# Private vector search benchmark plan

These are agreed experiments, with no results yet. Apply the [retrieval quality gate](adr/0003-single-partition-retrieval.md#integration-gate) before comparing full systems. Start with a query embedding and finish when the client has the ordered IDs.

## Research hypothesis and acceptance

Test whether the two-server design can match the retrieval quality and accuracy of current comparable methods while keeping total communication, client workload and additional storage low under the [agreed privacy model](adr/0001-private-search-scope.md).

Privacy, correct arithmetic, exact ranking within the selected partition under the chosen quantization and competitive retrieval quality are mandatory. A performance improvement cannot compensate for a failed requirement. Mark unresolved claims as unverified.

The provisional quality floor is the agreed ANN baseline’s mean ANN Recall@10 minus **five absolute percentage points**. A baseline at 80% sets a floor of 75%. Select the comparator and review the margin on validation data, then freeze both before held-out evaluation. Report semantic quality separately. A paper’s hit rate cannot supply the ANN reference value.

## Interpreting results

Prioritize lower total online traffic and lower client costs together. A client improvement with higher total traffic can count as partial success if mandatory requirements hold. Investigate trade-offs in either direction, even when a headline metric improves. Quantify absolute and relative changes, isolate the responsible phase, repeat under matched conditions and report uncertainty. Flag large regressions explicitly.

Show Pareto frontiers among systems with comparable quality, trust and disclosure guarantees. Keep a system on the frontier if no alternative is at least as good in every reported dimension and better in at least one. Flag missing measurements instead of assuming favorable values.

Preserve negative results and the original implementation. Measure the bottleneck and document alternatives before deciding whether to change any selected component. Require a separate architecture decision and compare any replacement against the preserved baseline.

## Publication goal

Prepare a reproducible research paper and artifact covering the problem, related work, threat model, protocol, correctness arguments, security analysis, complexity, implementation, comparative evaluation, ablations, limitations and future work. Distinguish proofs, measurements, assumptions and projections.

Track three verdicts independently.

- **Engineering** — verify functional correctness, interoperability and the agreed disclosure boundaries for each implementation.
- **Research** — evaluate the quality and cost hypotheses, including partial successes and negative findings.
- **Publication** — check support for every claim, the [two planned variants](adr/0006-first-paper-scope.md) and independent reproduction from pinned builds, permitted datasets, commands and figure scripts. The owner decides when to publish or release code.

## Cost of restricting output

Measure time, traffic, rounds and preprocessing for private selection and client delivery separately from scoring. Keep the client’s output identical across experiments. Attribute the measured component costs explicitly. Without a matched comparison, the entire cost of selection cannot be attributed solely to privacy. Record other systems’ output policies alongside their numbers.

## Accounting

Report [cold and warm queries](../GLOSSARY.md#language) separately. Include necessary process starts in cold latency. Report warm queries as steady state. Disclose any per-request process launches in both cases.

Measure logical payload, serialized messages and actual network bytes separately. Use actual bytes as the primary communication metric. Record the capture layer, transport and encryption overhead, retransmissions and direction on each of the three links. Count each transmission once. Report setup separately and include it once in cold totals.

For 1, 100, 1,000, 10,000 and 1,000,000 queries, report amortized costs. Divide the sum of reusable setup, snapshot updates, router distribution, session setup, consumed preprocessing and online work by the query count. State snapshot, client and session counts. Charge replenishment even when material was generated before timing began.

## Workloads

- Measure one query first. Then run 1, 2, 4, 8, 16 and 32 concurrent clients. Report throughput, median and p95 response latency, peak memory and failures at each level.
- Use measured localhost latency and simulated round-trip delays of 1, 10, 50 and 100 ms. Control client-to-server and inter-server bandwidth independently. Record the actual settings.
- Test a workstation and a constrained client. Report router inference, key generation, serialization, response processing, total client CPU time, peak memory and persistent storage independently. Include client workload in acceptance review.

## Retrieval experiments

Start with one million MS MARCO passages, 384-dimensional all-MiniLM-L6-v2 embeddings and 1,000 partitions. This follows [Tiptoe++ §4](https://65610.csail.mit.edu/2025/reports/tiptoe.pdf). Keep 128 dimensions for early synthetic tests. After the first benchmark, add SIFT1M under its native distance metric and a higher-dimensional semantic dataset. Report each workload separately.

The [published Tiptoe++ source](https://github.com/DeweiFeng/6.5610-project) is available. Pin it independently during reproduction. Record the revision, passage and query IDs, embedding model revision, normalization, partition assignments and seeds. Identify any missing original artifacts. Distinguish a matched configuration from an exact reproduction. Label single-cluster and wider bin ranking separately.

Use [ANN Recall@10](../GLOSSARY.md#language) as the primary metric. With relevance judgments, report Hit Rate@10, MRR@10 and NDCG@10, plus MRR@100 for the legacy comparison. Keep the published Tiptoe++ “Recall@10” under its original label pending reproduction. The [R1 evidence](../research/01_review/M0_architecture/01_literature-review/output/literature.md#tiptoe-metric-discrepancy) documents a conflict between the paper and evaluator. Record how passage sampling affects the number of queries with relevant items.

Use 100 queries for smoke tests, 1,000 for preliminary evaluation and all eligible held-out queries for the main run, targeting at least 5,000. Save query selections, report confidence intervals and justify any smaller end-to-end sample. Keep the paper's 100-query comparison separate.

## Baselines and ablations

- Establish exact floating-point neighbors by exhaustive search and cross-check with FAISS Flat. Compare FAISS IVF, HNSW, plaintext METIS with learned routing and its quantized counterpart.
- Review Tiptoe, Tiptoe++, [Pacmann](https://github.com/wuwuz/Pacmann), [SANNS](https://www.usenix.org/conference/usenixsecurity20/presentation/chen-hao) and recent private search research before selecting runnable comparisons. Investigate Pacmann client storage, setup, per-query work and traffic. Separate published figures from independent measurements.
- Vary one factor at a time where feasible. Compare k-means with METIS, centroid with learned routing, nearest-neighbor with coverage labels, embedding precisions, arithmetic widths and plaintext with private execution. Match scale across ring widths to isolate width effects. Otherwise label the [configuration comparison](adr/0004-arithmetic-and-identifiers.md) as a joint change.

## Comparisons and cost

For every method report hardware, network, dataset size, dimension, retrieval quality, trust assumptions, persistent storage and preprocessing time and traffic. Distinguish reusable state from consumed material. Mark unavailable measurements explicitly.

Report measured resource use first. Derive cost per million queries separately using configurable prices for server compute, transfer and storage. Include preprocessing and amortized index construction. State pricing date, utilization, retention period and update frequency. Avoid counting resource charges twice.
