---
name: mc-update
description: >-
  Check installed SkillFoundry skills against the latest GitHub release and
  branch revision, and optionally install verified updates after approval.
---

# Check SkillFoundry updates on GitHub

Inspect locally installed SkillFoundry skills and compare their recorded version and source revision against GitHub (`PeterNg2333/SkillFoundry` by default, or the `--repo` the user specifies).

## 1. Check installed versions against GitHub (read-only)

Run the bundled checker script from this skill's directory (Python 3.10+, standard library only):

```sh
python scripts/check_update.py --repo PeterNg2333/SkillFoundry --branch main
```

Use `--json` for machine-readable output, `--skill <name>` to check specific skills, or `--roots <dir1> <dir2>` to override the default skill directories (`$CODEX_HOME/skills` or `~/.codex/skills`, `~/.agents/skills`, and `~/.gemini/config/skills`). If GitHub rate-limits unauthenticated requests, reuse `GH_TOKEN` or `GITHUB_TOKEN` from the environment.

The script reads each installed skill's `distribution.json` and `.installation.json`, compares them with GitHub's latest release (when published), the branch `VERSION` file, and branch HEAD commit, and uses the GitHub compare API to distinguish skills whose own source files changed from skills unchanged since the installed revision.

## 2. Report status clearly

Summarize:

- Remote repository, branch, remote `VERSION`, latest GitHub release (or none published yet), and branch HEAD SHA.
- Each installed root and which skills are `up-to-date`, `release-available`, `update-available`, `repo-ahead-skill-unchanged`, `dirty-local`, `local-ahead-or-unpushed`, or `unknown`.
- Any network, permission, or rate-limit blocker encountered.

Stop after reporting unless the user explicitly asks to install or apply updates.

## 3. Apply updates only after explicit approval

Never copy skill files directly over an installed directory. Always install through a verified versioned ZIP:

- **When a matching GitHub release ZIP exists:** run the repository installer with `--github <owner>/<repo> --version <version> --skill <name> --platform <platform> --replace --dest <root>` (use `--platform any` for instruction-only skills, or host platform such as `windows-amd64` for `maintainable-code`) and verify the checksum against the release `SHA256SUMS` or `.sha256` file.
- **When no GitHub release exists yet:** pull the verified commit in the local `SkillFoundry` checkout, run `sh scripts/package.sh <name> --version <version>`, and install the resulting ZIP with `sh scripts/install.sh <archive> --replace --dest <root>`.

After installing, confirm each installed skill's `.installation.json` SHA-256 matches its ZIP and rerun `check_update.py` to verify the updated status.
