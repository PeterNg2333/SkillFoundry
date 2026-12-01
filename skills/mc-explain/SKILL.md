---
name: mc-explain
description: Explain how a subsystem works, why a decision was made, or both at the user's pace.
---

# Explain a subsystem

Use `how` for runtime flow and architecture, `why` for design rationale, and `teach` for a walkthrough that combines the two. Infer the mode from the user's question when it is clear.

Ask whether to delegate before reading a large input in any mode. Wait for the answer. Reuse a decision that already covers this scope, including the question required for `how` and `teach`. When working directly, limit files per phase and keep summaries with evidence pointers. [Guard the context window original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-guard-the-context-window/SKILL.md)

## How

Before investigating in `how` or `teach`, ask whether to delegate and wait for the answer when no decision covers the scope. Continue directly when the user chooses the current agent. Explore the codebase to answer how the subsystem works. Trace the entry point, ownership, layers, and actual runtime flow. Cite representative files and symbols.

## Why

Read the commits and PR discussions that introduced the target and each later change. Cite what the authors wrote, mark your own inferences as inferences, and say which questions the record leaves open. Read current code for context when needed.

## Teach

After the delegation decision, gather the runtime evidence from **How** and the rationale from **Why** within the same requested scope. Start with a plain definition and a small concrete example. Add moving parts in order. Use a series of small diagrams when it helps and preserve the confidence of the historical evidence.

Keep the explanation read-only. Lead with the main point and add detail at the user's pace.

Adapted from pstack's [how](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/how/SKILL.md), [why](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/why/SKILL.md), and [teach](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/teach/SKILL.md). [MIT license](LICENSE)
