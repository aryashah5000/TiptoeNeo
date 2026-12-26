---
stage: M4
requires: [M3]
artifact: import.md
---
# M4 · Verify direct B1 import

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../02_implementation/M3_private-scoring/output/scoring.md` and `../../02_implementation/M3_private-scoring/output/check.md`
- Reference — `../../../docs/SPEC.md`, `../../../docs/adr/0005-implementation-boundaries.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Test a standalone helper against native fixtures, then import external residues and actual M3 fixtures in both parties. Check native layout, positioned reads, corruption and session isolation.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/import.md`
- `output/check.md`

## Check
Native and externally authored files preserve each expected residue and computation. Wrong headers, lengths, roles and sessions fail closed. No private-input resharing.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are [M5 · Validate signed tournament selection](../../02_implementation/M5_secure-top-k/CONTEXT.md).
