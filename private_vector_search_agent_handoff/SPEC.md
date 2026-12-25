# Technical Specification — Two-Server DPF + Semi2k Private Vector Search

**Version:** Draft v0.1, 2026-12-24  
**Status:** Design specification; not an implementation claim.  
**Companion:** [`CONTEXT.md`](CONTEXT.md) gives motivations, prior decisions, and agent review questions.

## 0. Normative language and scope

- **MUST**: required for this prototype's correctness/security objective.
- **SHOULD**: recommended; deviation requires explicit justification.
- **OPEN / VERIFY**: unresolved, must be established against a pinned dependency revision before coding a dependent feature.
- Implement *two semi-honest non-colluding servers*, client-private query and selected partition, replicated plaintext server-side embedding data, and client-only top-k output.
- This system is **not** malicious-secure, does not hide plaintext DB from either server, and does not guarantee exact global top-k.
- Start with **Google scalar weighted DPF + MP-SPDZ Semi2k B1 direct share-file import**. Do not silently switch to private-input resharing or vector-valued FSS.

## 1. System actors, trust model, and assets

| Actor | Holds | Must not learn |
|---|---|---|
| Client | Plaintext query `q`, router model/weights `W`, selected partition `c`, DPF keys it generates | Database vectors / IDs beyond authorized outputs (subject to query interface limits) |
| Server 0 | Full replicated embedding DB, ID map, validity flags, its own DPF keys & local shares, Semi2k state | `q`, `c`, candidate scores/selected IDs, top-k winners, beyond inherently known DB |
| Server 1 | Same DB and public layout, its own DPF keys & local shares, Semi2k state | Same privacy targets |

Threat assumptions: authenticated encrypted channels; servers follow protocol; servers do not collude; a server sees its own memory, CPU work, messages and timing; client receives only allowed outputs. Leakage from public dimensions `(N, C, S, d, k)`, public routing model, query count/timing, and final client output is outside stronger guarantees. **Do not claim full database confidentiality, query unlinkability, or malicious security**. Explicit access-pattern and timing privacy tests are required.

## 2. Protocol parameters

| Symbol / setting | Baseline | Notes / constraints |
|---|---|---|
| `N` | dataset-dependent | Number of real embedded items. |
| `d` | dataset-dependent; initial example `128` | Query/database embedding dimensionality. |
| `C` | benchmark-configurable | Number of METIS partitions. |
| `S` | `max_j count(partition_j)` or configured bound | Common padded slots per partition. |
| `k` | benchmark-configurable; example `10` | Require `k <=` number of valid vectors in selected partition, or define explicit insufficient-result behavior with no leakage. |
| `R` | `Z/(2^64)Z` | DPF output group and Semi2k score/id/validity arithmetic ring. |
| `F` | `2^16` | 16 fractional bits per embedding coordinate, provisional. |
| score scale | `F^2 = 2^32` | True only when query and vector are both encoded at scale `F`. |
| top-k backend | MP-SPDZ Semi2k | 2 parties, semi-honest, ring-64 build settings to validate. |
| DPF count | `d + 1` logical pairs | `d` scalar weighted coordinate functions plus one ID/validity selector. |
| DPF index bits | `ceil(log2 C)` | Handle unused points when `C` is not a power of 2. |
| output ordering | descending score; tie rule to specify | Ties must be deterministic and computed privately, e.g. favor smaller public local index. |

### Numeric encoding

Define `encode(x) = round_to_nearest(F * x)` as signed integer, then `residue(z) = z mod 2^64` represented by an unsigned 64-bit value. Specify exact rounding policy at implementation time, and validate client/server consistency.

For each valid database vector coordinate `v[j,i,t]`, publish to server storage `vtilde[j,i,t] = residue(encode(v[j,i,t]))`.

For each client query coordinate, `qtilde[t] = residue(encode(q[t]))`.

The **reconstructed** integer score for selected partition `c` and slot `i` is:

```text
score_int[i] = signed64((SUM_t qtilde[t] * vtilde[c,i,t]) mod 2^64)
score_real[i] ≈ score_int[i] / 2^32
```

