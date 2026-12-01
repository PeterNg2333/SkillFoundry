---
name: mc-blast-radius
description: Trace what a scoped change can affect beyond the diff and test the assumption that keeps it safe.
---

# Blast radius

Find what a change breaks somewhere else, before it ships.

For a big or wide change or a large input, ask the user whether to delegate before reading the bulk of the material. Wait for the answer. Reuse a decision that already covers this scope. When working directly, limit files per phase and keep summaries with evidence pointers. [Guard the context window original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-guard-the-context-window/SKILL.md)

Read the diff, the symbols it adds, changes, and deletes, and what it now does differently. Follow dependencies past direct callers through data, shared state, lifecycle, and versioned interfaces.

## Prove the key assumption

Find the one fact the change is safe because of. Read the source of the library you call, check its pinned version, and trace the failure through the real entry point. Run a focused test or scratch script against the real code. Keep the product tree read-only during analysis.

For each consequential risk, record the file and line, the failure case, and the strongest evidence you obtained. Evidence can be a source location, a traced condition that rules out the bad case, a focused executable check, or a reproduction in the running app. Mark any unproven assumption.

## What to hand back

Give the change summary, its key safety assumption, confirmed risks, cleared cases with evidence, and the cheapest check that would catch a remaining risk. Include the exact command and result for checks you ran.

Adapted from pstack's [blast radius](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/blast-radius/SKILL.md). [MIT license](LICENSE)
