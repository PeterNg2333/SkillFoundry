---
name: mc-recall
description: Reconstruct working context from explicitly named threads or files and verify repository facts with local Git.
---

# Recall

Rebuild the user's working context and hand back a tight capsule of where things stand now and what to do next. Keep this invocation read-only.

## Lock the scope before reading

Use only the exact thread links or IDs, file paths, and attachments the user names for this invocation. Reflect the named sources and any topic or time range in the brief. With no named source, ask for one before reading. Use the host's exact-thread reader for thread IDs or links. In T3 Code, cite the thread links returned by that reader. Read the relevant portions directly. Keep history searches, linked sources, external trackers, and delegation outside this workflow.

## Verify against local Git

Extract decisions, open threads, and the branch, commit, or path references that matter. Check those references against Git in the active repository. Use read-only Git queries against local state, such as status, log, show, or diff. Distinguish the evidence in the named source from what Git confirms now. Mark missing or inaccessible sources, remote status, and claims local Git cannot prove as unverified.

## Write the brief

- **Capsule.** Give up to five bullets on the goal, decisions, and current state.
- **Sources.** Give a status for each named thread or file, with its source link and any matching Git evidence.
- **Open items.** Keep only unresolved problems, stale claims, or gaps that affect the named topic.
- **Next move.** Name one concrete next action and stop after the brief.

Adapted from pstack's [recall](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/recall/SKILL.md). [MIT license](LICENSE)
