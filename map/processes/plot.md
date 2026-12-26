---
type: process
status: verified
universe: live
revision: f420d1e
verified: 2026-12-25
consumes: ["../objects/evaluation/logs.md","../objects/evaluation/mrr.md"]
produces: ["../objects/evaluation/figure.md"]
---
# Render Figure 9

## Input → Movement → Output

[Performance CSV](../objects/evaluation/logs.md), [MRR results](../objects/evaluation/mrr.md) → render figure 9 → [Figure 9](../objects/evaluation/figure.md)

## Why this shape

The plot needs independent cost and quality inputs.

## Steps

1. Parse benchmark CSV files. [plots/plot.py:634](../../plots/plot.py#L634)
2. Dispatch Figure 9 with the MRR path. [plots/plot.py:642](../../plots/plot.py#L642)
3. Load quality series. [plots/plot.py:430](../../plots/plot.py#L430) · [plots/plot.py:435](../../plots/plot.py#L435)

## If you change this

- **Hits** — CSV and JSON readers and CLI.
- **Does not hit** — Raw query generation.

## Surfaces

Follow the linked input writers and output readers above.

## See

[Entry point](../../plots/plot.py#L634)
