---
type: object
cluster: search
universe: live
status: verified
revision: f420d1e
verified: 2026-12-25
entity: search/protocol/client.go
---
# Retrieved URL results

The client uses ranked document offsets to select a URL chunk and display entries.

## Why this shape

Only offsets in the retrieved chunk can be resolved from that reply.

## Shape

The client reconstructs scores, sorts positions and decodes the URL answer for display.

## Connected to

[PIR addresses](../search/addresses.md)

## If you change this

- **Hits** — Review URL query selection, chunk filtering and display.
- **Does not hit** — Offline MRR parsing, which reads a separate Python search log.

## Surfaces

[search/protocol/client.go:202](../../../search/protocol/client.go#L202) · [search/protocol/client.go:213](../../../search/protocol/client.go#L213) · [search/protocol/client.go:226](../../../search/protocol/client.go#L226) · [search/protocol/client.go:232](../../../search/protocol/client.go#L232)

## See

[search/protocol/client.go:189](../../../search/protocol/client.go#L189)
