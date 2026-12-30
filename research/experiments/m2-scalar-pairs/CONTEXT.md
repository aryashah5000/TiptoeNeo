---
type: experiment
title: "m2-scalar-pairs · Do parsed scalar keys reconstruct the same point through both APIs?"
status: complete
---
# m2-scalar-pairs · Do parsed scalar keys reconstruct the same point through both APIs?

## Inputs

[Issue 15](https://github.com/aryashah5000/TiptoeNeo/issues/15) and the [M2 contract](../../02_implementation/M2_scalar-dpf/CONTEXT.md) require exact reconstruction at every index. The [synthetic C++ test](../../../private-vector-search/scalar/scalar_test.cc) uses a single level with log domain size 2 for C = 3 and 4. Targets run from 0 through C − 1. Index 3 is always evaluated, even when unused. No dataset or split applies.

For each target, test 0, selector 1, 7, −7 encoded by unsigned conversion, and the maximum residue. Use both A (uint64_t) and B (uint32_t). Each target and weight receives 64 independent GenerateKeys calls with fresh library randomness. On each platform this gives 4,480 pairs and 17,920 point comparisons per API. Never seed the library deterministically or emit key material.

## Process

From `/Users/aryashah/Projects/tiptoe` at `a30a5477c1f49e14f4d17f68aa6dbb619706ba2a` plus the accompanying [runner](../../../private-vector-search/scalar/verify.sh) and [test target](../../../private-vector-search/scalar/BUILD.bazel). Use the [issue 14 host and image](../m2-build-smoke/CONTEXT.md#review-replay-on-2026-12-29), Apple M5 Pro, 15 logical CPUs, 24 GiB host RAM, macOS 26.6 with SDK 26.5 and Apple Clang 21.0.0. Linux uses Ubuntu 24.04 ARM64 and Clang 18.1.3 inside Docker Desktop, no explicit container memory cap. To recreate the local tag, run the Docker build below before the Linux test.

```sh
docker build --platform linux/arm64 --no-cache -t tiptoe-m2:14-review private-vector-search/builds
```

Each command starts a fresh checkout of Google DPF `10ad1dc63162c433a96b3cfd6b160f380093a89b` and its own Bazel 9.3.0 cache. The runner checks Bazel's platform digest, requires the pinned module lock and disables test result caching. Use optimized C++17 with six jobs on macOS and four on Linux. The macOS deployment target is 13.0.

```sh
TMPDIR=/private/tmp bash private-vector-search/scalar/verify.sh
docker run --rm --platform linux/arm64 -v "$PWD/private-vector-search/scalar:/scalar:ro" tiptoe-m2:14-review bash /scalar/verify.sh
```

For each party serialize a separate DpfKey, measure its length, parse it into a fresh message and check the party index. EvaluateAt takes the four indices at level zero. EvaluateNext uses a fresh context and empty prefixes. Add the two outputs independently for each API with unsigned wrap at the configured width. Require each sum to equal the scalar weight at the target and zero elsewhere. The target 2, weight 7 case uses the literal vector [0, 0, 7, 0].

## Outputs

Initial macOS development used an overlay on the issue 14 checkout. Sandbox process inspection failed during Bazel shutdown. With host process checks available, the missing implementation first failed compilation. The target-2 test passed after adding point evaluation. The expansion check failed until EvaluateNext was added. All four size checks failed with empty length sets and passed after recording serialized lengths. The clean runs below replace these development checks.

The [captured output](results.txt) retains only the platform, counts, observed key lengths and verdict. On 2026-12-30 UTC the native command ran at 00:51:31–00:53:56 and Linux at 00:51:30–00:54:24. Each exited 0 with four passing tests. The Linux image ID was `sha256:5d494eea9fae29732ec2006acc4d755b6445e093b33664297d90b00ae17483a0`.

| Verified input | SHA-256 |
|---|---|
| MODULE.bazel.lock | `ac14e1c99b0e91c05491c6d7645a6d40c7918790846eaffb7dc4b26d959df9ad` |
| BUILD.bazel | `72a87caadc57bd26a310d46b09d3479a99fa845abc986379f277ce3e561385eb` |
| scalar_test.cc | `0459fabcd5b4dadccddd45f85c18f8847f2395939b085eadc3b4941571800392` |
| verify.sh | `fedcc8f4aa3830b1715ac939fdc41efab24097211a247654e8cdccb7a7f32baf` |

## Check

**Pass for issue 15.** Both APIs matched every expected point on each platform. Each party saw multiple serialized lengths in all 70 combinations of width, C, target and weight. A varying case means at least two distinct sizes in its 64 trials. [Issue 26](https://github.com/aryashah5000/TiptoeNeo/issues/26) must account for this variation before keys become observable on a service link. These are sampled lengths of single protobuf messages. No transport overhead, batch framing, size bound, privacy guarantee or C = 1 validation follows.
