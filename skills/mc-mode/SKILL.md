---
name: mc-mode
description: Choose and run the appropriate SkillFoundry workflow when the user explicitly starts the mode.
---

# SkillFoundry mode

Restate the user's goal and the smallest result that meets it. Select the local workflow from the request, stay within the requested phase, and use actual repository evidence to decide what comes next.

Before reading a large input, ask the user whether to delegate and wait for the answer. Reuse a decision that already covers this scope and carry it into the selected workflow. When working directly, limit files per phase and keep summaries with evidence pointers. [Guard the context window original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-guard-the-context-window/SKILL.md)

## Choose the workflow

| Request | Read and follow |
| --- | --- |
| Define requirements or acceptance | `mc-spec` |
| Set ownership, types, and module boundaries | `mc-design` |
| Reproduce a defect and write an issue | `mc-diagnose` |
| Implement an agreed change or fix | `mc-implement` |
| Check a result, proof, or performance claim | `mc-verify` with the requested mode |
| Explicitly create or update verification files | `mc-create-verification` or `mc-maintain-verification` |
| Review a diff or trace its downstream impact | `mc-review` or `mc-blast-radius` |
| Explain code flow, history, or both | `mc-explain` with the requested mode |
| Clean up, verify, and commit locally to end a session | `mc-wrapup` |
| Push, monitor deployment, and run live post-deploy E2E | `mc-ship` |
| Check installed SkillFoundry skills against GitHub for updates | `mc-update` |

Read the selected SkillFoundry `SKILL.md` from the current repository's skill sources or its local Codex installation. Follow its instructions and any applicable bundled reference. When the user requests a multi-phase result, perform the authorized phases in order and carry each phase's evidence to the next. If the selected skill is unavailable, tell the user which local component is needed.

Keep each workflow's output and decision gates. A request for a spec ends at the draft. Diagnosis ends at the issue draft. Honor each workflow's delegation gate. Commits, rebases, pull requests, and external changes require a user request for those actions.

When a decision or approval is required, ask and pause all work that depends on the answer. While waiting, continue only work that is already authorized and independent of the answer. Resume the paused work once the user resolves the decision. [Never Block on the Human original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-never-block-on-the-human/SKILL.md)

## Execute a playbook

Use this path when the user explicitly asks `$mc-mode` to execute a playbook. Use the identified playbook from the conversation or the named file. If it is missing or ambiguous, ask for it. Check the current baseline against the playbook before changing anything. Pause for open decisions that affect the next unit or for a material change to the agreed scope.

Follow the approved order and dependencies, using the relevant workflow for each unit. Continue an independent authorized unit while a decision is pending when the playbook permits the order. Ask and wait before any delegation, including Arena, unless the user already approved the same delegation for this execution. For each unit, state the expected result, make the smallest change, measure it against the real artifact, and record the result and deciding evidence before dependent work. Use the playbook's stop or reversal conditions when a check fails. Verify the original definition of done across the whole result. [pstack figure-it-out original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/figure-it-out/SKILL.md)

Allow temporary breakage only within a user-approved, isolated local migration or rewrite phase. Keep it within the declared scope and check for unexpected failures. Require the planned checks to pass at the verification gate before advancing or handing off the work. [Outcome-Oriented Execution original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-outcome-oriented-execution/SKILL.md)

For complex work in an authorized execution phase, deliver a rerunnable script or check that carries out or verifies the work. Run it and give its path, command, and result. In a planning phase, specify the artifact for execution. Keep read-only workflows within their existing scope. [Build the Lever original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-build-the-lever/SKILL.md)

Before reporting completion, verify the result against the checks required by the selected workflows. Give the result, the evidence, and any open decision.

Adapted from pstack's [poteto mode](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/poteto-mode/SKILL.md). [MIT license](LICENSE)