For `u` in `[0, 2^64)`, `signed64(u) = u` if `u < 2^63`, else `u - 2^64`. **Do not interpret individual shares as signed scores.** Comparisons must use the signed value of the reconstructed secret via a secure protocol.

**Overflow invariant:** prove upper bounds on `|SUM_t encode(q_t)*encode(v_t)|` and on differences used by the chosen secure comparison, under all supported inputs. Conservative initial target: bound all magnitudes well below `2^62`, then verify MP-SPDZ signed comparison bit-length/range constraints. Fail closed on inputs outside validated bounds; no silent wraparound as an intended similarity value.

### Dataset/public layout

Both servers MUST agree on `dataset_version`, `partition_version`, `router_version`, `C`, `S`, `d`, `ring_bits`, `fraction_bits`, `ID[j,i]`, `valid[j,i]`, and embeddings. Each `(j,i)` is the same semantic candidate at both servers. Global IDs MUST be stable and unique as specified by the data format; padded slots have `valid=0` and an arbitrary placeholder ID that is never returned.

## 3. Offline pipeline

1. Create/normalize embeddings and stable global document IDs.
2. Build a reproducible k-nearest-neighbor graph. Record algorithm, graph-k, metric, preprocessing and seeds.
3. Partition graph using METIS; record partition sizes, IDs, balance, clustering quality and partition/version hash.
4. Pad all partitions to `S` in a deterministic layout; generate `valid` flags; treat placeholders as unselectable.
5. Train a client-side linear router `W`; define supervised labels clearly (e.g. partition containing query's nearest neighbor). Record training data and generalization tests.
6. Quantize server embeddings into modular 64-bit residues and replicate across servers, together with ID and validity maps.
7. Distribute validated public router/layout metadata to client; establish authenticated per-server endpoints.

The database can be held in ordinary server memory; it is NOT secret-shared between servers.

## 4. Online request protocol

### 4.1 Client routing

```text
Input: embedding q ∈ R^d
c = argmax_j (W q)[j]
qtilde[t] = encode(q[t]) mod 2^64   for t=0..d-1
```

`c` MUST NOT be sent in plaintext. Router computation is local to client. Ensure chosen model and dataset versions are consistent with server layout.

### 4.2 DPF key generation

For each `t ∈ [0,d)` define a scalar point function over partition index `j`:

```text
f_t(j) = qtilde[t]  when j = c
         0          otherwise
```

Define an additional scalar selector:

```text
g(j) = 1 when j = c
       0 otherwise
```

Generate independent DPF key pairs `(K[0,t], K[1,t])` for all `t`, and `(K[0,id], K[1,id])` for `g`. All target the same `c`; use independent, cryptographically sound randomness per key generation. Batch all keys destined for each party. Do NOT share key pairs between parties.

**Required correctness** for each index `j` and dimension `t`:

```text
Eval(K[0,t], j) + Eval(K[1,t], j) == f_t(j) mod 2^64
Eval(K[0,id], j) + Eval(K[1,id], j) == g(j) mod 2^64
```

**VERIFY BEFORE IMPLEMENTATION:** Google library supports scalar weighted `beta`, exact chosen `uint64` reconstruction, and full-domain evaluation; review actual API in pinned revision. It is an **incremental DPF implementation** whose vector of hierarchy-level betas should not be confused with our later vector-valued query FSS.

### 4.3 Per-server local scoring

Each party `a` independently evaluates all its DPFs for **all public partitions** (and only public-domain-dependent work) and computes for each candidate slot `i ∈ [0,S)`:

```text
score_share[a,i] = sum_j sum_t Eval(K[a,t],j)  * vtilde[j,i,t]   (mod 2^64)
id_share[a,i]    = sum_j       Eval(K[a,id],j) * ID[j,i]          (mod 2^64)
valid_share[a,i] = sum_j       Eval(K[a,id],j) * valid[j,i]       (mod 2^64)
```

These formulas are linear in the DPF output shares because DB entries, IDs and validity flags are plaintext to the servers. They require no inter-server interaction during this stage. Note computational complexity `Θ(C*S*d)` multiplications/additions in the straightforward implementation; DPF evaluation also incurs expansion cost. Do not shortcut only the selected partition or branch on secret-derived data.

Each server holds three length-`S` arrays, never a plaintext candidate list:

```text
score_share[a, 0..S-1]
id_share[a,    0..S-1]
valid_share[a, 0..S-1]
```

Invariant for every `i` after summing corresponding party shares modulo `2^64`:

```text
score = sum_t qtilde[t] * vtilde[c,i,t]
id    = ID[c,i]
valid = valid[c,i]
```

The two parties MUST NOT send each other their **raw** arrays, log combined arrays, or reconstruct them in the production pipeline. Reconstruct only in isolated tests with synthetic data.

### 4.4 DPF → Semi2k Method B1: external share-file import

**Chosen path: direct import of existing shares.** `sint.get_input_from()` private re-sharing is **not** the baseline.

- Each party's local adapter consumes only *its own* `score_share`, `id_share`, `valid_share` arrays and writes them into that party's local Semi2k-compatible share file.
- Files MUST use the exact pinned MP-SPDZ protocol-specific **header, serialization, endianness, share order, and path naming**, not an invented raw `uint64_t[]` format.
- For a first adapter, choose a fixed public record order; e.g. `(all scores, all IDs, all validity values)` for `3*S` secret elements. Document offsets `score=0`, `id=S`, `valid=2*S`. If the verified MP-SPDZ API imposes a different ordering, change both sides consistently.
- Each server MUST import its own residues unchanged. Never reinterpret/re-encode individual shares as signed *secrets*.
- Pin exact versions of Google DPF and MP-SPDZ and store `schema_version`, layout hash, and expected `S` in separate **nonsecret** metadata, unless share file format requires a different verified header.
- Confirm `sint.read_from_file()` semantics on the pinned MP-SPDZ version and validate an externally generated file by loading and securely computing on it.

**Do not assume documentation's file-write example is enough to infer the binary format.** A recommended test method is to have a known valid Semi2k program write shares using its own `write_to_file`, inspect protocol output routines, and generate a byte-compatible file with a controlled, synthetic share pair. Ensure producer and loader agree on file names/starting positions (the API's position semantics may refer to a transaction stream, not arbitrary array offsets).

