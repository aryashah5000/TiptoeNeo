# Use compact, immutable database snapshots

The prototype will publish each database, partition layout and router as one version so both servers and the client use compatible data. We accept offline rebuilds to avoid coordinating incremental updates. Storage precision is independent of arithmetic width because persisting a full ring word for every coordinate would inflate both replicas.

## Consequences

Aim for the size of a compact plaintext collection per server. Report bytes per item, both replicas together, padding, cryptographic overhead, temporary memory and client state separately. Keep the database off the client, minimize router size and retain no per-query files after completion.

Support configurable dimensions starting at 128 and include 384, 768 and 1,536 in the benchmark plan. Use one million items for the first full benchmark, ten million for scaling and one hundred million as a design target. Label projections separately from measurements.

Treat comparable retrieval quality as a condition for comparing costs. Establish the acceptable recall gap from baseline measurements before evaluating candidate configurations. Measure routing coverage, quantization loss and end-to-end recall separately.

## Serving layout and precision experiments

Choose the serving representation using the plaintext experiment. Compare signed query and database coordinate widths of 16/16, 16/8 and 8/8 bits against the original precision. Record each scale separately. Defer sub-byte storage until those baselines exist. See the [arithmetic decision](0004-arithmetic-and-identifiers.md) for the separate ring-width comparison.

Retain one serving representation only if observable sizes disclose nothing beyond agreed public information. Fix widths, padding and message envelopes by public configuration. Check file, read, temporary allocation and wire sizes across different contents and queries of the same public shape. Reject value-dependent compression or query-dependent fetch sizes that expose additional information. Measure offline construction artifacts separately.

Client state is limited to router weights, public metadata and credentials. Keep query-specific material transient. Measure persistent disk, idle resident memory, peak memory for one query and peak memory under concurrency separately.

Normalize nonzero finite vectors before quantizing. Reject zero vectors, nonfinite inputs and out-of-range encoded values. Round halfway cases to even. Reject duplicate global IDs during snapshot preparation. Break equal candidate scores by smaller local slot.
