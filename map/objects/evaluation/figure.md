---
type: object
cluster: evaluation
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: plots/plot.py
---
# Figure 9

The fig9 plotting function combines quality data and performance series.

## Why this shape

The comparison joins independent measurements at plotting time.

## Shape

The plots CLI passes parsed performance data and the quality file to fig9.

## Connected to

[MRR results](../evaluation/mrr.md)

## If you change this

- **Hits** — Check CLI argument handling and the plotted series.
- **Does not hit** — Server preprocessing.

## Surfaces

[plots/plot.py:430](../../../plots/plot.py#L430) · [plots/plot.py:634](../../../plots/plot.py#L634) · [plots/plot.py:642](../../../plots/plot.py#L642)

## See

[plots/plot.py:409](../../../plots/plot.py#L409)
