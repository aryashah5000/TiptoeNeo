"""Encode the pinned passage sample and cross-check exact training rankings."""

import argparse
import json
from pathlib import Path

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

from oracle import cross_check
from sample import DIMENSION, MODEL, REVISION, rows, sha256

PROGRESS_INTERVAL = 10_000
MODEL_HASHES = {
    "model.onnx": "6fd5d72fe4589f189f8ebc006442dbb529bb7ce38f8082112682524616046452",
    "tokenizer.json": "be50c3628f2bf5bb5e3a7f17b1f74611b2561a3a27eeab05e5aa30f411572037",
}


def pool(hidden, mask):
    weights = mask[..., None].astype(np.float32)
    return (hidden * weights).sum(axis=1) / weights.sum(axis=1)


class Encoder:
    def __init__(self, model):
        for file, digest in MODEL_HASHES.items():
            if sha256(model / file) != digest:
                raise ValueError(f"unexpected {file}")
        self.tokenizer = Tokenizer.from_file(str(model / "tokenizer.json"))
        self.tokenizer.enable_truncation(max_length=256)
        self.tokenizer.enable_padding()
        self.session = ort.InferenceSession(model / "model.onnx", providers=["CPUExecutionProvider"])

    def encode(self, texts):
        tokens = self.tokenizer.encode_batch(texts)
        inputs = {
            "input_ids": np.array([token.ids for token in tokens]),
            "attention_mask": np.array([token.attention_mask for token in tokens]),
            "token_type_ids": np.array([token.type_ids for token in tokens]),
        }
        hidden, = self.session.run(None, inputs)
        return pool(hidden, inputs["attention_mask"])


def encode_rows(encoder, path, ids, output):
    shape = (len(ids), DIMENSION)
    if output.exists():
        cached = np.load(output, mmap_mode="r")
        if cached.shape != shape or cached.dtype != np.float32:
            raise ValueError(f"expected float32 cache with shape {shape} at {output}")
        return cached
    temp = output.with_suffix(".partial")
    positions = {idx: i for i, idx in enumerate(ids)}
    vectors = np.lib.format.open_memmap(temp, mode="w+", dtype="float32", shape=shape)
    batch = []
    next_report = PROGRESS_INTERVAL
    for idx, text in rows(path):
        if idx not in positions:
            continue
        batch.append((positions.pop(idx), text))
        if len(batch) == 32 or not positions:
            offsets, texts = zip(*batch)
            vectors[list(offsets)] = encoder.encode(list(texts))
            batch.clear()
            completed = len(ids) - len(positions)
            if completed >= next_report or not positions:
                print(f"{output.name}: {completed} / {len(ids)}", flush=True)
                next_report += PROGRESS_INTERVAL
        if not positions:
            break
    if positions:
        raise ValueError("missing rows")
    vectors.flush()
    temp.replace(output)
    return vectors


def run(root, model, limit):
    manifest = json.loads((root / "manifest.json").read_text())
    if manifest["dimension"] != DIMENSION:
        raise ValueError("unexpected embedding dimension")
    if (manifest["model"], manifest["revision"]) != (MODEL, REVISION):
        raise ValueError("unexpected model")
    for file, digest in manifest["files"].items():
        if sha256(root / file) != digest:
            raise ValueError(f"changed input {file}")
    encoder = Encoder(model)
    output = root / ("full" if not limit else f"smoke-{limit}")
    output = output / sha256(root / "manifest.json")
    output.mkdir(exist_ok=True, parents=True)
    ids = manifest["ids"]
    if limit is not None and not 100 <= limit <= len(ids["passages"]):
        raise ValueError("expected 100 <= limit <= passage count")
    passages = ids["passages"][:limit]
    queries = ids["train"][:100]
    vectors = encode_rows(encoder, root / "collection.tsv", passages, output / "passages.npy")
    probes = encode_rows(encoder, root / "queries.train.tsv", queries, output / "queries.npy")
    rankings = cross_check(vectors, probes, DIMENSION, 100)
    np.save(output / "rankings.npy", rankings)
    print(f"Matched top 100 for {len(probes)} training queries across {len(passages)} passages")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("model", type=Path)
    parser.add_argument("--limit", type=int, help="smoke test on first N sampled passages")
    args = parser.parse_args()
    run(args.root, args.model, args.limit)
