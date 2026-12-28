---
type: evidence
stage: R2
issue: 2
date: 2026-12-27
revision: ea0a6837aa5783bd623ed2dc5242c62bb5e39d35
---
# R2 · One scalar search from publication to ordered IDs

## Scope and revision

Codex reviewed [issue 2](https://github.com/aryashah5000/TiptoeNeo/issues/2) under the [R2 grant](../../authorization.md) recorded with this audit. The revision above pins the protocol inputs and R1 evidence. The [specification](../../../../../docs/SPEC.md) governs. [R1 passed](../../01_literature-review/output/check.md). Its [comparison](../../01_literature-review/output/literature.md) motivates keeping single-partition quality and client disclosure separate from wider-bin results. No published result validates this service.

## Findings

**Keep the proposed scalar path for validation.** The logical shapes agree if replicas match, the keys add in the configured ring and the import preserves each residue. Two interfaces still block an integration claim. Logical element counts do not specify native Semi2k files, and selecting secret IDs does not establish delivery to an authenticated external client. No component change is justified by this trace.

**Priority.** Resolve the allowed views and output binding in R3, then check the native reader and external client against pinned sources in R4 before integrating. Evaluate retrieval quality independently in M1. Cost comparisons depend on matched quality and complete measurements.

### Trace and failure contract

Illustrative request only. Let N = 301, C = 3, S = 101, d = 384, with real counts (100, 101, 100). The client omits k, so k = 10. Suppose local routing chooses partition 2. Counts and that choice are explanatory fixture data. Never log them as a request trace. The [public contract](../../../../../docs/SPEC.md#1-functionality-and-privacy) permits dimensions, k, configuration and versions, router parameters and query occurrence and timing. It excludes timing that identifies the query or route.

[ASSUMED](../../../../../docs/assumptions.md) throughout are A1, semi-honest participants with independent non-colluding servers, A2, immutable matching replicas and router, A3, authenticated encrypted channels and endpoint identities, and A4, representative permitted queries and judgments for training and evaluation. Version and identity checks still apply. Each test below is **UNVERIFIED**. Failures describe design requirements. Peer abort coordination, client-side response validation, replay-state lifetime and error reporting are proposed safeguards pending review. No row describes observed runtime behavior.

| Producer → consumer | Shape, premise and permitted view | Failure behavior | Outstanding test |
|---|---|---|---|
| Corpus builder → METIS and snapshot packer | N finite nonzero d-vectors, normalized, plus unique dense uint32 chunk IDs. Ordered graph, metric, degree and seed stay offline. | Block publication for malformed rows, ID overflow, duplicates, missing assignments or any count below 100. Rebuild offline. | M1 reproduce layout, reject a 99-item partition even with spare slots elsewhere. |
| Packer → both servers | Identical signed int16 coordinates [C,S,d] for B, uint32 IDs and validity bits [C,S]. Deterministic slots and bounded padding. Both servers know the layout and mapping. | Reject count above S, invalid encoding, inconsistent digest or different mapping. Never serve a partial update. | M1 swap two slots on one replica, change only validity, check rejected snapshots and constant storage shape. |
| Trainer and publisher → client and replicas | Linear W[C,d] trained for global top-ten coverage, frozen tie rules, snapshot binding for schema, dataset, partition, IDs, router, metric, scales, ring and public limit. Client receives W and agreed metadata only. | Withhold incomplete snapshot. Reject stale router or configuration. No partition map or per-partition counts in client metadata. | M1 compare disjoint splits and nearest-neighbor labels. M6 mix versions mid-request. Verify public binding does not expose extra layout data. |
| Caller → local C++ client | One embedding [d], omitted or public integer k. Validate 1 through 100 before routing. Normalize, choose argmax(Wq) locally, then encode q. Only client knows q and c. | Reject invalid k, dimension, nonfinite or zero input and out-of-range conversion locally. Never consult selected occupancy. | M1 test omitted, 0, 1, 100, 101, fractional k, router ties and halfway rounding. |
| Client key generator → party a | One fresh independent Google scalar pair per coordinate with payload round-even(16384 q[t]) mod 2^32 and one independent selector pair, all targeting c. Party a gets only its d+1 keys, in fixed order, with authenticated session binding. Selector payload one serves IDs and validity. | Reject mismatched role, batch shape, domain, level, wire version or ring. Abort on key generation failure. | M2 check zero, negative and endpoint payloads, unused points and serialized lengths. M6 verify nonce and role checks. |
| Party evaluator → same party scorer | For each public index j, d coordinate residues plus one selector residue per party on a fixed schedule. Here 385 keys per party over four indices. Use the same selector residue for both ID and validity. Accumulate only j = 0,1,2. Index 3 contributes nothing. No clear target or peer arrays. | Reject unsupported domain or evaluation shape. Never skip work based on key values, padding or route. | M2 test C = 3 and powers of two. Resolve C = 1 support before enabling it. M3 compare read schedules for all choices. |
| Scorer → same party B1 writer | Three residue arrays [S] in score, ID, validity order plus local session metadata. For B, sign-extend stored coordinates into the 32-bit ring. No signed interpretation of shares. | Abort on missing elements, mismatched layout or unvalidated arithmetic. Never reconstruct or send local arrays. | M3 compare all three synthetic sums with an isolated integer oracle, including negative coordinates, zero payloads and padding. |
| B1 writer → local Semi2k reader | 3S native secret elements with logical starts 0, S, 2S. Separate binding metadata. Only local residues enter the isolated party path. | Reject wrong build, signature, lengths, position, EOF or session. Clean both success and abort paths. No resharing fallback. | R4/M4 compare native and independent fixtures including high bits, truncation, trailing bytes, wrong party and concurrent sessions. |
| Two Semi2k readers → secure tournament | S secret tuples (score, ID, active, original position). Initialize activity from validity and positions from public slot order. Carry winning position secretly. Repeat k times. | Block unvalidated comparator widths or shapes. Enforce occupancy offline. Never open a winner or branch on a secret to handle an error. | M5 odd S, all negative, invalid high score, ties, k = occupancy. Check each winning slot alone becomes inactive and stays inactive. |
| Semi2k party 0 ↔ party 1 | Authenticated encrypted protocol messages for the pinned program and public S, k and ring. Separate preprocessing from online rounds. Each peer sees only its own protocol view. Exact frame lengths and round counts remain UNVERIFIED. No raw input arrays, clear comparisons or winners. | Reject peer, role, program or session mismatch. Abort on disconnect without releasing results. | R3/R4 specify the allowed transcript and identify channel support. M6 vary winners at fixed shape, compare message schedules and lengths, disconnect one peer and check cleanup. |
| Tournament → authenticated external client | Secret ordered ID vector [k] becomes exactly k distinct uint32 IDs at the requesting client only. Parties learn no winners. No scores, flags, positions, documents or additional results. Wire framing remains open. | Reject wrong recipient, replay, partial, duplicate or misbound response. Release no partial list. Clean session state. | R4/M6 verify two parties and external client, unsigned high bit, swapped clients, disconnects and absence of clear party output. |
| Session controller → both parties and client | Bind client identity, role, nonce, public k, snapshot, program and output policy throughout. Only endpoint-required metadata. Keep private transient material out of logs. | Fail closed on stale, replayed or crossed sessions. Abort peers, dispose of temporary files and buffers. Expose no partition-dependent error. | R3/M6 interleave requests and fail one party. Check cleanup, replay handling and fixed allocation, file, read and wire sizes. Compare timing and schedules separately. |

**Trace check.** Each server processes 303 physical slots and produces 101 shares per field. The resulting 303 local elements begin at 0, 101 and 202. These are element ordinals, never assumed byte offsets. Ten tournaments over 101 slots must ignore the selected partition’s padding even if every valid score is negative. Equal maxima at slots 4 and 7 yield the ID at 4 first, then the ID at 7 if those are the only maxima. The client receives ten IDs, not ten slot numbers. This example is a hand calculation, not a run.

### Conditional consistency

**MATHEMATICALLY_VERIFIED under the stated premises.** For each slot, adding the two local sums from [§4](../../../../../docs/SPEC.md#4-scalar-search-interfaces) distributes over the identical plaintext factors. If paired coordinate evaluations sum to the encoded query value only at c and zero elsewhere, only the dot product at c remains. The same identity with selector weight one yields ID[c,i] and valid[c,i]. This requires the same ring, order and replica on both sides. It says nothing about the distribution of individual shares or the client’s view.

With at least 100 real items per partition, before round r starting at 1 at least 100 − (r − 1) remain active for r ≤ k ≤ 100. If active beats inactive, signed scores compare correctly and ties favor smaller original slots, each round picks the next valid item. Updating every activity bit by retaining it only when its slot differs from the secret winner preserves previous exclusions. Unique snapshot IDs then imply k distinct IDs. No sentinel score or online occupancy test is needed.

### Reconciliation with the draft

The [historical handoff](../../../../../private_vector_search_agent_handoff/CONTEXT.md) and [draft v0.1](../../../../../private_vector_search_agent_handoff/SPEC.md) explain intent. The decisions below supersede examples in those files. A superseded choice is not a failed experiment.

| Draft sections | Current decision and consequence |
|---|---|
| §§1, 4.6, 5–6 | [ADR 1](../../../../../docs/adr/0001-private-search-scope.md) keeps two non-colluding replicas and explicitly includes a semi-honest client. Remove optional scores, flags, document PIR and sensitive debugging from the service contract. Public query timing does not authorize route-dependent timing. |
| §§2–3 | [ADR 2](../../../../../docs/adr/0002-compact-snapshots.md) requires normalized vectors, compact storage independent of ring width, fixed observable sizes and immutable snapshots. ID stability is per snapshot and chunk. Count mappings and both replicas. |
| §§2–4.1 | [ADR 3](../../../../../docs/adr/0003-single-partition-retrieval.md) replaces selected-count checks with publication validation and a public k limit. Train one top-ten coverage router for all k. Nearest-neighbor labels are a comparison. Router ties still need a frozen policy. Ranking ties use smaller slots. |
| §§2, 4–6 | [ADR 4](../../../../../docs/adr/0004-arithmetic-and-identifiers.md) retains 64/16 as A. B uses 32/14, nearest-even coordinates scaled by 16384 and integer scores scaled by 2^28. C and D use 32/12 and 32/8. Keep IDs unsigned. Never reuse the draft’s 64-bit file schema, score decoder or bounds for B. |
| §§4.2–5, 8–9 | [ADR 5](../../../../../docs/adr/0005-implementation-boundaries.md) retains single-level Google weighted DPFs, direct B1 and repeated tournaments. Separate Python preparation and oracle, C++ library and CLI, standalone adapter and MP-SPDZ program from Tiptoe. Use the [current milestone sequence](../../../../CONTEXT.md) and plaintext gate. |
| §§7–8 | [ADR 6](../../../../../docs/adr/0006-first-paper-scope.md) includes vector-valued FSS in the first paper alongside the reproducible scalar baseline. A hierarchy of scalar payloads does not establish a vector interface. Keep quality and disclosure matched. |

### Open compatibility claims

Each row remains **UNVERIFIED** under the [claim register](../../../../../docs/research-claims.md). Tests in the trace inherit that status. These are gates for dependent work, not reasons to replace the selected architecture.

| Claim | Unresolved dependency and smallest discriminating check |
|---|---|
| C1 · numeric path | Bound accumulated scores, signed differences, padding and position comparisons at each supported dimension. Test nearest-even boundaries and high-bit IDs through A–D against separate integer oracles. Do not infer comparator width from ring width. |
| C1 · builds and keys | R4 must pin native macOS ARM64 and Linux toolchains and dependencies. M2 must verify single-level key format, group, party convention, full domain and modular sums for A and B before relying on them. |
| C1 · import and selection | R4/M4 must establish filenames, signatures, byte order, element widths, cursor units and EOF behavior. M5 must verify signed comparisons, secret tuple selection and cumulative exclusion on imported shares. |
| C2 · retrieval | M1 must freeze data, splits, metric, graph, labels, ties, precision, baseline and margin. Compare exact global, routed and quantized rankings on the same queries before full integration. |
| C3 · permitted views | R3 must account for common targets, reused selector outputs across two fields, correlated local inputs, published router and layout binding, repeat queries and observable failures. A correct sum cannot establish privacy. Keep the replica digest server-side unless its client disclosure is justified. |
| C3 · external output | R4/M6 must establish authenticated client-only decoding and session isolation. Define fixed envelopes and replay-state lifetime compatible with cleanup. Verify no general reveal or private telemetry. |
| C4 · cost | R5 model and M7 measure both client links, inter-party traffic, setup, local scan, temporary storage, replicated data, client state and tournament costs separately. No savings inferred from smaller coordinates. |
| C5 · vector variant | M8 requires its own interface, correctness and privacy evidence under matched routing, selection and output. Scalar evidence cannot close this claim. |

## Reproduction

Read the protocol inputs at the recorded revision and the grant and verdict alongside this file. [Google’s API header](https://github.com/google/distributed_point_functions/blob/master/dpf/distributed_point_function.h) and [MP-SPDZ I/O documentation](https://mp-spdz.readthedocs.io/en/stable/io.html) are discovery links only. No dependency revision, build, execution, security proof or benchmark is asserted here. Run `python3 -I _tools/links.py` and `python3 -I _tools/status.py` from the repository root to check references and verdict state.

## Limitations and next decision

The [open questions](../../../../../docs/open-questions.md) remain open. After owner authorization, R3 should specify allowed views for a normal request, a rejected session and repeated requests before R4 tests the implementation interfaces. R6 also needs R3–R5. No later work is authorized here.
