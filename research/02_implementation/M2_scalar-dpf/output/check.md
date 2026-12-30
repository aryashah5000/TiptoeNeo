fail: M2 still requires the numerical configuration and bounds checks in issue 16.
# M2 · CPU dependencies and scalar correctness

Codex reviewed [issue 14](https://github.com/aryashah5000/TiptoeNeo/issues/14) on 2026-12-29 under the [grant](../authorization.md). Revision `4709d6ed12656eaa1635922c2bd745086f5b43cc` plus the accompanying local [build scripts](../../../../private-vector-search/builds/verify.sh) and [evidence](scalar.md).

**Issue 14 passes.** Both platforms built the R4 pins, passed the DPF target, rejected the 32-bit schedule on stock A and matched both signed fixtures. The [CPU build record](../../../experiments/m2-build-smoke/CONTEXT.md) covers dependency builds and signed arithmetic smoke checks only.

**Issue 15 passes.** Codex reviewed the [scalar results](scalar.md#serialized-scalar-pairs) on 2026-12-29 (New York) under the [extended grant](../authorization.md), revision `a30a5477c1f49e14f4d17f68aa6dbb619706ba2a` plus the accompanying harness. Both platforms passed every point and full expansion check for A and B, including target 2 with weight 7, the unused index at C = 3 and boundary payloads. The [experiment](../../../experiments/m2-scalar-pairs/CONTEXT.md) records variable serialized lengths per party for [issue 26](https://github.com/aryashah5000/TiptoeNeo/issues/26). C = 1 remains unverified.

The [M2 plan](../../../01_review/M0_architecture/07_implementation-plan/output/plan.md#independent-starts) still requires [issue 16](https://github.com/aryashah5000/TiptoeNeo/issues/16). M3 stays blocked pending a full [M2](../CONTEXT.md) pass and owner review.
