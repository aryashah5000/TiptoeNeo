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
