# Private Vector Search — Agent Context Handoff

**Project:** A two-server, privacy-preserving approximate vector search system derived from Tiptoe++ ideas.
**Status:** Architecture selected; implementation and benchmarks are NOT yet validated.
**Last consolidated:** 2026-12-24.
**Audience:** Coding/research agents tasked with critiquing, implementing, and benchmarking the design.

> **Agent directive:** Treat `SPEC.md` as the target design, not as evidence that an API or security property has been implemented. Challenge assumptions, identify errors, inspect pinned upstream source, propose improvements, and record any deviations. Never claim end-to-end privacy or performance until supported by tests/analysis. Do not silently substitute a different threat model or change major decisions.

## 1. Research objective

Build a private vector search protocol that protects the client's query embedding and routing choice from either individual server, and restricts what the client receives to authorized top-k results, while optimizing (in priority order) **communication**, online latency/compute, storage/preprocessing, and retrieval accuracy. The system uses two *non-colluding semi-honest* servers holding **replicated plaintext database embeddings, global document IDs, and optional documents**. It does **not** hide database data from servers.

The search is *approximate globally*: the client selects a METIS partition with a learned router; secure top-k is exact only among the selected partition's valid candidates, subject to quantization/ties.

## 2. Architecture decisions already made

| Area | Selected baseline | Notes |
|---|---|---|
| Partitioning | Build k-NN graph, partition using METIS | Approximately balanced, pad to equal public slot count. |
| Routing | Client-side learned linear router, `c = argmax_j (Wq)_j` | Router and partition metadata must be available to client. |
| Private scoring | Multiple **independent scalar weighted DPFs** | `d` for query dimensions, **1 for ID/validity selection**; all target same `c`. |
| DPF library | Google [`distributed_point_functions`](https://github.com/google/distributed_point_functions) | Pin version; verify actual numeric/output-group semantics and evaluation API. |
| Query/score arithmetic | `Z/(2^64)Z`, initially 16 fractional bits per embedding coordinate | Score dot product scales by `2^32`; no overflow or signed ambiguity allowed. |
| Server computation | Each party evaluates its DPF keys for all partitions; locally accumulates shares of candidate scores, global IDs, validity | No inter-server communication needed for *linear scoring*, but full-domain work required. |
| MPC | MP-SPDZ [`Semi2k`](https://github.com/data61/MP-SPDZ), two parties, semi-honest | Signed secure comparisons and secure conditional selection. |
| DPF→MPC interface | **Method B1: direct import of existing additive shares using protocol-specific share files** | No reconstruction, no extra private-input resharing; write adapter and verify exact file format. |
| Selection | Repeated oblivious tournament for top-k | Carry `(score, global_id, validity, local_position/selection indicator)` under secrecy. |
| Reveal | Final top-k global IDs, optional scores, **to client only** | Explicitly avoid revealing candidate lists or compare bits to either server. |
| Optimization later | Replace `d+1` scalar DPFs with vector-valued FSS | Treat as second-generation optimization, not baseline. |
| Optional document retrieval | Ordinary DPF-PIR by known **global document IDs**, after top-k | Separate retrieval stage; NOT required to learn winning IDs. |

**Do not backtrack to Method A private-input resharing unless B1 proves infeasible; document findings and ask for a deliberate architecture change.** B1 is specifically direct file-based import, distinct from B2 runtime injection.

## 3. Agreed notation and data flow

- `N`: number of real indexed vectors; `d`: embedding dimension; `C`: METIS partition count; `S`: padded slot count per partition; `k`: output count.
- `c`: query-specific partition selected **locally by client**.
- `v[j,i,t]`: plaintext server-held database coordinate at partition `j`, padded slot `i`, dimension `t`.
- `ID[j,i]`: stable global vector/document ID at slot `(j,i)`; distinct from local slot `i` and partition `j`.
- `valid[j,i] ∈ {0,1}`: 1 if slot holds a real vector, otherwise 0.
- `F = 2^16`; `qtilde[t] = round(F*q[t])`; `vtilde[j,i,t] = round(F*v[j,i,t])`, encoded modulo `2^64`.
- Scalar weighted point function `f_t(j) = qtilde[t]` if `j=c`, else 0, for each `t = 0..d-1`.
- ID selector `g(j)=1` if `j=c`, else 0. **Same selector shares can be used for both IDs and validity**.
- For party `a ∈ {0,1}`, DPF key output shares `f[a,t](j)`, `g[a](j)`, with reconstruction by **addition modulo `2^64`** (verify implementation's share convention).
- Local server computations:

  ```text
  score_share[a,i] = SUM_j SUM_t f[a,t](j) * vtilde[j,i,t]  mod 2^64
  id_share[a,i]    = SUM_j g[a](j) * ID[j,i]              mod 2^64
  valid_share[a,i] = SUM_j g[a](j) * valid[j,i]           mod 2^64
  ```

- Combined shares yield selected-partition fixed-point score, selected global ID, and validity. **Do not combine/reconstruct them during production scoring.**
- Semi2k ingests these as pre-existing 64-bit additive shares through local share files, securely selects k winners, and returns only authorized outputs to client.

## 4. Why choices were made

- **Multiple scalar DPFs first:** easy per-coordinate testability; can independently validate weighted point functions. Key count is `d+1` **pairs**, but one batched request per server is possible; not `d+1` network round trips.
- **Weighted DPF rather than regular DPF + public `q`:** disclosing `q` would violate client privacy. Regular DPF + secret-shared `q` requires interactive secret-secret multiplication during scoring. Weighted DPF encodes the product of selection and query at *client key generation*.
- **Global IDs alongside scores:** avoid subsequent k regular PIR calls just to discover global IDs; one ID selector DPF yields all local-slot ID shares to accompany scores through MPC. ID selector also yields validity shares.
- **Semi2k:** compatible *mathematically* with additive shares in `Z/(2^64)Z`, supports MPC arithmetic and comparisons; fast two-party semi-honest prototype. Mathematical compatibility ≠ ready-made share-file adapter.
- **B1 direct import over Method A:** avoids extra private-input resharing stage. Both methods can preserve privacy, and *neither* requires sending one server's **raw** DPF shares to the other. Semi2k top-k *does* communicate masked protocol messages.
- **16-bit fractional fixed point:** starting point only; scales input embeddings by `2^16`, dot-product integer scores by `2^32`. Compare encoded integer scores directly as **signed**, with sufficient headroom.
- **Negative numbers:** stored as **residues** modulo `2^64` (e.g. `-1` as `2^64 - 1`); must interpret *reconstructed secret* as signed for ranking; individual share signs have no meaning.

## 5. Explicitly unresolved or high-risk issues

1. **Exact Google DPF API and additive output convention**: inspect code for weighted `beta`, `uint64` support, domain bits `ceil(log2 C)`, padded non-power-of-two domain, `EvaluateAt` versus other modes, key party sign convention, and memory/performance. Google library's **incremental DPF hierarchy vector of betas is NOT automatically a vector-valued query payload**.
2. **MP-SPDZ direct share-file format:** verify pinned version's header/metadata, protocol fingerprint, serialization, input path, index semantics, expected share type and whether `read_from_file` can consume externally created files. There is **no claimed turnkey adapter**. Prefer generate-real-file + inspect/roundtrip tests to guesses about bytes.
3. **Ring and secure comparison:** confirm ring-64 Semi2k compile settings, compiler `sint` signed `>` comparison bit length/range, subtraction overflow, quantization error, negative dot products. Set provable score bounds. Using 16 fractional bits on *both* operands gives a `2^32` score scale.
4. **Protect partition via timing/access patterns:** do uniform full partition-domain scoring independent of `c`; pad, standardize output sizes, avoid variable-time behavior depending on selected partition. Timing side channels require explicit evaluation.
5. **Oblivious top-k:** validity handling, ties (deterministic public tie rule if needed), secret winner index tracking and exclusion. Do not reveal intermediate tournament results or use secret-dependent indexing into clear server memory.
6. **Client-only result delivery:** verify MP-SPDZ's client interfaces, ensure server doesn't receive reconstructed results; establish authentication and correct recipient; never call a general reveal to servers.
7. **Real efficiency:** weighted DPF scoring still processes `C*S*d` terms; Semi2k comparison/selection may dominate communication. Establish head-to-head baseline on same dataset/hardware. Do not assert a speedup prematurely.
8. **Query / document lifecycle:** router training, labels, recall, metadata versioning, document ID lookup, updates, optional ordinary DPF-PIR retrieval, authorization, leakage over repeated queries.
9. **Semi-honest scope:** no malicious server/client security or server collusion resistance; each server knows plaintext DB. A client repeatedly querying top-k may accumulate information despite single-query output limit.
10. **Dependency compatibility:** Google's library is C++/Bazel; MP-SPDZ C++/build scripts; B1 adapter must be runnable separately or cleanly integrated; AMD ROCm GPU is available locally but CPU proof-of-correctness is first target.

## 6. Agent instructions for research grilling

Before writing large amounts of code, challenge these questions and provide evidence-backed answers:

1. Does a **single scalar weighted Google DPF** support arbitrary `uint64_t beta` and reconstruction by *sum* (not XOR or subtraction)? If not, what is the exact safe conversion?
2. Is importing arbitrary externally generated additive ring shares into Semi2k share files supported in our pinned revision? What exact bytes, headers, paths, and APIs prove it?
3. Does the MPC comparison handle signed 64-bit fixed-point dot products with correct range, including `-0.5` versus `+0.1` and subtraction boundaries?
4. Are score, ID, and valid shares aligned and secure for every padded slot? Can ties, invalid entries, or zero-real-vector partitions cause leaks?
5. How will winner **position** be secretly represented and invalidated on subsequent tournaments?
6. Who receives revealed results? Can a non-computing client obtain scores/IDs while server parties learn neither?
7. Does the per-party DPF evaluation workload depend only on public dimensions rather than selected partition or payload values?
8. How much traffic do all DPF keys, Semi2k preprocessing, MPC online comparisons, and client outputs actually require?
9. What are the desired security claims and what does **not** follow from semi-honesty/non-collusion?
10. Can we construct a reproducible end-to-end toy test and differential tests against a plaintext implementation without reconstructing candidate arrays in production?

For each unresolved point: mark **verified / unverified / blocked**, show source file+version or an executable test, and propose the smallest next experiment.

## 7. Immediate milestones

- **M1:** Toy Google DPF `uint64` weighted reconstruction tests across selected/nonselected partitions and negative payloads.
- **M2:** Compute score/ID/valid share arrays from two replicated toy databases; reconstruct **only inside test harness** and compare to plaintext.
- **M3:** Generate minimal valid MP-SPDZ Semi2k share files; load externally produced additive shares; test signed comparison without plaintext leakage.
- **M4:** Secure tournament of `(score,id,valid,position)` pairs, including elimination, tie tests and padding.
- **M5:** Client-only output integration; complete local two-party end-to-end test.
- **M6:** Instrument client bytes, inter-server online/preprocessing bytes, key sizes, run times and recall.
- **M7:** Reproduce baselines and investigate vector-valued FSS as follow-on optimization.

## 8. Primary upstream links

- Google DPF repo: https://github.com/google/distributed_point_functions
- Google DPF README: https://github.com/google/distributed_point_functions/blob/master/README.md
- Google DPF header/API: https://github.com/google/distributed_point_functions/blob/master/dpf/distributed_point_function.h
- MP-SPDZ repo: https://github.com/data61/MP-SPDZ
- MP-SPDZ I/O docs: https://mp-spdz.readthedocs.io/en/stable/io.html
- MP-SPDZ low-level docs: https://mp-spdz.readthedocs.io/en/latest/low-level.html
- MP-SPDZ high-level functions from C++: https://mp-spdz.readthedocs.io/en/stable/function-export.html
- MP-SPDZ Semi2k share type: https://github.com/data61/MP-SPDZ/blob/master/Protocols/Semi2kShare.h
- Tiptoe original: https://github.com/ahenzinger/tiptoe
- Tiptoe++ paper (verify exact version/contents): https://65610.csail.mit.edu/2025/reports/tiptoe.pdf

## 9. Conventions for agents

- Cite upstream code/docs for API assertions and pin commit hashes in implementation notes.
- Keep `score_share`, `id_share`, `valid_share`, `position_share` terminology unambiguous; local slot index is not global ID.
- Never log secret keys, plaintext queries or intermediate secret-shared candidate values to central telemetry.
- Use integer modular arithmetic in code rather than floating-point computations on secret shares.
- Client-side test reconstructions are not evidence of production privacy; keep debug/reconstruction paths physically separated.
- Preserve security boundaries while optimizing: reduced overhead must not introduce raw cross-server share transfer.
