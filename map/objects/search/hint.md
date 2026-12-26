---
type: object
cluster: search
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: search/protocol/server.go
---
# TiptoeHint

TiptoeHint couples PIR hints with parameters, service flags and address maps.

## Why this shape

Client setup needs to know which databases the metadata describes.

## Shape

Server preprocessing populates the hint. Client setup consumes its maps. Check persisted server state when changing fields.

## Connected to

[PIR addresses](../search/addresses.md)

## If you change this

- **Hits** — Review server serialization, coordinator aggregation and Client.Setup.
- **Does not hit** — The text embedder JSON output.

## Surfaces

[search/protocol/server.go:65](../../../search/protocol/server.go#L65) · [search/protocol/server.go:99](../../../search/protocol/server.go#L99) · [search/protocol/client.go:269](../../../search/protocol/client.go#L269) · [search/protocol/client.go:285](../../../search/protocol/client.go#L285) · [search/protocol/gob.go:45](../../../search/protocol/gob.go#L45)

## See

[search/protocol/server.go:24](../../../search/protocol/server.go#L24)
