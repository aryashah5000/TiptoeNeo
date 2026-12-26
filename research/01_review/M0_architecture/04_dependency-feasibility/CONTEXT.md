---
stage: R4
requires: [R3]
artifact: compatibility.md
---
# R4 · Check dependency feasibility

Follow the [research contract](../../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../../01_review/M0_architecture/03_security-model/output/security.md` and `../../../01_review/M0_architecture/03_security-model/output/check.md`
- Reference — `../../../../docs/references.md`, `../../../../docs/adr/0004-arithmetic-and-identifiers.md`. Read only sections relevant to this check.
- Reference — `../../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Pin exact upstream sources. Inspect native ARM64 and Linux builds, A and B, B1 and external client support. Limit executable work to isolated synthetic probes. Capture commands, results and blockers.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/compatibility.md`
- `output/check.md`

## Check
Every required interface has a pin and evidence classification or a blocking issue and smallest next experiment.

Apply the [verdict and failure rules](../../../CONTEXT.md). On pass continue within M0 to [R5 · Account for computation and traffic](../../../01_review/M0_architecture/05_complexity-analysis/CONTEXT.md) and [R6 · Prioritize unresolved risks](../../../01_review/M0_architecture/06_risk-register/CONTEXT.md).
