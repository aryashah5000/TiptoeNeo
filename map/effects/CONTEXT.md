# Choose cards by change

## Inputs
- Working — [affected flow](../processes/_index.md).
- Reference — [card schema](../_meta/schema.md).

## Process
1. Pick a changed object on either side and read that card’s direct impacts and exclusions.
2. Follow the linked process upstream to writers and downstream to readers. Check external consumers with the owner before moving files.

| Change area | Input cards | Output cards |
|---|---|---|
| [Build the serving layout](../processes/serving.md) | [Text cluster files](../objects/corpus/files.md) | [In-memory Corpus](../objects/corpus/data.md), [PIR addresses](../objects/search/addresses.md), [TiptoeHint](../objects/search/hint.md) |
| [Run a client search](../processes/request.md) | [Query embedding message](../objects/search/query.md), [TiptoeHint](../objects/search/hint.md), [PIR addresses](../objects/search/addresses.md) | [Retrieved URL results](../objects/search/result.md) |
| [Compute legacy MRR](../processes/quality.md) | [Quality run configuration](../objects/evaluation/config.md) | [MRR results](../objects/evaluation/mrr.md) |
| [Render Figure 9](../processes/plot.md) | [Performance CSV](../objects/evaluation/logs.md), [MRR results](../objects/evaluation/mrr.md) | [Figure 9](../objects/evaluation/figure.md) |

## Outputs
Update the affected cards and these links.

## Check
Verify each change route against the cited source in both directions.
