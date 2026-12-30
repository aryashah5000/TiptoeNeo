---
type: evidence
stage: M1
issues: [8, 9, 10]
date: 2026-12-29
revision: d52511725b4e06d240452346eef5ebebe1658f09
---
# M1 · Exact retrieval oracle and offline snapshots

## Scope and revision

Codex worked on [issue 8](https://github.com/aryashah5000/TiptoeNeo/issues/8) under the [M1 grant](../authorization.md) after the [M0 pass](../../../01_review/M0_architecture/output/check.md). The replay used the [Python implementation](../../../../private-vector-search/retrieval/README.md) at the revision above.

## Findings

- **EXPERIMENTALLY_VERIFIED** · Two builds produced identical manifests. Each records the sorted one-million-passage mapping from dense ID to MS MARCO passage ID and the exact membership of training (100,000), validation (5,000) and held-out (10,000) query sets. Sampling uses seed 20261229 and de-duplicates query text before splitting. This independently drawn sample does not reproduce the original Tiptoe++ IDs.
- **EXPERIMENTALLY_VERIFIED** · Eight tests passed. They cover a 128-dimensional cutoff tie, invalid vectors on either side, 384-dimensional ordered search, result count validation, padding-aware pooling, reproducible disjoint sampling, ambiguous query IDs and stale caches.
- **EXPERIMENTALLY_VERIFIED** · All 100 training probes returned identical ordered top-100 IDs both on the first 1,000 passages and on the entire million-passage sample. A replay on the saved embeddings reproduced the rankings file byte for byte. Exhaustive float32 inner products and FAISS FlatIP use identical L2-normalized vectors. Equal scores favor smaller dense IDs even at the cutoff.

## Reproduction

See the [experiment record](../../../experiments/m1-exact-smoke/CONTEXT.md) for source hashes, environment, root commands and results. The [runner instructions](../../../../private-vector-search/retrieval/README.md) pin all-MiniLM-L6-v2 revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, preprocessing, selection and tie rules. The local manifest, texts, embeddings and rankings stay outside version control.

## Versioned METIS snapshots

Codex implemented [issue 9](https://github.com/aryashah5000/TiptoeNeo/issues/9) under the [continued grant](../authorization.md#issue-9) at base `a30a5477c1f49e14f4d17f68aa6dbb619706ba2a` plus the accompanying [offline builder](../../../../private-vector-search/retrieval/build_snapshot.py). The revision in the header identifies the earlier oracle replay.

- **EXPERIMENTALLY_VERIFIED** · The [snapshot experiment](../../../experiments/m1-metis-snapshot/CONTEXT.md) rebuilt the full layout four times. Each of the million dense unsigned IDs occupies exactly one valid slot. The 1,000 partitions hold 969 to 1,030 real items each, with 30,000 padded slots total. All layout digests agreed.
- **EXPERIMENTALLY_VERIFIED** · The [publication checks](../../../../private-vector-search/retrieval/test_snapshot.py) reject low occupancy, duplicate IDs, replica changes and invalid bindings. Only public dimensions, numerical and schema fields, the independent layout version and an absent router marker reach the offline client file. Private counts and digests remain server-side.

## Single-partition ceiling

Under the [issue 10 grant](../authorization.md#issue-10), Codex measured 1,000 validation queries at base `f0c826757d9c6db5f33feda99f0ee0fce9ad7268` plus the [evaluation code](../../../../private-vector-search/retrieval/ceiling.py).

- **EXPERIMENTALLY_VERIFIED** · Mean maximum ANN Recall@10 was 69.19%, 66.37% and 63.78% for 500, 1,000 and 2,000 partitions respectively. The [experiment](../../../experiments/m1-ceiling/CONTEXT.md) reports all six cutoffs, intervals, query-level files and separate relevance metrics. Local search attained each predicted maximum.
- **EXPERIMENTALLY_VERIFIED** · [Strict rank agreement failed](../../../experiments/m1-ceiling-strict/CONTEXT.md) on validation. Three adjacent swaps left every evaluated top-k set unchanged. With 1,000 partitions, 51 of 1,000 queries had a judged hit at ten. Only 73 queries retained any positive in the corpus.

## Limitations and next decision

The oracle smoke test measures agreement, independent of retrieval quality. No held-out queries were evaluated. [Claim C2](../../../../docs/research-claims.md) remains unverified pending separate authorized work on routing, quantization and the held-out quality gate.
