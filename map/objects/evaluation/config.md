---
type: object
cluster: evaluation
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: quality-eval/update_configs.py
---
# Quality run configuration

Five JSON configurations select offline search variants.

## Why this shape

The runner injects local data paths before invoking Python searches.

## Shape

update_configs rewrites tracked JSON files. The runner passes each to search.py.

## Connected to

[MRR results](../evaluation/mrr.md)

## If you change this

- **Hits** — Review the runner, config loader and each variant. Use an isolated checkout for runs.
- **Does not hit** — The online Go client.

## Surfaces

[quality-eval/update_configs.py:72](../../../quality-eval/update_configs.py#L72) · [quality-eval/run_quality_exp.sh:6](../../../quality-eval/run_quality_exp.sh#L6) · [cluster/kmeans/search.py:294](../../../cluster/kmeans/search.py#L294)

## See

[quality-eval/update_configs.py:20](../../../quality-eval/update_configs.py#L20)
