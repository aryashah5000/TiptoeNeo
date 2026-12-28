---
type: evidence
stage: R6
issue: 6
date: 2026-12-28
revision: f1a9b259745e3ee63aef44aea8fe31face0efc50
---
# R6 · Architectural risks and independent work

## Scope and revision

Codex reviewed [issue 6](https://github.com/aryashah5000/TiptoeNeo/issues/6) under the [R6 grant](../../authorization.md) on `m0`. The revision above pins [R2 architecture](../../02_architecture-review/output/check.md), [R3 privacy](../../03_security-model/output/check.md), [R4 dependencies](../../04_dependency-feasibility/output/check.md) and [R5 costs](../../05_complexity-analysis/output/check.md). All four reviews passed. [C1–C5](../../../../../docs/research-claims.md) remain **UNVERIFIED**. Each risk below is open. The priorities are review judgments, not measured probabilities.

## Findings

**Protect the two independent paths to M6.** A correct private implementation cannot rescue poor retrieval. A strong plaintext result cannot establish private execution. After M0 review and separate grants, test the retrieval floor in M1 and the scalar key path in M2 independently. Flag client-only delivery and the composed privacy argument for R7 planning now. A failure there could invalidate an otherwise correct service.

### Dependency boundaries

| If this remains unresolved | What it blocks | What can still proceed with authorization |
|---|---|---|
| M1 snapshot or quality | M1 pass, M6 integration and dependent evaluation | M2 → M3 → M4 → M5 on isolated synthetic fixtures, subject to each preceding pass |
| M2 keys, M3 scoring, M4 import or M5 selection | The failed stage and its successors along that chain, including M6 | M1 data preparation and retrieval validation |
| M6 delivery or disclosure | Affected integration checks and M7 onward if M6 fails. Missing formal evidence independently blocks C3. | Earlier component checks within their grants. Preserve partial results without claiming service privacy. |
| M7 measurement or M8 vector evidence | M7 failure blocks M8. M9 needs both M7 and M8, and M10 needs M9. | Retain verified scalar results if M8 fails. Report adverse measurements separately from missing measurements. |

The [catalog](../../../../CONTEXT.md) governs stage dependencies. The exits below resolve individual risks only. They neither replace stage checks nor authorize work.

### P0 · Correctness, disclosure and integration blockers

P0 covers failures that can invalidate a required output, privacy boundary or prerequisite for scalar integration. Within each branch investigate the earliest dependency first. The final column identifies a decision trigger for the owner if the proposed resolution cannot preserve the current scope.

| ID and affected milestone | Evidence and consequence | Proposed resolution and observable exit | Owner decision if needed |
|---|---|---|---|
| 01 · M1, M6 · C2/C3 | [R2 publication](../../02_architecture-review/output/architecture.md#trace-and-failure-contract) and [R3 views](../../03_security-model/output/security.md#permitted-views). A deficient partition or stale router can produce too few results or expose occupancy. | Validate every snapshot offline. Reject a 99-item partition and swapped slots or validity on one replica. Accept only matching versions with every count ≥ 100. Show that public metadata excludes counts and internal digest, and invalid k fails before routing. | Approve any change to public k, occupancy policy or client metadata. |
| 02 · M1 · C2 | [R2 retrieval](../../02_architecture-review/output/architecture.md#open-compatibility-claims). Single-partition routing and quantization may lose different neighbors. | Freeze permitted data and query IDs, splits, metric, graph, C, labels, tie rules, precision, ANN comparator and validated margin before held-out testing. Compare exact global, oracle-partition, routed and quantized results on identical queries. On a miss isolate layout, routing and quantization losses before retesting. Require held-out ANN Recall@10 at or above the [frozen floor](../../../../../docs/benchmark-plan.md#research-hypothesis-and-acceptance). | Review any change to the agreed margin, metric or single-partition design. Keep SIFT1M separate. |
| 03 · M2 → M3 · C1 | [R4 scalar keys](../../04_dependency-feasibility/output/compatibility.md#scalar-keys-and-ring-dispatch). Registered integer types do not establish serialized pair interoperability. | Pin native macOS ARM64 and Linux builds. Round-trip A and B keys for C = 3 and 4. At target 2, weight 7, require [0, 0, 7, 0]. Check every point against the oracle for zero, negative, maximum and selector weights. Keep C = 1 unverified until tested. | Review a library, platform or domain change. |
| 04 · M3, M5 · C1 | [R2 conditional sums](../../02_architecture-review/output/architecture.md#conditional-consistency). Wrong extension, wrap or mismatched slots can corrupt ranking despite correct keys. | Bound coordinates, padding, scores and signed differences for each enabled width and dimension. Check nearest-even boundaries and extrema against separate A–D integer oracles. In isolated fixtures require all S score, ID and validity sums to match, including high-bit IDs and padding. | Review changes to scale, ring or supported dimensions. |
| 05 · M4–M5 · C1 | [R4 dispatch](../../04_dependency-feasibility/output/compatibility.md#scalar-keys-and-ring-dispatch). Stock 64-bit dispatch cannot establish B. | On each target run a 64-bit control and a clean 32-bit custom Semi2k build with matching schedules. Require rejection of unsupported 32-bit execution on stock VM, then correct two-party addition and negative comparison on both supported builds. | Review any upstream patch, replacement or removal of B. |
| 06 · M4 · C1/C3 | [R4 persistence](../../04_dependency-feasibility/output/compatibility.md#b1-persistence). Signature reset, trailing data or crossed paths can hide invalid imports. | Compare native and independent S = 3 files per role and width, then M3 fixtures. Require identical local residues, H + 3Sw bytes for header H and element width w, read stops S, 2S, −1 and matching computation. Reject bad headers, suffixes, truncation and mixed sessions before reset or use. Verify cleanup on abort and success. | Changing direct import or resharing requires architecture review. |
| 07 · M5 · C1/C3 | [R2 selection](../../02_architecture-review/output/architecture.md#trace-and-failure-contract). Invalid maxima, ties or restored winners can violate ordered distinct output. | Use signed comparisons and cumulative oblivious masking. Check odd S, negative scores, tied maxima, invalid high scores and k equal to occupancy. Require exact oracle order with smaller slots first on ties and no duplicates. Inspect for and reject secret-dependent control flow, clear winner indices and intermediate winner openings. | Review a different selection protocol or tie policy. |
| 08 · M6 · C3 | [R4 client](../../04_dependency-feasibility/output/compatibility.md#external-client-and-channels). The example lacks 32-bit dispatch and transport hooks alone cannot bind a response to a request. | Test a C++ receiver with A and B, including 0x80000000 and 0xffffffff. Require only the intended client to decode exactly k ordered uint32 IDs. Reject missing or wrong certificates, plaintext channels, wrong recipients, swapped replies and partial lists. Inspect both parties for clear output. | Review any recipient, authentication, trust or output change. |
| 09 · M6 and scalar privacy claim · C3 | [R3 joint obligation](../../03_security-model/output/security.md#joint-security-obligation). Shared targets, selector reuse and correlated B1 inputs connect stages. Component correctness leaves the joint view open. | First map the correlated share distribution to the MPC input assumptions. Obtain separate review of a formal argument for the client and each server over adaptive histories, including key randomness, local shares, preprocessing, MPC and delivery. Require every [R3 obligation](../../03_security-model/output/security.md#evidence-required) to map to a justified premise and independent implementation evidence before asserting C3. | Revisit trust if operators or telemetry combine views. Any relaxation of leakage or adversary scope requires approval. |
| 10 · M6–M7 · C3 | [R3 histories and observations](../../03_security-model/output/security.md#evidence-required). Lengths, retries, timing and retained state may disclose routes even when contents are encrypted. | Define replay lifetime, failure responses and timing model. Interleave repeated and distinct requests, replay and disconnect. Require rejection, isolated cleanup, no sensitive logs and invariant file, allocation, read and wire sizes at fixed public shape. Compare access schedules and timing separately against the stated model. Unexplained differences keep the claim open. | Review changes to allowed observations or retention assumptions. |

### P1 · Evaluation and publication blockers

P1 covers evidence needed after integration. Capture the corresponding counters during design so that later comparisons can be audited. A measured regression is a research finding even when measurement succeeds.

| ID and affected milestone | Evidence and consequence | Proposed resolution and observable exit | Owner decision if needed |
|---|---|---|---|
| 11 · M7 · C4 | [R5 traffic](../../05_complexity-analysis/output/cost-model.md#network-ledger) and [reuse](../../05_complexity-analysis/output/cost-model.md#reusable-and-consumed-work). Omitting replenishment or counting both endpoints distorts total traffic. | Reconcile one cold and warm request against six sender directions. Separate payload, framing, IP totals, setup and consumption. Require packet totals to reconcile once and preprocessing depletion to match inventory including waste. Recompute amortization from recorded event counts. | Approve paid resources before use or changes to the accounting boundary. |
| 12 · M7, M9 · C4 | [R5 scan](../../05_complexity-analysis/output/cost-model.md#online-work-per-successful-request) and [memory](../../05_complexity-analysis/output/cost-model.md#files-storage-and-peak-memory). Smaller files can coexist with higher client cost or scan time. | Measure actual S, router and key CPU, scan, B1 I/O, selection rounds, delivery, both replicas and simultaneous memory peaks. Require repeatable phase totals and prediction residuals across client and network profiles. Compare only at matched quality, trust and disclosure. Report uncertainty, losses and missing data. | Review changes to comparators, workloads or performance acceptance. |
| 13 · M8 → M9 → M10 · C5 | [R2 vector scope](../../02_architecture-review/output/architecture.md#open-compatibility-claims) and [R3 vector evidence](../../03_security-model/output/security.md#evidence-required). Scalar results cannot validate a vector payload. | Preserve the scalar baseline. Require independent vector interface tests, identical ordered oracle outputs under matched semantics, separate formal review and observation checks, and matched cost runs before comparative claims. | Review any variant substitution or change to paper scope. Release requires owner approval. |

## Reproduction

At the recorded revision follow the linked R2–R5 findings and verdicts. Compare each row with the [open questions](../../../../../docs/open-questions.md) and catalog dependencies. From the repository root run `python3 -I _tools/links.py` and `python3 -I _tools/status.py` for references and stage status. This is a document review. No implementation, experiment or proof ran.

## Limitations and next decision

The register proposes tests and escalation points. No design change, funding, claim closure or new acceptance threshold was approved. Keep failed evidence and recheck affected downstream results after fixes. The next decision is whether to authorize R7 to turn these risks into a delivery plan. M0 still requires R7 and its own closeout.
