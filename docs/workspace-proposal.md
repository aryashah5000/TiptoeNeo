# Proposed ICM workspace for Tiptoe and private vector search

Design review only. No milestone is authorized by this document. The owner approves workspace setup separately from executing M0. Once adopted, preserve this proposal as the interview record. The live contracts and specification will govern future runs.

## Routes and ownership

A single root catalog routes readers to the existing Tiptoe system map, the proposed search system or the next research task. The following tree includes future locations. Create a working folder with its contract, a record from its template and an output only when there is real content.

```text
AGENTS.md                         Short task router
CONTEXT.md                        Dependencies, status and approval rules
GLOSSARY.md                       Agreed terminology
private_vector_search_agent_handoff/
  CONTEXT.md, SPEC.md             Original historical inputs
docs/
  SPEC.md                         Authoritative proposed protocol
  adr/                            Decisions and rationale
  benchmark-plan.md               Measurements and acceptance
  assumptions.md, open-questions.md
  research-claims.md, references.md
  workspace-proposal.md           This design review
map/
  AGENTS.md, CONTEXT.md
  _meta/schema.md
  _templates/{object,process}.md
  objects/{corpus,search,evaluation}/
  processes/
  effects/CONTEXT.md
research/
  CONTEXT.md
  01_review/
    M0_architecture/
      01_literature-review/
      02_architecture-review/
      03_security-model/
      04_dependency-feasibility/
      05_complexity-analysis/
      06_risk-register/
      07_implementation-plan/
  02_implementation/
    M1_plaintext-retrieval/
    M2_scalar-dpf/
    M3_private-scoring/
    M4_b1-import/
    M5_secure-top-k/
    M6_scalar-integration/
  03_evaluation/
    M7_scalar-benchmarks/
    M8_vector-fss/
    M9_comparisons/
    M10_publication/
  experiments/
    CONTEXT.md, _index.md
    <experiment-id>/
  _templates/                     Stage, evidence and experiment starters
_tools/                           Shared link, status and index checks
private-vector-search/            Created during authorized implementation
  client/  server/  common/  partitioning/  routing/
  dpf/  mpc/  benchmarks/  tests/  third_party/
```

Every numbered stage and milestone gets a CONTEXT.md. Milestone IDs use the agreed M0–M10 numbering. The dependency graph governs execution even when independent work is possible. M8 belongs to the evaluation phase because it extends a measured baseline. Its implementation lives with the other source modules. Shared scripts live once at the root. Keep the stock link checker’s contract-input checks and ignore inline code when recognizing Markdown links so the historical DPF formulas remain intact.

**How to resume.** Follow the root route to the research catalog and one stage contract. Read only the relevant inputs, ideally under 8,000 tokens. Route changes to the original implementation through the map. Keep agent-specific entry points as pointers to AGENTS.md.

## Specification consolidation

Preserve these sources and reconcile them in the future docs/SPEC.md. Use the original handoff to recover context. Accepted interview decisions supersede conflicting draft choices. Record unresolved conflicts for the owner.

| Subject | Decision home and effect |
|---|---|
| Disclosure | [Scope](adr/0001-private-search-scope.md) limits the client to ordered IDs under semi-honest assumptions. The privacy objective requires its own argument. |
| Data lifecycle | [Compact snapshots](adr/0002-compact-snapshots.md) separate stored precision from arithmetic and set the query-independent size policy. |
| Retrieval | [Routing](adr/0003-single-partition-retrieval.md) fixes one partition, public result limits and the plaintext quality gate. |
| Numerical behavior | [Configuration B](adr/0004-arithmetic-and-identifiers.md) is preferred, with A as the original reference. Neither compatibility nor savings are presumed. |
| Engineering | [Implementation boundaries](adr/0005-implementation-boundaries.md) specify the C++ library and CLI, Python reference, native macOS first and Linux reproducibility. |
| Publication | [First paper](adr/0006-first-paper-scope.md) includes the scalar baseline and vector-valued FSS. [Benchmark plan](benchmark-plan.md) governs comparisons and separate verdicts. |

Retain Google scalar weighted DPFs, B1 direct import and repeated secure tournament selection. Track requirements in the specification, reasons in ADRs, terms in the [glossary](../GLOSSARY.md), open decisions in the question register and run results in experiments. Link from claims to those records. A target design is never evidence that a component works.

## Dependencies and gates

```text
M0 → M1 ──────────────────┐
  └→ M2 → M3 → M4 → M5 ───┴→ M6 → M7 → M8 → M9 → M10
```

M1 and M2 can proceed independently after authorization. M2–M5 may use fixed synthetic fixtures while M1 is open. M6 requires both M1 and M5. An M0 feasibility probe answers a narrow question and cannot pass a later milestone. Develop security arguments and reproducibility records throughout.

