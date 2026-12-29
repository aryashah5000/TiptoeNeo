fail: the million-passage comparison is pending and the M1 layout and quality checks remain untested.
# M1 · Retrieval verdict

Codex reviewed the [issue 8 evidence](retrieval.md) on 2026-12-29 at base `4709d6ed12656eaa1635922c2bd745086f5b43cc` plus the accompanying uncommitted implementation against the [M1 contract](../CONTEXT.md).

- Two manifest builds agree. Distinct training, validation and held-out memberships are reproducible.
- Synthetic checks and the [1,000-passage smoke test](../../../experiments/m1-exact-smoke/CONTEXT.md) pass. The full corpus check is pending.
- No partition occupancy or held-out quality check was authorized by this ticket. M6 remains blocked.
