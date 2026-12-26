---
stage: M6
requires: [M1, M5]
artifact: integration.md
---
# M6 · Integrate the scalar service

Follow the [research contract](../../CONTEXT.md) within the authorized scope.

## Inputs
- Working — `../../02_implementation/M1_plaintext-retrieval/output/retrieval.md` and `../../02_implementation/M1_plaintext-retrieval/output/check.md`
- Working — `../../02_implementation/M5_secure-top-k/output/tournament.md` and `../../02_implementation/M5_secure-top-k/output/check.md`
- Reference — `../../../docs/SPEC.md`, `../../../docs/adr/0005-implementation-boundaries.md`. Read only sections relevant to this check.
- Reference — `../../_templates/evidence.md`.

## Process
1. Confirm authorization, prerequisite verdicts and nonempty inputs. Stop on missing evidence.
2. Run two independent parties and an external client through library and CLI. Exercise valid queries, interleaving, replay, wrong identities, stale snapshots and interrupted cleanup. Inspect message types and public sizes.
3. Record the reviewed revision, evidence links, limitations and exact reproduction commands for executable work.

## Outputs
- `output/integration.md`
- `output/check.md`

## Check
Authorized queries match the routed oracle and deliver only ordered IDs to the correct client. Invalid sessions disclose nothing, private files are cleaned and size invariance is checked.

Apply the [verdict and failure rules](../../CONTEXT.md). After owner review, eligible successors are [M7 · Measure scalar costs](../../03_evaluation/M7_scalar-benchmarks/CONTEXT.md).