A minimal *illustrative* MPC-side program shape (API signature MUST be checked; not copy-paste production code):

```python
# MP-SPDZ-style pseudocode only
scores = load_existing_semi2k_shares("score region", S)
ids    = load_existing_semi2k_shares("ID region", S)
valid  = load_existing_semi2k_shares("valid region", S)
# all values remain secret-shared
```

**Potential protocol pitfall:** mathematical additivity of DPF outputs doesn't by itself prove that external shares satisfy Semi2k's expected distribution, local representation, authenticated metadata, or file compatibility. Verify through source and adversarial checks. Evaluate whether key evaluation shares are computationally indistinguishable as required by the relevant DPF security definition.

### 4.5 Semi2k top-k

Implement a **repeated oblivious maximum tournament** over secret `(score, global_id, valid, local_position)` candidate tuples.

Semantics:

- Candidate `A` outranks `B` if `valid_A > valid_B`, else if both valid and `score_A > score_B`, else follow deterministic tie-breaking (e.g. smaller *public* local slot index). A valid negative score ALWAYS beats an invalid padded slot.
- Evaluate pairwise winners securely; comparison bits remain secret-shared.
- For a secret comparison bit `t` (`1` iff `A` wins), conditional arithmetic selection for score/ID/position uses:

  ```text
  winner_score = B_score + t * (A_score - B_score)
  winner_id    = B_id    + t * (A_id    - B_id)
  winner_pos   = B_pos   + t * (A_pos   - B_pos)
  ```

