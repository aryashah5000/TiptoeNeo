---
type: experiment
title: "m1-ceiling · How much of each exact top k can one partition cover?"
status: complete
---
# m1-ceiling · How much of each exact top k can one partition cover?

## Inputs

[Issue 10](https://github.com/aryashah5000/TiptoeNeo/issues/10) measures the [oracle router](../../../GLOSSARY.md#language) before routing and quantization. Predeclare C = 1,000 (the [#9 layout](../m1-metis-snapshot/CONTEXT.md)), 500 and 2,000 to halve and double the baseline, with all other graph settings fixed. Use k = 1, 5, 10, 20, 50 and 100. Select the first 1,000 validation queries in [#8 manifest](../m1-exact-smoke/CONTEXT.md) draw order for a [preliminary evaluation](../../../docs/benchmark-plan.md#retrieval-experiments). Do not evaluate held-out queries until the router, comparator and margin are frozen. Use ascending dense ID to break equal scores, smallest partition ID to break equal coverage. Compute judged hits on exact float search within the winning partition separately.

## Process

From `/Users/aryashah/Projects/tiptoe`, base `f0c826757d9c6db5f33feda99f0ee0fce9ad7268` plus the accompanying [evaluation code](../../../private-vector-search/retrieval/ceiling.py). Apple M5 Pro, macOS 26.6 ARM64, 15 logical CPUs, 24 GiB RAM, no added process limits. Use the [#9 dependencies](../m1-metis-snapshot/CONTEXT.md), Python 3.13.18 and [setup commands](../../../private-vector-search/retrieval/README.md#single-partition-ceiling-on-validation-queries). MS MARCO qrels.train.tsv SHA-256 `641b3c9391ea19e4a3d9e3284299f07be6725ff2dd11591a3d4d3f293db17cf2`.

```sh
/private/tmp/m1env/bin/python private-vector-search/retrieval/ceiling.py /private/tmp/m1-data /private/tmp/m1-model /private/tmp/m1-snapshot-2 /private/tmp/m1-ceiling-final
/private/tmp/m1env/bin/python -m unittest discover -s private-vector-search/retrieval -v
/private/tmp/m1-type/bin/mypy --check-untyped-defs --python-executable /private/tmp/m1env/bin/python --ignore-missing-imports --cache-dir /private/tmp/m1-mypy private-vector-search/retrieval
```

Use the exact global top 100 once per query. For each k, count how many IDs in the prefix land in each partition. Divide the largest count by k and verify it against the actual overlap from exact float search in the winning partition. Compute the mean over all 1,000 queries. Use the 2.5th and 97.5th percentiles of 2,000 bootstrap means, sampling queries with replacement with seed 20261229. Use common resampled indices across C and k. These intervals capture query sampling variability conditional on each fixed layout.

Map judged passage IDs through the pinned sample manifest. Among 1,000 validation queries, 619 have a positive in the source judgments and 73 retain a positive in this corpus. Compute hit rate as the fraction with at least one judged positive in the local top k. Unjudged items count as misses. Binary NDCG uses the number of retained positives capped at k for the ideal list, and zero when none survive. Report all-query, source-judged and retained-positive denominators separately. Sparse judgments and sampling limit interpretation.

## Outputs

The [strict attempt](../m1-ceiling-strict/CONTEXT.md) stopped at the first ordering difference. The final evaluation ran 04:53:10–04:55:24 UTC on 2026-12-30 and exited 0. It preserved both orders and used the same exhaustive NumPy scores and dense-ID tie rule. FAISS swapped adjacent ranks 64–65, 67–68 and 32–33 on validation rows 565, 643 and 708 respectively (zero-based rows, one-based ranks). All six top-k sets agreed for all 1,000 queries. Complete order agreement is limited to the earlier training smoke test. A replay of the [#8 full command](../m1-exact-smoke/CONTEXT.md#process) at 04:53:16–04:53:27 UTC returned 0 and reproduced that earlier rankings digest. All 21 retrieval tests and type checks on 11 files passed in the same window, exit 0.

The [original layout](../m1-metis-snapshot/CONTEXT.md) was loaded and checked against its pinned digest. The two additional layouts use the same graph construction and seed, built offline for analysis only. Their partition maps are saved for subsequent comparisons.

| C | Real items per partition | Layout SHA-256 |
|---|---|---|
| 500 | 1,940–2,060 | `8067807e4d391a0ab2a280f491027d0ff5dacfb8b0eacc434b6b652b7968b249` |
| 1000 | 969–1,030 | `de6e506d8e62e77a9ca260d97010da2ac7c00ae3093922267e422f51e28eb0f9` |
| 2000 | 483–515 | `01a2d2a22f0505da59ccc922dee6fd4d91f3f206ffcf095c580d2343fd5ae764` |

### Mean best single-partition coverage

Values are percentages with 95% bootstrap intervals. Each query can choose a different best partition for each k.

| k | C = 500 | C = 1,000 | C = 2,000 |
|---|---|---|---|
| 1 | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] |
| 5 | 74.12 [72.64, 75.66] | 71.64 [70.08, 73.26] | 69.44 [67.86, 71.02] |
| 10 | 69.19 [67.63, 70.81] | 66.37 [64.80, 68.06] | 63.78 [62.18, 65.45] |
| 20 | 64.23 [62.65, 65.93] | 61.04 [59.45, 62.79] | 57.71 [56.10, 59.40] |
| 50 | 57.75 [56.16, 59.38] | 53.49 [51.92, 55.11] | 49.70 [48.18, 51.34] |
| 100 | 51.82 [50.33, 53.39] | 46.98 [45.52, 48.51] | 42.30 [40.93, 43.83] |

### Judged hit rate

Percentages use three denominators. This oracle maximizes overlap with exact neighbors, so increasing k may change the selected partition and lose a relevant item. MRR and NDCG are in [the aggregate output](summary.json).

| C | k | All 1,000 | Judged 619 | Retained 73 |
|---|---|---|---|---|
| 500 | 1 | 3.50 | 5.65 | 47.95 |
| 500 | 5 | 5.00 | 8.08 | 68.49 |
| 500 | 10 | 4.70 | 7.59 | 64.38 |
| 500 | 20 | 4.80 | 7.75 | 65.75 |
| 500 | 50 | 4.90 | 7.92 | 67.12 |
| 500 | 100 | 5.00 | 8.08 | 68.49 |
| 1000 | 1 | 3.50 | 5.65 | 47.95 |
| 1000 | 5 | 4.80 | 7.75 | 65.75 |
| 1000 | 10 | 5.10 | 8.24 | 69.86 |
| 1000 | 20 | 4.90 | 7.92 | 67.12 |
| 1000 | 50 | 5.10 | 8.24 | 69.86 |
| 1000 | 100 | 5.10 | 8.24 | 69.86 |
| 2000 | 1 | 3.50 | 5.65 | 47.95 |
| 2000 | 5 | 4.50 | 7.27 | 61.64 |
| 2000 | 10 | 4.90 | 7.92 | 67.12 |
| 2000 | 20 | 4.60 | 7.43 | 63.01 |
| 2000 | 50 | 4.60 | 7.43 | 63.01 |
| 2000 | 100 | 4.50 | 7.27 | 61.64 |

### Local data for the router comparison

The [file schema](../../../private-vector-search/retrieval/README.md#single-partition-ceiling-on-validation-queries) identifies query IDs, group maps and ordered rankings. Keep these under `/private/tmp/m1-ceiling-final` outside Git. Temporary files can be rebuilt using the commands above. The tracked summary contains aggregate metrics only.

| File | SHA-256 |
|---|---|
| faiss.npy | `2d70d8270d29695c84dfb31d749bc5f0b3032b26b512267e873a99a0adb01078` |
| groups-1000.npy | `4f38ea599da2cf96ebdd236049ef7d83a0ca138b5f9ee1c2b0bcef0ee7ac10d1` |
| groups-2000.npy | `ea5c6245967d27476b1cde042f1aeeee83813dbfffe42fdfa61acb25305e7f09` |
| groups-500.npy | `3f0204583afe0d844b911f83e00f7105dfe2b866406af08d21fa119f24bb0a7a` |
| queries-1000.csv | `cab7d2be59e0ee319fba7abe85ea00053dcb89d0f7eadd26d655ee3f56a5443a` |
| queries-2000.csv | `544aa92f43f42a468c5df265bd106da59528566c1fd8a24f1df813ebeeb417b1` |
| queries-500.csv | `b7c56bd75f6d68df063e3ca2d962f69fbcfabd9c5f24accca6666809e2714d5e` |
| queries.npy | `ac77d551ec3727e8240848091053efcad792a0a63d5356326c092ed441584527` |
| query_ids.npy | `30fbff4ef59bee47cea5122c2620dce505ec4b48568a8af86a8db2c93a6a3a4a` |
| rankings.npy | `964d0bd337595979baf3a64d9b361f164d5efb0858e4d85326fb93ff6da1bf9d` |
| summary.json | `21a217ed258d69233fdc2feb7dbac1a82123b0c196c71ca0c826f136c5025ca6` |

## Check

**Pass for issue 10.** The [hand-counted and tied fixtures](../../../private-vector-search/retrieval/test_ceiling.py) return 3/5 and 2/5. Local search attained the predicted overlap on all 18,000 query, layout and k combinations. At C = 1,000 even the best partition misses 33.63% of the global top ten on average. This limits any one-partition router on these validation queries. The quality gate still needs a frozen comparator and held-out evaluation.
