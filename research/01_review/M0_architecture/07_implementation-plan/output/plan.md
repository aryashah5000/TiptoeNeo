---
type: evidence
stage: R7
issue: 7
date: 2026-12-28
revision: 2e24f65e25e9ccb6d543f5c664f52683e894b5ca
---
# R7 · Implementation order and acceptance tests

## Scope and revision

Codex reviewed [issue 7](https://github.com/aryashah5000/TiptoeNeo/issues/7) on `m0` under the [R7 and M0 grant](../../authorization.md). The base above pins the [R6 pass](../../06_risk-register/output/check.md), [13 open risks](../../06_risk-register/output/risks.md), [specification](../../../../../docs/SPEC.md), [implementation boundaries](../../../../../docs/adr/0005-implementation-boundaries.md) and [milestone graph](../../../../CONTEXT.md). Ticket numbers refer to the [TiptoeNeo backlog](https://github.com/aryashah5000/TiptoeNeo/issues) reviewed on 2026-12-28.

## Findings

**Start with two independent questions after owner review.** M1 tests whether one partition can meet the quality floor. M2 tests whether the scalar dependencies work on both platforms. M2 through M5 use isolated synthetic fixtures without waiting for M1. M6 needs both M1 and M5. Test authenticated external delivery first in M6 so a decoder failure surfaces before service assembly.

### Run conventions

Keep all new implementation under `private-vector-search/` once authorized. Preserve Tiptoe. Develop on native macOS ARM64 (M5 Pro), reproduce builds in a pinned Linux container and use separate Linux hosts for distributed measurements when needed. Record CPU, SDK or image digest, compilers, flags, manifests and source revisions. Use Python for preparation, reference and orchestration, C++ for the reusable search library, CLI, servers and standalone adapter, and MP-SPDZ compiler language for selection.

The table maps each ticket group to command templates below. **No prototype target exists at this revision.** These are runner interfaces for planning. Bind the variables to real targets when each module exists. From the repository root use absolute paths for checkout and suite directories. Record each component's literal invocation, arguments, fixture version, seed, working directory and exit status in its milestone evidence. A missing target, empty suite or unverified platform leaves the check open.

| Runner | Command template and inputs |
|---|---|
| Python tests | `python3 -m unittest discover -s "${SUITE:?}" -v` for a populated component test directory. Discovery is a proposed convention. |
| Native tests | `"${TEST_BINARY:?}"` for the built, self-contained C++ fixture suite for the named component. Record any required fixture arguments with the target. |
| DPF build check | `(cd "${DPF_ROOT:?}" && bazel test -c opt //dpf:distributed_point_function_test)` using the pinned checkout. Also run the project pair tests. |
| Semi2k build check | `make -C "${MP_ROOT:?}" semi2k-party.x` in separate clean trees for stock A and custom B. Set `MOD = -DRING_SIZE=32` in B's CONFIG.mine. |
| MPC compilation | `(cd "${MP_ROOT:?}" && ./compile.py -R "${BITS:?}" "${PROGRAM:?}")` for each actual program with 64 or 32 matching the VM. Compilation alone cannot pass a two-party test. |
| Orchestration | `python3 "${DRIVER:?}" "${MANIFEST:?}"` as a proposed interface for a fixture or workload driver. Pin input files, endpoint roles, binary paths and expected outputs in the manifest. Record child commands and statuses, including both parties and any external client. Exclude secrets. |

At each start check the [workspace contract](../../../../../CONTEXT.md), owner grant, prerequisite artifacts, verdicts and live GitHub blockers. Each stage below links to its contract. Write the named artifact under that stage's `output/` with a sibling `check.md`. Register measurements in the [experiment registry](../../../../experiments/CONTEXT.md). Preserve failed evidence, repair and rerun the failed test, then revalidate dependent results. Stop dependent work on failure and stop for owner review at every milestone boundary.

### Independent starts

#### [M1 · Plaintext retrieval](../../../../02_implementation/M1_plaintext-retrieval/CONTEXT.md) · requires M0 · risks 01–02

Deliver `retrieval.md` with Python tests and orchestration on native CPU and a reproducible Linux environment. Pin Python dependencies, FAISS, METIS, the embedding model and permitted inputs.

- **#8–9 · Oracle and snapshot.** Begin with synthetic ties, invalid vectors and a deficient 99-item partition. Then sample one million MS MARCO passages at 384 dimensions with recorded IDs, seeds and disjoint splits. Require exhaustive normalized rankings to agree with FAISS Flat under the tie rule. Rebuild the graph and layout deterministically. Check unique unsigned IDs, one real slot per chunk, matching replicas, padding exclusion and ≥100 real items per partition.
- **#10–11 · Ceiling and router.** Start at 1,000 partitions and sweep C. For k in 1, 5, 10, 20, 50 and 100 measure best single-partition coverage against exact neighbors. Compare top-ten coverage labels with nearest-neighbor labels and centroid routing. Freeze graph settings, deterministic ties, W and snapshot binding. Report router bytes and inference time.
- **#12–13 · Precision and gate.** Hold layout fixed across 16/16, 16/8 and 8/8 storage trials and A–D arithmetic. Record widths, scales, bytes per item and public sizes. Freeze comparator and validated margin before held-out evaluation. Require ANN Recall@10 to meet the [quality floor](../../../../../docs/benchmark-plan.md#research-hypothesis-and-acceptance), provisionally baseline minus five percentage points. Report intervals and semantic metrics separately.

On failure withhold the snapshot or block M6. Compare global, oracle-partition, routed and quantized rankings on the same queries to isolate the loss. M2 remains independent.

#### [M2 · Scalar dependencies](../../../../02_implementation/M2_scalar-dpf/CONTEXT.md) · requires M0 · risks 03–05

Deliver `scalar.md`. Use DPF and Semi2k build checks, MPC compilation, native tests and orchestration on **both** CPU platforms. Start from the [R4 pins](../../04_dependency-feasibility/output/compatibility.md#findings). Resolve Bazel, Clang, protobuf and the locked DPF modules, then patched libOTe, GMP, libsodium, OpenSSL and Boost for Semi2k.

- **#14 · Builds.** Rebuild cleanly. Compare stock 64-bit and custom 32-bit execution on a synthetic addition and signed comparison. Verify unsupported stock dispatch rejects 32 bits.
- **#15 · Weighted pairs.** Serialize and parse fresh party keys for every target at C = 3 and 4. Require point and full-domain evaluation sums to match the independent oracle, including [0, 0, 7, 0] at target 2, zero, encoded negatives, maximum residues and selector one. Measure each party's envelope without recording keys.
- **#16 · Numeric bounds.** Compare A (64/16) and B (32/14) ring/fractional bits with separate exact integer oracles. Bound scores, differences and padded values for each enabled dimension. Check nearest-even ties, endpoints, actual runtime widths and high-bit IDs.

On failure preserve the platform and width matrix, isolate build, serialization or arithmetic errors and block M3. Keep C = 1 disabled pending evidence. Escalate any library or scope change.

### Scalar implementation chain

Use the pinned M2 CPU environments on macOS ARM64 and Linux for M3–M6. Keep the Python reference isolated from serving code. Tiny synthetic shapes exercise primitives only and cannot waive publication requirements.

#### [M3 · Local scoring](../../../../02_implementation/M3_private-scoring/CONTEXT.md) · requires M2 · risks 03–04

Deliver `scoring.md`. **#17–18** use native tests and orchestration on two independent synthetic replicas. Start with non-power-of-two C and 128 dimensions, then cover every supported shape. Generate d + 1 pairs per request, reuse one selector for ID and validity and scan all public slots. Only the test oracle combines the two sets of three S-element arrays. Require zero mismatches for every target, padding, negative coordinates and unsigned high-bit IDs. Require identical public schedules, allocations and message sizes, zero scoring transfers and no service reconstruction path. Record CPU, peak memory and timing uncertainty. Block M4 on a discrepancy and isolate the failing field, ring or scan step.

#### [M4 · Direct B1 import](../../../../02_implementation/M4_b1-import/CONTEXT.md) · requires M3 · risks 05–06

Deliver `import.md`. Use MPC compilation, native tests and orchestration on A and B.

- **#19** write native S = 3 fixtures with asymmetric bytes, zero, top bit and all ones. Check signature, endianness, protocol, bulk reads and positions 0, S and 2S. Expect region stops S, 2S and −1 at exact EOF.
- **#20–21** compare the standalone C++ writer byte for byte with native output for identical local residues. Require header plus 3S elements, unchanged bits and oracle agreement on two-party computation with external and M3 fixtures. Reject malformed, truncated, trailing, stale, wrong-role and crossed files before use. Interleave requests and verify isolated cleanup on completion and abort.

On failure block M5 and compare native and adapter files by region. No raw transfer, reconstruction or private-input resharing fallback.

#### [M5 · Secure selection](../../../../02_implementation/M5_secure-top-k/CONTEXT.md) · requires M4 · risks 04–05, 07

Deliver `tournament.md`. **#22–23** use MPC compilation and orchestration with imported shares. Test signed pairs first, then repeated tournaments at S = 4, k = 3, odd tails, all ties, negative and extreme differences, high invalid scores, high-bit IDs and k equal to occupancy. Require exact distinct valid IDs on every seeded case, smaller original slots on ties and cumulative exclusion. Inspect openings and addresses for exposed comparisons, positions or secret indexing. On failure block M6 and separate comparator, tuple selection and mask tests.

#### [M6 · Scalar integration](../../../../02_implementation/M6_scalar-integration/CONTEXT.md) · requires M1 and M5 · risks 01, 08–10

Deliver `integration.md`. Use native tests, MPC compilation and orchestration with two independently controlled parties, encrypted authenticated channels and an external C++ client.

- **#24** test only-recipient delivery before full integration. Verify the negotiated output mode and unsigned decoding of 1, 0x80000000 and 0xffffffff on A and B. Reject wrong or extra recipients, expired sessions and missing credentials. Neither party may receive clear winners.
- **#25** run local W inference, scoring, B1 and selection through the same library and thin CLI. Require exactly the routed quantized oracle's ordered IDs for every integer k from 1 through 100. Verify omitted k matches explicit 10. Reject 0, 101 and fractional counts locally before routing.
- **#26** bind identity, role, nonce, k, snapshot, program and output policy. Interleave, replay, cross responses, interrupt and change versions. Require no partial disclosure, isolated cleanup, no private telemetry and invariant observable sizes at fixed public shape. Inspect access schedules and timing separately. Review [R3 obligations](../../03_security-model/output/security.md#evidence-required) for correlated shares, histories and client decoding independently of the runtime tests.

Block M7 on any integration failure. Record unresolved formal obligations against C3 even if the implementation tests pass. Escalate trust or disclosure changes to the owner.

### Evaluation and local publication

#### [M7 · Scalar costs](../../../../03_evaluation/M7_scalar-benchmarks/CONTEXT.md) · requires M6 · risks 10–12

Deliver `scalar-costs.md`. **#27–29** use Python orchestration and analysis on the pinned scalar revision, workstation and constrained clients and controlled Linux servers. Reconcile one cold and warm request with the [R5 model](../../05_complexity-analysis/output/cost-model.md#network-ledger), counting six sender directions once. Separate setup, consumed preprocessing, CPU, storage, peaks, latency and selection versus delivery. Sweep 1–32 clients by powers of two, localhost and 1/10/50/100 ms RTT with independent link bandwidth. Report throughput, median, p95, failures, amortization, uncertainty and per-phase regressions. Require a reproducible record per reported configuration. Rerun inconsistent counters before M8. Preserve adverse results and mark missing data.

#### [M8 · Vector FSS](../../../../03_evaluation/M8_vector-fss/CONTEXT.md) · requires M7 · risk 13

Deliver `vector.md`. **#30–32** review candidate semantics, available implementations and build support first. Pin the reviewed dependency and run native tests and orchestration on the same CPU matrix as scalar. Preserve scalar regressions. Replay matched snapshots, routed queries, precision, selection and delivery. Require ordered oracle agreement, isolation, size checks, independent security evidence and matched costs. Do not infer vector support from incremental scalar keys. Block M9 and escalate unresolved feasibility or disclosure changes.

#### [M9 · Comparisons](../../../../03_evaluation/M9_comparisons/CONTEXT.md) · requires M7 and M8 · risks 12–13

Deliver `comparisons.md`. **#33–34** use Python orchestration and analysis on matched M7 profiles with pinned baseline environments. Compare exact, FAISS, HNSW and plaintext routing controls and eligible Tiptoe, Tiptoe++, Pacmann and SANNS reproductions. Separate reported results, ANN recall and hit rate. Isolate partition, router, label, quantization, ring and private execution effects where feasible. Require each figure to link to runs with intervals, assumptions, quality, trust, scope and output differences. Report exclusions, negative findings, Pareto trade-offs and dated price assumptions. Withhold unsupported rankings and repair missing provenance before M10.

#### [M10 · Local artifact](../../../../03_evaluation/M10_publication/CONTEXT.md) · requires M9 · risk 13

Deliver `publication.md`. **#35–36** use orchestration and Python tests in a clean pinned Linux environment, repeating native checks for platform-specific claims. Rebuild both variants from permitted data, rerun correctness tests and independently regenerate figures and tables. Trace claims to sources, arguments or runs. Audit permissions, secrets and limitations. Require formal support for privacy claims and separate engineering, research and publication verdicts. Remove unsupported claims or record gaps and rerun failed reproduction. Keep the artifact local for the owner's release decision.

## Reproduction

Review ticket ranges against the linked contracts and R6 risk IDs at the recorded base. Run `python3 -I _tools/links.py` and `python3 -I _tools/status.py` at repository root. These check workspace evidence only. No proposed runner was used to claim a prototype result.

## Limitations and next decision

Data permissions and splits, comparator and margin, native builds, B1 interoperability, authenticated delivery, formal arguments, measured bottlenecks and vector choice remain open. Changing architecture, trust, scope or acceptance criteria requires owner review. Seek approval before paid infrastructure or external release. Proceed only to the M0 evidence review within this grant.
