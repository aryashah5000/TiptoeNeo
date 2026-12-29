---
type: evidence
stage: R1
issue: 1
date: 2026-12-27
revision: 83c09629fd16a0813244887ce2564489b9d1f1d4
---
# R1 · Which private search results can TiptoeNeo compare?

## Scope and revision

[Issue 1](https://github.com/aryashah5000/TiptoeNeo/issues/1) asks for comparable evidence for the [benchmark plan](../../../../../docs/benchmark-plan.md). This review uses the [project vocabulary](../../../../../GLOSSARY.md) and [output policy](../../../../../docs/adr/0001-private-search-scope.md) at the revision above. Codex reviewed these sources on 2026-12-27 under the [R1 grant](../../authorization.md). **No system was built, benchmarked or independently reproduced.** Measurements below belong to the cited authors. SOURCE_VERIFIED applies only to behavior observed in pinned source code. Paper results are author-reported. Performance on our workload, equivalence of builds and security of the proposed system remain UNVERIFIED.

## Findings

**Use three comparisons.** Tiptoe++ is the closest retrieval workload. SANNS and Panther are the closest output policies. Pacmann, Amora and BiSON show why client storage and work outside the response window should be measured explicitly. None of these published rows establishes the cost of two replicated servers returning only ordered IDs to an external client.

| Question | Starting comparison | What must be held fixed |
|---|---|---|
| Can one selected partition recover enough neighbors? | Tiptoe++ single cluster and bin separately, against exact global search | Same passage IDs, embeddings, queries, ground truth and k. Separate bin expansion from routing. |
| How expensive is private selection? | SANNS and Panther on SIFT1M | Match metric, candidate scope, output, recall, network and preprocessing. Their client participates in secure computation. |
| How much work moves to the client? | Pacmann, Amora and BiSON | Separate state held between searches, first download, post-query traffic, computation and online bytes. Identify who owns the corpus. |

### Dataset sources

| Dataset | Which results use it | What remains unverified |
|---|---|---|
| [English C4](https://www.tensorflow.org/datasets/catalog/c4) | [Tiptoe §8](https://pdos.csail.mit.edu/papers/tiptoe%3Asosp23.pdf) uses 364M web pages for text search costs. | Exact release and indexed page IDs. |
| [MS MARCO document and passage collections](https://microsoft.github.io/msmarco/Datasets.html) | Tiptoe and Pacmann report document quality. Tiptoe++ samples passages. | Exact sample IDs, query order and judgments shared across runs. Document judgments cannot score passage IDs directly. |
| [SIFT benchmark datasets](https://corpus-texmex.irisa.fr/) | SANNS, Panther, Amora and BiSON report SIFT1M results. Pacmann reports SIFT100M. | The catalog was inaccessible during review. The papers establish the workloads. File hashes, query subsets and reference IDs remain unverified. |

### Who learns what?

Each row summarizes the authors’ model. Protocol messages received by a client can expose more than the displayed result. “Unknown” means the cited source does not establish a comparable quantity here. It never means zero.

| System | Trust and client-visible information | Client setup, retained state and per-query work |
|---|---|---|
| [Tiptoe §§2, 6, 8](https://pdos.csail.mit.edu/papers/tiptoe%3Asosp23.pdf) | One logical service. Query privacy against servers acting together, even if they deviate. Result integrity and availability excluded. Client recovers cluster scores and a URL chunk. | Text model and centroids downloaded once. Prepare a fresh token per query, embed, route, decrypt scores, rank and retrieve URLs. Exact idle memory unknown. |
| [Tiptoe++ §§3–4](https://65610.csail.mit.edu/2025/reports/tiptoe.pdf) | Retains Tiptoe’s query-private service model. Client ranks scores in a cluster or a wider bin. Independent proof for the modified system unverified. | Learned router and initial hint, then offline hint exchange before each query. Decrypt and sort locally. Total retained bytes including router unknown. |
| [Pacmann §§2, 5 and Table 1](https://proceedings.iclr.cc/paper_files/paper/2025/file/391d50b3fe1c59b3e2b8b644e0c8fe81-Paper-Conference.pdf) | Single semi-honest server, query privacy on a public graph. Client receives visited vectors and neighbor lists. | Stream index to initialize per-client PIR hints. Traverse graph, score locally and update client state after each query. See storage below. |
| [SANNS §§1, 4–5](https://arxiv.org/pdf/1904.02033v5) | Semi-honest two-party computation between querying client and database server. Client receives approximate neighbor IDs. | Clustered variant preprocesses Floram per client. Per query the client participates in OT, distance, selection and retrieval. Retained bytes unknown. |
| [Panther §§4–5, 8](https://opencryptology.org/2024/1774/text) | One client and one server, static semi-honest corruption of either. Client receives selected IDs. | Client takes part in encrypted distance computation, private retrieval and selection. Comparable enrollment bytes, CPU split and retained bytes unknown. |
| [Amora §§3–5, 7](https://arxiv.org/pdf/2610.21174v1) | One semi-honest server with public data. Client sees partition distances and neighbor information. | Retain PIR hints and routing information. Client maintains candidate heap, retrieves groups and prunes locally. |
| [BiSON, threat model and Tables III, VI–VII](https://opencryptology.org/2026/1343/text) | Semi-honest server stores a client-owned encrypted corpus. Client has access to its graph and documents. Different data ownership from the public-index task. | Build and upload encrypted data, retain compressed embeddings and ORAM state. Client traverses, reranks and performs eviction. Setup traffic unknown here. |

### Text retrieval and the cost of setup

**Tiptoe.** [Table 7 and Figure 9](https://pdos.csail.mit.edu/papers/tiptoe%3Asosp23.pdf) use different corpora. The 364M-document, 192-dimensional web index costs 0.27 GiB for the client model and 0.02 GiB for centroids. The reported 56.9 MiB per text query includes 42.2 MiB for the token before query entry. Ranking alone accounts for 11.6 MiB up and 0.5 MiB down. The 2.7 s perceived latency excludes advance work. MRR@100 uses MS MARCO document judgments. Pairing it with web-index traffic does not produce a matched workload. The local [client](../../../../../search/protocol/client.go#L189) and [MRR parser](../../../../../quality-eval/mrr.py#L28) show score recovery and first-judgment handling.

**Tiptoe++.** [Table 1 and Figure 3](https://65610.csail.mit.edu/2025/reports/tiptoe.pdf) use one million sampled MS MARCO passages, 384-dimensional all-MiniLM-L6-v2 embeddings and 1,000 clusters. Separate the initial 8,365-byte hint from 32.38 MiB sent and 13.80 MiB returned offline per query. Online costs are 30.49 KiB up, 988.47 KiB down and 57.45 ms. Bin ranking takes 9.70 ms versus 1.05 ms for one cluster. The scope of model inference in that latency needs confirmation.

#### Tiptoe++ metric discrepancy

[Tiptoe++ Table 1](https://65610.csail.mit.edu/2025/reports/tiptoe.pdf) holds graph partitioning and learned routing fixed across these two configurations on the reported 100-query evaluation.

| Candidate scope | Reported “Recall@10” | Reported MRR@10 |
|---|---:|---:|
| C5, single cluster | 49.7% | 51.4% |
| C6, wider bin | 52.8% | 55.3% |

C5 is the closer comparison for a single partition. The increase from C5 to C6 measures the effect of expanding the candidate pool in the authors’ experiment. Both rows conflict with the paper’s description of recall as a query-level hit. For the same relevance judgments and queries, each reciprocal rank is at most the hit indicator. The reported means violate that inequality. A single unweighted set of 100 binary outcomes would also move in whole percentage points.

The [published evaluator](https://github.com/DeweiFeng/6.5610-project/blob/acbaa5d00391949da2d0efab357a8bb72c145ff6/evaluate.py#L15-L44) instead divides the overlap of two sets of ten cluster/position pairs by ten and assigns reciprocal rank using only the first reference pair. For example, returning the first reference item at rank one and nine unrelated items yields overlap 0.1, a hit of 1 and reciprocal rank 1. This explains how an inversion is possible. It does not establish which code or reference file produced Table 1.

**Decision for reproduction.** Preserve the reported labels verbatim. Recover the exact sample, query order, mapping and reference-generation method. Check counts and alignment before scoring. Recompute ANN Recall@10 against exact global neighbors and Hit Rate@10 and MRR@10 against judgments separately. Neither published percentage sets our acceptance floor.

**Pacmann.** The [ICLR 2025 paper, Table 1](https://proceedings.iclr.cc/paper_files/paper/2025/file/391d50b3fe1c59b3e2b8b644e0c8fe81-Paper-Conference.pdf) and [revised ePrint, correction preceding Table 1](https://opencryptology.org/2024/1600/text) differ on the MS MARCO online number. The correction cites 3,150 KB in a saved run. The WAN figures below preserve the authors’ units. The last column adds rounded online and mandatory maintenance traffic, excluding enrollment.

| Dataset and quality | Client initialization | Retained | Online | Maintenance per query | Recurring sum |
|---|---|---|---|---|---|
| MS MARCO documents, 3M, MRR@100 0.266 | 2.7 GB, 9.1 s | 0.6 GB | 20 rounds, 1.1 s, 1.5 MB originally, 3.1 MB corrected | 60.1 MB | ≈63.2 MB corrected |
| SIFT100M, ANN Recall@10 0.90 | 59.6 GB, 271.6 s | 2.9 GB | 32 rounds, 3.0 s, 14.4 MB | 399.4 MB | ≈413.8 MB |

This supports the concern about retained state and recurring traffic for those workloads. Client-only CPU and the result at one million passages remain unknown. Do not charge enrollment on every warm request or exclude the update because it occurs after the response.

### SIFT1M comparison windows

These rows share a dataset name and scale. No row is a controlled rerun against another. SIFT uses its own distance conventions. Keep it separate from the normalized text service. Preserve MB, GB, MiB and GiB as reported. Do not infer wire bytes or client CPU from a paper’s aggregate protocol figures.

| Source and setting | Reported workload and cost | Quality definition and limitation |
|---|---|---|
| [SANNS preprint §5, Table 1](https://arxiv.org/pdf/1904.02033v5), single-thread clustered, 128 dimensions | Per-client preprocessing 484 MB. Per-query OT phase 156 MB. Separate query total 1.77 GB and 8.06 s fast / 59.7 s slow. | Mean fraction of true top ten returned, at least 0.90. Preserve OT as its own cost. No matched web-search workload. |
| [Panther §8, Tables 9–10](https://opencryptology.org/2024/1774/text), 128 dimensions | 92.9 MB, 1.49 s LAN / 9.32 s WAN. WAN uses 320 Mbps and 74 ms RTT. | Top-ten accuracy 88.85% on SIFT1M. Authors use different plaintext clustering and estimate SANNS time from traffic. Use SANNS’s own measurements for its timings. |
| [Amora §7, Table 2](https://arxiv.org/pdf/2610.21174v1), 50 ms RTT model | 92.79 MB setup traffic and reported storage, 0.75 MB per query in five rounds, 0.289 s. | Recall@10 0.921 ± 0.005, ten runs. Latency includes modeled round delays. Its Pacmann comparison includes amortization in bytes. |
| [BiSON Tables III, VI and VII](https://opencryptology.org/2026/1343/text), in-memory LAN, 10 Gbps, 0.3 ms RTT | Client storage 46 MB. Four search round trips. Response window 0.11 MB and 6 ms, full operation 1.41 MB and 9 ms. | LAN ANN Recall@10 90.24%. Count eviction in total cost. The data owner is the client. |

### Conditions that limit comparison

The following settings come from the experimental sections linked above. Comparable transport-level counters, persistent server overhead and isolated client CPU are unknown for this comparison unless specified. No missing field was treated as zero.

| Source | Test environment and setup boundary |
|---|---|
| Tiptoe §8 | AWS text client with 4 vCPUs and 32 GiB, coordinator link 100 Mbps and 50 ms RTT. Table 7 gives 37.7 s of client preprocessing per query. Download time unknown. |
| Tiptoe++ §4 | One 96-core machine with 1 TB of RAM simulates both endpoints. Reported index build 6.6 minutes. Network profile unknown. |
| Pacmann §5.1 | Xeon E5-2680, 256 GB, simulated WAN RTT 50 ms. Text uses 3.2M documents (rounded to 3M in the table), 768 dimensions reduced to 192, first 1,000 queries. Server graph construction takes 8.5 minutes for text and 343.5 minutes for SIFT. |
| SANNS §5.1 | Two Azure F72s_v2 instances, 144 GB each. Fast and slow latencies are 0.5 and 34 ms. Preprocessing takes 12.6 and 24.7 s respectively. |
| Panther §8 | Cloud instances with 64 vCPUs and 256 GB, 32 threads per party. LAN 4 Gbps, 1 ms RTT. Client preprocessing time unknown. |
| Amora §7 | Single Core i7-10700, 64 GB. SIFT1M graph build 111.8 s and PIR preprocessing 6.45 s. Bandwidth assumption unverified. |
| BiSON Tables I–III | Two Azure hosts. Four ORAM threads. Initial client build and upload duration unknown here. |

SIFT1M here denotes one million 128-dimensional descriptors. SANNS and BiSON count true neighbors among ten results. Panther reports top-ten accuracy and Amora reports Recall@10. Their exact reference IDs, tie rules and scoring equivalence to the project’s ten-item denominator remain unverified. Preserve those labels pending a common oracle.

## Reproduction and source revisions

The ePrint text links can change. The version histories at review time listed [Pacmann](https://opencryptology.org/2024/1600) dated 2026-11-14, [Panther](https://opencryptology.org/2024/1774) dated 2026-04-28 and [BiSON](https://opencryptology.org/2026/1343) dated 2026-11-13. Use those dates when checking tables against later revisions.

These are inspection anchors, not assertions that the papers used these commits. The links pin available code. No external implementation was run. Check all revisions again before reproduction.

| Implementation | Evidence and limits |
|---|---|
| [Tiptoe](https://github.com/ahenzinger/tiptoe/tree/ba7cae43ab8686328897aabd3b7f861622d8ac8a) | Local search and quality code match this revision. [Artifact tag v0](https://github.com/ahenzinger/tiptoe/tree/076b9ae2f226427302c5fc6ecd3e361b3eaedaa5) is a distinct reproduction target. |
| [Tiptoe++](https://github.com/DeweiFeng/6.5610-project/tree/acbaa5d00391949da2d0efab357a8bb72c145ff6) | Inspect cluster-only and bin modes separately. Confirm what produced the reference pairs. |
| [Pacmann](https://github.com/wuwuz/Pacmann/tree/ac59599146e24dce6b75ddcff26ea3389bd36798) | The README documents an MS MARCO document workflow. Verify the corrected row before reusing it. |
| [SANNS publication](https://www.usenix.org/conference/usenixsecurity20/presentation/chen-hao) | No confirmed author implementation revision located. Panther Table 9 describes the absence of public source. Keep this a literature-only comparison unless verified. |
| [OpenPanther](https://github.com/AntCPLab/OpenPanther/tree/6a52fb08f85f09f88e80f4f8cc46f929f82e8c04) | README identifies a separate SPU pin. Preserve the dependency revision with any run. |
| [Amora project link](https://github.com/meander-wqh/Amora) | The paper points here. GitHub API and remote HEAD did not resolve in this session. Revision unknown. |
| [BiSON](https://github.com/r-dott/bison/tree/47353876f3e1fa06741ff306978c8c86fabfac39) | README identifies the system. Check dataset preparation and eviction accounting before comparison. |

## Limitations and next decision

For the [planned benchmark](../../../../../docs/benchmark-plan.md#retrieval-experiments), freeze the dataset split, exact reference and comparable ANN baseline on validation data before testing. Treat the five-point tolerance as provisional. For the scalar and vector-valued variants, count both client links and the inter-server link once each. Separate reusable setup, query-specific preprocessing, response traffic and deferred work. Match disclosure or describe it explicitly. No cross-paper ranking, speedup or formal privacy conclusion follows from these numbers.
