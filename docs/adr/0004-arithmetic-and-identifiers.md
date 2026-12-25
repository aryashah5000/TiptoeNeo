# Prefer configuration B for the private search prototype

Use 32-bit ring arithmetic with 14 fractional bits per normalized coordinate as the design target. This lets both endpoints of the normalized range fit in signed 16-bit storage while leaving room for signed score differences. This decision revises the 64-bit target in the original [handoff](../../private_vector_search_agent_handoff/CONTEXT.md) and [draft specification](../../private_vector_search_agent_handoff/SPEC.md) for the proposed implementation.

## Comparison plan

| Configuration | Ring bits | Fractional bits per operand | Purpose |
|---|---:|---:|---|
| A | 64 | 16 | Original correctness reference |
| B | 32 | 14 | Preferred configuration |
| C | 32 | 12 | Precision comparison |
| D | 32 | 8 | Lower precision comparison |

For B the coordinate scale is 16,384 and the score scale is 268,435,456. Compare each configuration against its own exact integer oracle. Measure ranking changes against the floating-point reference. Equal rankings across scales are not required. The [compact storage trials](0002-compact-snapshots.md) vary total coordinate width separately.

Before relying on B, validate bounds for each supported dimension, including signed differences, and test the 32-bit Google DPF outputs, custom Semi2k build, direct B1 persistence and tournament comparisons together. Benchmark all four configurations. Compatibility, retrieval quality and cost savings remain unverified.

## Identifiers and observable sizes

Use dense unsigned 32-bit global item IDs stable within a snapshot. Check capacity at publication. Preserve unsigned interpretation through client decoding and count any server-side mapping to external identifiers in storage totals.

Apply the [public size policy](0002-compact-snapshots.md#serving-layout-and-precision-experiments) to every configuration. For a fixed public shape, varying embedding values, queries, selected partitions, scores or winners must leave observable sizes unchanged.
