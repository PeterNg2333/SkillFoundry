---
name: mc-ship
description: >-
  Manually invoked push, deployment-watch, and post-deploy E2E verification
  workflow. Use ONLY when the user explicitly invokes mc-ship or asks to commit,
  push, deploy, and verify live end-to-end behavior.
---

# Ship and verify live

Own delivery from pre-push verification through live post-deploy checks. Pushing to `main` or `dev` frequently triggers automatic deployment, so never push unverified changes, never force-push shared branches without explicit approval, and never report a release as deployed without live evidence.

## 1. Pass the local pre-push gate first

Complete `$mc-wrapup` steps 1 through 5 (or verify the clean commit already passed them):

- Stop temporary local servers/subagents and clean disposable artifacts.
- Run local tests, builds, typechecks, `git diff --check`, and `maintainable-check` (when configured) **after** the final edit.
- Scan staged files and diffs so no local-only working files or plaintext secrets are pushed.
- **Snapshot trap check:** When a deploy builds from a working copy or separate worktree (for example, Docker builds outside Git HEAD), verify the build inputs match the committed revision before pushing or tagging.

## 2. Detect the deploy path and capture a pre-push baseline

Inspect `.github/workflows/`, `deploy/`, `README.md`, and the target branch/PR setup to see whether pushing or merging triggers CI/CD or a live deployment (such as Cloud Run, AKS, or UCloud).

- **Capture the live baseline before pushing.** If a live endpoint or cluster already runs this service, read its current `/version` SHA, revision, or image digest **before** pushing or merging. This prevents mistaking an old cached instance for the new rollout.

## 3. Push, open a PR, or merge as requested

- Check ahead/behind state against upstream and push the target branch cleanly.
- When opening a PR, follow a concise briefing body (`## Why`, `## What changed`, `## Scope`, `## Tradeoffs`, `## Blast Radius`, `## Verification`) with small, ordered commits.
- When authorized to merge a PR, confirm the repository's merge rule (for example, linear rebase vs squash) and read back the PR state (`gh pr view` or the host PR tool) to confirm it actually merged rather than remaining queued on auto-merge.

## 4. Monitor CI and rollout to live readiness

Wait for CI workflows, container image builds, and rollout steps to complete, then verify the target runtime reports ready (such as `1/1 Ready` or healthy status) **and** matches the pushed commit SHA or built image digest.

- **Stop on real blockers.** If CI/CD fails or halts on missing cloud permissions, secrets, or manual environment approvals, stop immediately, cite the exact failing run or missing permission, and report what is live versus blocked.

## 5. Run post-deploy live E2E verification

When the push or merge deploys a service or UI:

- Verify `/health` and `/version` (or cluster image ID/digest) on the **real deployed URL** match the baseline delta and target commit.
- Run the repository's smoke or E2E suite against the live deployed target (plus screenshots or observable output checks when UI behavior changed).
- If local and live verification used disposable test records or temporary local helper processes, clean them up and confirm they are stopped/removed afterward.

## 6. Record post-deploy notes without tripping common traps

Decide deliberately where—and whether—to record deployment evidence (tag, image digest, live URL, E2E counts, operational caveats, or remaining blockers):

- **Do not create `handoff.md` by default.** Handoffs are for incomplete tasks or unofficial quick notes for the next agent. If the task is fully done and the repository does not use a handoff file, skip creating one.
- **Prefer the repository's own docs for durable traps.** If deployment uncovered non-obvious operational traps, required permissions, or runbook quirks that future maintainers need, document them in the relevant existing doc inside the repo (or the repo's existing handoff file when it tracks checkpoints/incomplete work).
- **Avoid the CI re-trigger loop.** Before committing and pushing a post-deploy doc or handoff update back to a deploy-triggering branch (`main` or `dev`), check workflow `paths-ignore` rules or commit predictable doc notes before the release push. If pushing a follow-up doc commit would needlessly rebuild and redeploy, either leave it as a local commit (and say so) or use a safe skip rule only if the repository's CI supports it.

Re-check `git status --short --branch` and remote ref alignment before finishing.

## Reply

Report the pushed branch/PR and commit SHA, the pre-deploy vs post-deploy live version/digest/revision, CI/deploy run links, exact local and live E2E check commands and pass counts, any post-deploy cleanup verified, and whether any doc/handoff update was pushed or kept local.

Adapted from pstack's [shipping](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/poteto-mode/playbooks/shipping.md), [opening a PR](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/poteto-mode/playbooks/opening-a-pr.md), and [prove it works](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-prove-it-works/SKILL.md), with live-deploy verification and fresh-check gate ideas from gstack's `land-and-deploy` and superpowers' `verification-before-completion`. [MIT license](LICENSE)
