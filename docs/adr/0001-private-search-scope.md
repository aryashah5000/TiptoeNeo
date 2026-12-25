# Limit private search results to ordered item IDs

The research prototype assumes a semi-honest client and two semi-honest servers that do not collude. Each server holds the plaintext database, and only the requesting client receives the [search result](../../GLOSSARY.md#language). We accept the cost of selecting winners privately because giving the client candidate scores would disclose more database information than the search requires.

## Consequences

The privacy objective allows only each participant’s own inputs, authorized outputs and agreed public observations. Observing when a query occurs is permitted. Inferring its embedding or selected partition from timing remains outside that allowance. The design makes no claim of protection against malicious behavior or collusion.

The goal is zero additional leakage under these assumptions. Before claiming privacy, define the ideal functionality, each participant’s allowed view and the scope of repeated requests. Supply a formal security argument and separate implementation evidence. Document any unmodeled observations and limitations. An unresolved obligation blocks the corresponding claim.

The IDs-only rule applies to all prototype experiments. Document retrieval and private retrieval-augmented generation are outside the first paper.

Evaluate competing designs at comparable retrieval quality and disclose differences in trust assumptions. Prioritize total online communication while reporting client work, latency, server compute, preprocessing, absolute storage, storage overhead and estimated cost per million queries separately. A smaller overhead ratio alone cannot justify a larger database footprint.

The [benchmark plan](../benchmark-plan.md) defines measurement boundaries and workloads.
