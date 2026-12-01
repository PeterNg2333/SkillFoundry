---
name: mc-spec
description: Draft a task spec with observable acceptance criteria from an explicit $mc-spec request.
---

# Draft a task spec

Before reading a large input, ask the user whether to delegate and wait for the answer. Reuse a decision that already covers this scope. When working directly, limit files per phase and keep summaries with evidence pointers. [Guard the context window original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-guard-the-context-window/SKILL.md)

Restate in your own words what you think the user's goals are and what problem they're trying to solve. Go deeper within the requested scope. Before drafting the spec, do four things.

1. Say what a top professional in this field would do to address the stated problem.
2. Name the rawest material they would start from. When the request depends on existing behavior, confirm it at the affected entry point or in its tests.
3. Name the specific methods and tools they would use.
4. Say what, other than you or me, would show the result is right.

Return a short Markdown-formatted `.spec` draft with **Intent**, **Scope**, and **Acceptance**. Preserve the user's classes, interfaces, responsibilities, and constraints in **Given Structure** when supplied. Turn the evidence into observable acceptance criteria and label assumptions that affect them.

Use **Open Decisions** when needed. For a choice an experiment can settle, describe the experiment and what it would show. Leave unresolved product or preference choices to the user.

Return the draft in chat unless the user specifies where to save it. Stop after drafting the spec.

Adapted from pstack's [`sharpen`](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/sharpen/SKILL.md) and [`in-your-own-words`](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/in-your-own-words/SKILL.md). [MIT license](LICENSE)
