---
type: evidence
stage: R5
issue: 5
date: 2026-12-28
revision: 13c3a0aeae1a6af25e34cc94d11a00a23916a261
---
# R5 · Cost of one snapshot and one search

## Scope and revision

Codex reviewed [issue 5](https://github.com/aryashah5000/TiptoeNeo/issues/5) under the [R5 grant](../../authorization.md) on `m0`. The revision above pins the [specification](../../../../../docs/SPEC.md), [benchmark plan](../../../../../docs/benchmark-plan.md), [R4 source review](../../04_dependency-feasibility/output/compatibility.md) and [passing prerequisite](../../04_dependency-feasibility/output/check.md). The dependency pins and unverified build and delivery assumptions carry forward from R4.

## Findings

**Both servers scan every padded slot.** More partitions can shorten selection if S falls, but increase dense routing work and can increase padding. A smaller ring reduces the expected B1 body. Its effect on total traffic depends on key serialization, preprocessing, secure selection and delivery. [C4](../../../../../docs/research-claims.md) remains **UNVERIFIED**. All counts below are conditional estimates or counter definitions. No measurement or performance advantage is claimed.

### Dimensions and accounting boundary

Let N be real chunks, C partitions, S common slots per partition, d coordinates and k requested IDs. Use C ≥ 2, S ≥ maximum occupancy, minimum occupancy ≥ 100 and 1 ≤ k ≤ 100. Write L = ceil(log2 C), D = 2^L and P = CS. Scan P slots including P − N pads. With padding factor P/N fixed, scan work scales with Nd and S scales with N/C. Recompute S for each layout. Do not substitute the mean occupancy for the maximum.

Use bytes (B), seconds (s), CPU-seconds summed across worker threads, and counts of the named operations. A ring element takes w = 8 B for A or 4 B for B in the expected native body. Stored coordinate width b is separate (B uses 2 B). Compare A and B as a joint precision and width change. Log the actual layout, scales and compiled widths.

For every row collect per-owner, per-phase process-tree CPU deltas and monotonic elapsed time. Use disjoint phase tags for CPU attribution. Reconcile with process totals and report unattributed overhead. Overlapping spans, operation counts and CPU time are separate views. Start the online request with an embedding and finish at validated ordered IDs. Record failures, retry work and cleanup separately. Counters may record aggregate counts and sizes only, excluding secret values and message contents.

### Reusable and consumed work

| Owner and frequency | Cost basis | Counter to collect |
|---|---|---|
| Builder per snapshot including initial publication | Normalize Nd coordinates, construct graph, partition, train and validate router, pack P slots and verify layout. Algorithm and convergence determine graph and training work. | Per-stage timers, distance evaluations, edge count, partition iterations, training examples and epochs, bytes read and written, rejected rebuilds. |
| Publisher and each server per installation or update | Transfer each actual replica or delta once per destination, verify it and activate it. | Sender bytes by destination, receiver verification CPU and local write bytes, versions installed. Distinguish local copies from transfers. |
| Publisher and client per router cache fill | Dense W has Cd entries of r B each plus public metadata. Count initial downloads and refreshes. | Cache misses, manifest and serialized router lengths, sender bytes and client load time. |
| Build host and endpoints per reusable build or initialization | Compile program per shape as required, start processes, initialize state and load files. | Build and launch counts, elapsed and CPU seconds, file reads. Record actual reuse lifetime and the share allocated to this horizon. Charge per-request launches to online work instead. |
| Endpoints per session on each link | Connection, authentication, handshake and reusable setup. | Connection counts, setup packets and bytes by direction, handshake time and rounds. Include reconnects. |
| Each party per consumed preprocessing batch | Track units by type for selection and delivery, including material discarded after aborts. | Inventory before + generated − inventory after, adjusted for transfers. Reconcile with consumption and waste counters. Measure generation CPU, traffic, storage and reads by batch. |

For type t with homogeneous batches, charge units depleted times generation resources per usable unit. For a mixed batch allocate the measured cost once across outputs with disclosed weights. Report remaining inventory separately. Charge replenishment even for prefetched stock. For live generation tag resource use once as preprocessing and retain stalls in latency. If inseparable, report the combined observation and flag missing attribution. Never add a second estimated bill to the same observation.

### Online work per successful request

Each server row applies separately to party 0 and party 1. Count joint protocol operations once across the pair and measure the CPU of each participant. Timers include serialization, validation and local I/O where executed.

| Owner and phase | Conditional count per query | Counter to collect |
|---|---|---|
| Client input and routing | d validation, normalization and encoding steps per pass, Cd dense multiply-accumulates and C − 1 argmax comparisons | Input dimensions, router kernel shapes, comparison count and stage CPU. |
| Client key generation and upload | d + 1 fresh scalar pairs at depth L, two batches of d + 1 keys. Model generation by pair count times measured cost at L and w. | Pair calls, batch lengths, encoding and send CPU separately. |
| Each server, parsing and expansion | d + 1 key parses and (d + 1)D output residues for full expansion. Ignore D − C unused indices per key in scoring. | Parsed keys, evaluated points and evaluator CPU. Measure actual expansion strategy. |
| Each server, local scoring | Pd score products and 2P ID and validity products with one selector. With zero-initialized accumulators, one modular accumulation per product. | Loop extents, slot reads, multiply and accumulate counts, hardware memory traffic if available. No peer array transfer. |
| Each server, B1 | Export and import 3S elements each way locally. | Adapter and reader timers, elements processed and file counters below. |
| Both parties, private selection | k(S − 1) tuple comparisons and winning tuple selections for pairwise reduction with odd byes. S(k − 1) slot updates if masking only between rounds. Add S if masking after the last round. | Compiler and VM counts for signed comparisons, tie and activity logic, conditional moves, equality masks, preprocessing units, synchronized rounds and bytes. |
| Both parties, delivery | k protected IDs, output refresh and client-share transmission. | Output instructions, openings by type, rounds, material consumed, encoding time and bytes separately from selection. |
| Client receive and verify | Two responses for one k-ID result. | Decode, combine and validate CPU and accepted ID count. |
| Each endpoint, request control | Session binding, request checks, per-request launches, cleanup and errors. | Launches, validation and cleanup spans, abort and retry counts. |

For balanced binary reductions the comparison depth is k ceil(log2 S) layers before masking and delivery. A layer can involve many protocol rounds. Measure rounds from synchronization events, never from packet counts. Fit phase CPU and byte estimates to observed shapes and validate on held-out shapes. Keep distinct coefficients for width, hardware, batch size and variant. Vector FSS requires new key, expansion and downstream counters under matched disclosure.

### Network ledger

For each phase and direction keep three columns in B. Record logical objects and their field widths, serialized application bytes from actual buffer lengths including envelopes, and primary network bytes from sender-side IP packet lengths including headers, encrypted framing, ACKs and retransmissions. Capture once at a defined interface per direction with offload effects controlled. For loopback use one observation per emitted packet. Reconcile receiver totals separately. Keep packet metadata only. Never sum the three columns.

For each direction record bytes entering TLS and encrypted stream bytes leaving TLS before packetization. Attribute handshake records separately. For application records the difference gives encryption and record overhead with compression disabled. Track any extra application framing between serialization and TLS. For TCP reconcile sender IP bytes as first-transmission payload plus retransmitted payload plus IP and TCP headers across all packets. Count pure ACK packets separately for diagnostics, with their bytes already in headers. Use sequence ranges to identify repeated payload. These breakdowns explain the sender total without increasing it.

| Direction per query | Logical basis | Serialized and network attribution |
|---|---|---|
| Client → 0 and client → 1, separate rows in a run | d + 1 party-specific keys each plus request binding | Sum individual encoded lengths and batch overhead per recipient. Measure padded frames and sender packets. |
| 0 → client and 1 → client, separate rows in a run | Conditional on [R4 framing](../../04_dependency-feasibility/output/compatibility.md#external-client-and-channels), kw B of shares each in passive mode or 3kw B each in active mode | Measure actual encoded response and sender packets per party. The single decoded result occupies 4k B and adds no transmission. |
| 0 → 1 | Selection and output messages by protocol round | Count typed elements by width, serialized buffers and sender packets by phase. |
| 1 → 0 | Reverse selection and output messages | Record independently, without assuming symmetry. |

Include reverse control traffic on every link. For online sender totals Bxy from x to y and client u, total B = Bu0 + Bu1 + B0u + B1u + B01 + B10. The first four terms are the client subtotal. Record setup, distribution and preprocessing in disjoint ledgers using the same direction rule, including any separate publisher links. Assign shared packets once using a disclosed allocation or retain a shared bucket within the link total. Separate application retries from transport retransmission. Check fixed-shape message and access invariance independently of network noise.

### Files, storage and peak memory

| Owner and frequency | Estimate in B | Counter to collect |
|---|---|---|
| Each server per snapshot | P(db + 4) + V + M + A_extra for coordinates, uint32 IDs, validity region V, mapping M and remaining files or alignment A_extra | Manifest and file lengths, allocated disk blocks and component offsets. Sum both actual replicas. Report padding and overhead relative to a stated single-copy raw N × d × b baseline. |
| Client per installed version | Cdr plus metadata, credentials and other persistent state | File inventory and allocated blocks per client. Report cache copies and version overlap. |
| Builder and servers per build or update | Graph, training scratch, staged replicas, retained versions and preprocessing inventory | Track temporary and persistent disk high-water marks over the update timeline. Count overlapping copies only while present. |
| Each server per scan | One logical pass over coordinates, IDs and validity reads P(db + 4) + V for a contiguous layout | Instrument requested ranges, cache faults and physical device bytes separately. Cached reads can produce no device traffic. |
| Each server per B1 request | With native header H, one file of H + 3Sw. One full write and one full read give 2(H + 3Sw) logical B under a single-pass assumption. | Stat each file, trace aggregate read/write lengths including repeated headers, EOF checks, sidecars and cleanup. Compare device counters separately. Count concurrent files in scratch space. |
| Client per active query | Candidate buffers include query, two key batches and responses alongside resident W. | Track live allocations by phase and process-tree resident high-water mark, including serialization and TLS. |
| Each server per active query | Full materialization would use (d + 1)Dw for evaluations and 3Sw for accumulators, plus resident replica pages, VM, preprocessing and transport buffers. | Sample simultaneous resident bytes, mapped pages and allocator peaks by phase. Verify streamed or reused buffers from lifetimes. |
| Builder per snapshot | Graph, vectors, model and packing buffers can overlap. | Record peak resident bytes for the build process tree and phase at peak. |

Measure peak memory as the maximum simultaneous footprint per host over time, accounting for shared pages once. Record idle baseline, peak and increment at each concurrency. Do not add independent phase peaks, file lengths or per-request estimates to observed RSS.

### Cold, warm and amortized costs

Cold starts without cached router or connections. Include required launches, downloads, authentication and initialization once. Warm reuses initialized servers, authenticated sessions and cached W with fresh request material. Report end-to-end wall time directly, including waits on the critical path. Keep offline construction separate from observed search latency.

For each additive resource and owner evaluate the following over Q requests. Each symbol denotes the sum of actual events in its category over that horizon.

```text
per request = (reusable builds and starts + snapshot builds and installations
             + router fills + session setup + consumed preprocessing
             + online attempts including retries and cleanup) / Q
```

Use Q = 1, 100, 1,000, 10,000 and 1,000,000. Record initial and updated snapshot counts, clients, cache fills, sessions, restarts, failures and successes. Count a retry under its original request. Also report cost per success where defined. Use phase components directly, never add inclusive cold totals again. For a simple one-snapshot, one-client, one-session projection with fixed setup F and constant recurring cost R, the result is F/Q + R. Peak memory, persistent capacity and latency percentiles are not amortized this way.

Start with one request, then 1, 2, 4, 8, 16 and 32 concurrent clients on workstation and constrained profiles. Record completions/s, failures, median and p95 latency, peak memory and uncertainty across repetitions. Sweep localhost and 1, 10, 50 and 100 ms RTT with independently controlled client and peer bandwidth. Compare measured phase totals with predictions and report absolute and relative residuals where defined. Require matched quality, trust and disclosure before ranking systems.

For a separate million-query price projection multiply billed server time, billable directional transfer and integrated storage byte-time by compatible unit prices. State pricing date, utilization, billing units, retention and update cadence. Include construction and replenishment once. Exclude bundled resources from separate charges.

### Worked projection

For the planned N = 1,000,000, C = 1,000 and d = 384, **assume** S = 1,024, k = 10, B and one validity byte per slot. Actual S is unknown. The client performs 384,000 router multiply-accumulates and generates 385 pairs. Each server produces 394,240 evaluation residues, processes 393,216,000 coordinate products and 2,048,000 selector products, and writes a 12,288 B B1 body plus H. The packed array estimate is 791,552,000 B per replica before mapping and alignment. Together the parties run 10,230 tuple comparisons and 9,216 between-round slot updates. Passive response shares would occupy 40 B per party before framing. None of these figures predicts actual network bytes.

## Reproduction

Review the formulas against specification §§2–6 and the benchmark accounting rules at the pinned revision. From `/Users/aryashah/Projects/tiptoe` both arithmetic checks exited 0. No executable prototype or benchmark was run.

```sh
python3 - <<'PY'
C, S, d, k, w, b = 1000, 1024, 384, 10, 4, 2
D = 1 << (C - 1).bit_length()
counts = (C*d, d+1, (d+1)*D, C*S*d, 2*C*S, 3*S*w,
          C*S*(b*d+4+1), k*(S-1), (k-1)*S, k*w)
assert counts == (384000, 385, 394240, 393216000, 2048000, 12288,
                  791552000, 10230, 9216, 40)
print(counts)
PY
python3 - <<'PY'
for S in (100,101,1024):
    for k in (1,10,100):
        n=S
        depth=comparisons=0
        while n>1:
            comparisons+=n//2
            n=(n+1)//2
            depth+=1
        assert comparisons*k==k*(S-1)
        assert depth==(S-1).bit_length()
        assert sum(S for _ in range(1,k))==S*(k-1)
print('9 tournament cases passed')
PY
```

## Limitations and next decision

The smallest calibration is one synthetic cold and one warm request at identical public shape with sender totals reconciled against the six directions, local B1 lengths and preprocessing inventory. Native builds, actual key lengths, header sizes, compiler mode, protocol rounds and memory residency remain open. Record future runs in the [experiment registry](../../../../experiments/CONTEXT.md). R6 requires separate authorization.
