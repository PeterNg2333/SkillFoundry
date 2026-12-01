---
name: mc-arena
description: Compare independent approaches to the same task using explicitly authorized agents and verified evidence.
---

# Arena

## Frame

After explicit invocation, read `skillfoundry.workflow.json` at the active project's Git root, or at its workspace root without Git, for `models.arenaRunners`. Use the requested candidate count, otherwise the configured list length or two by default. Write one brief for every candidate. Give the goal, scope, constraints, deliverable, and the test that would prove success. Choose concrete dimensions that distinguish approaches.

## Fan out

Apply current-request choices first, then saved models in list order, then existing defaults for unassigned candidates. `inherit-parent` and `auto` inherit the active chat settings. For named saved models, `budget` maps `large` to `xhigh`, `medium` to `high`, and `small` to `medium`. Check the selected model and effort before delegation. If the file is malformed or a saved setting needed for this run is unsupported, report it and ask for a choice before delegating with that setting.

Delegate the same brief independently after the user invokes this entry. Use the available delegation tool and the user's provider or model choices. Give write-capable candidates separate authorized workspaces and have each return its artifact, verification, and tradeoffs. Keep candidate briefs equivalent and record any attempt that could not run.

## Compare and select

Compare all candidates against the same test and evidence. Validate the deciding claims against the artifact. Pick a base and identify the strongest compatible parts from the other candidates. When the user requests a combined artifact, integrate only the selected portions and rerun the verification. Keep Git delivery actions within the user's request.

Return the comparison, evidence, selection, and remaining uncertainties. [Original pstack arena](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/arena/SKILL.md) · [MIT license](LICENSE)
