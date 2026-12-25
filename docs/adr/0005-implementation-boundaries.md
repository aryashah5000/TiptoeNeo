# Keep the private search implementation separate from Tiptoe

Build the prototype under `private-vector-search/` in the Tiptoe repository. Keeping the original implementation intact preserves a comparison baseline while allowing the new system to use its own dependencies and tests.

## Runtime and experiments

Develop primarily on native macOS ARM64 using the M5 Pro CPU. Verify native Google DPF and MP-SPDZ compatibility early. Use Linux containers for reproducibility and compatibility tests, and separate Linux hosts for distributed experiments when needed. ROCm is outside the planned work.

Use C++ for the client, local router inference, servers, weighted DPFs, scoring and B1 adapter. Use the MP-SPDZ compiler language for secure selection. Use Python for dataset preparation, partitioning orchestration, router training, benchmark orchestration, analysis and the independent plaintext reference.

## Integration boundaries

Expose search through a reusable C++ library. The CLI delegates to the same library so applications, tests and benchmarks exercise the same search path. Defer additional language bindings.

Develop B1 as a standalone component first. Each server writes only its own score, global item ID and validity shares in the format required by the pinned Semi2k reader. The adapter receives the outputs of local scoring, never the original key pairs. It must preserve each share without reconstructing or resharing values.

Pin Google DPF and MP-SPDZ revisions, compiler versions, flags and dependency manifests. Prefer supported interfaces and local adapters. Document and independently test any necessary upstream patch. The project's Tiptoe fork is separate from these dependency decisions.

## Checks

Keep the plaintext reference executable throughout development and isolated from the serving path. Give each component its own reproducible test command, fixtures and acceptance criteria. Cover invalid inputs, boundary cases and randomized comparisons where applicable. A failed check blocks dependent integration.
