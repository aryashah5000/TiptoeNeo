---
stage: R1
requires: []
artifact: literature.md
---
# R1 · Compare published systems

This is the first substage of an authorized M0 review.

## Inputs
- Working — `../../../../docs/open-questions.md`
- Reference — `../../../../docs/references.md`, `../../../../docs/benchmark-plan.md`. Read only sections relevant to this check.
- Reference — `../../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Choose primary reports and pinned implementations. Separate reported numbers from reproductions and compare client storage, traffic, trust, disclosure and workload.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/literature.md`
- `output/check.md`

## Check
Each comparison has a source, measurement definition and explicit gaps.

Apply the [verdict and failure rules](../../../CONTEXT.md). On pass continue within M0 to [R2 · Trace the proposed architecture](../../../01_review/M0_architecture/02_architecture-review/CONTEXT.md).
