---
type: evidence
stage: M1
issue: 8
date: 2026-12-29
revision: d52511725b4e06d240452346eef5ebebe1658f09
---
# M1 · Exact retrieval oracle

## Scope and revision

Codex worked on [issue 8](https://github.com/aryashah5000/TiptoeNeo/issues/8) under the [M1 grant](../authorization.md) after the [M0 pass](../../../01_review/M0_architecture/output/check.md). The replay used the [Python implementation](../../../../private-vector-search/retrieval/README.md) at the revision above.

## Findings

- **EXPERIMENTALLY_VERIFIED** · Two builds produced identical manifests. Each records the sorted one-million-passage mapping from dense ID to MS MARCO passage ID and the exact membership of training (100,000), validation (5,000) and held-out (10,000) query sets. Sampling uses seed 20261229 and de-duplicates query text before splitting. This independently drawn sample does not reproduce the original Tiptoe++ IDs.
- **EXPERIMENTALLY_VERIFIED** · Eight tests passed. They cover a 128-dimensional cutoff tie, invalid vectors on either side, 384-dimensional ordered search, result count validation, padding-aware pooling, reproducible disjoint sampling, ambiguous query IDs and stale caches.
- **EXPERIMENTALLY_VERIFIED** · All 100 training probes returned identical ordered top-100 IDs both on the first 1,000 passages and on the entire million-passage sample. A replay on the saved embeddings reproduced the rankings file byte for byte. Exhaustive float32 inner products and FAISS FlatIP use identical L2-normalized vectors. Equal scores favor smaller dense IDs even at the cutoff.

## Reproduction

See the [experiment record](../../../experiments/m1-exact-smoke/CONTEXT.md) for source hashes, environment, root commands and results. The [runner instructions](../../../../private-vector-search/retrieval/README.md) pin all-MiniLM-L6-v2 revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, preprocessing, selection and tie rules. The local manifest, texts, embeddings and rankings stay outside version control.

## Limitations and next decision

The oracle smoke test measures agreement, independent of retrieval quality. No held-out queries were evaluated. [Claim C2](../../../../docs/research-claims.md) remains unverified pending separate authorized work on layout, routing, quantization and the held-out quality gate.
