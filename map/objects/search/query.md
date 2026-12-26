---
type: object
cluster: search
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: search/protocol/client.go
---
# Query embedding message

The client decodes Cluster_index and Emb from the Python process.

## Why this shape

The same Go round accepts text and image producers through a shared JSON shape.

## Shape

The Python scripts emit a cluster number and vector. The client builds an embedding request.

## Connected to

[Retrieved URL results](../search/result.md)

## If you change this

- **Hits** — Keep both encoders and the Go decoder aligned.
- **Does not hit** — The persisted corpus record format.

## Surfaces

[search/embeddings/embed_text.py:79](../../../search/embeddings/embed_text.py#L79) · [search/embeddings/embed_img.py:83](../../../search/embeddings/embed_img.py#L83) · [search/protocol/client.go:176](../../../search/protocol/client.go#L176)

## See

[search/protocol/client.go:159](../../../search/protocol/client.go#L159)
