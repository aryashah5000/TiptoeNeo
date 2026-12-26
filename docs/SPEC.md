# Private vector search · consolidated specification

Design target approved for workspace setup, 2026-12-25. This is the implementation reference for the proposed system. The [original draft](../private_vector_search_agent_handoff/SPEC.md) and [handoff](../private_vector_search_agent_handoff/CONTEXT.md) preserve history. The [research catalog](../research/CONTEXT.md) owns milestone order. See [claims](research-claims.md) for evidence. No protocol milestone has been validated by this specification.

## 1. Functionality and privacy

An authenticated external client supplies a [query embedding](../GLOSSARY.md) and public result count k. Two non-colluding semi-honest servers hold identical plaintext databases. The client is semi-honest too. Accept every integer k from 1 through 100 by default, with omitted k set to 10. Apply the service-wide public range check before routing.

Return exactly k distinct, ordered, unsigned global item IDs to that client alone. Each embedded chunk counts independently. Rank valid items by descending quantized inner product within one selected partition. Smaller local slot wins a tie. Retrieval is approximate globally. Keep scores, other candidates, partition occupancy responses, validity flags, documents and local positions out of the result. Apply this contract to both variants and every client experiment. Document retrieval and RAG are outside scope.

Target zero additional leakage beyond inputs, authorized output and [permitted observations](../GLOSSARY.md). Public data include N real items, C partitions, S slots per partition, d coordinates, k, public configuration and versions, router parameters, query occurrence and timing. Each server already knows the database and layout. Neither may learn the query, chosen partition or winning identities through messages, access patterns, logs, timing or storage sizes. A clear partition choice stays local. Model repeated queries and auxiliary state. No collusion, malicious security or unlinkability guarantee is claimed. Follow [ADR 1](adr/0001-private-search-scope.md) before making privacy claims.

## 2. Snapshot and routing

1. Require finite, nonzero embeddings of the configured dimension. Normalize to unit L2 norm. Assign dense unique unsigned 32-bit IDs stable within each immutable snapshot. Check capacity, retain external mappings server-side and count their storage.
2. Construct a reproducible nearest-neighbor graph for normalized cosine similarity. Record metric, graph degree, algorithm, seeds, item order and preprocessing. Partition using METIS. Sweep C in evaluation. Require every real count to be at least the public limit before publishing. Rework deficient snapshots offline.
3. Use a common public S covering the largest partition. Order slots deterministically. Record aligned coordinates, ID and a validity bit per slot. Real slots have value 1. Padded slots have 0 with bounded placeholder values and can never win. Bind a layout digest to both replicas.
4. Train one linear router W using representative training queries and greatest coverage of the global top ten. Compare against nearest-neighbor labels. Keep training, validation and test queries separate. Freeze deterministic tie handling before a run. The normalized client vector q selects c = argmax(Wq) locally. No client-side copy of the corpus or partition maps is required.
5. Bind schema, dataset, partition, ID mapping, router, precision and layout versions to one snapshot. Publish only agreed metadata and W to the client. Pin one snapshot for the duration of the request. Refuse inconsistent versions. Keep only the serving representation where sizes meet the [storage policy](adr/0002-compact-snapshots.md).

## 3. Numerical contract

Use [configuration B](adr/0004-arithmetic-and-identifiers.md) as the design target. The reference A retains the original 64-bit choice. Test A through D and distinguish storage width from scale and ring width. For B, encode each normalized coordinate as round-to-nearest-even of 16384 times the coordinate. Store signed 16-bit coordinates. Convert signed integers to residues modulo 2^32 for computation. The resulting integer dot product has scale 2^28. Other experiments record separate coordinate scales Fq and Fv and score scale Fq × Fv. Eight fractional bits do not guarantee eight-bit storage.

Reject invalid values before conversion. Use exact integer modular arithmetic for shares. Interpret a score as signed only in the comparison protocol or the independent synthetic oracle. IDs remain unsigned, including values with the high bit set. Before enabling a configuration, establish bounds on coordinates, accumulated scores, padded values and score differences for the actual dimension and comparison width. Test extrema, negative scores, zero and rounding boundaries. No silent saturation or unintended ranking wrap. A smaller ring needs its own build, serialization and end-to-end evidence.

