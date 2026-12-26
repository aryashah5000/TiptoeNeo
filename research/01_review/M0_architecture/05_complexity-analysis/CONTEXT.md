---
stage: R5
requires: [R4]
artifact: cost-model.md
---
# R5 · Account for computation and traffic

Follow the [research contract](../../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../../01_review/M0_architecture/04_dependency-feasibility/output/compatibility.md` and `../../../01_review/M0_architecture/04_dependency-feasibility/output/check.md`
- Reference — `../../../../docs/SPEC.md`, `../../../../docs/benchmark-plan.md`. Read only sections relevant to this check.
- Reference — `../../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Separate client work, per-party work, setup, online transfers, file traffic, storage and peak memory. Label estimates and state units, reuse and scaling assumptions.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/cost-model.md`
- `output/check.md`

## Check
Every cost term has a unit, owner, frequency and measurement plan without double counting.

Apply the [verdict and failure rules](../../../CONTEXT.md). On pass continue within M0 to [R6 · Prioritize unresolved risks](../../../01_review/M0_architecture/06_risk-register/CONTEXT.md).
