---
name: mc-swarm
description: Delegate independent slices of a user-scoped task and produce a verified aggregate result.
---

# Swarm

## Frame

Split the task into independent slices. Give each worker one goal, scope, expected output, and evidence requirement. Identify shared state and dependencies before starting. Prefer disjoint scopes and sequence overlapping writes.

## Fan out

After explicit invocation, read `skillfoundry.workflow.json` at the active project's Git root, or at its workspace root without Git, for `models.swarmWorker`. Apply current-request choices first, then the saved worker model, then existing defaults. `inherit-parent` and `auto` inherit the active chat settings. For a named saved model, `budget` maps `large` to `xhigh`, `medium` to `high`, and `small` to `medium`. Check the selected model and effort before delegation. If the file is malformed or a saved setting needed for this run is unsupported, report it and ask for a choice before delegating with that setting.

Start the authorized workers with the relevant delegation tool and the user's provider or model choices. Match the number and scope of workers to the independently useful slices and the available concurrency. Keep read-only work read-only and give authorized writes explicit ownership or isolation.

## Aggregate and report

Collect every worker result. Combine evidence by the original scope, merge findings that share a root cause, and confirm decisive claims against the artifact. Mark incomplete slices and missing evidence. Give the aggregate result and any conflicts that need the user's decision.

Adapted from pstack's [swarm](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/swarm/SKILL.md). [MIT license](LICENSE)
