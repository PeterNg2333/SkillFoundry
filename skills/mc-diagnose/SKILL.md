---
name: mc-diagnose
description: Reproduce a bug and turn the evidence into an implementation-ready issue description.
---

# Diagnose a bug

Be scientific. Trace the symptom to the first place the system violates its expected behavior.

1. Reproduce it yourself on the matching surface. If direct reproduction stalls, synthesize the trigger, tighten conditions, or use temporary instrumentation. Record the smallest steps, expected result, actual result, and runtime output. State the limitation when reproduction is partial or blocked.
2. Binary-search the cause. Form the candidate hypotheses, then rule them out until one survives. Start with a trace from the affected entry point to the value that changes. When program state is unclear, add temporary instrumentation or logging and read it as the code runs.
3. Ask whether the state that triggered the symptom is legitimate. Confirm the surviving mechanism with runtime evidence when possible. Label it as a hypothesis when the evidence is incomplete.

Return an issue draft with **Expected**, **Actual**, **Reproduction**, **Evidence**, **Cause**, and **Acceptance**. Name the affected file or symbol and the check that would establish the fix. Leave the issue draft in chat unless the user specifies a file to update. Stop after the diagnosis and issue draft.

Adapted from pstack's [bug-fix playbook](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/poteto-mode/playbooks/bug-fix.md) and [fix root causes](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-fix-root-causes/SKILL.md). [MIT license](LICENSE)
