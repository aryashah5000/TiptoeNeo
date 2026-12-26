# Maintain the Tiptoe map

## Inputs
- Working — [Tiptoe tree](../README.md) and the source linked from the affected card.
- Reference — `_meta/schema.md` and `../CONTEXT.md`.

## Process
1. Trace direct callers and consumers. Follow the [object contract](objects/CONTEXT.md) before mapping a process.
2. Update the [impact routes](effects/CONTEXT.md). Rebuild indexes using the workspace commands.

## Outputs
Source-linked objects, process cards and generated indexes. The map covers the main text path and evaluation interfaces. A missing card makes no claim about disuse.

## Check
Walk from a change route to the owning line and back through its consumers. Recheck excluded impacts and any external consumers. The owner reported none during setup.
