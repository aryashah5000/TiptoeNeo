---
stage: R2
requires: [R1]
artifact: architecture.md
---
# R2 · Trace the proposed architecture

Follow the [research contract](../../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../../01_review/M0_architecture/01_literature-review/output/literature.md` and `../../../01_review/M0_architecture/01_literature-review/output/check.md`
- Reference — `../../../../docs/SPEC.md`, `../../../../docs/open-questions.md`. Read only sections relevant to this check.
- Reference — `../../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Trace snapshot creation, routing, key distribution, scoring, import and delivery. Identify mismatched assumptions and classify each consequential claim.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/architecture.md`
- `output/check.md`

## Check
Every boundary has a producer, consumer, shape, permitted disclosure and unresolved test.

Apply the [verdict and failure rules](../../../CONTEXT.md). On pass continue within M0 to [R3 · Define the privacy obligations](../../../01_review/M0_architecture/03_security-model/CONTEXT.md) and [R6 · Prioritize unresolved risks](../../../01_review/M0_architecture/06_risk-register/CONTEXT.md).
