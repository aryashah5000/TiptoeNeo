---
type: experiment
title: "m1-ceiling-strict · Does strict global order transfer to validation?"
status: failed
---
# m1-ceiling-strict · Does strict global order transfer to validation?

## Inputs

The [validation sweep](../m1-ceiling/CONTEXT.md) uses 1,000 validation queries, the #8 passage cache and the same CPU environment. The first attempt called the strict [cross_check](../../../private-vector-search/retrieval/oracle.py) used for #8 before computing any coverage.

## Process

From `/Users/aryashah/Projects/tiptoe` at base `f0c826757d9c6db5f33feda99f0ee0fce9ad7268` plus the intermediate #10 runner, 2026-12-30 04:51:46 UTC, failed by 04:52:44 UTC (exit 1).

```sh
/private/tmp/m1env/bin/python private-vector-search/retrieval/ceiling.py /private/tmp/m1-data /private/tmp/m1-model /private/tmp/m1-snapshot-2 /private/tmp/m1-ceiling
```

## Outputs

The strict comparator halted at validation row 565 (zero-based). NumPy and FAISS reversed ranks 64 and 65. No reported prefix ends between them. No coverage was calculated. This intermediate runner was not retained. To replay the strict check after the [final run](../m1-ceiling/CONTEXT.md), run the command below from the same root.

```sh
PYTHONPATH=private-vector-search/retrieval /private/tmp/m1env/bin/python - <<'PY'
import numpy as np
from oracle import cross_check
from build_snapshot import MANIFEST
items = np.load(f"/private/tmp/m1-data/full/{MANIFEST}/passages.npy", mmap_mode="r")
cross_check(items, np.load("/private/tmp/m1-ceiling-final/queries.npy"), k=100)
PY
```

The strict replay ran 04:54:27–04:55:12 UTC on the same date and reproduced the same failure at row 565, exit 1.

## Check

**Fail for complete ordered agreement.** Preserve both rankings for the full validation set and measure set differences at all requested cutoffs. Keep the #8 strict acceptance check unchanged and use its exhaustive NumPy order as the reference. Do not extrapolate the #8 training sample's complete agreement to other queries.
