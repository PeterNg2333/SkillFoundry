---
name: mc-design
description: Refine a task spec into component ownership, interfaces, and design decisions.
---

# Refine the design

Before writing code, trace every system the change touches. Read the affected entry points and callers. Start from the spec or request and preserve the user's named classes, interfaces, and responsibilities.

Sketch types, signatures, and module boundaries. Compare two shapes when the choice would change ownership, callers, or behavior. Use the repository evidence to recommend the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Consider redesigning an open boundary when workarounds repeat around it. Leave unresolved product or preference choices to the user.

Return the proposed ownership, interfaces, control flow, affected files, and open decisions. Tie meaningful design choices to the spec. Return the design in chat unless the user specifies a spec path to update. Stop after the design.

Adapted from pstack's [`architect`](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/architect/SKILL.md). [MIT license](LICENSE)
