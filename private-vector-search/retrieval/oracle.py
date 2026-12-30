"""Exhaustive cosine search with an independent FAISS FlatIP check."""

import faiss
import numpy as np

from sample import DIMENSION


def normalize(rows, dimension):
    values = np.asarray(rows, dtype=np.float64)
    if values.ndim != 2 or values.shape[1] != dimension or not values.size:
        raise ValueError("expected nonempty matrix of the configured dimension")
    if not np.isfinite(values).all():
        raise ValueError("nonfinite coordinate")
    scale = np.max(np.abs(values), axis=1, keepdims=True)
    if (scale == 0).any():
        raise ValueError("zero vector")
    values = values / scale
    return (values / np.linalg.norm(values, axis=1, keepdims=True)).astype(np.float32)


def flat_top(index, query, k):
    # A heap can drop smaller IDs tied at the cutoff. Expand until all are seen.
    count = min(k + 1, index.ntotal)
    while True:
        scores, ids = index.search(query[None], count)
        if count == index.ntotal or scores[0, -1] < scores[0, k - 1]:
            return ids[0, np.lexsort((ids[0], -scores[0]))[:k]]
        count = min(count * 2, index.ntotal)


def normalized_items(items, dimension):
    vectors = np.empty((len(items), dimension), dtype=np.float32)
    for start in range(0, len(items), 8192):
        vectors[start:start + 8192] = normalize(items[start:start + 8192], dimension)
    return vectors


def ranking_pairs(vectors, queries, k):
    """Compare the same normalized inputs without discarding either order."""
    dimension = vectors.shape[1]
    index = faiss.IndexFlatIP(dimension)
    index.add(vectors)
    for query in queries:
        scores = np.einsum("ij,j->i", vectors, query)
        cutoff = np.partition(scores, -k)[-k]
        ids = np.flatnonzero(scores >= cutoff)
        ordered = ids[np.argsort(-scores[ids], kind="stable")[:k]]
        flat = flat_top(index, query, k)
        yield ordered, flat


def cross_check(items, queries, dimension=DIMENSION, k=10):
    if type(k) is not int or not 1 <= k <= min(100, len(items)) or len(items) > 2**32:
        raise ValueError("invalid k or corpus size")
    queries = normalize(queries, dimension)
    vectors = normalized_items(items, dimension)
    results = []
    for i, (ordered, flat) in enumerate(ranking_pairs(vectors, queries, k)):
        if not np.array_equal(ordered, flat):
            raise ValueError(f"query {i}: NumPy {ordered} differs from FAISS {flat}")
        results.append(ordered)
    return np.asarray(results, dtype=np.uint32)
