# Workspace contract

The [specification](docs/SPEC.md) governs the proposed prototype. The [map](map/AGENTS.md) describes the original code. The [interview proposal](docs/workspace-proposal.md) and [handoff](private_vector_search_agent_handoff/SPEC.md) are historical. They do not authorize work.

## Resume

1. Run `python3 -I _tools/status.py` at the repository root. Read the [catalog](research/CONTEXT.md) and the selected contract. Limit each read to the named inputs and relevant sections, about 8,000 tokens.
2. Require explicit owner authorization for the requested milestone. Setup approval covers documentation and tooling only. Record later grants in that milestone’s `authorization.md` from the [starter](research/_templates/authorization.md). Preserve scope, date and source of the decision. Never infer a grant from a technical pass.
3. Work within the authorized milestone. Inspect sources, implement agreed changes, test, fix, refactor and update evidence. Advance automatically through passing substages. A failure blocks dependent work. Independent authorized branches may continue.
4. Stop for owner review at each milestone boundary. Ask before changing architecture, trust assumptions, acceptance criteria or scope, incurring paid infrastructure charges or releasing anything externally.

## Git checkpoints

The owner stages, commits and pushes. After each cohesive verified change give affected paths, checks and a suggested commit subject. Flag a push opportunity after each passing substage and before risky work or a separate workstream. Check the remote destination first. Continue authorized work between checkpoints unless asked to pause. Leave Git state and remotes alone unless explicitly requested.

## Maintenance

From the root run `python3 -I _tools/index.py map/objects/*/ map/processes research/experiments` after card changes. Run `python3 -I _tools/links.py` and the status command before handoff. Generated indexes come from frontmatter. The shared tools support both trees. Add source modules under `private-vector-search/` only during authorized implementation.
