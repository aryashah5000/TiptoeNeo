---
stage: {ID}
requires: [{prior IDs separated by comma and space}]
artifact: {name}.md
---
# {ID} · {job}

{Scope and implementation boundaries}

## Inputs
- Working — `{prior-stage}/output/{artifact}.md` and `{prior-stage}/output/check.md`
- Reference — `{relative path to governing file}`

## Process
1. Confirm the owner grant, input versions and prerequisite passes.
2. {Perform one task. Include exact command from root for executable steps.}
3. Link the record, limitations and code revision.

## Outputs
- `output/{name}.md`
- `output/check.md`

## Check
{Reviewer, observable acceptance criteria, failure action and allowed successor. Apply research/CONTEXT.md.}
