# Research claim register

These are hypotheses. Each claim needs a scoped [evidence record](../research/_templates/evidence.md) linked to the source revision, reviewed proof or [experiment](../research/experiments/CONTEXT.md).

| ID | Claim to test | Status | Evidence required |
|---|---|---|---|
| C1 | Configuration B supports the complete arithmetic and B1 path | UNVERIFIED | Bounds, build, differential and interoperability results |
| C2 | Retrieval meets the [quality floor](benchmark-plan.md#research-hypothesis-and-acceptance) | UNVERIFIED | Frozen baseline and held-out results |
| C3 | The scalar system meets the [privacy objective](SPEC.md) | UNVERIFIED | Formal argument plus implementation and observation checks |
| C4 | Client costs and total traffic are competitive at matched quality | UNVERIFIED | Measured link and client records |
| C5 | Vector-valued FSS preserves semantics and privacy | UNVERIFIED | Separate proof, tests and matched experiments |

Use ASSUMED for a premise, UNVERIFIED for an open claim, SOURCE_VERIFIED for pinned source behavior, MATHEMATICALLY_VERIFIED for reviewed reasoning, EXPERIMENTALLY_VERIFIED for reproducible observations and REFUTED for contrary evidence. Split claims when evidence supports only part. No category implies another.
