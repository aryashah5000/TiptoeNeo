"""Validation-only, exact single-partition retrieval ceiling."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from build_snapshot import EMBEDDINGS, MANIFEST
from embed import Encoder, encode_rows
from oracle import normalize, normalized_items, ranking_pairs
from sample import DIMENSION, SEED, sha256
from snapshot import build, load_replica, publish

KS = (1, 5, 10, 20, 50, 100)
QRELS = "641b3c9391ea19e4a3d9e3284299f07be6725ff2dd11591a3d4d3f293db17cf2"
LAYOUT = "de6e506d8e62e77a9ca260d97010da2ac7c00ae3093922267e422f51e28eb0f9"


def compare_prefixes(reference, alternate):
    """Number of queries whose top-k membership differs for each cutoff."""
    return {k: int(np.any(np.sort(reference[:, :k]) != np.sort(alternate[:, :k]), axis=1).sum())
            for k in KS}


def best_partition(groups, top):
    if (top.ndim != 1 or not len(top) or top.dtype.kind not in "ui"
            or top.min() < 0 or top.max() >= len(groups) or np.unique(top).size != len(top)):
        raise ValueError("expected distinct global neighbor IDs")
    counts = np.bincount(groups[top])
    winner = int(counts.argmax())
    return winner, int(counts[winner]) / len(top)


def evaluate(query, top, groups, slots, vectors, relevant):
    """Score a normalized query in its winning partition with no quantization."""
    winner, coverage = best_partition(groups, top)
    ids = slots[winner]
    scores = np.einsum("ij,j->i", vectors[ids], query)
    ranked = ids[np.lexsort((ids, -scores))[:len(top)]]
    if np.intersect1d(ranked, top).size / len(top) != coverage:
        raise ValueError("local ranking did not attain the ceiling")
    hits = np.array([item in relevant for item in ranked])
    discount = 1 / np.log2(np.arange(2, len(top) + 2))
    ideal = discount[:len(relevant)].sum()
    return dict(partition=winner, coverage=coverage, hit=int(hits.any()),
                rr=1 / (int(hits.argmax()) + 1) if hits.any() else 0.0,
                ndcg=float(discount[hits].sum() / ideal) if ideal else 0.0)


def judgments(records, queries, passages):
    dense = {pid: i for i, pid in enumerate(passages)}
    relevant: dict[int, set[int]] = {qid: set() for qid in queries}
    judged = set()
    for line in records:
        qid, _, pid, label = map(int, line.split())
        if qid in relevant and label > 0:
            judged.add(qid)
            if pid in dense:
                relevant[qid].add(dense[pid])
    return relevant, judged


def summarize(rows):
    # Resample the same validation indices for every C and k.
    coverage = np.array([row["coverage"] for row in rows])
    rng = np.random.default_rng(SEED)
    means = rng.choice(coverage, size=(2000, len(rows))).mean(axis=1)
    lower, upper = np.quantile(means, [0.025, 0.975])
    result = dict(mean=coverage.mean(), low=lower, high=upper)
    for field in ("hit", "rr", "ndcg"):
        for subset, flag in (("all", None), ("judged", "judged"), ("retained", "retained")):
            values = [row[field] for row in rows if not flag or row[flag]]
            result[f"{field}_{subset}"] = sum(values) / len(values) if values else None
    return result


def measure(layout, vectors, queries, query_ids, rankings, relevant, judged, output):
    count = len(layout.ids)
    slots = [layout.real_items(i)[0] for i in range(count)]
    groups = np.empty(len(vectors), dtype=np.int32)
    for i, ids in enumerate(slots):
        groups[ids] = i
    np.save(output / f"groups-{count}.npy", groups)
    print(count, layout.digest, min(map(len, slots)), max(map(len, slots)), flush=True)

    summary = {}
    with (output / f"queries-{count}.csv").open("x", newline="") as file:
        for k in KS:
            rows = []
            for qid, query, ranking in zip(query_ids, queries, rankings, strict=True):
                row = evaluate(query, ranking[:k], groups, slots, vectors, relevant[qid])
                rows.append(dict(qid=qid, C=count, k=k, judged=int(qid in judged),
                                 retained=int(bool(relevant[qid])), **row))
            if k == KS[0]:
                writer = csv.DictWriter(file, fieldnames=list(rows[0]))
                writer.writeheader()
            writer.writerows(rows)
            summary[k] = summarize(rows)
    return dict(digest=layout.digest, metrics=summary)


def run(root, model, snapshot, output):
    raw = root / "full" / MANIFEST / "passages.npy"
    manifest = root / "manifest.json"
    qrels = root / "qrels.train.tsv"
    source = root / "queries.train.tsv"
    if sha256(manifest) != MANIFEST or sha256(raw) != EMBEDDINGS or sha256(qrels) != QRELS:
        raise ValueError("expected pinned #8 corpus, manifest and MS MARCO judgments")
    data = json.loads(manifest.read_text())
    if sha256(source) != data["files"][source.name]:
        raise ValueError("query source changed")
    left = load_replica(snapshot / "left")
    publish(left, load_replica(snapshot / "right"), LAYOUT, "offline-2")

    output.mkdir(mode=0o700)
    query_ids = data["ids"]["validation"][:1000]
    with qrels.open() as file:
        relevant, judged = judgments(file, query_ids, data["ids"]["passages"])
    print("Queries, judged, retained", len(query_ids), len(judged), sum(map(bool, relevant.values())))
    np.save(output / "query_ids.npy", query_ids)
    queries = encode_rows(Encoder(model), source, query_ids, output / "queries.npy")
    items = np.load(raw, mmap_mode="r")
    vectors = normalized_items(items, DIMENSION)
    normalized = normalize(queries, DIMENSION)
    pairs = list(ranking_pairs(vectors, normalized, max(KS)))
    rankings = np.array([exact for exact, _ in pairs], dtype=np.uint32)
    alternate = np.array([flat for _, flat in pairs], dtype=np.uint32)
    np.save(output / "rankings.npy", rankings)
    np.save(output / "faiss.npy", alternate)
    print("Order differences (zero-based)", np.argwhere(rankings != alternate).tolist())
    print("Set differences", compare_prefixes(rankings, alternate), flush=True)
    results = {}
    for count in (1000, 500, 2000):
        layout = left if count == 1000 else build(items, DIMENSION, count, MANIFEST)
        results[count] = measure(layout, vectors, normalized, query_ids, rankings,
                                 relevant, judged, output)
        del layout
    (output / "summary.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("root", "model", "snapshot", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    run(args.root, args.model, args.snapshot, args.output)
