---
type: evidence
stage: M0
issue: 7
date: 2026-12-28
revision: 2e24f65e25e9ccb6d543f5c664f52683e894b5ca
---
# M0 · Feasibility review and owner decision

## Scope and revision

Codex reviewed [issue 7](https://github.com/aryashah5000/TiptoeNeo/issues/7) under the [M0 grant](../authorization.md) on `m0`. The revision above pins R1–R6 and the [design](../../../../docs/SPEC.md). R7 and this closeout are part of the same working change.

## Findings

**Recommend independent validation of retrieval quality and native dependencies.** All seven reviews passed. The design has an implementation order and explicit tests for failure. The reviews establish no working service, measured advantage or security guarantee.

### Seven review outcomes

| Evidence | Verdict | What the review established and what remains open |
|---|---|---|
| [R1 · Literature](../01_literature-review/output/literature.md) | [pass](../01_literature-review/output/check.md) | Seven systems compared. The Tiptoe++ metric discrepancy requires separate ANN recall and hit-rate reporting. Dataset reproduction remains open. |
| [R2 · Architecture](../02_architecture-review/output/architecture.md) | [pass](../02_architecture-review/output/check.md) | The share sums and repeated selection are conditionally consistent given matching replicas, correct arithmetic and valid occupancy. Native interoperability remains open. |
| [R3 · Privacy](../03_security-model/output/security.md) | [pass](../03_security-model/output/check.md) | Allowed client and server views are defined. Joint histories, correlated shares, observable failures and timing still need formal and implementation evidence. |
| [R4 · Dependencies](../04_dependency-feasibility/output/compatibility.md) | [pass](../04_dependency-feasibility/output/check.md) | Pinned source supports scalar integer types and a custom 32-bit dispatch path. The client example lacks 32-bit dispatch. Neither platform was built. |
| [R5 · Costs](../05_complexity-analysis/output/cost-model.md) | [pass](../05_complexity-analysis/output/check.md) | A conditional model covers both full scans, private selection, directional traffic and resource use. Worked counts are projections. |
| [R6 · Risks](../06_risk-register/output/risks.md) | [pass](../06_risk-register/output/check.md) | Ten P0 and three P1 risks have exit tests and decision triggers. All remain open. |
| [R7 · Roadmap](../07_implementation-plan/output/plan.md) | [pass](../07_implementation-plan/output/check.md) | M1–M10 map to tickets, modules, platforms, fixtures, runner templates, tests and failure responses. Executable project targets await implementation. |

### Assumptions and unresolved obligations

[ASSUMED A1–A4](../../../../docs/assumptions.md) cover independent semi-honest parties without collusion, matching immutable replicas and router, authenticated endpoints and availability of permitted representative data. Revisit these premises if operators share telemetry, versions diverge, trust stores change or sampling terms differ.

All [claims](../../../../docs/research-claims.md) remain **UNVERIFIED**. Keep the [open questions](../../../../docs/open-questions.md) open until a linked result or owner decision resolves each one.

| Priority and scope | Blocker and disposition |
|---|---|
| P0 · C2 · M1 | Freeze permitted data, splits, ANN comparator, margin, graph, router ties and precision. Reject deficient layouts. A missed held-out floor blocks M6. Isolate layout, routing and quantization losses. |
| P0 · C1 · M2–M5 | Rebuild on macOS ARM64 and Linux. Check serialized pairs, arithmetic bounds and all scoring fields, then native B1 parity and signed tournament results. A failure stops the dependent chain. |
| P0 · C3 · M6 | Test external client-only decoding, session isolation and size invariance first against synthetic fixtures. Failure blocks integrated benchmarking. Formal composition and timing justification remain independent obligations even if tests pass. |
| P1 · C4 · M7 and M9 | Reconcile actual client and peer costs, preprocessing and storage under matched quality. Missing evidence prevents a comparative claim. Preserve adverse results. |
| P1 · C5 · M8–M10 | Select and independently validate a vector variant, preserve scalar reproduction and require separate privacy support before comparative publication claims. |

## Reproduction

From `/Users/aryashah/Projects/tiptoe` inspect each linked artifact alongside its verdict. Run `python3 -I _tools/links.py` and `python3 -I _tools/status.py` from that root. Each exited 0 at closeout. Verify the printed R1–R7 and M0 states explicitly. The status tool reports technical evidence only. No prototype or benchmark ran.

## Limitations and next decision

The owner may authorize either branch, both independently, or neither.

- [M1 · Plaintext retrieval](../../../02_implementation/M1_plaintext-retrieval/CONTEXT.md) starts with [#8](https://github.com/aryashah5000/TiptoeNeo/issues/8), a reproducible sample and exact retrieval oracle. This tests whether the quality target is attainable.
- [M2 · Scalar dependencies](../../../02_implementation/M2_scalar-dpf/CONTEXT.md) starts with [#14](https://github.com/aryashah5000/TiptoeNeo/issues/14), reproducible native and Linux builds. Synthetic fixtures keep this path independent of M1.

M6 needs both M1 and M5. No implementation, architecture change, paid infrastructure or release is authorized by this review. Stop for owner review under the [workspace contract](../../../../CONTEXT.md).
