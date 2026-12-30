---
type: experiment
title: "m1-exact-smoke · Do exhaustive and FAISS rankings agree?"
status: complete
---
# m1-exact-smoke · Do exhaustive and FAISS rankings agree?

## Inputs

[Issue 8](https://github.com/aryashah5000/TiptoeNeo/issues/8) requires ordered ID agreement. Use the [M1 input manifest and frozen ranking rule](../../../private-vector-search/retrieval/README.md). Seed 20261229. Compare top 100 on the first 100 training queries. Reserve validation and held-out queries for later authorized work.

## Process

Run from `/Users/aryashah/Projects/tiptoe` on 2026-12-29. Base `4709d6ed12656eaa1635922c2bd745086f5b43cc` plus the initial [implementation](../../../private-vector-search/retrieval/README.md). Native macOS 26.6 (25G72), ARM64 Apple M5 Pro, 15 logical CPUs, 24 GiB RAM, no explicit process caps. Python 3.13.18 with [pinned dependencies](../../../private-vector-search/retrieval/requirements.txt) and default CPU threading.

The [setup commands](../../../private-vector-search/retrieval/README.md) use Microsoft's MS MARCO passage ranking archives and the pinned MiniLM model. Input and selection SHA-256 values follow.

| File | SHA-256 |
|---|---|
| collection.tar.gz | `70667529e474322327d6441c8f7b621f2a805a7f6220897d9f80e5a8294bd62e` |
| queries.tar.gz | `05e4c62c9c8520cd695725340d4c990627fd1a92eb8a71b88e3c746031ba6de8` |
| collection.tsv | `86e0c5820be6b22280337a67e54cbb626645453d9ac3c377bac45abb81c5653d` |
| queries.train.tsv | `4583ebd42180bf0de26a06024d4679fdf627f33cce4b0048ae4c6fc85254506a` |
| manifest.json | `c27d2c60618f4ef9cf5979868d6a6c1f2a2764f66f80f546f2bc1eb77ce8795c` |

```sh
/private/tmp/m1env/bin/python -m unittest discover -s private-vector-search/retrieval -v
/private/tmp/m1env/bin/python private-vector-search/retrieval/sample.py /private/tmp/m1-data
/private/tmp/m1env/bin/python private-vector-search/retrieval/embed.py /private/tmp/m1-data /private/tmp/m1-model --limit 1000
/private/tmp/m1env/bin/python private-vector-search/retrieval/embed.py /private/tmp/m1-data /private/tmp/m1-model
```

For the final replay at `d52511725b4e06d240452346eef5ebebe1658f09`, repeat the unit test and full embed commands above. The runner checks the inputs and reads the completed float32 arrays from the manifest-specific cache. It recomputes the rankings. Check the digests before and after replay and type-check with mypy 2.5.0 in a separate environment.

```sh
shasum -a 256 /private/tmp/m1-data/manifest.json /private/tmp/m1-data/full/*/*.npy
/private/tmp/m1-type/bin/mypy --python-executable /private/tmp/m1env/bin/python --ignore-missing-imports --cache-dir /private/tmp/m1-mypy private-vector-search/retrieval
```

## Outputs

Times through the initial full run are UTC on December 29. The final checks were on December 30 UTC.

| UTC | Result |
|---|---|
| 06:03:46 | Seven tests passed, exit 0. |
| 06:03:58–06:04:05 and 06:04:29–06:04:39 | Two manifest builds exited 0 with identical digests. |
| 06:04:08–06:04:17 | First 1,000 sampled passages. All 100 ordered lists matched, exit 0. Local rankings.npy SHA-256 `5db1d9972d4739f52a941449250daa4e6e167e167a3c1b0a369bee93c4e8b4a3`. |
| 06:04:17–approximately 22:58 | Original run logged 1,000,000 passages, 100 queries and matching top 100 for all probes. End time from file modification. Original process exit status unavailable after handoff. |
| Dec 30 00:27:41–00:27:49 | Full replay exited 0. All 100 lists matched. The rankings digest was unchanged. |
| Dec 30 00:27:46–00:27:54 | All eight tests passed including stale cache rejection. The runtime environment lacked mypy. The separate type checker passed all six files. Both successful commands exited 0. |

The full run produced the following local files under `full/<manifest SHA-256>/`.

| File | Shape | SHA-256 |
|---|---|---|
| passages.npy | 1,000,000 × 384 | `99a72da6f36486393c7956418ba8104ce1c21768529b4b1f158f9d6e425b26bd` |
| queries.npy | 100 × 384 | `4b43b0070fb1c82004c84f73cdc8e2d185e2b770160b2f1c7d5e813366a03d97` |
| rankings.npy | 100 × 100 | `0937b94fdd5f70b080beae776066ecade2b517d59d753f27e7d6b9d6839f5d12` |

## Check

**Pass for issue 8.** Exhaustive NumPy and FAISS FlatIP agreed at every ordered position under the frozen tie rule. The replay reused the embeddings. It checks ranking reproducibility and leaves independent re-encoding and held-out retrieval quality untested.
