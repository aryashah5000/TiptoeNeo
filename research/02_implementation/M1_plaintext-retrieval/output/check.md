fail: M1 still requires partition occupancy and held-out quality checks.
# M1 · Retrieval verdict

**Issue 8 passes.** Codex reviewed the [oracle evidence](retrieval.md) on 2026-12-29 (New York) at revision `d52511725b4e06d240452346eef5ebebe1658f09` against the [M1 contract](../CONTEXT.md).

- Two manifest builds agree. The seeded passage mapping and disjoint training, validation and held-out query sets are reproducible.
- Synthetic checks cover cutoff ties and rejection of zero, nonfinite and wrong-dimension vectors.
- The [full comparison and replay](../../../experiments/m1-exact-smoke/CONTEXT.md#outputs) matched all 100 ordered top-100 lists on one million 384-dimensional passages.

No partition occupancy or held-out quality check was authorized by this ticket. M6 remains blocked.
