---
name: mc-verify
description: Run checks against a change and report what each check establishes, with an explicit formal verification option.
---

# Verify the change

Before reading a large input, ask the user whether to delegate and wait for the answer. Reuse a decision that already covers this scope. When working directly, limit files per phase and keep summaries with evidence pointers. [Guard the context window original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-guard-the-context-window/SKILL.md)

Verify every output by checking the real thing directly. Run the feature, read the actual value, inspect the diff. When a check fails, suspect the observation method before the system.

Map each acceptance criterion to an observable result at the real entry point. Reuse the project's documented behavior, regression, and static checks, including the SkillFoundry checker when the project uses it. Use a deterministic comparison when it makes the result easy to rerun. When adding or updating tests, follow the test design rules: assert observable behavior rather than markup, CSS, or display text; avoid hardcoded copy or brittle selectors; parameterize data-only case variations (`it.each` / `describe.each` in web tests, `subTest` in Python); and derive expected values from fixtures except for immutable domain or contract rules (such as an 18-year-old age check or fixed status codes).

Report the command, scope, and outcome of each check. Mark the acceptance criteria that passed, failed, or lack evidence. For a failure, give the smallest input or trace that reproduces it.

Use [formal verification](references/formal.md) for `$mc-verify formal` or an explicit request for a proof or model-conformance check. Return the verification results with their bounds and assumptions.

Use [benchmark verification](references/benchmark.md) for `$mc-verify benchmark` or an explicit request to assess a performance claim.

Adapted from pstack's [prove it works](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-prove-it-works/SKILL.md) and [formal verification skill](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/create-formal-verification-skill/SKILL.md). [MIT license](LICENSE)
