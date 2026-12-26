---
stage: M7
requires: [M6]
artifact: scalar-costs.md
---
# M7 · Measure scalar costs

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../02_implementation/M6_scalar-integration/output/integration.md` and `../../02_implementation/M6_scalar-integration/output/check.md`
- Reference — `../../../docs/benchmark-plan.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Preserve the scalar revision. Measure cold and warm costs, setup, client and server resources, network profiles and concurrency. Reconcile transfers and investigate regressions.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/scalar-costs.md`
- `output/check.md`

## Check
Each reported configuration links reproducible counts and uncertainty. Missing measurements and negative outcomes are explicit.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are [M8 · Evaluate the vector-valued variant](../../03_evaluation/M8_vector-fss/CONTEXT.md) and [M9 · Compare variants and baselines](../../03_evaluation/M9_comparisons/CONTEXT.md).