| Milestone | Required evidence before owner review |
|---|---|
| M0 | Cited review, assumptions, prioritized risks with proposed resolutions, and implementation plan. Identify blockers and the smallest tests that would resolve them. |
| M1 | Versioned snapshot, exact and quantized references, oracle and learned routing results, approved comparison and held-out quality verdict under the [benchmark plan](benchmark-plan.md). |
| M2 | Pinned builds, scalar fixtures and serialized size measurements. Reconstructed synthetic answers match the oracle at all tested indices and boundaries. |
| M3 | Synthetic score, ID and validity arrays match the independent oracle. Identical public scan schedules and no production reconstruction. |
| M4 | Standalone B1 round-trip, native interoperability and failure tests. Imported values preserve every tested residue and reject invalid files or mismatched sessions. |
| M5 | Tournament outputs match the ordered oracle for ties, negatives, padding, range limits and repeated exclusion. Check intermediate disclosure boundaries. |
| M6 | Reproducible two-party and external client run. Verify recipient binding, IDs only, request isolation, observable sizes and cleanup. |
| M7 | Reproducible scalar cost breakdown, storage and client measurements, bottlenecks and unexplained regressions. Preserve the baseline. |
| M8 | Independently validated vector-valued variant, matched semantics and separate security evidence. Bring unresolved feasibility back to the owner. |
| M9 | Matched comparisons, ablations, uncertainty, failures and explicit trade-offs. Separate functional success from the efficiency hypothesis. |
| M10 | Claim-to-evidence audit, paper, limitations and independently reproducible figures. The owner controls public release. |

### M0 checks

1. Literature review links each relevant system to primary evidence and identifies differences in trust, output and cost accounting.
2. Architecture review traces the proposed data flow to its assumptions, interfaces and responsibilities.
3. Security model states each permitted observation, proof obligation and open limitation.
4. Dependency feasibility records pinned source evidence and narrowly scoped probes where needed, including the custom arithmetic build, B1 and client delivery.
5. Complexity analysis separates client, party, setup, online, storage and peak memory costs. Mark estimates as estimates.
6. Risk register assigns priority, evidence, dependency affected, proposed fix and next test to every material issue.
7. Implementation plan maps modules and dependencies to executable checks, success criteria and milestone blockers.

## Stage contract and evidence

Each contract names one job, exact relative working and reference paths under Inputs, numbered Process steps, Outputs and one concrete Check. Include prerequisites, implementation boundaries, runnable commands from the repository root where applicable, failure conditions and permitted successors. Copy starters from templates. Stage outputs are evidence and links to source, never duplicate code trees.

A non-human check writes output/check.md beside the work. Its first line is `pass` or `fail: <reason>`. A failed check stops dependent work. Record human decisions in the relevant stage record. Keep technical pass and owner authorization distinct. No output means no completion. Derive any summary or index from on-disk records. Never prefill a verdict.

Use ASSUMED for an explicit premise, SOURCE_VERIFIED for a pinned citation, MATHEMATICALLY_VERIFIED for a reviewed derivation, EXPERIMENTALLY_VERIFIED for a reproducible test, UNVERIFIED for an open claim and REFUTED for contradictory evidence. Scope each claim to its evidence. A source citation cannot establish runtime behavior.

Each experiment record captures ID, question, hypothesis, revision and local changes, dependency pins, data and configuration, hardware, seeds, command, outputs, interpretation and limitations. Store one canonical result and link it from the stage and claim. Generate the registry index from records. Exclude sensitive data and private run material from version control.

## Autonomy and Git checkpoints

Within an authorized milestone, inspect sources, run local tests, implement agreed work, fix bugs, refactor routinely and update evidence. Advance through passing substages. Stop at a major milestone boundary for owner review and authorization of the next milestone or branch. Ask before changing architecture or trust assumptions, relaxing a gate, expanding research scope, using paid infrastructure or releasing anything externally.

The owner commits and pushes. After each cohesive, checked change, report the affected paths, check results and a suggested commit subject. Call out a push opportunity after each passing substage and before a new independent workstream or risky change. Keep going within the approved scope unless the owner requests a pause. Git checkpoints do not authorize another milestone. Verify the destination before suggesting a push. Leave remotes, staging, commits and pushes untouched unless explicitly requested.

## Migration and validation

| Existing path | Proposed home | Role and known references |
|---|---|---|
| README.md, tiptoe-arch.png, LICENSE | Unchanged | Reference catalog, figure and license. README embeds the figure and names the original workflows. |
| embedding/, dim-reduce/, cluster/, search/, manifests | Unchanged | Reference implementation. Imports, scripts, the README and relative paths depend on the layout. |
| perf-eval/, quality-eval/, plots/, tf-idf/ | Unchanged | Evaluation code and historical outputs. Scripts cross directories and plot commands consume logs. |
| [Original context](../private_vector_search_agent_handoff/CONTEXT.md) and [original spec](../private_vector_search_agent_handoff/SPEC.md) | Unchanged | Historical design inputs referenced by the numerical decision and each other. |
| GLOSSARY.md, docs/adr/, docs/benchmark-plan.md | Unchanged | Interview references with existing relative links. |
| Root routes, map, research contracts, shared tools and consolidated spec | New paths | Additive setup after approval. No source migration or archival. |

No external path consumers were reported. Recheck case-insensitive collisions before creating files. Map corpus, search and evaluation objects first, then verified movement through indexing, requests and evaluation. Each verified card cites source lines and revision and names direct impacts and exclusions. Keep proposals outside the live map. Generate indexes and test a change path in reverse.

Before accepting setup, walk from the root to a stage in two reads, resolve links and contract inputs, inspect the impact index against source, confirm empty stages have no verdicts and verify existing paths are intact. Report setup for review before M0.
