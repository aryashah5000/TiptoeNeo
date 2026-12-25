# Private vector search

These terms describe the proposed two-server search system.

## Language

**Semi-honest participant**:
A client or server that follows the agreed protocol but may try to infer additional information from everything it observes.

**Indexed item**:
A single retrievable unit with one embedding and one **Global item ID**. Different chunks of the same document can be separate indexed items.
_Avoid_: Document when referring to a single chunk

**Global item ID**:
A dense unsigned identifier unique across all partitions of a **Database snapshot**. It stays stable within that snapshot. An external document identifier may differ.
_Avoid_: Slot number, partition index

**Selected partition**:
The subset of the collection chosen for a query. Only valid **Indexed items** in this subset compete for places in the **Search result**.

**Search result**:
The ordered list of k **Global item IDs** returned to the requesting client. The order conveys rank. Scores, candidate lists, local positions and document contents are excluded.

**Cosine similarity**:
The inner product of two nonzero unit-length embeddings. It is the reference similarity measure before quantization.

**Query privacy**:
The objective of keeping the query embedding and **Selected partition** private from either server acting alone.

**Database privacy**:
The objective of limiting what the client learns about the collection to the **Search result** and agreed public information.

**Total online communication**:
All bytes transmitted during a search between the client and servers and between the servers, counting each transmission once.

**Cold query**:
A search starting without a cached **Router** or established connections. It includes required initialization, authentication and router download.

**Warm query**:
A search using a cached **Router**, initialized servers and established authenticated connections. Query-specific material is fresh.

**Permitted leakage**:
Information an observer is allowed to learn beyond its own inputs and authorized output. For the prototype this includes public dimensions, router parameters, requested result count, and query occurrence and timing.

**Replicated database size**:
The combined size of two copies of the real indexed embeddings and their **Global item IDs** at the stated storage precision.

**Persistent storage overhead**:
Server storage retained between queries beyond the **Replicated database size**. Client storage is measured separately.

**Database snapshot**:
An immutable, versioned collection of **Indexed items** together with the partition assignments, router and numerical settings that belong to that version.

**Partition occupancy**:
The number of real **Indexed items** in a partition. Padding occupies space but contributes no items.

**Storage precision**:
The number of bits retained per stored coordinate.

**Quantization precision**:
The resolution at which a coordinate is approximated.

**Arithmetic precision**:
The bit width used for computation.

**ANN Recall@k**:
The fraction of the exact global top k nearest neighbors that appear in the **Search result** for the same query.

**Hit Rate@k**:
The fraction of evaluated queries with at least one judged-relevant item among the first k results.

**MRR@k**:
The mean reciprocal rank of the first judged-relevant item for each query, assigning zero when none appears in the first k results.

**NDCG@k**:
The relevance of the first k results, discounted by rank and normalized against the ideal ordering for each query.

**Public result limit**:
The largest number of results the service accepts per query. The same limit applies across all queries and **Database snapshots**.

**Top-k coverage**:
The fraction of a query’s exact global top k items that belong to a given partition.

**Router**:
The model that chooses one **Selected partition** for a query.

**Router inference**:
The client’s use of the trained **Router** to score partitions for a **Query embedding** and select the highest-scoring partition.

**Oracle router**:
An evaluation-only selector that chooses a partition with the highest **Top-k coverage** for a query. Its coverage is the maximum **ANN Recall@k** attainable by searching one partition of that fixed layout.

**Query embedding**:
The vector representing a search request. It is the input to the vector search service.

**Fractional bits**:
The exponent f in a fixed-point scale of 2^f. Adjacent representable values differ by 2^−f. The full coordinate also needs space for its sign and range.
