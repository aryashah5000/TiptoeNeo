# GitHub Issues on TiptoeNeo

Track work on [aryashah5000/TiptoeNeo](https://github.com/aryashah5000/TiptoeNeo/issues). The GitHub CLI can default to the upstream Tiptoe project. Before writing, verify the fork with `gh repo view aryashah5000/TiptoeNeo --json nameWithOwner`. Use `-R aryashah5000/TiptoeNeo` on every issue command and `repos/aryashah5000/TiptoeNeo/` for REST endpoints.

## Workflow

1. Search open and closed issues before creating a ticket. Read its full description, comments and dependencies.
2. Use the corresponding [M0–M10 milestone](../../research/CONTEXT.md) and [triage label](triage-labels.md). For approved, fully specified tickets use `ready-for-agent`.
3. Use native GitHub blocking relationships with the actual issue numbers. For example, pass `--blocked-by <number>` on creation. Use sub-issues for work derived from a parent issue.
4. Work only on tickets with no open blockers and explicit [milestone authorization](../../CONTEXT.md). A label never grants that authorization.

**PRs as a request surface: no.**
