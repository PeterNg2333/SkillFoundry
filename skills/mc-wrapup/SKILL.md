---
name: mc-wrapup
description: >-
  Manually invoked local session closeout workflow. Use ONLY when the user
  explicitly invokes mc-wrapup or asks to end, wrap up, clean up, and commit a
  session locally without pushing.
---

# Wrap up this session

Own a clean local closeout and leave a checkpoint a cold-start agent can resume from. Keep this workflow strictly local unless the user explicitly asks to push through `$mc-ship` or a separate push request.

## 1. Read the repository contract and stop cleanly

Inspect `git status --short --branch`, `git worktree list`, and the repository's own instructions (`AGENTS.md`, `README.md`, existing handoff files, and `checkignore.json` or `check.json`) before touching anything.

Stop at a safe boundary. Finish or cleanly back out of any half-done edit, cancel nested subagents or background tasks from this run, and stop any temporary local test servers or background processes started during the session.

## 2. Clean up with safety gates

Remove only session-generated disposable artifacts allowed by the repository's rules, such as test data copies, temporary checkpoints or model weights, generated Python or build caches, scratch outputs, and stale prunable Git worktree registrations.

- **Guard user and local state.** Never delete untracked credentials or local environment files (`.env`, service-account keys, private configs), user-kept data, or unrelated uncommitted code (`wip`). Ask and wait before discarding tracked edits or ambiguous files.
- **Verify removal.** Re-check the target paths, process list, or `git worktree list` after cleanup and confirm the temporary artifacts and test services are actually gone.

## 3. Run the verification and leak gate

Run the relevant checks **after** the final code edits and cleanup so no stale pass result is carried forward:

- Project unit, integration, typecheck, or build checks, plus `git diff --check` and any lockfile check (`uv lock --check`, etc.).
- `maintainable-check` when the repository declares `checkignore.json` or `check.json` (or run `$mc-check` on the changed scope).
- **Local-file and secret scan.** Inspect candidate staged files and untracked paths against `.gitignore` and `.dockerignore`, and check the diff to confirm no plaintext credentials or local-only working files can enter Git.

Fix or clearly mark any failing check before proceeding. Do not claim a check passed without running it after the last edit.

## 4. Update handoff or notes only when warranted

Do not create a `handoff.md` in a repository that does not use one and does not need one. Treat a handoff as an unofficial quick note for the next agent or a record of incomplete work:

- **Existing handoff file (`handoff.md`, `docs/handoff.md`, or repo-specific handoff):** Update it when work is incomplete, when a verified checkpoint changed, or when operational traps and resume details matter for the next agent.
- **No existing handoff file:** If the task is cleanly finished with no leftover caveats, skip creating one. If durable traps or runbook rules belong in the repository, record them in the appropriate existing repo doc; leave a quick resume note only when the task is unfinished or the user asked for one.
- **Decision trail (`decisions.tsv`):** Keep local audit logs untracked per `$mc-audit-trail` unless the user explicitly approves committing them.

## 5. Create an atomic local commit (or save pending)

- If the user explicitly asked to save pending notes without committing, leave the tree uncommitted and verify `git diff --check`.
- Otherwise, stage only the intended source, test, and doc/handoff changes for this session, leaving unrelated staged or unstaged work intact (ask first if changes are tangled in the same files).
- Commit locally on the current branch with a clear message. Never push, rebase shared branches, or open a PR here.
- Re-run `git status --short --branch` and `git log -1 --oneline` after committing to confirm tree cleanliness and ahead/behind status.

## Reply

Report the branch and commit SHA (or uncommitted state) with ahead/behind status, what was cleaned and verified gone, each check command run after final edits with exact pass/fail counts, any files intentionally left local or uncommitted, and the first concrete action on resume. In T3 Code, mention settling the thread or unwatching PRs only if requested.

Adapted from pstack's [pause safely](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/poteto-mode/playbooks/pause-safely.md), [worktree cleanup](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md), [never block on the human](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-never-block-on-the-human/SKILL.md), and [prove it works](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-prove-it-works/SKILL.md). [MIT license](LICENSE)
