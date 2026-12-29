"""Prepare a local reproducible MS MARCO passage and query manifest."""

import argparse
import hashlib
import json
import random
from pathlib import Path

SEED = 20261229
DIMENSION = 384
MODEL = "sentence-transformers/all-MiniLM-L6-v2"
REVISION = "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"


def sha256(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def rows(path):
    with path.open(encoding="utf-8") as file:
        for line in file:
            idx, text = line.rstrip("\n").split("\t", 1)
            yield int(idx), text


def select(root, count, sizes, seed):
    rng = random.Random(seed)
    population = 0
    for idx, _ in rows(root / "collection.tsv"):
        if idx != population:
            raise ValueError("expected dense passage IDs in ascending order")
        population += 1
    passages = sorted(rng.sample(range(population), count))

    seen = set()
    query_ids = set()
    unique = []
    for idx, text in rows(root / "queries.train.tsv"):
        if idx in query_ids:
            raise ValueError("duplicate query ID")
        query_ids.add(idx)
        key = " ".join(text.casefold().split())
        if key and key not in seen:
            seen.add(key)
            unique.append(idx)
    ids = rng.sample(unique, sum(sizes))
    train, validation, _ = sizes
    end = train + validation
    return dict(passages=passages, train=ids[:train], validation=ids[train:end], held_out=ids[end:])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    files = {f: sha256(args.root / f) for f in ("collection.tsv", "queries.train.tsv")}
    ids = select(args.root, 1_000_000, (100_000, 5_000, 10_000), SEED)
    manifest = dict(ids=ids, files=files, seed=SEED, model=MODEL, revision=REVISION,
                    dimension=DIMENSION, normalization="L2", order="descending inner product, ascending dense ID")
    (args.root / "manifest.json").write_text(json.dumps(manifest) + "\n")