- Arithmetic multiplications with secret `t` are secure MPC operations; do not multiply local shares naively.
- After selecting one winner, obliviously invalidate/exclude **only that slot** from the next tournament. Do **not** publicly index into the candidate array with the secret winner position. A straightforward method is to compute secret equality of each public local position against secret winner position, and update secret active bits; this may be expensive. Benchmark a tournament tree/oblivious masking alternative later.
- Repeat `k` times; do not reveal intermediate winners or comparisons.
- For `S` candidates, baseline comparisons approximately `k*(S-1)` (plus validity/position/equality logic) if recomputing whole tournament. Example `S=1000, k=10` -> `9990` pairwise comparisons, not `9990` independent network round trips.
- Use signed comparisons for quantized scores and enforce quantization/overflow invariants.
- Define behavior if fewer than `k` valid candidates, duplicate IDs, empty partitions, invalid `k`, or ties. Favor input validation with public constraints; never reveal actual private partition size in an unintended way.

**MP-SPDZ compile/runtime checks:** verify signed comparison bit length and ring compile options for Semi2k 64-bit; don't assume a bare `sint` `>` comparator always satisfies our bound without configurations. Confirm all secret inputs loaded with proper shape/ownership.

### 4.6 Client-only result delivery

- Output ONLY final `k` IDs, optionally their encoded scores and proof-of-validity flags if explicitly authorized; never candidate arrays or secret local positions.
- Reveal to an authenticated **non-computing client**, not to the two servers. Inspect MP-SPDZ `reveal_to_clients` and associated client socket example; verify real behavior with parties and one client.
- Decode returned signed score integers with division by `2^32`, assuming chosen scaling unchanged.
- If full documents are needed, after the client learns IDs, perform separate ordinary two-server DPF-PIR over an ID-indexed document store. This is a separate query/retrieval stage; do not confuse ID selection during scoring with document PIR.

## 5. Interfaces and example schemas (internal, not on-wire standards)

The schema below expresses public metadata and module boundaries. Actual DPF key wire format MUST be the pinned Google DPF format, and MP-SPDZ share files MUST be the verified protocol format.

```text
PublicIndexMetadata {
  schema_version, dataset_version, partition_version, router_version,
  N, C, S, d, k_max, fractional_bits=16, ring_bits=64,
  metric, layout_hash, global_id_mapping_version
}

ClientSearchRequestToServerA {
  public_metadata_version, request_nonce, k,
  dpf_keys_for_coordinate[0..d-1], dpf_key_for_id_and_valid
}

LocalScoringOutputA {                  # NEVER broadcast
  score_shares: uint64[S],
  id_shares:    uint64[S],
  valid_shares: uint64[S],
  layout_hash
}

ClientTopKResponse {
  request_nonce, result_count,
  global_ids: global_id[k],
  optional_scores: signed_fixed_point[k]
}
```

Public query length, `k`, and model versions may leak intentionally; document allowed leakage. Request IDs and authentication avoid cross-request share mixups. Do not log DPF keys or local shares beyond secure debugging environments.

## 6. Security invariants and tests

### Required invariants

1. Each server receives one key from each DPF pair; no second-server key or raw share received.
2. Selected partition `c` and query embedding `q` never transmitted in clear to either server.
3. Every server follows the same public scan pattern independent of `c`.
4. All score/ID/valid shares use `Z/(2^64)Z` and matching public slot order.
5. No candidate arrays reconstructed in production; no winner positions revealed to either server.
6. Semi2k secure comparison respects signed fixed-point arithmetic and range bounds.
7. Final secrets are revealed only via authenticated client-only channel.
8. Non-collusion and semi-honesty are clearly documented; avoid stronger privacy claims.

### Test matrix

