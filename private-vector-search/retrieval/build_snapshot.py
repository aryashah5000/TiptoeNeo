"""Independently build two replicas from the pinned issue 8 corpus."""

import argparse
import json
from pathlib import Path

import numpy as np

from sample import DIMENSION, sha256
from snapshot import build, graph_settings, load_replica, publish, write_replica

MANIFEST = "c27d2c60618f4ef9cf5979868d6a6c1f2a2764f66f80f546f2bc1eb77ce8795c"
EMBEDDINGS = "99a72da6f36486393c7956418ba8104ce1c21768529b4b1f158f9d6e425b26bd"


def run(root, destination, binding):
    manifest = root / "manifest.json"
    corpus = root / "full" / MANIFEST / "passages.npy"
    if sha256(manifest) != MANIFEST or sha256(corpus) != EMBEDDINGS:
        raise ValueError("expected issue 8 mapping and embeddings")
    items = np.load(corpus, mmap_mode="r")
    destination.mkdir(mode=0o700)
    for side in ("left", "right"):
        print(f"Building {side}", flush=True)
        layout = build(items, DIMENSION, 1000, MANIFEST)
        write_replica(destination / side, layout)
        actual = layout.digest
        if side == "left":
            digest = actual
        print(side, actual, flush=True)
        del layout

    left = load_replica(destination / "left")
    right = load_replica(destination / "right")
    client = publish(left, right, digest, binding)
    np.testing.assert_array_equal(left.ids, right.ids)
    sizes = left.valid.sum(axis=1)
    private = dict(layout_binding=binding, digest=digest, occupancy=sizes.tolist(),
                   mapping=MANIFEST, embeddings=EMBEDDINGS, graph=graph_settings(len(items)))
    (destination / "server.json").write_text(json.dumps(private) + "\n")
    (destination / "client.json").write_text(json.dumps(client) + "\n")
    print(client)
    print("Occupancy min/mean/max", sizes.min(), sizes.mean(), sizes.max())
    print("Padding", left.valid.size - len(items))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("binding", help="fresh public version offline-N independent of content")
    args = parser.parse_args()
    run(args.root, args.destination, args.binding)
