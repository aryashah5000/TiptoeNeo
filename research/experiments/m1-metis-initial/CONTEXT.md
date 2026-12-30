---
type: experiment
title: "m1-metis-initial · Initial replica comparison"
status: historical
---
# m1-metis-initial · Initial replica comparison

## Inputs

Same [inputs, graph settings and host](../m1-metis-snapshot/CONTEXT.md) as the final replay. Base `a30a5477c1f49e14f4d17f68aa6dbb619706ba2a` with an earlier local runner.

## Process

From `/Users/aryashah/Projects/tiptoe` on 2026-12-30 UTC.

```sh
/private/tmp/m1env/bin/python private-vector-search/retrieval/build_snapshot.py /private/tmp/m1-data /private/tmp/m1-snapshot-1 offline-1
```

## Outputs

00:50:36–00:51:37. First pair of independent builds passed, exit 0. The initial runner preceded stricter binding syntax, the explicit slot order check at publication and the graph settings field on disk.

Both replicas produced layout SHA-256 `de6e506d8e62e77a9ca260d97010da2ac7c00ae3093922267e422f51e28eb0f9`.

## Check

The initial comparison passed. The intermediate source was not retained, so this run cannot be replayed exactly. Use the [final independent rebuilds](../m1-metis-snapshot/CONTEXT.md#outputs) for acceptance.
