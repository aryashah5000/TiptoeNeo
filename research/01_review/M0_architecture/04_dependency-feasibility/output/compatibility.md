---
type: evidence
stage: R4
issue: 4
date: 2026-12-28
revision: 81b29ee44fff6b6577ff03ea145ecd5df33caca8
---
# R4 · Dependency feasibility before integration

## Scope and revision

Codex reviewed [issue 4](https://github.com/aryashah5000/TiptoeNeo/issues/4) on `m0` under the [R4 grant](../../authorization.md). The revision above pins the [R3 obligations](../../03_security-model/output/security.md), [R3 pass](../../03_security-model/output/check.md), [references](../../../../../docs/references.md) and [arithmetic decision](../../../../../docs/adr/0004-arithmetic-and-identifiers.md).

## Findings

**Keep both configurations in the test plan.** A has a stock 64-bit VM dispatch and a matching external client example. B has a scalar type and a configurable VM path, but the example client lacks 32-bit dispatch. Direct B1 import has a native reader contract for both widths. No platform has a demonstrated end-to-end path here.

[Claim categories](../../../../../docs/research-claims.md) apply separately. **SOURCE_VERIFIED** below describes code at these pins, including what upstream tests assert. All proposed tests, platform builds, interoperability and security properties remain **UNVERIFIED**. C1 and C3 stay open.

- [Google distributed_point_functions](https://github.com/google/distributed_point_functions/tree/10ad1dc63162c433a96b3cfd6b160f380093a89b) at `10ad1dc63162c433a96b3cfd6b160f380093a89b`.
- [MP-SPDZ](https://github.com/data61/MP-SPDZ/tree/e2974ea0ee2d3589b439e24dfbc89ac4041142aa) at `e2974ea0ee2d3589b439e24dfbc89ac4041142aa`, including its recorded submodule references. Submodule contents were not initialized.

### Platform build paths

| Dependency | SOURCE_VERIFIED | UNVERIFIED blocker and smallest next test |
|---|---|---|
| Google DPF | [Build settings](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/.bazelrc) select Clang, C++17 and remote JDK 21. [Module manifest](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/MODULE.bazel) and [lock](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/MODULE.bazel.lock) cover dependencies including protobuf, BoringSSL and Highway. [Presubmit](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/.github/workflows/presubmit.yml#L30-L56) specifies Ubuntu 24.04. | Bazel and Bazelisk absent here. Ubuntu workflow configuration gives no native Mac result. On native macOS arm64 and a pinned Linux image separately, record Bazel, Clang, SDK, CPU and resolved modules, then run the [scalar test target](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/dpf/BUILD#L107-L116) in optimized mode before the M2 fixture. |
| MP-SPDZ | [Requirements](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/README.md#L285-L305) include Apple Silicon, system Clang on Mac, patched libOTe, GMP, libsodium, OpenSSL and Boost. [CONFIG](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/CONFIG#L34-L72) uses Homebrew paths on Darwin, Linux x86 AVX2 detection and Linux ARM CPU selection. [Flags](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/CONFIG#L119-L137) include C++20. | Neither platform built. Resolve submodules and library versions separately, including [libOTe2](https://github.com/mkskeller/libOTe/tree/fe6b2ff82a976a5332b3a2efe325831588b1324a) if selected. Record image digest or SDK, architecture, compiler and effective flags. Build [semi2k-party.x](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Makefile#L270-L280) twice in clean directories per platform and run one two-party arithmetic fixture per width. |

Linux was unavailable through Docker on this host. Linux architecture and image remain to be pinned. Keep each platform's result separate and verify native architecture before counting a pass.

### Scalar keys and ring dispatch

**SOURCE_VERIFIED.** Google defines [integer output modulo powers of two](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/dpf/distributed_point_function.proto#L24-L32) and registers [uint32_t and uint64_t](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/dpf/distributed_point_function.cc#L625-L636). Use single-level [Create and GenerateKeys](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/dpf/distributed_point_function.h#L90-L195), one [DpfKey](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/dpf/distributed_point_function.proto#L129-L140) per party and [EvaluateNext with empty prefixes](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/dpf/distributed_point_function.h#L326-L334) on each fresh context. The [test oracle](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/dpf/distributed_point_function_test.cc#L438-L458) adds party outputs at the chosen width and expects the weight only at the target. Use unsigned residues for negative weights. XOR and arbitrary moduli describe other types.

[semi2k-party](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Machines/semi2k-party.cpp) selects the [ring machine](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Processor/RingMachine.h#L44-L54). Its [dispatch](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Processor/RingMachine.hpp#L54-L77) uses the requested or scheduled ring. The [compiler and VM settings](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/README.md#L451-L458) must agree.

| Configuration | Scalar payload | Program and VM | Smallest remaining check |
|---|---|---|---|
| A | uint64_t, 16 fractional bits per operand | `-R 64`, built-in 64 | Compare two-party addition and a negative signed comparison with the 64-bit oracle. |
| B | uint32_t, 14 fractional bits per operand | `-R 32`, rebuild with `MOD = -DRING_SIZE=32` in CONFIG.mine | Confirm stock VM rejects the 32-bit schedule, then run the same operations on the custom build against the 32-bit oracle. |

**UNVERIFIED.** For [M2](../../../../02_implementation/M2_scalar-dpf/CONTEXT.md), serialize and parse both keys for C = 3 and 4 using log domain size 2. At target 2 and weight 7 require [0, 0, 7, 0] after modular addition, including unused point 3 for C = 3. Repeat with zero, encoded negatives, maximum residue and selector one. Test C = 1 separately before enabling it. Check party ordering and fresh d+1 pairs and measure per-party sizes across values. [Protobuf integer fields](https://github.com/google/distributed_point_functions/blob/10ad1dc63162c433a96b3cfd6b160f380093a89b/dpf/distributed_point_function.proto#L64-L83) alone give no fixed-length guarantee. Check the full envelope before relying on size invariance.

### B1 persistence

**SOURCE_VERIFIED.** [Semi2kShare](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Protocols/Semi2kShare.h#L18-L32) uses [SemiShare](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Protocols/SemiShare.h#L58-L125) over SignedZ2. The [compiler API](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Compiler/types.py#L894-L931) uses element positions. The [VM](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Processor/Processor.hpp#L416-L450) reads into secret registers. The [file implementation](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Processor/Binary_File_IO.hpp#L33-L149) determines the following contract.

- Each party uses its own `Persistence/Transactions-P<party>.data`. The [signature](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Tools/Buffer.h#L76-L162) contains type and specification, with a MAC key only for MAC-bearing types. [ShareInterface](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Protocols/ShareInterface.h#L47) defaults to no MAC. The [stream writer](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Tools/octetStream.cpp#L264-L270) prefixes the signature with its native [size_t length](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Tools/octetStream.h#L106-L108). Measure the entire header H from a native fixture. The signature does not bind a request or recipient.
- [Size and assign](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Math/Z2k.h#L52-L116), [signed binary output](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Math/Z2k.h#L524-L538) and [raw write](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Math/Z2k.hpp#L178-L187) imply native byte order. Expect w = 8 bytes for A and 4 for B. Read score, ID and validity at elements 0, S and 2S, byte positions H, H + Sw and H + 2Sw. Require exactly H + 3Sw bytes. Preserve all residue bits.
- For three consecutive S-element reads expect stops S, 2S and −1 at exact EOF. A trailing byte yields a nonterminal cursor instead. A short read raises a persistence error. Missing files give −2 at the VM boundary and the compiler helper defaults to stopping. Signature mismatch can cause the reset path to rewrite a header. Validate before startup and test that lifecycle explicitly.

**UNVERIFIED.** In [M4](../../../../02_implementation/M4_b1-import/CONTEXT.md) first write a native S = 3 fixture per party and width with asymmetric bytes, zero, top bit and all ones. Compare header, endianness, length, cursor and each local residue with an independent writer, then run a two-party synthetic computation. Reject truncation, suffixes, changed headers, wrong role and crossed sessions before consumption. Isolate working directories, bind session metadata separately and check cleanup on success and abort. No resharing fallback.

### External client and channels

**SOURCE_VERIFIED.** [sint.reveal_to_clients](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Compiler/types.py#L2779-L2813) opens a random mask and sends refreshed shares to selected sockets. It sends one share per value in passive mode or triples when active. [Program state](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Compiler/program.py#L240-L245) starts active. The [sample program](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Programs/Source/bankers_bonus.mpc#L25-L32) can set that flag from an argument. Verify the compiled mode explicitly. The [C++ receiver](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/ExternalIO/Client.hpp#L125-L178) infers framing from the first length, checks lengths and adds across sockets. The [example switch](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/ExternalIO/bankers-bonus-client.cpp#L130-L155) handles 64, 104 and 128 but lacks 32. The generic receiver is a candidate for a local B client adapter.

[Client setup](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/ExternalIO/Client.hpp#L10-L34) sends a client number before TLS and compares specifications across parties. [Party setup](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Processor/ExternalClients.cpp#L54-L68) uses that number for the expected certificate name. [TLS code](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Networking/ssl_sockets.h#L50-L76) requests peer verification and name checks. [Online options](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Processor/OnlineOptions.cpp#L161-L232) expose encryption controls. These hooks alone establish neither mandatory mutual authentication nor request binding.

**UNVERIFIED.** First connect one external C++ client to two parties with synthetic secret IDs 1, 0x80000000 and 0xffffffff. Test A and explicitly instantiate B with `Z2<32>`. Require agreed ring and framing, exact ordered uint32 decoding and no clear IDs at either party. Reject missing or wrong certificates, a wrong recipient and unencrypted peer traffic. Then in M6 bind identity, role, nonce, k, snapshot, program and output policy across channels. Swap replies between concurrent requests, replay one and disconnect a party. Require no partial release or sensitive telemetry. Repeat [R3 observation checks](../../03_security-model/output/security.md#evidence-required) separately.

## Reproduction

Source inspection only. From `/Users/aryashah/Projects/tiptoe` on 2026-12-28, Apple M5 Pro arm64, macOS 26.6 (25G72), Darwin 25.6.0, Apple Clang 21.0.0 (clang-2100.1.1.101), Git 2.50.1 (Apple Git-155), Python 3.9.6. No dependency build, compiler flags applied, executable probe or benchmark. No Linux runtime result.

The following acquisition commands succeeded (exit 0). The temporary directory name was allocated by mktemp.

```sh
mktemp -d /private/tmp/tiptoe-r4.XXXXXX
cd /private/tmp/tiptoe-r4.lW6eNz && git clone --depth 1 https://github.com/google/distributed_point_functions.git dpf && git clone --depth 1 https://github.com/data61/MP-SPDZ.git mpc
git -C dpf rev-parse HEAD
git -C mpc rev-parse HEAD
```

Both worktrees were clean. To reproduce the inspection independently of moving branches, use the following commands from the workspace root (replay instructions only).

```sh
work=$(mktemp -d /private/tmp/tiptoe-r4.XXXXXX) || exit 1
fetch_review_source() {
    git init -q "$work/$1" &&
    git -C "$work/$1" fetch --depth=1 "$2" "$3" &&
    git -C "$work/$1" checkout --detach "$3" &&
    git -C "$work/$1" rev-parse HEAD
}
fetch_review_source dpf https://github.com/google/distributed_point_functions.git 10ad1dc63162c433a96b3cfd6b160f380093a89b
fetch_review_source mpc https://github.com/data61/MP-SPDZ.git e2974ea0ee2d3589b439e24dfbc89ac4041142aa
```

Compare the cited files at those revisions. From the workspace root run `python3 -I _tools/links.py` and `python3 -I _tools/status.py`.

## Limitations and next decision

The [open questions](../../../../../docs/open-questions.md) remain unresolved. Prioritize native 32-bit dispatch and external decoding alongside the 64-bit control before integration. R5 may model both widths after authorization, keeping header, framing and measured costs separate. No downstream milestone passes here.
