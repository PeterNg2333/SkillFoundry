---
name: mc-correct
description: Fix recurring agent mistakes and verify the strongest applicable prevention through a versioned skill, repository enforcement, a regression test, or contextual review.
---

# Correct

The operator keeps correcting agents for the same mistakes. Change the skill or repo so the next agent can't make them, or so a concrete check catches them. Assume a contributor sees only the files they opened, copies the nearest example, and takes the shortest path that compiles.

## Find the mistake classes

Start with the supplied corrections. Read relevant recent commits, reverts, review comments, agent instructions, and comments that explain workarounds. Group the mistakes into classes. A class counts once it has happened twice. Cite the incidents and identify the common cause before changing a rule. Check the affected callers and a legitimate case that could look similar.

## Fix each class at the highest level that works

Consider the levels in this order and use the first that fits the evidence and the authorized workspaces.

| Priority | Where to fix it | When it applies |
| --- | --- | --- |
| 1 | Versioned skill | The lesson holds across projects using the skill. Fix the source of the owning skill or its reusable checker or tool, then verify and package a new version through its distribution workflow. For SkillFoundry checker behavior, start with a failing CLI regression. |
| 2 | Specific repository | The invariant belongs to one repo. Eliminate it with architecture first, then types. If bad code still compiles, use the repo's lint or CI check and name the supported path in the error. If violations are already common, catch new ones within the project's policy. |
| 3 | Regression test | The issue is observable behavior. Reproduce the failure through the normal entry point and check that the fix preserves a valid case. |
| 4 | LLM check | Context and judgment determine whether the pattern is a problem. Write a focused review criterion with what to inspect, a case to flag, a case to allow, and the evidence the reviewer must cite. Report the check as advisory. |

If a higher level fits but its source is outside the authorized scope, name the destination and use the highest effective level available for this run. Keep a contextual judgment at level 4 even when its criterion lives in a versioned review skill.

## Fix and prove

Fix the most frequent evidenced classes first. Scope changes to the recurring mistake, including any lint or CI changes it requires. Prove a new deterministic check fails on a real past mistake and passes on the corrected and permitted cases. Use the same check locally and in CI when CI enforces the rule. For a contextual check, run a review pass against both examples and give the evidence for each result. Keep an unverified fix separate from confirmed results.

Record the rule and its enforcement in the existing owning skill, repo policy, or test. A direct `$mc-correct` invocation authorizes one local commit per verified class. Commit only the changes for that class, with unrelated staged and unstaged work preserved. Pushes and published releases require a separate request.

Return each class with its evidence, chosen level, why a higher level did not work, the verification result, and the skill version or local commit when applicable.

Adapted from pstack's [correct](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/correct/SKILL.md). [MIT license](LICENSE)
