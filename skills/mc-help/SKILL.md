---
name: mc-help
description: Explain SkillFoundry checker and workflow commands and give copyable examples.
---

# SkillFoundry help

Answer the user's question about SkillFoundry, hand them a prompt they can send, and link the file the answer came from. Infer the need from the message and the conversation. With no question, give a brief overview of checker and workflow commands.

Keep help read-only. Read only the relevant skill documentation and answer without scanning the project. If the message asks you to do the work, give a copyable `$mc-mode <request>` command and stop. Execution starts when the user sends that command explicitly.

## Checker usage

Read the relevant sections of `references/checks.md` and `references/smells.md` in the installed `maintainable-code` skill under `$CODEX_HOME/skills` (default `~/.codex/skills`). Show the syntax, supported checks, or examples the user needs for `$mc-check`, `$mc-review-smells`, `$mc-add-smell`, or `$mc-help`.

## Workflow usage

Start a task with `$mc-mode`, a goal, and a check that can pass or fail. For a question about one phase, name its shortcut and give one example prompt.

| The user wants to | Shortcut |
| --- | --- |
| Define requirements and acceptance criteria | `$mc-spec` |
| Refine the design or define ownership | `$mc-design` |
| Reproduce a defect and write an issue | `$mc-diagnose` |
| Implement an agreed change | `$mc-implement` |
| Check a result, proof, or performance claim | `$mc-verify` |
| Review a diff | `$mc-review` |
| Clean up, check, and commit locally to end a session | `$mc-wrapup` |
| Push, monitor deployment, and run live post-deploy E2E | `$mc-ship` |
| Check installed SkillFoundry skills against GitHub for updates | `$mc-update` |

For exact syntax or other workflow shortcuts, read the relevant `SKILL.md` in the local SkillFoundry installation or source tree as documentation. Those files own the details.

Adapted from pstack's [poteto-help](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/poteto-help/SKILL.md). [MIT license](LICENSE)
