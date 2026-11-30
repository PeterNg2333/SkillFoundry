# Workflow shortcuts and upstream sources

The workflow starts with `$mc-spec`. Use `$mc-design` to refine a spec, `$mc-diagnose` for a reproducible issue description, `$mc-implement` to make the change, `$mc-verify` to check it, and `$mc-review` to review the diff. Each shortcut has its own package under `skills/`. In Codex, `agents/openai.yaml` keeps it out of ordinary model context and allows explicit selection. [Floor-selection walkthrough](../skills/mc-verify/examples/floor-selection/floor-selection.spec)

## Source revisions

| Upstream | Adopted revision | Checkout | License |
| --- | --- | --- | --- |
| pstack in Cursor Plugins | [`837719080ab799afe01f1ed142f0feb64a6302bf`](https://github.com/cursor/plugins/tree/837719080ab799afe01f1ed142f0feb64a6302bf/pstack) | `.tmp/upstreams/cursor-plugins/pstack` | MIT |

Each shortcut carries its adapted prompt in its own `SKILL.md` and has the relevant license. The formal verification prompt lives in the bundled `mc-verify` reference. Source links identify the upstream text and revision used for each adaptation.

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
