---
type: experiment
title: "m2-build-smoke · Do the pinned CPU dependencies build and run?"
status: complete
---
# m2-build-smoke · Do the pinned CPU dependencies build and run?

## Inputs

[Issue 14](https://github.com/aryashah5000/TiptoeNeo/issues/14) and the [M2 evidence](../../02_implementation/M2_scalar-dpf/output/scalar.md) define the checks. The [fixture](../../../private-vector-search/builds/smoke.mpc) uses synthetic public inputs −7 and 10. No sampling, train/test split or deterministic protocol randomness. Base `4709d6ed12656eaa1635922c2bd745086f5b43cc` plus the local build scripts.

- Google DPF `10ad1dc63162c433a96b3cfd6b160f380093a89b`. Bazel 9.3.0, optimized Clang C++17, remote JDK 21, lockfile mode error. SHA-256 for MODULE.bazel is `9b7d8b745d0ac7224dc8a722b3778f38265dfc316f750bb51809ba1b15bb2556`, for MODULE.bazel.lock v28 `ac14e1c99b0e91c05491c6d7645a6d40c7918790846eaffb7dc4b26d959df9ad`. Direct dependencies include protobuf 36.2, Abseil 20260817.0 and BoringSSL 0.20261208.0.
- MP-SPDZ `e2974ea0ee2d3589b439e24dfbc89ac4041142aa`. SHA-256 for CONFIG is `810021ec7e2cf5ce98393357cf414198ec87b1cf42975fea829c173ec591497a`, for Makefile `72994e5606079c197e5a6cdab4019a54f42d7e0a5895a7c82941aa2b3eda8ea9`. Clang++ C++20, `-O3 -g -Werror -DNO_AVX_OT -DUSE_GF2N_LONG`, Linux adds `-mcpu=native`. Default A, B adds only `MOD = -DRING_SIZE=32`. Four make jobs. The runner logs full commands and submodule status.
- Both use libOTe2 `fe6b2ff82a976a5332b3a2efe325831588b1324a`, cryptoTools `f70175e0cbd36b808475c0c1bbf585304e43d3d0`, SimplestOT_C `7ef7666909e493a18c99efe56f97cc4d13723005`, SIMDe `0ba20859e9f557cee161d2cab2728b56dca7ec38`, sse2neon `ddca67108e3e96a288e9aa7e31bfacca2309f624`. Nested cryptoTools uses that SIMDe and sse2neon `29716df957401e9c357348e9b73c95a38cdcd34f`. SIMDe pins munit `da8f73412998e4f1adf1100dc187533a51af77fd`.

## Process

From `/Users/aryashah/Projects/tiptoe` on 2026-12-29, Apple M5 Pro, macOS 26.6 (25G72), SDK 26.5, Apple Clang 21.0.0, GNU Make 3.81, Git 2.50.1, Python 3.9.6, Homebrew OpenSSL 3.5.9. Isolated arm64 Tahoe bottles for Boost 1.92.0_1, GMP 6.3.0, libsodium 1.0.22 and CMake 4.5.2. [Bootstrap](../../../private-vector-search/builds/native.sh) verifies digests before extraction and uses cached bottles by version or downloads them by digest from the public Homebrew registry. No system installs.

Linux ran under Docker Desktop 4.103.0, engine 29.10.2, 15 Apple ARM64 vCPUs, about 7.75 GiB of VM memory, no extra container memory limit. Ubuntu 24.04 index digest `sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09`, [dated APT sources and CA bootstrap](../../../private-vector-search/builds/Dockerfile). Ubuntu Clang 18.1.3, GNU Make 4.3, Git 2.43.0, Python 3.12.3, CMake 3.28.3, Boost 1.83, GMP 6.3.0, libsodium 1.0.18, OpenSSL 3.0.13. The runner emits the installed package manifest before testing.

Commands from the root. Individual `dpf`, `A` or `B` checks also work inside the image via `bash verify.sh A` etc. Omitting the argument runs all three and returns failure if any check fails.

```sh
TMPDIR=/private/tmp bash private-vector-search/builds/native.sh dpf
TMPDIR=/private/tmp bash private-vector-search/builds/native.sh A
TMPDIR=/private/tmp bash private-vector-search/builds/native.sh B
docker build --platform linux/arm64 --no-cache -t tiptoe-m2:14 private-vector-search/builds
docker run --rm --platform linux/arm64 tiptoe-m2:14
```

## Outputs

All times UTC. First attempts on macOS from 06:01:44 to 06:02:33 exited 1. Bazel 8.5.0 rejected lock v28. The first Semi2k builds rejected GMP deprecation warnings and could not locate OpenSSL headers. System include paths and explicit OpenSSL paths resolved these errors. At 06:02:41 Bazel 9.3.0 accepted the lock and reached Abseil but default macOS deployment settings rejected aligned allocation in entropy_pool.cc. At 06:03:49 stock A built but failed before dispatch because unrelocated Homebrew dylibs retained placeholder paths. One in-progress edit also interrupted the early runner before B. Final native attempts use fresh trees, an explicit deployment target and static archives.

The first two Docker builds returned 1 because APT could not locate packages when snapshot options were applied to the default ARM ports source. The direct snapshot mirror required root certificates absent from the base image. Bootstrapping the CA bundle from pinned Alpine resolved TLS verification. Clean Docker build exited 0 with image index `sha256:1cb71d2d59a310f9f93bcba85369739e281bc73da887e5553f1bebb07652e9ac`. Linux started 06:04:59 with four Bazel jobs. The final runner also supports individual selection and emits full Linux build transcripts for capture.

[Selected raw test output](results.txt) excludes generated credentials and temporary worktrees.

Native completed runs (exit 0 for all three). The host slept during these runs. Timestamps describe execution windows only.

| Check | UTC | Observed output |
|---|---|---|
| DPF, six jobs | 06:04:13–06:07:23 | `[  PASSED  ] 12059 tests.` from 32 suites |
| Stock A | 06:06:01–06:11:51 | Both parties refused the 32-bit schedule, then `M2 sum=3 lt=1 gt=0` at 64 bits |
| Custom B | 06:05:52–06:11:48 | `M2 sum=3 lt=1 gt=0` at 32 bits |

Both A and B resolved coproto `8dce3918b06c80dbcd65baeb899f1a694433f926`, macoro `ee5fa61a9bc2e4cd4cdddea8d4a6485332e8d58e`, function2 `02ca99831de59c7c3a4b834789260253cace0ced` and libdivide `66190e9daa603cabe95d99f09fb79b5c186d0417`. The native 64-bit MP-SPDZ program hash was `483c3dba77dbfe3f4f958428a959466150b74a06f66bb8a5a954e4917464b73e`. Both 32-bit compilations produced `cc9ac02797a0aec480d13ea29742e9be2dd77592e778a1dc558c16befb919edb`. Each stock rejection log contained `The virtual machine is not compiled for 32-bit computation.`

Linux finished the DPF test at 06:12:20 (exit 0, 12,059 tests from 32 suites). A ran from 06:12:20 to 06:13:58 (exit 0). Both VM processes rejected the 32-bit schedule before A returned the expected result at 64 bits. B ran from 06:13:58 to 06:15:44 with a fresh tree and returned the expected result at 32 bits (exit 0). Docker run exited 0.

### Compiler reproducibility

Linux Python 3.12.3 emitted different MP-SPDZ bytecode hashes from native Python 3.9.6 despite matching schedule widths and tape instruction counts. Native Python 3.13.18 reproduced **both Linux hashes** and both native VMs still gave `M2 sum=3 lt=1 gt=0`. This isolates a Python version effect within one host. Pin the compiler interpreter when comparing artifacts byte for byte.

| Width | Linux 3.12.3 and native 3.13.18 program hash |
|---|---|
| 64 | `57d854678ff956ff252e48b74ba7b491efb5589b77a1bb332482807209da7236` |
| 32 | `db5c2bbe035723c05289214c4fca000b5cd6ecbe713bf32f33895fc0679c7f04` |

At 06:13 UTC the sandbox initially denied loopback (exit 1). With local sockets available both replays exited 0. From the repository root, substitute the native build directories printed for A and B.

```sh
for bits in 64 32; do
    if [ "$bits" = 64 ]; then tree=/private/tmp/m2.a9aVtXmN; else tree=/private/tmp/m2.344mjrNP; fi
    (cd "$tree/mpc-$bits" &&
     cp Programs/Source/smoke.mpc Programs/Source/alternate.mpc &&
     PYTHONHASHSEED=0 /opt/homebrew/bin/python3.13 compile.py -R "$bits" alternate &&
     PLAYERS=2 bash Scripts/semi2k.sh alternate -R "$bits" &&
     grep -Fx 'M2 sum=3 lt=1 gt=0' logs/alternate-0) || exit 1
done
```

### Review replay on 2026-12-29

The initial runs above preceded the final logging and Homebrew isolation changes. The final runner clears MP-SPDZ's global Homebrew search flags on macOS and checks bottle digests independently of current formula versions. This replay used the cached bottles. The registry fallback was not needed.

From the same repository root, run the following commands with the accompanying scripts. Each exited 0.

```sh
TMPDIR=/private/tmp bash private-vector-search/builds/native.sh
docker build --platform linux/arm64 --no-cache -t tiptoe-m2:14-review private-vector-search/builds
docker run --rm --platform linux/arm64 tiptoe-m2:14-review
```

The native run took place at 06:17:32–06:23:13 UTC. Linux build and execution took place at 06:17:40–06:26:21 UTC, image index `sha256:5d494eea9fae29732ec2006acc4d755b6445e093b33664297d90b00ae17483a0`. On each platform all three checks exited 0. Bazel reported one passing target. Both stock parties diagnosed unsupported 32-bit computation. Both signed runs returned `M2 sum=3 lt=1 gt=0`.

| Tested file | SHA-256 |
|---|---|
| Dockerfile | `c239aca64ae3b539f47a6345e35027272d2d9b78879144713f394366134a41bb` |
| native.sh | `9718916d130eed718ea3ce00c751f813c65499956e25d3ad0d415be9487bca68` |
| smoke.mpc | `c41c906232709de33141a98d9d5dfb7452eb6ad00d70ffa3670112cfffd20b28` |
| verify.sh | `4ca99bbb2d49e9b9ff83eb301d4b5d20204a83c1d8aa3ba65cfc503469bb63ec` |

## Check

**Pass for issue 14.** Both CPU environments passed the locked DPF target, stock rejection and two-party arithmetic checks at both widths. No service performance or privacy claim follows.
