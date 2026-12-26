---
stage: M5
requires: [M4]
artifact: tournament.md
---
# M5 · Validate signed tournament selection

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../02_implementation/M4_b1-import/output/import.md` and `../../02_implementation/M4_b1-import/output/check.md`
- Reference — `../../../docs/SPEC.md`, `../../../docs/adr/0004-arithmetic-and-identifiers.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Differential-test quantized tuples, negative and extreme differences, odd tails, equal maxima, high invalid scores, high-bit IDs, S=4 with k=3 and full occupancy. Inspect data access and openings.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/tournament.md`
- `output/check.md`

## Check
Exact ordered distinct IDs match the oracle for every fixture and seeded case. No invalid winner, exposed intermediate position or secret-dependent address.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are [M6 · Integrate the scalar service](../../02_implementation/M6_scalar-integration/CONTEXT.md). M6 needs both M1 and M5.
