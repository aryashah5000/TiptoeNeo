---
stage: M1
requires: [M0]
artifact: retrieval.md
---
# M1 · Validate plaintext retrieval

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../01_review/M0_architecture/output/review.md` and `../../01_review/M0_architecture/output/check.md`
- Reference — `../../../docs/SPEC.md`, `../../../docs/benchmark-plan.md`, `../../../docs/adr/0003-single-partition-retrieval.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Build the isolated Python oracle, versioned layout, METIS partitions and linear router. Compare global, oracle, routed and quantized results. Freeze validation choices before held-out tests.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/retrieval.md`
- `output/check.md`

## Check
All partitions satisfy the public limit and held-out quality meets the frozen floor. A miss blocks M6 and requires separate routing, layout and quantization diagnostics.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are [M6 · Integrate the scalar service](../../02_implementation/M6_scalar-integration/CONTEXT.md). M6 needs both M1 and M5.