| Test | Input | Pass criterion |
|---|---|---|
| DPF selected/nonselected | `C=4`, `c=2`, `beta=7` | Reconstructed outputs `[0,0,7,0]`. |
| Negative DPF payload | `beta=-32768 mod 2^64` | Correct modular reconstruction, signed decode `-32768`. |
| 64-bit boundary | `beta=0`, `1`, `2^64-1` | No truncation, correct group addition. |
| Index domain padding | `C=3`, domain bits `2` | Index 3 is never treated as a real partition. |
| Score/ID/valid share check | Small replicated DB | Test-only reconstruction matches plaintext quantized scoring and selected global IDs. |
| Negative score comparison | `-0.5` vs `+0.1`, encoded **score** scale `2^32` | Positive candidate wins under signed comparator. |
| Extra headroom | Values near proven safe score bounds | No erroneous signed wrap or comparison mismatch. |
| Share serialization | Known synthetic share pairs | Google DPF→adapter→MP-SPDZ reader produces expected value in isolated test. |
| No cross-server raw shares | Instrument network | No raw score/ID/valid arrays traverse party-to-party link. |
| Padded slot exclusion | Invalid score appears numerically maximal | Invalid never wins. |
| Duplicate maxima/ties | Equal highest scores | Stable deterministic tie behavior; no duplicate winner. |
| Exclusion | `S=4, k=3` | Correct top-3 distinct candidates without revealing positions. |
| Client-only reveal | Two parties + external client | Parties cannot read plaintext top-k results; client can. |
| Cross-request isolation | Interleaved requests | Version/nonce mismatch fails closed, no share mixups. |
| Differential/property tests | Random small datasets, signed vectors | Secure result matches plaintext quantized top-k over selected partition. |

**Security testing beyond correctness:** review output leakage, the chosen DPF security theorem, number of keys with common `c`, timing/data-obliviousness, authenticated endpoint behavior, and malicious misuse boundaries. An ordinary correctness test does not prove privacy.

## 7. Performance instrumentation and acceptance targets

Do not invent performance targets before measurement. Report **separate** numbers for:

1. Client→server key bytes: each party and aggregate; DPF keygen CPU/memory.
2. DPF full-domain evaluation time/CPU/memory; local `C*S*d` dot-product work; query preprocessing.
3. Share-file adapter write/read bytes and latency; process-launch overhead.
4. Semi2k online bytes/rounds/runtime; setup/offline preprocessing bytes/runtime; secure comparison, secret mux, winner exclusion breakdown.
5. Server storage and duplication; router/partition preprocessing.
6. Client response bytes/latency, optional document PIR retrieval bytes/latency.
7. Accuracy: recall@k vs global plaintext nearest-neighbor reference; selected-partition recall and routing recall separately; effect of 16-bit quantization.
8. Scalability vs `N`, `C`, `S`, `d`, `k`, number of simultaneous clients.

Compare on matched dataset/hardware/precision/security model to original Tiptoe / Tiptoe++ where implementations are available. Do not label a two-server assumption an apples-to-apples security replacement of a single-server system. Primary scientific risk: Semi2k secure top-k online communication could dominate gains from DPF query compression.

## 8. Development plan and milestones

### Milestone M1 — Google DPF weighted-function correctness

**Deliverables:** Minimal C++ executable and tests proving `uint64` weighted point function for `C=4`, negative payload and non-target zeros. Include key byte size. Pin Google DPF commit hash. **Exit:** all test reconstruction assertions pass, API verified.

### Milestone M2 — Two-party scoring arrays

**Deliverables:** Encoded toy DB, independently evaluated party keys, three secret-shared arrays per party, test-only plaintext checker for scores/IDs/validity. Include `C=3` non-power-of-two test. **Exit:** differential tests pass without production reconstruction code.

### Milestone M3 — Direct Semi2k share-file adapter (B1)

**Deliverables:** Pinned MP-SPDZ build; generated valid share file baseline; byte-level format notes; adapter; read+secure compute integration test. **Exit:** MP-SPDZ correctly processes externally generated additive shares; no private-input re-sharing.

### Milestone M4 — Secure signed top-k

**Deliverables:** Repeated tournament with `(score,id,valid,position)` tuples, negative score, ties, padding and winner exclusion. **Exit:** randomized differential tests match plaintext top-k; no secret-dependent access/reveals.

### Milestone M5 — Client-only output / complete local service

