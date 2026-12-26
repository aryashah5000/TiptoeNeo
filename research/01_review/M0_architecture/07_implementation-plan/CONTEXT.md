---
stage: R7
requires: [R6]
artifact: plan.md
---
# R7 · Plan implementation

Follow the [research contract](../../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../../01_review/M0_architecture/06_risk-register/output/risks.md` and `../../../01_review/M0_architecture/06_risk-register/output/check.md`
- Reference — `../../../../docs/SPEC.md`, `../../../../docs/adr/0005-implementation-boundaries.md`. Read only sections relevant to this check.
- Reference — `../../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Map risks to concrete modules, platform and build dependencies, test fixtures, run commands and acceptance gates. Keep open decisions visible.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/plan.md`
- `output/check.md`

## Check
Each milestone has a bounded deliverable, dependencies, measurable tests and a response to failure.

Apply the [verdict and failure rules](../../../CONTEXT.md). On pass continue within M0 to [M0 · Review feasibility and plan delivery](../../../01_review/M0_architecture/CONTEXT.md).
