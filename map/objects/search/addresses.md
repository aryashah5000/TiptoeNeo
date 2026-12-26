---
type: object
cluster: search
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: search/database/index_map.go
---
# PIR addresses

ClusterMap identifies embedding starts and SubclusterMap identifies URL chunks.

## Why this shape

The two database layouts need separate mappings from a cluster and document offset.

## Shape

Builders write packed addresses. Coordinator merges maps and client methods translate logical positions.

## Connected to

[TiptoeHint](../search/hint.md)

## If you change this

- **Hits** — Update map producers, both merge paths and query addressing.
- **Does not hit** — The offline clustering algorithm.

## Surfaces

[search/database/build_database.go:66](../../../search/database/build_database.go#L66) · [search/database/build_database.go:123](../../../search/database/build_database.go#L123) · [search/protocol/coordinator.go:242](../../../search/protocol/coordinator.go#L242) · [search/protocol/coordinator.go:269](../../../search/protocol/coordinator.go#L269) · [search/protocol/client.go:338](../../../search/protocol/client.go#L338) · [search/protocol/client.go:363](../../../search/protocol/client.go#L363)

## See

[search/database/index_map.go:11](../../../search/database/index_map.go#L11)
