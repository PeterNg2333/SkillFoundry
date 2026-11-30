---
name: mc-verify
description: Run checks against a change and report what each check establishes, with an explicit formal verification option.
---

# Verify the change

Verify every output by checking the real thing directly. Run the feature, read the actual value, inspect the diff. When a check fails, suspect the observation method before the system.

Map each acceptance criterion to an observable result at the real entry point. Reuse the project's documented behavior, regression, and static checks, including the SkillFoundry checker when the project uses it. Use a deterministic comparison when it makes the result easy to rerun.

Report the command, scope, and outcome of each check. Mark the acceptance criteria that passed, failed, or lack evidence. For a failure, give the smallest input or trace that reproduces it.

Use [formal verification](references/formal.md) for `$mc-verify formal` or an explicit request for a proof or model-conformance check. Return the verification results with their bounds and assumptions.

Adapted from pstack's [prove it works](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-prove-it-works/SKILL.md) and [formal verification skill](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/create-formal-verification-skill/SKILL.md). [MIT license](LICENSE)
