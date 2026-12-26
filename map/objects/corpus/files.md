---
type: object
cluster: corpus
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: cluster/kmeans/process-all.py
---
# Text cluster files

Nested cluster shards become a flat namespace of numbered text files.

## Why this shape

A stable numbering lets both Go readers resolve the same cluster.

## Shape

Python writes delimited records and URL bundle separators. The alignment script symlinks them into the Go path layout.

## Connected to

[In-memory Corpus](../corpus/data.md)

## If you change this

- **Hits** — Update alignment, path formatting and both text readers.
- **Does not hit** — The online query JSON schema.

## Surfaces

[perf-eval/s3/align_clusters.py:25](../../../perf-eval/s3/align_clusters.py#L25) · [search/config/paths.go:7](../../../search/config/paths.go#L7) · [search/corpus/read_corpus.go:135](../../../search/corpus/read_corpus.go#L135) · [search/corpus/read_corpus.go:207](../../../search/corpus/read_corpus.go#L207)

## See

[cluster/kmeans/process-all.py:221](../../../cluster/kmeans/process-all.py#L221)
