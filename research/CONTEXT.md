# Research catalog and execution contract

Run `python3 -I _tools/status.py` from the root for evidence status. Follow the [owner approval rules](../CONTEXT.md) before any work. The two independent branches after M0 can be authorized separately. M0 starts at R1 and closes after R7.

| Milestone | Required passes |
|---|---|
| [M0 · Review feasibility and plan delivery](01_review/M0_architecture/CONTEXT.md) | R7 |
| [M1 · Validate plaintext retrieval](02_implementation/M1_plaintext-retrieval/CONTEXT.md) | M0 |
| [M2 · Validate scalar dependencies](02_implementation/M2_scalar-dpf/CONTEXT.md) | M0 |
| [M3 · Check local scoring](02_implementation/M3_private-scoring/CONTEXT.md) | M2 |
| [M4 · Verify direct B1 import](02_implementation/M4_b1-import/CONTEXT.md) | M3 |
| [M5 · Validate signed tournament selection](02_implementation/M5_secure-top-k/CONTEXT.md) | M4 |
| [M6 · Integrate the scalar service](02_implementation/M6_scalar-integration/CONTEXT.md) | M1 + M5 |
| [M7 · Measure scalar costs](03_evaluation/M7_scalar-benchmarks/CONTEXT.md) | M6 |
| [M8 · Evaluate the vector-valued variant](03_evaluation/M8_vector-fss/CONTEXT.md) | M7 |
| [M9 · Compare variants and baselines](03_evaluation/M9_comparisons/CONTEXT.md) | M7 + M8 |
| [M10 · Assemble the paper and artifact](03_evaluation/M10_publication/CONTEXT.md) | M9 |

## M0 review sequence

- [R1 · Compare published systems](01_review/M0_architecture/01_literature-review/CONTEXT.md)
- [R2 · Trace the proposed architecture](01_review/M0_architecture/02_architecture-review/CONTEXT.md)
- [R3 · Define the privacy obligations](01_review/M0_architecture/03_security-model/CONTEXT.md)
- [R4 · Check dependency feasibility](01_review/M0_architecture/04_dependency-feasibility/CONTEXT.md)
- [R5 · Account for computation and traffic](01_review/M0_architecture/05_complexity-analysis/CONTEXT.md)
- [R6 · Prioritize unresolved risks](01_review/M0_architecture/06_risk-register/CONTEXT.md)
- [R7 · Plan implementation](01_review/M0_architecture/07_implementation-plan/CONTEXT.md)

## Evidence and verdicts

Copy the [evidence starter](_templates/evidence.md) to the stage’s named artifact when work begins. Store measurements in the [experiment registry](experiments/CONTEXT.md) and link them. Code lives under the implementation tree, never in the evidence folder. Record the exact working directory, command from repo root and exit status once a runnable target exists. Never invent commands or pass results for unbuilt code.

A reviewer checks each named criterion. Record the verdict beside the artifact in `output/check.md`. Start with exactly `pass` or `fail: <reason>` and identify the reviewer, date, revision, evidence and outstanding limitations. For human decisions record the owner's actual decision. An authorization is separate. A failed or missing verdict blocks dependent work. Preserve failed evidence and recheck after fixes. Revalidate downstream artifacts if their inputs change. A passing substage permits its successor within the same grant. Report each major pass for owner review.

Use [claim categories](../docs/research-claims.md) and [questions](../docs/open-questions.md). For a new stage copy the [stage template](_templates/stage.md). Each stage ID, dependency list and artifact name in frontmatter feeds the status tool.
