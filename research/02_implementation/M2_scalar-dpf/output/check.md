fail: M2 still requires serialized scalar pairs, reconstruction over every domain point and measured per-party sizes.
# M2 · Scope of issue 14

Codex reviewed [issue 14](https://github.com/aryashah5000/TiptoeNeo/issues/14) on 2026-12-29 under the [grant](../authorization.md). Revision `4709d6ed12656eaa1635922c2bd745086f5b43cc` plus the accompanying local [build scripts](../../../../private-vector-search/builds/verify.sh) and [evidence](scalar.md).

**Issue 14 passes.** Both platforms built the R4 pins, passed the DPF target, rejected the 32-bit schedule on stock A and matched both signed fixtures. The [CPU build record](../../../experiments/m2-build-smoke/CONTEXT.md) covers dependency builds and signed arithmetic smoke checks only. The [milestone](../CONTEXT.md) also requires project-generated scalar pairs for C = 3 and 4, every point including unused indices, zero, negative and maximum residues, the target-2 reconstruction [0, 0, 7, 0] and actual per-party sizes. Those checks remain outside this grant. M3 stays blocked pending a full M2 pass and owner review.
