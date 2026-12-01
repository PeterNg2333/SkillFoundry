---
name: mc-plan-workflow
description: Design an auditable playbook for a complex task and hand it back for review before execution.
---

# Plan the workflow

When the task matches no playbook, design one. The deliverable is the workflow itself, with phases that scale rigor to the task, test hypotheses against real evidence, and leave a decision trail a human can audit.

Ask and wait before delegating any planning work, including Arena. Before reading large inputs, ask whether to delegate. If working directly, scope the files per phase and retain summaries with evidence pointers.

## Frame

Ground the plan in the relevant entry points, constraints, and existing checks. State the definition of done as a pass-or-fail condition, the scope in rough units, and the blockers. Set the rigor by the cost of being wrong and the cost of reversal. Identify the units each open decision blocks. While waiting for a decision, continue only already authorized planning work that is independent of the answer. [Never Block on the Human original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-never-block-on-the-human/SKILL.md)

## Design the workflow

- Decompose the work into independently verifiable units. Sequence the riskiest unknown first, with scaffolding and verification before features.
- Plan the rerunnable script or check the execution will deliver. Name the artifact, command, pre-change baseline, and evidence it should produce on the real result. Reuse existing verification code where it fits. [Build the Lever original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-build-the-lever/SKILL.md)
- For each unit, give its hypothesis or intended result, scope, dependencies, test and expected observation. State what would trigger a stop or reversal. Identify where to record important decisions and evidence.
- If a migration or rewrite needs an intermediate failure, propose a named, isolated local phase for approval. List the expected failing checks, the recovery or reversal path, and the verification gate where every required check must pass before advancing. [Outcome-Oriented Execution original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-outcome-oriented-execution/SKILL.md)
- Identify candidate work for parallel execution only across independent seams. Treat any proposed delegation as a checkpoint that needs the user's approval before it starts.

## Hand back the playbook

Return the playbook with its goal, scope, definition of done, baseline, ordered units, verification, and open decisions. Present it in chat, or save it to the user's requested path. Keep project work in the planning phase and stop after delivering the playbook.

Give a copyable handoff for a separate explicit invocation, such as `$mc-mode Execute the playbook above.` For a saved playbook, use its path in the handoff.

Adapted from pstack's [figure-it-out](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/figure-it-out/SKILL.md). [MIT license](LICENSE)
