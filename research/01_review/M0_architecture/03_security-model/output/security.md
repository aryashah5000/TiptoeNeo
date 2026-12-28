---
type: evidence
stage: R3
issue: 3
date: 2026-12-27
revision: c88031155e8f0e1e1f71e21106b92ce333183425
---
# R3 · What each participant may learn

## Scope and revision

Codex reviewed [issue 3](https://github.com/aryashah5000/TiptoeNeo/issues/3) under the [R3 grant](../../authorization.md) on `m0`. The revision above pins the [R2 trace](../../02_architecture-review/output/architecture.md), [passing prerequisite](../../02_architecture-review/output/check.md), [specification](../../../../../docs/SPEC.md) §§1–6 and [ADR 1](../../../../../docs/adr/0001-private-search-scope.md).

## Findings

[Claims C3 and C5](../../../../../docs/research-claims.md) remain **UNVERIFIED**. R2 explains how the shares sum under stated conditions. Privacy requires accounting for everything one participant sees together, including its own randomness and retained state.

### Ideal functionality

Use [A1–A3](../../../../../docs/assumptions.md) as **ASSUMED** throughout. Consider one semi-honest participant at a time, with independent server control, identical immutable replicas matched to the router, and authenticated endpoints. The design also requires encrypted channels. A4 concerns evaluation data and supplies no privacy premise.

1. Publish only a validated snapshot with at least 100 real items in each partition, common padded capacity S and a frozen router tie rule. Pin that snapshot for a request. The client checks public integer k in 1–100 (default 10) before routing and rejects wrong dimensions, nonfinite or zero vectors locally. Local rejection generates no server request.
2. For normalized q, the client computes c = argmax(Wq) locally. The ideal search ranks only valid slots in c by decreasing integer inner product under the pinned encoding, breaking ties by increasing original slot. For B use nearest-even rounding at scale 16384 for both operands. Global retrieval is approximate.
3. Deliver exactly k distinct unsigned 32-bit global chunk IDs in rank order to the authenticated requester alone. Neither server receives a search output. No scores, other candidates, occupancy, validity, slot numbers, mappings or documents accompany the IDs.
4. Refuse stale, replayed or crossed sessions and unauthorized delivery. On failure release no partial result. Model a public validation failure or external disconnect only at endpoints that can observe it. Any extra error detail, secret-dependent abort or observable progress needs justification. Exact failure reporting and coordinated cleanup remain open.

### Permitted views

Public observations P comprise N, C, S, d, k, the public limit, W, agreed snapshot and configuration metadata including metric, scales, ring, schema, router version, other public versions and the public layout binding, and request occurrence and timing. Observing when a request arrives does not authorize latency that reveals its contents. Account for authenticated identity, role, nonce, program and output policy only at endpoints that need them. Do not treat private protocol messages as public metadata.

| Observer | Allowed basis for its view in addition to P | What the argument must explain |
|---|---|---|
| Client | Own embedding, derived q and c, own session inputs and ordered result or permitted failure | Both halves of every generated key pair, coins, both response streams and decoding state together must disclose no further database information. |
| Server 0 | Own plaintext replica including padding, counts, IDs and layout, local session inputs, no result | Its party-0 batch, evaluations, local arrays, B1 files, preprocessing, peer transcript and delivery state must reveal no additional information about q, c or winners. |
| Server 1 | Same database knowledge and its own session inputs, no result | Establish the same bound for the party-1 view, including any different send order, decoding role or output messages. Never supply the peer's private state to either server simulator. |

The client may infer facts from W and authorized rankings. The servers already know each slot's contents. The protected association is which partition and IDs a request selects. Keep the replica digest internal. The representation of the public layout binding remains open and must disclose no extra layout information. Public version names do not automatically authorize content-derived metadata.

### Joint security obligation

For each fixed observer p and any polynomial sequence of permitted requests, require computational indistinguishability at the chosen security parameter between the real joint view and an online simulation given only p's allowed history. Include the same admissible prior auxiliary information z in both distributions. Supply public events, own inputs and endpoint metadata as they occur and authorized outputs only when released. The simulator must generate consistent coins, messages, intermediate state and observations across prefixes. It cannot take real secret-dependent traces or newly retained secrets as auxiliary inputs.

Allow adaptive choices based on earlier results, repeats, retries, concurrent interleavings and snapshot changes between requests. Include caches, replay records, preprocessing state, files, logs and prior transcripts. For example, at identical public schedules a server should learn no extra equality signal from two identical queries versus two different queries. For a client compare databases consistent with the same public data and ordered answers throughout. Different authorized answers can themselves be informative. No unlinkability, query budget or protection from inference inherent in those answers is promised.

### Evidence required

Every row is **UNVERIFIED** under A1–A3 and the additional conditions shown. Each formal obligation concerns the joint view above. The checks can expose violations but cannot establish indistinguishability.

| Claim and additional premise | Open formal obligation | Separate implementation checks |
|---|---|---|
| C3 publication, agreed public fields | Account for W and all client-visible bindings using P alone. Justify that publication, validation and rejection give no additional layout or selected-count signal. | M1 inspect metadata, reject deficient partitions offline. M6 mix versions and compare responses across occupancies. |
| C3 key batch, fresh independent randomness | Establish single-party privacy for the actual weighted DPF domain and encoding jointly over d coordinate pairs and one selector pair sharing c, including zero and signed payloads. | M2 inspect party separation, lengths and randomness use for repeated targets, zero coordinates and unused indices. |
| C3 local scoring and B1, fixed scan and faithful import | Account for all three arrays as functions of the same local keys and replica. Include reuse of one selector for IDs and validity. Show the imported correlated shares and prior key view meet the MPC argument's input and preprocessing assumptions. Do not assume independent uniform shares. | M3 compare schedules and synthetic sums. R4/M4 verify native format, exact 3S elements, isolated paths, residue bits and cleanup. Keep reconstruction confined to isolated synthetic fixtures. |
| C3 selection, validated arithmetic and secure primitives | Compose both parties' respective MPC transcripts with their earlier views. Account for k tournaments, signed comparisons, ties, active bits and cumulative masking without revealing intermediate winners or positions. | M5 inspect openings, branches and indices. Vary ties, negative scores, padding and final active count at fixed S and k. |
| C3 delivery, protected channels and bound recipient | Explain the client's full decoding transcript from ordered IDs and allowed history, including its key generation state. Explain each sender's view without IDs. Bind client and inter-party channels to identity, party role, fresh nonce, k, snapshot, program and output policy. | R4 identify external decoding and authentication support. M6 test high-bit IDs, wrong recipients, swapped replies, partial delivery and absence of general reveals. |
| C3 histories and failures, fresh session state | Extend the argument across interleaved runs including randomness and preprocessing lifecycle, failure timing, replay state and residual data. Explain each visible failure from allowed events alone. | M6 interleave repeats and distinct requests, replay nonces, disconnect peers and inspect cleanup after success, abort and retry. Verify retention against a defined replay window. |
| C3 observations, explicit measurement boundary | Show observable sizes and access schedules depend only on allowed information. Bound any additional timing signal under a stated environment model. Include telemetry and storage in each observer's view. Require exact size invariance at fixed public configuration even if message contents are encrypted. | M6/M7 hold public inputs and event schedule fixed. Vary embeddings, routes, scores and winners. Compare file, allocation, read and wire sizes for exact invariance. Compare access order and timing distributions separately. Require logs, traces and committed artifacts to exclude private inputs, keys, shares and intermediates. Inspect success and failure paths. |
| C5 vector FSS, matched functionality and disclosure | Independently establish vector payload privacy, correlations, joint composition and every applicable publication, output, history and observation obligation above. | M8 repeat the corresponding checks with the vector implementation and compare ordered outputs against the same oracle. |

## Reproduction

Review the pinned sources above against the [R3 criteria](../CONTEXT.md) and the [verdict](check.md). This is a document review. No dependency probe, prototype, experiment or proof was run.

## Limitations and next decision

Malicious behavior, collusion, adaptive compromise, document retrieval and RAG are outside this review. Shared telemetry that pools both views calls A1 into question. Hardware side channels and observer access beyond the described endpoints remain unmodeled. Timing resolution, noise assumptions, replay retention and failure envelopes still need definitions. Keep the [security question](../../../../../docs/open-questions.md) open. After separate authorization, R4 should check native import and authenticated external output against pinned sources. Neither interface alone settles composition.
