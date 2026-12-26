---
type: object
cluster: evaluation
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: search/protocol/logging.go
---
# Performance CSV

Benchmark records contain positional latency and throughput fields.

## Why this shape

The plotting parser distinguishes latency and throughput by filename and expects specific header positions.

## Shape

Go benchmark writers emit records. Python parseCsv reads positional columns.

## Connected to

[Figure 9](../evaluation/figure.md)

## If you change this

- **Hits** — Update CSV writers and the plot parser together.
- **Does not hit** — The relevance judgments used by MRR.

## Surfaces

[search/protocol/bench.go:57](../../../search/protocol/bench.go#L57) · [search/protocol/bench.go:156](../../../search/protocol/bench.go#L156) · [plots/plot.py:47](../../../plots/plot.py#L47) · [plots/plot.py:68](../../../plots/plot.py#L68)

## See

[search/protocol/logging.go:154](../../../search/protocol/logging.go#L154)
