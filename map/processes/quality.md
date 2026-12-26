---
type: process
status: verified
universe: live
revision: f420d1e
verified: 2026-12-25
consumes: ["../objects/evaluation/config.md"]
produces: ["../objects/evaluation/mrr.md"]
---
# Compute legacy MRR

## Input → Movement → Output

[Quality run configuration](../objects/evaluation/config.md) → compute legacy mrr → [MRR results](../objects/evaluation/mrr.md)

## Why this shape

Each retrieval variant needs its own ranked log.

## Steps

1. Update paths and run the variants. [quality-eval/run_quality_exp.sh:6](../../quality-eval/run_quality_exp.sh#L6) · [quality-eval/run_quality_exp.sh:8](../../quality-eval/run_quality_exp.sh#L8)
2. Parse ranked logs and judgments. [quality-eval/mrr.py:9](../../quality-eval/mrr.py#L9) · [quality-eval/mrr.py:28](../../quality-eval/mrr.py#L28)
3. Calculate per-variant results and write JSON. [quality-eval/get-fig10-mrr.py:20](../../quality-eval/get-fig10-mrr.py#L20) · [quality-eval/get-fig10-mrr.py:27](../../quality-eval/get-fig10-mrr.py#L27)

## If you change this

- **Hits** — Runner, result parser and plot keys.
- **Does not hit** — Server hint construction.

## Surfaces

Follow the linked input writers and output readers above.

## See

[Entry point](../../quality-eval/run_quality_exp.sh#L6)
