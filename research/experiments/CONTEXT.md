# Experiment registry

## Inputs
- Working — the authorized stage's question and approved data.
- Reference — `../_templates/experiment.md` and `../../docs/benchmark-plan.md`.

## Process
1. Assign a unique kebab-case ID. Copy the template to that ID’s subdirectory as CONTEXT.md.
2. Capture the run and link it from the stage evidence. Keep secrets, raw private material and restricted data outside version control.
3. Run `python3 -I _tools/index.py research/experiments` at the root.

## Outputs
One record per run and a [generated registry](_index.md).

## Check
A reviewer must be able to reproduce the result from the record and permitted inputs. Preserve negative results.
