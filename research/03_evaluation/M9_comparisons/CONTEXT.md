---
stage: M9
requires: [M7, M8]
artifact: comparisons.md
---
# M9 · Compare variants and baselines

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../03_evaluation/M7_scalar-benchmarks/output/scalar-costs.md` and `../../03_evaluation/M7_scalar-benchmarks/output/check.md`
- Working — `../../03_evaluation/M8_vector-fss/output/vector.md` and `../../03_evaluation/M8_vector-fss/output/check.md`
- Reference — `../../../docs/benchmark-plan.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Use matched workloads for both variants and eligible baselines. Record ablations, confidence intervals, cost assumptions, trade-offs, exclusions and unsuccessful runs.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/comparisons.md`
- `output/check.md`

## Check
Every figure links to a reproducible record, and comparisons disclose differences in quality, trust, scope and output.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are [M10 · Assemble the paper and artifact](../../03_evaluation/M10_publication/CONTEXT.md).
