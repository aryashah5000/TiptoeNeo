fail: M1 still requires routing, quantization comparisons and held-out quality checks.
# M1 · Retrieval verdict

**Issue 8 passes.** Codex reviewed the [oracle evidence](retrieval.md) on 2026-12-29 (New York) at revision `d52511725b4e06d240452346eef5ebebe1658f09` against the [M1 contract](../CONTEXT.md).

- Two manifest builds agree. The seeded passage mapping and disjoint training, validation and held-out query sets are reproducible.
- Synthetic checks cover cutoff ties and rejection of zero, nonfinite and wrong-dimension vectors.
- The [full comparison and replay](../../../experiments/m1-exact-smoke/CONTEXT.md#outputs) matched all 100 ordered top-100 lists on one million 384-dimensional passages.

**Issue 9 passes.** Codex reviewed the [snapshot evidence](retrieval.md#versioned-metis-snapshots) on 2026-12-29 (New York) at base `a30a5477c1f49e14f4d17f68aa6dbb619706ba2a` with the local builder. Both final million-passage replicas agree. All 1,000 partitions exceed the public limit of 100. The [test and build record](../../../experiments/m1-metis-snapshot/CONTEXT.md) covers invalid snapshots, padding and client metadata.

The selected offline layout passes occupancy. No held-out quality checks have run. M6 remains blocked.
