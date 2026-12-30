---
name: mc-implement
description: Implement a scoped spec or bug fix and verify it through its normal entry points.
---

# Implement the agreed change

Before reading a large input, ask the user whether to delegate and wait for the answer. Reuse a decision that already covers this scope. When working directly, limit files per phase and keep summaries with evidence pointers. [Guard the context window original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-guard-the-context-window/SKILL.md)

Trace the affected subsystem. Start from the spec, bug diagnosis, or request. Keep the user's specified types and responsibilities, existing callers, and project conventions. If the request is an Interact work directive, follow the project's existing directive and verification workflow.

At a required decision or approval gate, ask and pause work that depends on the answer. Continue only already authorized work that is independent of it. [Never Block on the Human original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-never-block-on-the-human/SKILL.md)

For a bug fix, start with the regression workflow below. Make the scoped change directly. Keep the behavior at its owner. Collapse layers that only forward. Use names that make the behavior clear at the call site.

Use the [implementation principles](references/principles.md) for refactoring, sequencing a multi-step change, or dealing with an approved internal API migration. For complex work, deliver and run a rerunnable script or check, then report its path, command, and result.

Allow temporary breakage only in a user-approved, isolated local migration or rewrite phase. Require the planned checks to pass at its verification gate. Use the migration guidance in the implementation principles to define the boundary and recover from a failing gate.

## Code clarity rules

When writing or editing code:

1. **Avoid unnecessary wrappers; encapsulate when justified.** Prefer direct, linear code that reads top to bottom instead of extracting single-use helpers that only add indirection. Still encapsulate into functions, modules, or types when justified—for repeated reuse, or in larger or critical systems where an explicit boundary isolates domain invariants, state or lifecycle ownership, external contracts, or independent testing and change.
2. **Validate at boundaries; drop speculative defense.** Keep checks that affect correctness—validate untrusted inputs once at system boundaries, enforce real invariants, and handle known recoverable failures—then trust validated internal types. Do not add defensive guards, redundant post-validation checks, or broad fallback catches for hypothetical exceptions.
3. **Optimize for human reading cost over line count.** Minimize the layers and hidden state a reader must track, preferring explicit, straightforward steps over terse cleverness. Avoid unnecessary nested loops, speculative abstractions, and overly compressed expressions that hide intent just to save lines.

## Bug fixes

When fixing a bug with a clear, cheap test path, make the broken behavior executable before changing production code. The goal is a focused regression test that fails before the fix and passes after it.

1. **Understand the bug.** Identify the intended behavior, current behavior, affected path, and smallest observable reproduction.
2. **Choose the narrowest executable check.** Prefer the closest unit, component, integration, or regression test already used for that codepath. When a failing test would be impractical, use a targeted script, manual reproduction, or other focused check.
3. **Run the check before fixing.** Confirm it fails for the intended reason. If it passes or fails for an unrelated reason, correct the test or reproduction before editing the implementation.
4. **Fix the bug.** Make the smallest production change that satisfies the intended behavior while preserving nearby contracts.
5. **Rerun the regression test.** Confirm the test now passes.

## Test design rules

When writing or updating tests:

1. **Test behavior, not implementation.** Verify observable outcomes—such as which request was sent, which release or state took effect, job status, return values, or required side effects. Do not assert markup, CSS, or display text.
2. **Do not hardcode copy or selectors.** Changing display text or styling must not make a test fail; changing behavior must make it fail.
3. **Use parameterized tests.** When multiple cases differ only in data, write one test body driven by a case table (`it.each` / `describe.each` in web tests, `subTest` in Python, or the project's table-driven equivalent).
4. **Derive expected values from fixtures.** Do not repeat fixture values in assertions, except for immutable domain or contract rules (such as an 18-year-old age check or fixed status codes).

## Verify and report

Verify on the matching surface. Rerun the original reproduction or acceptance examples and the relevant project checks. Report what changed, the commands and results, and unresolved acceptance criteria. For a bug fix with unavailable failing-before evidence, state why and describe the closest regression check used.

Create commits, rebase, or open pull requests only when the user requests those actions.

Adapted from pstack's [TDD](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/tdd/SKILL.md), [feature playbook](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/poteto-mode/playbooks/feature.md), and [minimize reader load](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-minimize-reader-load/SKILL.md). [MIT license](LICENSE)
