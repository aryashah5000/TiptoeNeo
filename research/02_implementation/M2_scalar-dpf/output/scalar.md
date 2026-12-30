---
type: evidence
stage: M2
issue: 14
date: 2026-12-29
revision: 4709d6ed12656eaa1635922c2bd745086f5b43cc
---
# M2 · CPU dependency checks

## Scope and revision

[Issue 14](https://github.com/aryashah5000/TiptoeNeo/issues/14) under the [owner grant](../authorization.md) follows the [M0 review](../../../01_review/M0_architecture/output/review.md) and [pass](../../../01_review/M0_architecture/output/check.md). The revision above plus the accompanying uncommitted [build scripts](../../../../private-vector-search/builds/verify.sh) implement the [R4 checks](../../../01_review/M0_architecture/04_dependency-feasibility/output/compatibility.md#platform-build-paths). No Tiptoe source changed.

## Findings

**EXPERIMENTALLY_VERIFIED for issue 14.** All [recorded checks](../../../experiments/m2-build-smoke/results.txt) passed on the Apple M5 Pro and its Linux ARM64 Docker VM.

| Platform | DPF tests passed | Stock rejects 32 | A · 64 bits | B · 32 bits |
|---|---|---|---|---|
| macOS 26.6 | 12,059 | Both parties | 3, 1, 0 | 3, 1, 0 |
| Ubuntu 24.04 | 12,059 | Both parties | 3, 1, 0 | 3, 1, 0 |

Pin Python for bytecode identity. The [interpreter comparison](../../../experiments/m2-build-smoke/CONTEXT.md#compiler-reproducibility) found different bytecode between native Python 3.9.6 and Linux 3.12.3. Native 3.13.18 matched the Linux program hashes and preserved the expected results.

The [build record](../../../experiments/m2-build-smoke/CONTEXT.md) separates platform and width outcomes. The [synthetic program](../../../../private-vector-search/builds/smoke.mpc) reads −7 from party 0 and 10 from party 1. Both signed comparisons and the sum must produce exactly `M2 sum=3 lt=1 gt=0` on party 0. Compiling the same program for 32 bits on stock A tests dispatch by schedule alone. Both parties must diagnose unsupported 32-bit computation. A generic process error cannot satisfy this check.

## Reproduction

See the [commands and observations](../../../experiments/m2-build-smoke/CONTEXT.md#process), [macOS bootstrap](../../../../private-vector-search/builds/native.sh) and [Linux image](../../../../private-vector-search/builds/Dockerfile). The runner uses a new private directory per invocation, an isolated Bazel cache and distinct clean MP-SPDZ trees. Each check reports its exit status independently. No production inputs or credentials are needed.

## Limitations and next decision

[C1](../../../../docs/research-claims.md) remains UNVERIFIED. An upstream scalar test does not cover the project's serialized C = 3 and 4 key pairs, unused point, boundary payloads or per-party wire lengths. The synthetic program opens test results and supplies no evidence about service privacy or B1 interoperability. See the [verdict](check.md) before advancing.
