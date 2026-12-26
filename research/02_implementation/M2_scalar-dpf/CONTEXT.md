---
stage: M2
requires: [M0]
artifact: scalar.md
---
# M2 · Validate scalar dependencies

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../01_review/M0_architecture/output/review.md` and `../../01_review/M0_architecture/output/check.md`
- Reference — `../../../docs/SPEC.md`, `../../../docs/adr/0004-arithmetic-and-identifiers.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Pin CPU builds and test serialized scalar pairs in C++ using synthetic inputs. Cover C=3 and 4, unused indices, zero, negative and maximum residues. Compare A and B.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/scalar.md`
- `output/check.md`

## Check
All domain points match the independent oracle, including [0,0,7,0] at target 2 for beta 7. Record actual per-party sizes and build evidence.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are [M3 · Check local scoring](../../02_implementation/M3_private-scoring/CONTEXT.md).
