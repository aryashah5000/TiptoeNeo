---
type: object
cluster: corpus
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: search/corpus/corpus.go
---
# In-memory Corpus

Corpus holds embedding bytes, URL bundles and cluster offsets with Params.

## Why this shape

The embedding and URL builders consume different views of the same ordering.

## Shape

Text readers populate the corpus. Database builders read GetEmbedding and GetSubcluster.

## Connected to

[PIR addresses](../search/addresses.md)

## If you change this

- **Hits** — Check Params, accessors and both database builders.
- **Does not hit** — The plot CSV parser.

## Surfaces

[search/corpus/read_corpus.go:114](../../../search/corpus/read_corpus.go#L114) · [search/corpus/read_corpus.go:189](../../../search/corpus/read_corpus.go#L189) · [search/database/build_database.go:63](../../../search/database/build_database.go#L63) · [search/database/build_database.go:129](../../../search/database/build_database.go#L129)

## See

[search/corpus/corpus.go:16](../../../search/corpus/corpus.go#L16)
