# Workflow shortcuts and upstream sources

The workflow starts with `$mc-spec`. Use `$mc-design` to refine a spec, `$mc-diagnose` for a reproducible issue description, `$mc-implement` to make the change, `$mc-verify` to check it, and `$mc-review` to review the diff. Each shortcut has its own package under `skills/`. In Codex, `agents/openai.yaml` keeps it out of ordinary model context and allows explicit selection. [Floor-selection walkthrough](../skills/mc-verify/examples/floor-selection/floor-selection.spec)

`mc-catalog` is an original discovery entry, separate from the upstream workflows. Its metadata lists the 33 workflow/checker shortcuts and the core `maintainable-code` skill. It alone allows implicit invocation so agents can see the command names without loading workflow bodies. Listing a command does not authorize loading or executing it; the user must invoke it explicitly, or an explicitly invoked `$mc-mode` must select it. Keep the catalog description synchronized when adding or removing commands, within Codex's 1,024-character description limit. Do not add a shorter UI description that would replace the list in discovery.

## Source revisions

| Upstream | Adopted revision | Checkout | License |
| --- | --- | --- | --- |
| pstack in Cursor Plugins | [`837719080ab799afe01f1ed142f0feb64a6302bf`](https://github.com/cursor/plugins/tree/837719080ab799afe01f1ed142f0feb64a6302bf/pstack) | `.tmp/upstreams/cursor-plugins/pstack` | MIT |

Each shortcut carries its adapted prompt in its own `SKILL.md` and has the relevant license. The formal verification prompt lives in the bundled `mc-verify` reference. Source links identify the upstream text and revision used for each adaptation.

The bundled `mc-statechart` runtime has two local fixes relative to the pinned source: Windows publication into an existing empty output directory, and lazy validation of region initial-state and simultaneous-move combinations. Preserve the nonempty-output guard and projection checks when refreshing upstream. `node --experimental-strip-types --test scripts/test_statechart.mjs` covers both fixes, valid projections, and failure paths.

The [adoption record](pstack-adoption.md) links each pinned upstream prompt to its local destination or records it as an upstream-only reference.

Use `$mc-help` for checker and workflow usage and copyable commands. Send `$mc-mode <request>` to start work. The mode selects a workflow from the installed SkillFoundry shortcuts and keeps the selected skill's phase and decision gates. The individual shortcuts remain available for direct invocation.

Use `$mc-plan-workflow` to draft a playbook for work that needs several stages. Review it, then send `$mc-mode Execute the playbook above.` or name the saved playbook path. Both phases ask before delegating. [Planning workflow](../skills/mc-plan-workflow/SKILL.md)

Pending decisions pause the units that depend on the answer. Only already authorized, independent work continues. [Execution workflow](../skills/mc-mode/SKILL.md)

Complex execution delivers a rerunnable script or check with its path, command, and result. The playbook specifies it before implementation. [Implementation principle](../skills/mc-implement/references/principles.md#build-the-tool-that-does-or-proves-the-work)

Planned migration failures are allowed only inside an approved, isolated local phase. The playbook identifies the expected failures, the recovery path, and the checks that must pass at the verification gate. [Migration principle](../skills/mc-implement/references/principles.md#verify-migration-phase-boundaries)

For a novel UI interaction or architecture decision with no precedent in the repository, `$mc-design` compares two or three runnable prototypes in local scratch directories. It asks before any delegation and hands back the comparison within the design phase. [Design principle](../skills/mc-design/references/principles.md#exhaust-the-design-space)

When a redesign would change a class, interface, or responsibility the user already specified, `$mc-design` presents the proposed replacement and waits for approval before updating the design. [Redesign principle](../skills/mc-design/references/principles.md#redesign-from-first-principles)

Use `$mc-audit-trail` for a local decision log and a cross-provider review of this run's log and transcript. The audit entry is manual and asks before committing the log. [Audit workflow](../skills/mc-audit-trail/SKILL.md)

Use `$mc-recall` with explicit thread links or file paths. It gives a brief from those sources and verifies repository facts against local Git. [Recall workflow](../skills/mc-recall/SKILL.md)

Use `$mc-draft-skill` with named material to draft a personal mode or focused workflow. It presents a manual-only skill and proposed paths in chat, then waits for approval before writing. [Skill drafting workflow](../skills/mc-draft-skill/SKILL.md)

Use `$mc-setup` to set delegate models and a reasoning budget in the current project's `skillfoundry.workflow.json`. `$mc-arena` and `$mc-swarm` read their role settings when explicitly invoked. A model choice in the current request takes precedence. [Setup workflow](../skills/mc-setup/SKILL.md)

Use `$mc-correct` to prevent a recurring mistake. It tries a versioned skill first, then enforcement in the specific repository, then a regression test, then a contextual LLM check. A direct invocation authorizes scoped lint or CI changes and one local commit per verified class. [Correction workflow](../skills/mc-correct/SKILL.md)

Use `$mc-wrapup` to end a session locally without pushing. It stops temporary session servers, performs safety-gated cleanup with post-removal verification, runs fresh checks and a local-file/secret leak scan, updates an existing handoff only when needed, and creates a local commit. [Session wrap-up workflow](../skills/mc-wrapup/SKILL.md)

Use `$mc-ship` to push, deploy, and verify live behavior. It enforces `$mc-wrapup`'s local gate first, captures a live baseline before pushing, tracks CI and rollout readiness, runs post-deploy live E2E checks, and avoids CI re-trigger or unwanted handoff traps. [Ship workflow](../skills/mc-ship/SKILL.md)

## Large inputs

The six spec-to-review prompts, `mc-mode`, `mc-blast-radius`, and `mc-explain` ask and wait for a delegation decision before reading large inputs such as many long files, bulky logs, or wide diffs. They reuse a delegation decision that already covers the scope. With one agent, they size phases and cap scope, limit the files read per phase, and retain summaries with evidence pointers. [pstack original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-guard-the-context-window/SKILL.md)

## Inspect upstream changes

For a fresh checkout, run these commands from the SkillFoundry root:

```sh
mkdir -p .tmp/upstreams
git clone --sparse https://github.com/cursor/plugins.git .tmp/upstreams/cursor-plugins
git -C .tmp/upstreams/cursor-plugins sparse-checkout set pstack
```

From an existing checkout, fetch and compare the adopted revision against the fetched main branch:

```sh
adopted=837719080ab799afe01f1ed142f0feb64a6302bf
git -C .tmp/upstreams/cursor-plugins fetch origin
git -C .tmp/upstreams/cursor-plugins diff "$adopted" origin/main -- pstack/skills pstack/LICENSE
```

Copy the selected upstream Markdown verbatim into a draft, then compare its behavior with the agreed workflow. Ask the user about conflicts before applying them. Fine-tune the draft into the local `SKILL.md` or bundled reference, keeping the upstream wording where it fits. Update the source links and revision record together. Recheck manual invocation and the affected workflow, then package the updated shortcuts through `scripts/package.sh`. For another upstream such as Superpowers, add its repository, adopted revision, checkout, and license to the table when adopting its first instruction.
