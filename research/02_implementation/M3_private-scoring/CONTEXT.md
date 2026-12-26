---
stage: M3
requires: [M2]
artifact: scoring.md
---
# M3 · Check local scoring

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../02_implementation/M2_scalar-dpf/output/scalar.md` and `../../02_implementation/M2_scalar-dpf/output/check.md`
- Reference — `../../../docs/SPEC.md`, `../../../docs/adr/0002-compact-snapshots.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Use independent synthetic replicas and an isolated exact oracle. Compare all three ordered arrays for each target, negative coordinates, padding and unsigned IDs. Inspect public traces.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/scoring.md`
- `output/check.md`

## Check
Zero mismatches across the recorded suite, equal public schedules, no inter-party scoring transfers and no reconstruction in the serving path.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are [M4 · Verify direct B1 import](../../02_implementation/M4_b1-import/CONTEXT.md).
