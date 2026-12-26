---
type: process
status: verified
universe: live
revision: f420d1e
verified: 2026-12-25
consumes: ["../objects/corpus/files.md"]
produces: ["../objects/corpus/data.md","../objects/search/addresses.md","../objects/search/hint.md"]
---
# Build the serving layout

## Input → Movement → Output

[Text cluster files](../objects/corpus/files.md) → build the serving layout → [In-memory Corpus](../objects/corpus/data.md), [PIR addresses](../objects/search/addresses.md), [TiptoeHint](../objects/search/hint.md)

## Why this shape

URL and embedding services use distinct database shapes.

## Steps

1. Align nested paths. [perf-eval/s3/align_clusters.py:28](../../perf-eval/s3/align_clusters.py#L28)
2. Read the two corpus views. [search/protocol/server.go:142](../../search/protocol/server.go#L142) · [search/protocol/server.go:182](../../search/protocol/server.go#L182)
3. Build both databases and publish their maps in hints. [search/protocol/server.go:54](../../search/protocol/server.go#L54) · [search/protocol/server.go:88](../../search/protocol/server.go#L88)

## If you change this

- **Hits** — Path readers, builders and client setup.
- **Does not hit** — Quality JSON keys.

## Surfaces

Follow the linked input writers and output readers above.

## See

[Entry point](../../perf-eval/s3/align_clusters.py#L28)
