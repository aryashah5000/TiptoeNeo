---
type: object
cluster: evaluation
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: quality-eval/get-fig10-mrr.py
---
# MRR results

The legacy MRR JSON stores five named quality measurements.

## Why this shape

Figure 9 expects specific keys for its quality series.

## Shape

The scorer reads ranked logs and the first listed judgment per query, then writes JSON consumed by fig9.

## Connected to

[Figure 9](../evaluation/figure.md)

## If you change this

- **Hits** — Check rank cutoff, output keys and Figure 9 lookup.
- **Does not hit** — The benchmark latency writer.

## Surfaces

[quality-eval/get-fig10-mrr.py:27](../../../quality-eval/get-fig10-mrr.py#L27) · [quality-eval/mrr.py:6](../../../quality-eval/mrr.py#L6) · [quality-eval/mrr.py:28](../../../quality-eval/mrr.py#L28) · [plots/plot.py:435](../../../plots/plot.py#L435)

## See

[quality-eval/get-fig10-mrr.py:20](../../../quality-eval/get-fig10-mrr.py#L20)
