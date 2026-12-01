---
name: mc-setup
description: Configure SkillFoundry delegate models and reasoning budgets for the current project when explicitly invoked.
---

# Setup SkillFoundry

Set SkillFoundry's model per role in `skillfoundry.workflow.json` at the active project's Git root, or at the active workspace root for a project without Git. Only an explicit `$mc-setup` request can write this file. Keep all writes within that one file and leave Git staging to the user.

## Detect available models

Enumerate the model IDs and reasoning levels the active delegation tools support. Use the available model or capability listing when it exists. A real model ID must be confirmed available for the selected provider and effort. If availability cannot be confirmed, explain the gap and ask for an available choice. The aliases `inherit-parent` and `auto` run on the parent model without model or effort overrides.

## Load current state

Read the project file if it exists. Treat its budget and role values as the current choices. Otherwise start with the default budget `large` and the existing workflow defaults for omitted roles. If the file is malformed or is a symlink or junction, stop and report the issue. Use only the project-level file for this workflow.

## Budget, map, and confirm

Use choices already supplied by the user. Ask for missing choices and show the proposed budget, full role mapping, and destination before writing. Wait for confirmation if you proposed choices the user has yet to approve.

- `large` uses `xhigh` reasoning, `medium` uses `high`, and `small` uses `medium` for named models. The active chat and inherited workers keep their session settings.
- `arenaRunners` is an ordered list of at least two model IDs or aliases. Each entry gets one candidate by default, including alias entries. A candidate count in the current request takes precedence.
- `swarmWorker` is the default model for each authorized Swarm worker. An assignment in the current request takes precedence.

## Validate and write

Keep existing role choices unless the user changes them. Validate every named model and requested effort before writing. Report unavailable choices and wait for a supported replacement. Use UTF-8 JSON with `budget` and an optional `models` object. An omitted role uses that workflow's defaults. This example configures an Arena pair and an inherited Swarm worker.

```json
{
  "budget": "medium",
  "models": {
    "arenaRunners": ["inherit-parent", "auto"],
    "swarmWorker": "inherit-parent"
  }
}
```

Read back the saved file and tell the user the path and which explicitly invoked roles will use it. Re-running this skill updates the saved choices. Settings apply only to the delegated roles in `$mc-arena` and `$mc-swarm`.

Adapted from pstack's [setup-pstack](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/setup-pstack/SKILL.md). [MIT license](LICENSE)
