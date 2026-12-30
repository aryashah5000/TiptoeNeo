---
type: experiment
title: "m1-metis-snapshot · Can two builds reproduce every real slot?"
status: complete
---
# m1-metis-snapshot · Can two builds reproduce every real slot?

## Inputs

[Issue 9](https://github.com/aryashah5000/TiptoeNeo/issues/9) requires identical slot order and digest, exactly one slot per real ID and rejection of invalid replicas before publication. Use the [#8 manifest and full passage embeddings](../m1-exact-smoke/CONTEXT.md), without any queries. [The runner](../../../private-vector-search/retrieval/build_snapshot.py) checks the source SHA-256 values. Use synthetic 128-dimensional fixtures for the negative cases.

## Process

Run from `/Users/aryashah/Projects/tiptoe` at base `a30a5477c1f49e14f4d17f68aa6dbb619706ba2a` with the accompanying local [snapshot implementation](../../../private-vector-search/retrieval/snapshot.py). Apple M5 Pro, 15 logical CPUs, 24 GiB RAM, macOS 26.6 ARM64, no added process limits. Python 3.13.18, NumPy 2.2.6, faiss-cpu 1.11.0.post1, PyMetis 2025.2.2. Use the [setup instructions](../../../private-vector-search/retrieval/README.md#offline-metis-test-snapshot) and a separate mypy 2.5.0 environment for static checks.

- Preserve ascending dense ID order. Normalize 384-dimensional rows in float64 and convert to float32. Train FAISS IndexIVFFlat for normalized inner product with 2,048 lists, 8 iterations, a maximum of 64 training points per centroid and seed 20261229. One train/add thread, six search threads and four probed lists. Keep 16 approximate neighbors after self removal. Use the sorted, unweighted, undirected union.
- Run METIS k-way with seed 20261229 and 1,000 partitions. Sort each partition by dense ID. The public limit is 100. Pad to the largest occupancy. Configuration B uses signed int16 coordinates at scale 16384, ties to even, 32-bit ring configuration, uint32 IDs and boolean validity. Padding has zero coordinates, ID and validity.
- Recompute the graph and partition independently for each replica. Read back each stored layout, check validity, dense IDs, occupancy, slot order and digest against the builder's pin. Compare both ID matrices. Save counts, graph settings, input hashes and binding on the server. Only public fields go to the client.

```sh
/private/tmp/m1env/bin/python private-vector-search/retrieval/build_snapshot.py /private/tmp/m1-data /private/tmp/m1-snapshot-2 offline-2
/private/tmp/m1-type/bin/mypy --python-executable /private/tmp/m1env/bin/python --ignore-missing-imports --cache-dir /private/tmp/m1-mypy private-vector-search/retrieval
/private/tmp/m1env/bin/python -m unittest discover -s private-vector-search/retrieval -v
```

## Outputs

All times UTC on 2026-12-30 (December 29 in New York).

- 00:52:05–00:52:06. Type checking passed all nine files. All 15 tests passed, including seven [snapshot tests](../../../private-vector-search/retrieval/test_snapshot.py). Both commands exited 0.
- 00:52:00–00:53:21. Final replay exited 0. Both final builds matched the [historical run](../m1-metis-initial/CONTEXT.md) with private test layout SHA-256 `de6e506d8e62e77a9ca260d97010da2ac7c00ae3093922267e422f51e28eb0f9`. The final two `ids.npy` files both had SHA-256 `d38426df185f0ec7fc07ee39a7f4d73434f08793810647027f2bcd478e409fb2`.

The first line below is the content of `client.json`. The next two lines are offline diagnostics from the runner.

```text
{"schema": "metis-b-v1", "layout_binding": "offline-2", "N": 1000000, "C": 1000, "S": 1030, "d": 384, "metric": "cosine", "scale": 16384, "ring_bits": 32, "k_limit": 100, "router": null}
Occupancy min/mean/max 969 1000.0 1030
Padding 30000
```

Each replica has 1,030,000 slots of 773 bytes including a byte per boolean. The array payload occupies 796,190,000 bytes per replica, 1,592,380,000 combined before headers and metadata. The separate #8 manifest occupies 9,797,955 bytes including the dense-to-external ID mapping and query splits. Rebuild locally for exact assignment, validity and occupancy arrays. Keep these files outside version control.

## Check

**Pass for issue 9.** Each dense ID occurs exactly once. All counts are at least 100. Both final replicas have identical slot order and digest. The fixtures reject a 99-item partition, duplicated or swapped IDs, one changed validity flag, altered coordinates, stale datasets and malformed bindings. The negative-score fixture excludes all five zero padding slots. The public version is assigned independently from private content. No production binding, router, retrieval quality or cross-platform repeatability claim follows.
