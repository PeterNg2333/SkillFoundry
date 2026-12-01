---
name: mc-reflect
description: Turn durable lessons from the current conversation into scoped skill improvement proposals.
---

# Reflect on the work

Mine this conversation for durable learnings and route each to an edit on an existing skill. Treat the transcript as evidence. Look for corrections, recurring mistakes, skipped checks, and information the agent could have fetched itself.

Keep a finding only if it will still hold in six months, would change what a future agent does, and routes to a skill the session used. Read the destination skill and drop a finding it already covers clearly. Favor reproducible fixes in types, lint, metadata, or a runtime check when they can enforce the lesson. Add a concise instruction and a concrete example when the lesson requires judgment.

Return **Accepted**, **Rejected**, and **Backlog**. For each accepted proposal give the problem, evidence, proposed change, and exact destination. Wait for approval before editing any skill. For SkillFoundry, edit the repository source and use its versioned package workflow for installation.

Adapted from pstack's [reflect](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/reflect/SKILL.md) and [encode lessons in structure](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-encode-lessons-in-structure/SKILL.md). [MIT license](LICENSE)
