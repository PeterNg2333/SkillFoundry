---
name: mc-design
description: Refine a task spec into component ownership, interfaces, and design decisions.
---

# Refine the design

Before reading a large input, ask the user whether to delegate and wait for the answer. Reuse a decision that already covers this scope. When working directly, limit files per phase and keep summaries with evidence pointers. [Guard the context window original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-guard-the-context-window/SKILL.md)

Ask and wait before delegating design or prototype work, including Arena, unless the user already approved that delegation for this scope.

Before writing code, trace every system the change touches. Read the affected entry points and callers. Start from the spec or request and preserve the user's named classes, interfaces, and responsibilities.

Sketch types, signatures, and module boundaries. Compare two shapes when the choice would change ownership, callers, or behavior. Use the repository evidence to recommend the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Prefer direct, linear control flow over speculative abstractions or single-use wrappers, while still encapsulating explicit boundaries in larger or critical systems to protect domain invariants, state or lifecycle ownership, or external contracts; validate at untrusted boundaries and trust validated internal types rather than designing defensive checks for hypothetical internal states. Consider redesigning an open boundary when workarounds repeat around it. Leave unresolved product or preference choices to the user.

When integrating a new requirement, ask what the design would look like if it had been a foundational assumption. If the recommendation would change a class, interface, or responsibility the user specified, present it as a proposal and wait for approval before changing the agreed design or spec. Follow the redesign guidance in the design principles.

Use the [design principles](references/principles.md) when choosing a domain model, a data boundary, types, or ownership of shared state. For a TypeScript design, consult [TypeScript modeling](references/typescript.md) when choosing representation or validation.

For a novel UI interaction or architectural decision with no precedent in the codebase, build two or three competing local prototypes and compare them side by side. Follow the prototype guidance in the design principles.

Return the proposed ownership, interfaces, control flow, affected files, and open decisions. Tie meaningful design choices to the spec. When prototypes were required, include their paths, rerun commands, and the evidence that decides between them. Return the design in chat unless the user specifies a spec path to update. Stop after the design.

Adapted from pstack's [`architect`](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/architect/SKILL.md). [MIT license](LICENSE)
