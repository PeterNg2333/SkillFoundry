---
name: mc-no-comments
description: Inspect comments in a supplied diff and remove approved redundant comments after the user decides.
---

# Review comments

Use the caller's files or diff. Read the code around each comment and the symbols it describes. Find comments that repeat the code, describe removed behavior, or carry a constraint the code could enforce. Check licenses, API contracts, tooling directives, and rationales before proposing removal.

Return each proposed deletion with its file and line, the reason, and the source evidence. If the comment reveals confusing code or a missing constraint, report that separately so the user can decide what to change.

Wait for the user's approval before deleting comments. Apply the approved deletions within the requested scope and inspect the final diff. Run relevant checks when a comment can affect tooling or observable behavior.

Adapted from pstack's [no-comments](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/no-comments/SKILL.md) workflow and [Comment Sicko reviewer](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/agents/comment-sicko.md). [MIT license](LICENSE)
