---
name: mc-implement
description: Implement a scoped spec or bug fix and verify it through its normal entry points.
---

# Implement the agreed change

Trace the affected subsystem. Start from the spec, bug diagnosis, or request. Keep the user's specified types and responsibilities, existing callers, and project conventions. If the request is an Interact work directive, follow the project's existing directive and verification workflow.

For a bug fix, start with the regression workflow below. Make the scoped change directly. Keep the behavior at its owner. Collapse layers that only forward. Use names that make the behavior clear at the call site.

## Bug fixes

When fixing a bug with a clear, cheap test path, make the broken behavior executable before changing production code. The goal is a focused regression test that fails before the fix and passes after it.

1. **Understand the bug.** Identify the intended behavior, current behavior, affected path, and smallest observable reproduction.
2. **Choose the narrowest executable check.** Prefer the closest unit, component, integration, or regression test already used for that codepath. When a failing test would be impractical, use a targeted script, manual reproduction, or other focused check.
3. **Run the check before fixing.** Confirm it fails for the intended reason. If it passes or fails for an unrelated reason, correct the test or reproduction before editing the implementation.
4. **Fix the bug.** Make the smallest production change that satisfies the intended behavior while preserving nearby contracts.
5. **Rerun the regression test.** Confirm the test now passes.

## Verify and report

Verify on the matching surface. Rerun the original reproduction or acceptance examples and the relevant project checks. Report what changed, the commands and results, and unresolved acceptance criteria. For a bug fix with unavailable failing-before evidence, state why and describe the closest regression check used.

Create commits, rebase, or open pull requests only when the user requests those actions.

Adapted from pstack's [TDD](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/tdd/SKILL.md), [feature playbook](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/poteto-mode/playbooks/feature.md), and [minimize reader load](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-minimize-reader-load/SKILL.md). [MIT license](LICENSE)
