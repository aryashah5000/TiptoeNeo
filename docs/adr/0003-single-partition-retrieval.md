# Search one partition under a fixed public result limit

The prototype uses one client-side linear router to select a single METIS partition. This keeps client work and the candidate set small at the cost of missing neighbors in other partitions. Train the router to favor the partition with greatest [top-k coverage](../../GLOSSARY.md#language) and compare it with training on the partition containing the nearest neighbor.

## Consequences

The research deployment accepts every integer k from 1 through 100 and defaults to 10. Configure the public limit independently of dataset occupancy. Before publishing a snapshot, verify that every partition has at least that many real items. Rework an undersized snapshot offline. Validate requests against the public range before routing so a rejection cannot signal how many items a particular partition holds. Return exactly the requested number of valid IDs for every supported query.

Run a plaintext retrieval experiment before cryptographic integration. Compare exact global search, exact search in the routed partition and quantized search in that same partition on identical queries. Sweep partition counts and measure recall, router storage and client inference time. Revisit multi-partition routing only if the baseline falls short on quality.

## Router training and evaluation

Train one linear router on top-10 coverage labels for all supported result counts. Prefer representative query embeddings with disjoint training, validation and test sets. Label any experiment using database-derived queries separately. Measure the client from an existing query embedding onward and report text embedding costs separately.

Use ANN Recall@10 as the primary metric and report ANN recall at 1, 5, 20, 50 and 100. For each k, measure the best coverage across partitions using exact global neighbors as an oracle. This separates loss due to the layout from loss due to routing. Keep the selected partition fixed when measuring quantization loss. Follow the [benchmark plan](../benchmark-plan.md#retrieval-experiments) for semantic metrics.

## Integration gate

Require competitive plaintext retrieval quality before full cryptographic integration. Apply the [benchmark acceptance criteria](../benchmark-plan.md#research-hypothesis-and-acceptance). If quality falls short, diagnose the layout, router and quantization separately. Independent dependency feasibility tests may proceed. This gate has not yet been evaluated.
