---
stage: R6
requires: [R2, R3, R4, R5]
artifact: risks.md
---
# R6 · Prioritize unresolved risks

Follow the [research contract](../../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../../01_review/M0_architecture/02_architecture-review/output/architecture.md` and `../../../01_review/M0_architecture/02_architecture-review/output/check.md`
- Working — `../../../01_review/M0_architecture/03_security-model/output/security.md` and `../../../01_review/M0_architecture/03_security-model/output/check.md`
- Working — `../../../01_review/M0_architecture/04_dependency-feasibility/output/compatibility.md` and `../../../01_review/M0_architecture/04_dependency-feasibility/output/check.md`
- Working — `../../../01_review/M0_architecture/05_complexity-analysis/output/cost-model.md` and `../../../01_review/M0_architecture/05_complexity-analysis/output/check.md`
- Reference — `../../../../docs/research-claims.md`, `../../../../docs/open-questions.md`. Read only sections relevant to this check.
- Reference — `../../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Review one upstream finding at a time. Rank by severity and blocked dependency. Record evidence, proposed resolution and acceptance test.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/risks.md`
- `output/check.md`

## Check
Every blocking finding identifies an affected milestone, next test and owner decision if scope changes.

Apply the [verdict and failure rules](../../../CONTEXT.md). On pass continue within M0 to [R7 · Plan implementation](../../../01_review/M0_architecture/07_implementation-plan/CONTEXT.md).
