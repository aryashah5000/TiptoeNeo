# Exact retrieval oracle

Use Python 3.13.18 on CPU. Run from the repository root. Keep all inputs,
embeddings, external IDs and rankings outside the repository. Access the
[MS MARCO passage ranking data](https://microsoft.github.io/msmarco/Datasets.html)
only under its noncommercial research terms. This is an independent sample.
No original Tiptoe++ split is assumed.

```sh
python3.13 -m venv /private/tmp/m1env
. /private/tmp/m1env/bin/activate
python -m pip install -r private-vector-search/retrieval/requirements.txt
python -m unittest discover -s private-vector-search/retrieval -v
data=/private/tmp/m1-data
model=/private/tmp/m1-model
mkdir -p "$data" "$model"
base=https://msmarco-gkbqakfehxgtezgg.b01.azurefd.net/msmarcoranking
for name in collection queries; do
    curl -fSL "$base/$name.tar.gz" -o "$data/$name.tar.gz"
    tar -xzf "$data/$name.tar.gz" -C "$data"
done
revision=1110a243fdf4706b3f48f1d95db1a4f5529b4d41
url=https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/resolve/$revision
curl -fSL "$url/tokenizer.json" -o "$model/tokenizer.json"
curl -fSL "$url/onnx/model.onnx" -o "$model/model.onnx"
python private-vector-search/retrieval/sample.py "$data"
python private-vector-search/retrieval/embed.py "$data" "$model" --limit 1000
python private-vector-search/retrieval/embed.py "$data" "$model"
```

Verify the source and manifest SHA-256 digests against the M1 evidence before
encoding. The manifest records every sampled ID and both input file hashes.
With Python's random.Random seeded at 20261229, sample one million passage
IDs without replacement and sort numerically. The zero-based index in that
list is the dense unsigned global ID. Then sample 115,000 distinct IDs from
queries.train.tsv after retaining the first nonempty occurrence of each
case-folded text with whitespace collapsed. Assign consecutive slices of the
draw to training (100,000), validation (5,000) and held-out (10,000).
Only the first 100 training queries enter this smoke check. No quality
thresholds or held-out results are inferred.

Encode unmodified TSV text using the pinned tokenizer, at most 256 tokens
including special tokens. Use CPU ONNX Runtime in source order with batches
of 32 padded to the longest sequence and mask-aware mean pooling. Store raw
384-dimensional vectors and ordered top-100 IDs under
`$data/full/<manifest SHA-256>/` or `$data/smoke-1000/<manifest SHA-256>/`.
Re-running the command reuses complete .npy vectors for that manifest.
Use a fresh data directory to re-encode after changing preprocessing.

Both search paths receive identical float32 vectors after float64 L2
normalization with scaling to avoid overflow. Compare exhaustive NumPy
inner products against FAISS IndexFlatIP one query at a time. Rank by
descending float32 score, then ascending global ID for equal scores.
Expand the FAISS candidate count until every cutoff tie is included.
Any ordered ID mismatch fails, including a reversal from rounding.

## Offline METIS test snapshot

From the repository root, with the same environment and completed #8 cache,
install the updated requirements and choose a new destination and an unused
public version of the form `offline-N`. Assign that version independently of
the data. Keep the version paired with its trusted server record.

```sh
python -m pip install -r private-vector-search/retrieval/requirements.txt
python -m unittest discover -s private-vector-search/retrieval -p test_snapshot.py
python private-vector-search/retrieval/build_snapshot.py /private/tmp/m1-data /private/tmp/m1-snapshot-2 offline-2
```

[The builder](build_snapshot.py) checks both the #8 manifest and the raw
passage array against their recorded hashes. Keep the manifest on the
server to resolve dense IDs to external IDs. Each independent build reads
the same ascending dense IDs, L2-normalizes as in the oracle and constructs
an approximate cosine graph. FAISS IndexIVFFlat searches for 17 hits and
keeps the first 16 non-self hits in FAISS order. The graph uses the simple
undirected union, with self-loops removed and neighbors sorted by ID.
METIS partitions the unweighted graph into 1,000 parts. See the
[run record](../../research/experiments/m1-metis-snapshot/CONTEXT.md)
for the frozen settings. Repeatability is tested on the pinned CPU stack.

Each replica contains little-endian int16 coordinates rounded to nearest
even at scale 16384, little-endian uint32 dense IDs, a NumPy boolean per
slot and the source manifest hash. A row contains ascending real IDs then
zero-filled padding to the largest occupancy. ID zero is real. Always
use the validity mask, as in `Layout.real_items`, to exclude padded slots.
The digest binds the schema, dataset, shape, scale, public k limit and
typed array bytes. Verify both replicas with [publish](snapshot.py)
against the expected digest and public version from the trusted offline
record before use. Failed builds can leave private files for diagnosis.
Use a fresh directory for a retry.

Only `client.json` is client-facing. It is produced after checking both
replicas and comparing slot order. Keep `server.json`, both replicas and
the #8 files private. The public layout version is the snapshot identity
for this offline test. The router is absent. This exercise does not
authenticate metadata, implement live updates or authorize serving.

## Single-partition ceiling on validation queries

Use the pinned #8 corpus, model and query files and #9 snapshot offline-2.
Download the [MS MARCO training judgments](https://microsoft.github.io/msmarco/Datasets.html)
under the same research-only terms as the passages. The runner checks their
SHA-256 along with the manifest, source queries, embeddings and both replicas.
From the repository root in the retrieval environment, use a fresh output path.

```sh
curl -fSL https://msmarco-gkbqakfehxgtezgg.b01.azurefd.net/msmarcoranking/qrels.train.tsv -o /private/tmp/m1-data/qrels.train.tsv
python private-vector-search/retrieval/ceiling.py /private/tmp/m1-data /private/tmp/m1-model /private/tmp/m1-snapshot-2 /private/tmp/m1-ceiling-final
```

Use the first 1,000 validation queries. Take the NumPy global top 100 and use its
prefixes at k = 1, 5, 10, 20, 50 and 100. Count each prefix's dense IDs
by partition and divide the largest count by k. The lowest partition
index wins a tie. Search that partition using the original normalized
float32 vectors with smaller dense IDs first on ties. The runner checks
that local recall attains the predicted maximum before recording a row.

Keep the output directory private. For router comparisons, join
`queries-<C>.csv` on query ID, C and k. Each row gives the oracle partition,
coverage, whether the original query had a positive judgment, whether the
sample retained one, and the local ranking's hit, reciprocal rank and binary
NDCG. The selected partition can change with k. Reuse `groups-<C>.npy` as
the dense ID to partition map. Rows of `queries.npy` (raw embeddings) and
`rankings.npy` (global dense IDs) follow `query_ids.npy`. See
[the experiment record](../../research/experiments/m1-ceiling/CONTEXT.md)
for denominators and confidence intervals. No held-out split enters this run.

Unlike #8's strict order check, this runner retains both the NumPy order
and the FAISS FlatIP order (`faiss.npy`) to diagnose floating-point
differences. It prints differing positions and the count of prefix set
disagreements at each requested k. Inspect these before reusing results.

For later router comparisons, preserve the completed directory under
`private-vector-search/retrieval/local-results/m1-ceiling-final/`.
This local copy is excluded from Git. Recreate it with the command above
and a fresh destination if the private artifacts are unavailable.
