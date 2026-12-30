"""Offline configuration B test snapshots. Keep the digest and slots server-side."""

import hashlib
import json
import re
from dataclasses import dataclass

import faiss
import numpy as np
import pymetis

from oracle import normalize
from sample import SEED

LIMIT = 100
SCALE = 16384
DEGREE = 16
SCHEMA = "metis-b-v1"
ITERATIONS = 8
TRAIN_PER_CENTROID = 64
SEARCH_THREADS = 6


def graph_settings(n):
    lists = min(2048, n // TRAIN_PER_CENTROID)
    return dict(index="IndexIVFFlat", metric="normalized inner product", nlist=lists,
                nprobe=min(4, lists), iterations=ITERATIONS,
                max_points_per_centroid=TRAIN_PER_CENTROID, train_threads=1,
                search_threads=SEARCH_THREADS, degree=DEGREE, order="ascending dense ID",
                edges="undirected union, sorted, unweighted", partitioner="METIS k-way",
                seed=SEED)


def partition(vectors, count):
    """Approximate cosine kNN, then the simple undirected union in CSR order."""
    n, d = vectors.shape
    settings = graph_settings(n)
    lists = settings["nlist"]
    index = faiss.IndexIVFFlat(faiss.IndexFlatIP(d), d, lists, faiss.METRIC_INNER_PRODUCT)
    index.cp.seed = SEED
    index.cp.niter = ITERATIONS
    index.cp.max_points_per_centroid = TRAIN_PER_CENTROID
    index.nprobe = settings["nprobe"]
    previous = faiss.omp_get_max_threads()
    try:
        faiss.omp_set_num_threads(1)
        index.train(vectors)
        index.add(vectors)
        faiss.omp_set_num_threads(SEARCH_THREADS)
        _, neighbors = index.search(vectors, DEGREE + 1)
    finally:
        faiss.omp_set_num_threads(previous)

    # Remove self even when duplicate vectors displace it from the first hit.
    rows = np.arange(n)[:, None]
    keep = (neighbors != rows) & (neighbors >= 0)
    keep[:, -1] &= keep[:, :-1].sum(axis=1) < DEGREE
    if not (keep.sum(axis=1) == DEGREE).all():
        raise ValueError("insufficient IVF neighbors")
    dst = neighbors[keep].reshape(n, DEGREE)
    edges = np.unique(np.concatenate(((rows * n + dst).ravel(), (dst * n + rows).ravel())))
    starts = np.searchsorted(edges, np.arange(n + 1) * n)
    graph = pymetis.CSRAdjacency(starts, edges % n)
    result = pymetis.part_graph(count, adjacency=graph, recursive=False,
                                options=pymetis.Options(seed=SEED))
    return np.asarray(result.vertex_part)


@dataclass(frozen=True)
class Layout:
    dataset: str
    coordinates: np.ndarray
    ids: np.ndarray
    valid: np.ndarray

    def real_items(self, part):
        mask = self.valid[part]
        return self.ids[part, mask], self.coordinates[part, mask]

    @property
    def digest(self):
        h = hashlib.sha256(json.dumps([SCHEMA, self.dataset, self.coordinates.shape,
                                      SCALE, LIMIT]).encode())
        for array in (self.coordinates, self.ids, self.valid):
            h.update(array.dtype.str.encode())
            h.update(array)
        return h.hexdigest()


def pack(vectors, assignments, count, dataset):
    n, d = vectors.shape
    if n > 2**32:
        raise ValueError("global ID overflow")
    if (assignments.shape != (n,) or assignments.dtype.kind not in "iu"
            or (assignments < 0).any() or (assignments >= count).any()):
        raise ValueError("expected one assignment per global ID")
    sizes = np.bincount(assignments.astype(np.int64), minlength=count)
    if sizes.min() < LIMIT:
        raise ValueError("partition occupancy below public limit")
    width = int(sizes.max())
    ids = np.zeros((count, width), dtype="<u4")
    valid = np.arange(width) < sizes[:, None]
    ids[valid] = np.argsort(assignments, kind="stable")
    coordinates = np.zeros((count, width, d), dtype="<i2")
    for part, size in enumerate(sizes):
        coordinates[part, :size] = np.rint(vectors[ids[part, :size]] * SCALE)
    return Layout(dataset, coordinates, ids, valid)


def build(items, dimension, count, dataset):
    n = len(items)
    if not 2 <= count <= n // LIMIT or n > 2**32:
        raise ValueError("invalid item or partition count")
    vectors = np.empty((n, dimension), dtype=np.float32)
    for i in range(0, n, 8192):
        vectors[i:i + 8192] = normalize(items[i:i + 8192], dimension)
    return pack(vectors, partition(vectors, count), count, dataset)


def publish(left, right, expected_digest, binding):
    """Return only client fields, given a trusted offline (digest, binding) pair."""
    if type(binding) is not str or not re.fullmatch(r"offline-[0-9]{1,16}", binding):
        raise ValueError("expected independent layout version")
    for replica in (left, right):
        valid, ids = replica.valid, replica.ids
        c, s, d = replica.coordinates.shape
        if (valid.shape != (c, s) or ids.shape != (c, s) or valid.dtype != np.bool_
                or ids.dtype != "<u4" or replica.coordinates.dtype != "<i2"):
            raise ValueError("invalid replica format")
        sizes = valid.sum(axis=1)
        if sizes.min() < LIMIT or sizes.max() != s:
            raise ValueError("invalid occupancy")
        if not np.array_equal(valid, np.arange(s) < sizes[:, None]):
            raise ValueError("invalid slot validity")
        n = int(sizes.sum())
        if not np.array_equal(np.sort(ids[valid]), np.arange(n)):
            raise ValueError("duplicate or missing ID")
        if np.any(valid[:, 1:] & (ids[:, 1:] <= ids[:, :-1])):
            raise ValueError("noncanonical slot order")
        if replica.digest != expected_digest:
            raise ValueError("replica digest mismatch")
    return dict(schema=SCHEMA, layout_binding=binding, N=n, C=c, S=s, d=d,
                metric="cosine", scale=SCALE, ring_bits=32, k_limit=LIMIT, router=None)


def write_replica(folder, layout):
    folder.mkdir(mode=0o700)
    (folder / "dataset").write_text(layout.dataset)
    for name in ("coordinates", "ids", "valid"):
        np.save(folder / name, getattr(layout, name), allow_pickle=False)


def load_replica(folder):
    def read(name):
        return np.load(folder / f"{name}.npy", mmap_mode="r", allow_pickle=False)
    return Layout((folder / "dataset").read_text(), read("coordinates"), read("ids"), read("valid"))
