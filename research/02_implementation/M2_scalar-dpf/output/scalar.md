---
type: evidence
stage: M2
issues: [14, 15]
date: 2026-12-29
revision: a30a5477c1f49e14f4d17f68aa6dbb619706ba2a
---
# M2 · CPU dependency checks

## Scope and revision

[Issue 14](https://github.com/aryashah5000/TiptoeNeo/issues/14) under the [owner grant](../authorization.md) follows the [M0 review](../../../01_review/M0_architecture/output/review.md) and [pass](../../../01_review/M0_architecture/output/check.md). The [build scripts](../../../../private-vector-search/builds/verify.sh) implement the [R4 checks](../../../01_review/M0_architecture/04_dependency-feasibility/output/compatibility.md#platform-build-paths). [Issue 15](https://github.com/aryashah5000/TiptoeNeo/issues/15) extends this record at the revision above with the accompanying [C++ harness](../../../../private-vector-search/scalar/scalar_test.cc). No original Tiptoe source changed.

## Findings

**EXPERIMENTALLY_VERIFIED for issue 14.** All [recorded checks](../../../experiments/m2-build-smoke/results.txt) passed on the Apple M5 Pro and its Linux ARM64 Docker VM.

| Platform | DPF tests passed | Stock rejects 32 | A · 64 bits | B · 32 bits |
|---|---|---|---|---|
| macOS 26.6 | 12,059 | Both parties | 3, 1, 0 | 3, 1, 0 |
| Ubuntu 24.04 | 12,059 | Both parties | 3, 1, 0 | 3, 1, 0 |

Pin Python for bytecode identity. The [interpreter comparison](../../../experiments/m2-build-smoke/CONTEXT.md#compiler-reproducibility) found different bytecode between native Python 3.9.6 and Linux 3.12.3. Native 3.13.18 matched the Linux program hashes and preserved the expected results.

The [build record](../../../experiments/m2-build-smoke/CONTEXT.md) separates platform and width outcomes. The [synthetic program](../../../../private-vector-search/builds/smoke.mpc) reads −7 from party 0 and 10 from party 1. Both signed comparisons and the sum must produce exactly `M2 sum=3 lt=1 gt=0` on party 0. Compiling the same program for 32 bits on stock A tests dispatch by schedule alone. Both parties must diagnose unsupported 32-bit computation. A generic process error cannot satisfy this check.

### Serialized scalar pairs

**EXPERIMENTALLY_VERIFIED for issue 15.** In each CPU environment all 4,480 fresh single-level key pairs reconstructed the independent oracle through both EvaluateAt and full EvaluateNext expansion. Each API checked 17,920 positions. Every legal target at C = 3 and 4 passed for zero, selector one, seven, encoded −7 and the maximum residue at each width. Both APIs returned [0, 0, 7, 0] for target 2 with weight 7. Index 3 reconstructed zero for every C = 3 pair.

Observed serialized bytes per DpfKey, after 64 independent generations per target and weight, are shown below. Only parsed keys enter evaluation. No key material appears in the [results](../../../experiments/m2-scalar-pairs/results.txt).

| Platform | Configuration | C | Party 0 | Party 1 |
|---|---|---:|---:|---:|
| macOS | A · 64 bits | 3 | 74–84 | 76–86 |
| macOS | A · 64 bits | 4 | 74–84 | 75–86 |
| macOS | B · 32 bits | 3 | 60–64 | 62–66 |
| macOS | B · 32 bits | 4 | 59–64 | 61–66 |
| Linux | A · 64 bits | 3 | 74–84 | 75–86 |
| Linux | A · 64 bits | 4 | 73–84 | 76–86 |
| Linux | B · 32 bits | 3 | 60–64 | 62–66 |
| Linux | B · 32 bits | 4 | 60–64 | 62–66 |

**Size finding for [issue 26](https://github.com/aryashah5000/TiptoeNeo/issues/26).** Each party observed variable lengths even with the target and weight held fixed in every tested group. A raw protobuf cannot supply the [fixed public envelope](../../../../docs/adr/0002-compact-snapshots.md#serving-layout-and-precision-experiments) on its own. Sample maxima do not establish safe bounds. The measurements do not show whether an observer can infer the payload.

## Reproduction

The [scalar experiment](../../../experiments/m2-scalar-pairs/CONTEXT.md) records the independent harness commands, inputs and exit statuses on both platforms.

See the [commands and observations](../../../experiments/m2-build-smoke/CONTEXT.md#process), [macOS bootstrap](../../../../private-vector-search/builds/native.sh) and [Linux image](../../../../private-vector-search/builds/Dockerfile). The runner uses a new private directory per invocation, an isolated Bazel cache and distinct clean MP-SPDZ trees. Each check reports its exit status independently. No production inputs or credentials are needed.

## Limitations and next decision

[C1](../../../../docs/research-claims.md) remains UNVERIFIED. C = 1 remains disabled and unverified. The [numerical configuration checks](https://github.com/aryashah5000/TiptoeNeo/issues/16) remain pending. The synthetic program opens test results and supplies no evidence about service privacy or B1 interoperability. See the [verdict](check.md) before advancing.
