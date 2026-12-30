---
type: evidence
stage: M2
issues: [14, 15, 16]
date: 2026-12-29
revision: f0c826757d9c6db5f33feda99f0ee0fce9ad7268
---
# M2 · CPU dependency checks

## Scope and revision

[Issue 14](https://github.com/aryashah5000/TiptoeNeo/issues/14) under the [owner grant](../authorization.md) follows the [M0 review](../../../01_review/M0_architecture/output/review.md) and [pass](../../../01_review/M0_architecture/output/check.md). The [build scripts](../../../../private-vector-search/builds/verify.sh) implement the [R4 checks](../../../01_review/M0_architecture/04_dependency-feasibility/output/compatibility.md#platform-build-paths). [Issue 15](https://github.com/aryashah5000/TiptoeNeo/issues/15) extends this record at `a30a5477c1f49e14f4d17f68aa6dbb619706ba2a` with the accompanying [C++ harness](../../../../private-vector-search/scalar/scalar_test.cc). [Issue 16](https://github.com/aryashah5000/TiptoeNeo/issues/16) uses the header revision plus the local [numerical checks](../../../../private-vector-search/numerics/numerics.h). No original Tiptoe source changed.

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

### Numerical configurations

**MATHEMATICALLY_VERIFIED for issue 16.** For either [configuration](../../../../docs/adr/0004-arithmetic-and-identifiers.md), let F be the common coordinate scale and d the dimension. Rounding F times a unit vector to nearest even introduces at most 1/2 per coordinate, so the encoded Euclidean norm is at most R = F + ceil(√d / 2). Cauchy–Schwarz applied to the absolute products bounds their sum, every signed partial sum and the final dot product by R². A difference of two scores is bounded by 2R². A padded row must have only zeros and its score is zero. The validity mask remains necessary for ranking.

| Config | d | Signed storage | Coordinate range | Product magnitude ≤ F² | Accumulator magnitude ≤ R² | Difference magnitude ≤ 2R² |
|---|---:|---|---:|---:|---:|---:|
| A | 128 | int32 | ±65,536 | 4,294,967,296 | 4,295,753,764 | 8,591,507,528 |
| A | 384 | int32 | ±65,536 | 4,294,967,296 | 4,296,278,116 | 8,592,556,232 |
| B | 128 | int16 | ±16,384 | 268,435,456 | 268,632,100 | 537,264,200 |
| B | 384 | int16 | ±16,384 | 268,435,456 | 268,763,236 | 537,526,472 |

The C++ check accepts normalized coordinates in [−1, 1], tolerates 10⁻⁶ error in squared norm for float32 inputs and independently enforces the exact encoded norm bound before computing a product. The largest possible squared-norm validation sum before rejection is 384 × 2³², within uint64. The synthetic oracle uses signed int64 accumulation, also safe at this dimension. The tested score path converts each signed code to the designated unsigned word before multiplication and accumulation. These bounds apply to the reconstructed score. Individual secret shares can take any ring value.

**SOURCE_VERIFIED.** At the #14 pin the [compiler](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Compiler/program.py#L348-L355) sets input precision to ring width minus one. [Secret comparison](https://github.com/data61/MP-SPDZ/blob/e2974ea0ee2d3589b439e24dfbc89ac4041142aa/Compiler/types.py#L2900-L2908) subtracts and tests the sign with one more bit.

**EXPERIMENTALLY_VERIFIED.** On both ARM64 platforms, compiled input and scheduled LTZ widths were 63 and 64 for A, 31 and 32 for B. Both parties dispatched the matching ring. All A scores have magnitude below 2⁶² and differences below 2⁶³. B satisfies the corresponding 2³⁰ and 2³¹ limits. [The synthetic checks](../../../experiments/m2-numerical-configurations/CONTEXT.md) passed all signed orderings, random integer comparisons, endpoint and half-step cases. The uint32 decoder preserves 0, 1, 0x7fffffff, 0x80000000 and 0xffffffff without signed comparison. Wider residues exceeding uint32 are rejected. Other dimensions and unsafe widths are blocked before scoring.

## Reproduction

The [numerical experiment](../../../experiments/m2-numerical-configurations/CONTEXT.md#process) gives the C++ and MP-SPDZ commands and integer oracles.

The [scalar experiment](../../../experiments/m2-scalar-pairs/CONTEXT.md) records the independent harness commands, inputs and exit statuses on both platforms.

See the [commands and observations](../../../experiments/m2-build-smoke/CONTEXT.md#process), [macOS bootstrap](../../../../private-vector-search/builds/native.sh) and [Linux image](../../../../private-vector-search/builds/Dockerfile). The runner uses a new private directory per invocation, an isolated Bazel cache and distinct clean MP-SPDZ trees. Each check reports its exit status independently. No production inputs or credentials are needed.

## Limitations and next decision

[C1](../../../../docs/research-claims.md) remains UNVERIFIED. C = 1 remains disabled and unverified. Only A and B at d = 128 and 384 were checked. The synthetic program opens test results and supplies no evidence about service privacy or B1 interoperability. See the [verdict](check.md) before advancing.
