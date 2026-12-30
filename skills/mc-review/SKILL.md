---
name: mc-review
description: Review a scoped diff for behavior regressions, readability, ownership, and test coverage.
---

# Review a change

Before reading a large input, ask the user whether to delegate and wait for the answer. Reuse a decision that already covers this scope. When working directly, limit files per phase and keep summaries with evidence pointers. [Guard the context window original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-guard-the-context-window/SKILL.md)

Try to break the change within the requested scope. Report the findings and keep the review read-only.

## Frame

The scope is what the user names. State the intent in your own words using the spec, bug diagnosis, or user request. Read the diff and the callers whose behavior it can change. Trace data and state to their owner. Ask the user when the intent or scope is unclear.

## Verify

For a behavior finding, try a failing test, a repro script, or command output that shows the wrong behavior. Rerun the reproduction and compare the output with what the intent requires. Check that tests follow the test design rules: assert observable behavior rather than implementation details, markup, CSS, or display text; avoid hardcoded copy or brittle selectors so copy/style edits do not fail tests while behavior regressions do; parameterize data-only case variations (`it.each` / `describe.each` in web tests, `subTest` in Python); and derive expected values from fixtures instead of repeating literals, except for immutable domain or contract rules (such as an 18-year-old age check or fixed status codes). Mark unconfirmed behavior as a verification gap.

For a readability or ownership finding, cite the relevant code and callers, show the extra work a reader must do, and recommend the smallest correction that preserves useful boundaries and test seams. Look for:

- **Unnecessary wrappers vs. justified boundaries:** single-use helpers or forwarding wrappers that break top-to-bottom linear reading without repeated reuse or a justified boundary (preserve encapsulation that isolates domain invariants, state or lifecycle ownership, external contracts, or independent test/change seams in larger or critical systems).
- **Speculative defensive code:** guards, redundant post-validation checks, or broad fallback catches for hypothetical exceptions or already-validated internal types (preserve untrusted-boundary validation, real invariants, and known recoverable failure handling).
- **High reading cost traded for fewer lines:** extra indirection layers, hidden mutable state, unnecessary nested loops, speculative abstractions, or overly compressed expressions that obscure intent just to save lines.
- **Unclear state ownership:** responsibilities or mutations split across modules without a clear owner.

Merge findings that share a root cause.

## Output

Return the most important findings first. Give the file and line, the concrete consequence, and the smallest useful correction. Include the command and relevant output for runtime evidence. If there are no findings, say so and report any verification gaps.

Adapted from pstack's [`interrogate`](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/interrogate/SKILL.md), [minimize reader load](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-minimize-reader-load/SKILL.md), and [test behavior](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-test-behavior-not-implementation/SKILL.md). [MIT license](LICENSE)
