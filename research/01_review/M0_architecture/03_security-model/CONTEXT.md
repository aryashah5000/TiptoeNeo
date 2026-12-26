---
stage: R3
requires: [R2]
artifact: security.md
---
# R3 · Define the privacy obligations

Follow the [research contract](../../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../../01_review/M0_architecture/02_architecture-review/output/architecture.md` and `../../../01_review/M0_architecture/02_architecture-review/output/check.md`
- Reference — `../../../../docs/SPEC.md`, `../../../../docs/assumptions.md`. Read only sections relevant to this check.
- Reference — `../../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Specify per-participant views, allowed outputs and leakage. Cover repeated requests, observable timing, logs and composition. Separate proof obligations from tests.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/security.md`
- `output/check.md`

## Check
Each privacy statement has a stated assumption and either evidence or an explicit open obligation.

Apply the [verdict and failure rules](../../../CONTEXT.md). On pass continue within M0 to [R4 · Check dependency feasibility](../../../01_review/M0_architecture/04_dependency-feasibility/CONTEXT.md) and [R6 · Prioritize unresolved risks](../../../01_review/M0_architecture/06_risk-register/CONTEXT.md).