**Deliverables:** Two local party processes + client, authenticated routing/key delivery, B1 share import, MPC, client-only result. **Exit:** reproducible end-to-end toy run plus no-raw-share instrumentation.

### Milestone M6 — Experiments and threat-model report

**Deliverables:** Reproducible benchmark scripts, traffic accounting, recall curves, cost table, security assumptions and limitations. **Exit:** numbers documented; no unsupported “faster than Tiptoe++” claim.

### Later — Vector-valued FSS

Replace `d+1` scalar weighted DPFs with a vector-output construction that reuses tree expansion across query coordinates; preserve scoring and Semi2k inputs. Benchmark key bytes, keygen/evaluation and complete latency. **This is not in baseline scope.**

## 9. Expected implementation repository organization (suggestion)

```text
private-vector-search/
  docs/
    CONTEXT.md
    SPEC.md
    ASSUMPTIONS.md
    INTEGRATION_NOTES.md
  third_party/                 # pinned refs / build manifests
  partitioning/                # k-NN graph, METIS, padding
  routing/                     # learned W and client inference
  dpf/
    weighted_scalar_client/    # generate d+1 key pairs
    weighted_scalar_server/    # evaluate and score
    tests/
  mpc/
    semi2k_adapter/            # B1 share files / compatibility tests
    programs/                  # top-k MP-SPDZ program
    tests/
  client/                      # orchestration, result receiver
  server/                      # local scoring + MPC party process
  benchmarks/                  # bytes, latency, correctness, recall
  tests/e2e/
```

This is a proposed layout, not a requirement of Google's or MP-SPDZ's build systems. Keep third-party source modifications minimal and documented.

## 10. Research-agent review checklist / questions to grill

The coding agent MUST initially produce a short review table with **claim, status, evidence, risk, next experiment** for at least:

- Google DPF weighted 64-bit `beta` and exact share-combination operator.
- Incremental hierarchy API vs ordinary point-function semantics at a fixed domain level.
- Semi2k share-type and actual share-file format in pinned revision.
- How to generate a valid share file **without prior MPC execution**, or whether the format/metadata makes this infeasible without a local helper.
- Which `sint.read_from_file` API to call and what position argument means.
- Correct Semi2k signed comparison width relative to fixed-point dot-product bounds.
- Secret validity comparisons, ties, and oblivious elimination complexity.
- Whether non-computing client-only output is available and verified for Semi2k.
- Threats from server access patterns, key correlations, database changes, and collusion.
- Estimated **online/offline bandwidth** and whether DPF communication reduction survives MPC costs.

**Mandatory no-assumption rule:** If an API, binary format, security property, or runtime feature has not been tested or verified against source, say `UNVERIFIED` and implement the smallest proof-of-concept before depending on it.

## 11. References

- Google DPF repository: https://github.com/google/distributed_point_functions
- Google DPF README: https://github.com/google/distributed_point_functions/blob/master/README.md
- Google DPF API header: https://github.com/google/distributed_point_functions/blob/master/dpf/distributed_point_function.h
- MP-SPDZ repository: https://github.com/data61/MP-SPDZ
- MP-SPDZ I/O: https://mp-spdz.readthedocs.io/en/stable/io.html
- MP-SPDZ low-level: https://mp-spdz.readthedocs.io/en/latest/low-level.html
- MP-SPDZ C++ high-level function integration: https://mp-spdz.readthedocs.io/en/stable/function-export.html
- MP-SPDZ Semi2k share type: https://github.com/data61/MP-SPDZ/blob/master/Protocols/Semi2kShare.h
- Original Tiptoe repo: https://github.com/ahenzinger/tiptoe
- Tiptoe++ draft/report (confirm provenance and technical details): https://65610.csail.mit.edu/2025/reports/tiptoe.pdf

---

**Acceptance principle:** A runnable prototype is not enough. It must maintain precisely scoped privacy assumptions, produce mathematically correct secret shares, import them without reconstruction, rank them correctly under signed fixed-point arithmetic, disclose only authorized results to the client, and account for communication quantitatively.
