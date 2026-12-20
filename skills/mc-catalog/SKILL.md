---
name: mc-catalog
description: >-
  SkillFoundry discovery catalog only. Listed skills require explicit user invocation;
  do not load their instructions or run them automatically. An explicitly invoked
  mc-mode may select the required workflow. Available: maintainable-code, mc-add-smell,
  mc-arena, mc-audit-trail, mc-blast-radius, mc-check, mc-correct,
  mc-create-verification, mc-design, mc-diagnose, mc-draft-skill, mc-explain,
  mc-help, mc-implement, mc-init, mc-ketchup, mc-maintain-verification, mc-mode,
  mc-no-comments, mc-plan-workflow, mc-recall, mc-reflect, mc-reframe, mc-review,
  mc-review-smells, mc-setup, mc-ship, mc-spec, mc-statechart, mc-study-smells,
  mc-swarm, mc-update, mc-verify, mc-wrapup, mc-write.
---

# SkillFoundry discovery catalog

Use the command names in this skill's description to tell the user which SkillFoundry
skills are available. This is a discovery entry, not an execution workflow.

Do not read another skill's `SKILL.md`, references, or scripts merely because it is
listed here or appears relevant to a task. Wait for the user to explicitly invoke
the skill, such as `$mc-review`. An explicitly invoked `$mc-mode` may select and
load the workflows needed for the authorized task.

For usage guidance, suggest `$mc-help <question>`. Help explains commands and does
not start execution. For workflow execution, suggest `$mc-mode <request>` and wait
for the user's explicit invocation. If the user has already invoked a workflow,
follow that workflow and its required supporting instructions within the approved
scope; this catalog adds no authorization.
