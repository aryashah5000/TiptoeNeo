---
stage: M10
requires: [M9]
artifact: publication.md
---
# M10 · Assemble the paper and artifact

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../03_evaluation/M9_comparisons/output/comparisons.md` and `../../03_evaluation/M9_comparisons/output/check.md`
- Reference — `../../../docs/research-claims.md`, `../../../docs/benchmark-plan.md`, `../../../docs/adr/0006-first-paper-scope.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Trace each paper claim to evidence. Rebuild tables and figures independently and record data permissions, limitations and unresolved obligations. Prepare the local artifact only.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/publication.md`
- `output/check.md`

## Check
Assess engineering, hypotheses and publication separately. Require reproducible figures and formal support for privacy claims. External release remains with the owner.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are none.
