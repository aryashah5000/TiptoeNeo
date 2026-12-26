---
type: process
status: verified
universe: live
revision: f420d1e
verified: 2026-12-25
consumes: ["../objects/search/query.md","../objects/search/hint.md","../objects/search/addresses.md"]
produces: ["../objects/search/result.md"]
---
# Run a client search

## Input → Movement → Output

[Query embedding message](../objects/search/query.md), [TiptoeHint](../objects/search/hint.md), [PIR addresses](../objects/search/addresses.md) → run a client search → [Retrieved URL results](../objects/search/result.md)

## Why this shape

The URL request depends on the first score ranking.

## Steps

1. Install maps from the hint. [search/protocol/client.go:269](../../search/protocol/client.go#L269)
2. Decode the embedding and send the embedding query. [search/protocol/client.go:163](../../search/protocol/client.go#L163) · [search/protocol/client.go:184](../../search/protocol/client.go#L184)
3. Rank scores, request a URL chunk and reconstruct entries. [search/protocol/client.go:191](../../search/protocol/client.go#L191) · [search/protocol/client.go:202](../../search/protocol/client.go#L202) · [search/protocol/client.go:213](../../search/protocol/client.go#L213)

## If you change this

- **Hits** — Embedding process, PIR calls and result decoding.
- **Does not hit** — Offline plot selection.

## Surfaces

Follow the linked input writers and output readers above.

## See

[Entry point](../../search/protocol/client.go#L269)
