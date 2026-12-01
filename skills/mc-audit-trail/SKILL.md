---
name: mc-audit-trail
description: Keep a project-local decision log and audit the current run with an authorized reviewer from a different model provider.
---

# Show me your work

Keep one canonical log. Use the requested project-local path, or `decisions.tsv` in the project root. Use `.audit/<task-slug>.tsv` for independent efforts that need separate logs. Keep the log local. Ask the user and wait for explicit approval before committing it.

## Log decisions and checkpoints

Use the [TSV header](references/decision-log-template.tsv) with one row per decision. Keep cells single-line and use evidence pointers such as a file and line, commit, command result, trace, or screenshot path.

```sh
bash <skill-dir>/scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>
```

The [helper](scripts/log.sh) stamps the time in JST, adds the header on first use, and keeps text cells safe to open in spreadsheets. Quote each argument and use the installed skill's path. Retry a busy log append after the other append completes.

Log meaningful choices, completed units and their verification, pivots, reversals, and blockers. Keep what happened and why in plain words. Use an append-only trail. A correction adds a row that identifies the entry it supersedes. When a new run appends to an existing log, start with a `start` row that identifies the current run and the timestamp range of the previous rows.

## Audit the current run

Use the exact transcript for this run from the active session or the user-specified path. Check this run's rows against what happened and confirm that the evidence resolves and supports the claim. Append corrections for missing or inaccurate entries. Record any gap when the current transcript or evidence is unavailable.

A direct `$mc-audit-trail` invocation authorizes one read-only reviewer from a different model provider to inspect this run's log and transcript. Use the active agent's cross-provider delegation tools and restrict the brief and data to this run. Exclude credentials and unrelated material from the review inputs. Verify provider availability before delegating. If the transcript or a suitable provider is unavailable, report which part of the audit remains open.

Ask the reviewer to flag weak evidence, skipped checks, risky choices, and unlogged pivots, with pointers to specific rows or transcript moments. Finish with the local log path, the reviewer's model if a review ran, the flags, and any open audit item.

Adapted from pstack's [show-me-your-work](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/show-me-your-work/SKILL.md), including its [log helper](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/show-me-your-work/scripts/log.sh) and [TSV template](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/show-me-your-work/references/decision-log-template.tsv). [MIT license](LICENSE)
