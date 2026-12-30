---
type: experiment
title: "m2-numerical-configurations · Do signed comparisons cover A and B?"
status: complete
---
# m2-numerical-configurations · Do signed comparisons cover A and B?

## Inputs

[Issue 16](https://github.com/aryashah5000/TiptoeNeo/issues/16) requires the [bounds and rejection policy](../../02_implementation/M2_scalar-dpf/output/scalar.md#numerical-configurations) to hold at the actual comparison widths. Only synthetic fixtures enter this experiment. No dataset or query split applies. The [C++ test](../../../private-vector-search/numerics/test_numerics.cc) uses MT19937 seed 16 for 128 normalized vector pairs per configuration and dimension. It also checks signed coordinate extrema, zero, orthogonal and opposite vectors, padding, every signed half step and unsigned IDs. The [two-party fixture](../../../private-vector-search/numerics/numeric.mpc) compares seven signed pairs per width against [Python integers](../../../private-vector-search/numerics/verify.py).

## Process

From `/Users/aryashah/Projects/tiptoe`, base `f0c826757d9c6db5f33feda99f0ee0fce9ad7268` plus the accompanying numerical checks. Apple M5 Pro, 15 logical CPUs, 24 GiB RAM, ARM64 macOS 26.6, Apple Clang 21.0.0, Python 3.9.6. Docker Desktop ARM64 Ubuntu 24.04, 15 vCPUs, Clang 18.1.3, Python 3.12.3. No explicit container memory cap. Two local parties with a 120-second timeout per invocation. The [issue 14 record](../m2-build-smoke/CONTEXT.md#review-replay-on-2026-12-29) pins the toolchains, native bootstrap and Linux image. Both platforms use MP-SPDZ `e2974ea0ee2d3589b439e24dfbc89ac4041142aa` with stock A and clean B built with `MOD = -DRING_SIZE=32`.

Reuse the native build directory printed by the #14 final macOS run. On a fresh host run `TMPDIR=/private/tmp bash private-vector-search/builds/native.sh` first and substitute the printed directory. Rebuild the Linux tag using #14 if needed. Replace the temporary directory in each Linux argument with the corresponding printed build directory. The container is disposable. Use a new name if the recorded name is taken.

```sh
docker run -d --rm --name tiptoe-m2-num-HVXKX4T5 --platform linux/arm64 -v "$PWD/private-vector-search/numerics:/numerics:ro" tiptoe-m2:14-review sleep 7200
docker exec tiptoe-m2-num-HVXKX4T5 bash verify.sh A
docker exec tiptoe-m2-num-HVXKX4T5 bash verify.sh B
python3 private-vector-search/numerics/verify.py /private/tmp/m2.xnYv0IkZ/mpc-64 /private/tmp/m2.xnYv0IkZ/mpc-32
docker exec tiptoe-m2-num-HVXKX4T5 python3 /numerics/verify.py /tmp/m2.Hi6fAtcl/mpc-64 /tmp/m2.rtvj8Lb0/mpc-32
```

Each invocation builds a C++20 test with Clang `-O2 -Wall -Wextra -Werror`, then compiles `numeric.mpc` with matching `-R 64` and `-R 32` in fresh temporary directories. The runner reads the compiler's signed operand precision and the scheduled LTZ widths, checks each party's runtime dispatch and verifies every difference and comparison. Only then does it pass these widths to the C++ check. Unsupported 16-bit rings and unsafe B input or difference widths (29 or 30 respectively) must exit 2 without producing a score report.

## Outputs

On 2026-12-30 UTC, Docker startup and both Linux builds ran at 04:50:41–04:53:00, exit 0. Both stock rejection and both arithmetic smoke cases passed. At 04:54:01–04:54:03 both platforms passed the numerical commands with exit 0. The [matching output](results.txt) contains only synthetic checks. Positive, negative and equal orderings passed, including signed differences of ±(2^63 − 1) and ±(2^31 − 1). The B result at 384 dimensions covers differences of ±537,526,472.

Development checks caught missing bound and encoding implementations, acceptance of a tiny nonzero padded value whose square underflowed to zero and ignored width arguments. The corrected checks reject nonzero padding coordinate by coordinate and enforce widths before arithmetic. The initial compiler fixture used invalid formatting and the first runtime attempt lacked loopback access. The corrected program uses the pinned compiler's formatting and runs with local sockets. An early shell wrapper used a read-only zsh variable and failed after the probe. The final commands ran independently of that wrapper.

## Check

**Pass for issue 16.** Both widths and both enabled dimensions matched the independent integer checks on both hosts. Coverage ends at the synthetic arithmetic boundary. B1 interoperability, tournament composition and production client decoding require separate evidence.