## 4. Scalar search interfaces

| Boundary | Required data and behavior |
|---|---|
| Public snapshot | Schema and snapshot identity, public dimensions, metric, scales, ring width, k limit, router version and layout binding |
| Client to each party | Authenticated fresh request nonce, public configuration, k and only that party’s key batch |
| Local scorer to B1 | Three S-element arrays in score, ID, validity order with local nonsecret session metadata |
| Result to client | Authenticated request binding and exactly k ordered IDs |

For each query coordinate generate an independent Google scalar weighted DPF pair targeting c with the encoded coordinate as payload. Generate one further independent selector pair targeting c with payload one for both IDs and validity. Use fresh randomness for each pair and request. Use a single level and the pinned library wire format. A batch contains d+1 keys per server. Verify addition of evaluation outputs in the configured ring in an isolated harness. Do not assume an incremental hierarchy is a vector payload.

Use the public domain covering C and handle unused indices explicitly. Test non-power-of-two C. Each party scans the full public layout on the same schedule. For party a and each slot i, the required local sums modulo the chosen ring are

```text
score_share[a,i] = sum over j,t of f[a,t](j) × encoded_vector[j,i,t]
id_share[a,i]    = sum over j of g[a](j) × ID[j,i]
valid_share[a,i] = sum over j of g[a](j) × valid[j,i]
```

Here j ranges over real partition indices, t over dimensions, f denotes a coordinate key evaluation and g the selector evaluation. No raw array exchange during scoring. Only isolated synthetic tests may combine arrays to check the selected partition against an independent plaintext oracle. The service must have no such path.

## 5. B1 and tournament

Each party imports only its own residues directly into two-party MP-SPDZ Semi2k via protocol-specific share files. Pin upstream builds. Establish filenames, signature, native serialization, offsets, position semantics, endianness and EOF behavior with native fixtures and independent writer tests. The logical regions begin at elements 0, S and 2S. Verify the physical mapping. Preserve residue bits. Keep version and request binding separate from the native format. Require isolated local paths, exact length, cleanup on abort and completion, and rejection of malformed or crossed sessions. No private-input resharing, reconstruction or runtime injection substitution.

Run k secure maximum tournaments over tuples of score, ID, active bit and position. Active beats inactive even at negative scores. Among active candidates the greater signed score wins, then the smaller original position. Carry the winning tuple using secure conditional selection. Keep intermediate bits and winners secret. Invalidate only the previous winner using oblivious masking over public slots. Never use secret-derived clear indexing. Check odd slot counts, all ties, duplicate maxima, invalid high scores and k equal to occupancy.

## 6. Session and disclosure checks

Authenticate and encrypt client and inter-party channels. Bind client identity, party role, nonce, snapshot, program and output policy across the request. Fail closed on replay, stale metadata or mixed sessions. Deliver only the authorized output to the intended non-computing client. Never use a general plaintext reveal to the parties. Check wrong recipients and concurrent sessions.

At fixed public configuration require invariant observable file, allocation, read and wire sizes across queries, embeddings, partitions, scores and winners. Compare access schedules and timing separately. Exclude private inputs, keys, shares and intermediate values from logs, traces and committed artifacts. Document threat-model limits and require a formal argument and implementation evidence for each variant.

## 7. Delivery and evaluation

Follow the [implementation boundaries](adr/0005-implementation-boundaries.md) and [plaintext gate](adr/0003-single-partition-retrieval.md#integration-gate). Use the [benchmark plan](benchmark-plan.md) for the primary million-passage, 384-dimensional comparison, query selection, recall margin, accounting, controls and separate verdicts. Synthetic 128-dimensional work is a development fixture. Report projections separately.

Preserve a reproducible scalar baseline. Evaluate vector-valued FSS in the [first paper](adr/0006-first-paper-scope.md) under matched interfaces, disclosure, numerical semantics and measurements. Require independent review and tests. Record every deviation in a new ADR. [Open questions](open-questions.md) remain unresolved until their evidence is recorded.
