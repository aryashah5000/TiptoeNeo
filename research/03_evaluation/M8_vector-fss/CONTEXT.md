---
stage: M8
requires: [M7]
artifact: vector.md
---
# M8 · Evaluate the vector-valued variant

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../03_evaluation/M7_scalar-benchmarks/output/scalar-costs.md` and `../../03_evaluation/M7_scalar-benchmarks/output/check.md`
- Reference — `../../../docs/SPEC.md`, `../../../docs/adr/0006-first-paper-scope.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Keep the pinned scalar path intact. Record the reviewed variant, its assumptions and independent correctness and privacy evidence. Replay matched fixtures through the same selection and result interface.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/vector.md`
- `output/check.md`

## Check
Results match the corresponding oracle and separate evidence covers the variant. Escalate unresolved feasibility or changes in disclosure before proceeding.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are [M9 · Compare variants and baselines](../../03_evaluation/M9_comparisons/CONTEXT.md).
