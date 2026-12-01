---
name: mc-ketchup
description: Summarize what changed in this conversation and identify decisions waiting on the user.
---

# Catch up on this conversation

Catch the user up on what changed in this chat since their last substantive message, or the starting point they name. Check the current state of artifacts, PRs, or tests the conversation touched when that state matters. Keep this turn read-only.

Describe what changed in plain language. Name an outcome as finished when there is evidence it finished. For pending work, give the current state and the blocker if known. Use paths, commands, or counts when the person needs them to understand or act.

List only decisions or actions that still wait on the user. Include the context, options, evidence, and consequence needed to make each decision. Include older decisions that still apply. If a visual makes an existing artifact or relationship easier to understand, base it on the evidence already available.

For an explicit `video` request, use the bundled [video guide](references/video.md) to produce a local catch-up video from that evidence.

Adapted from pstack's [ketchup](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/ketchup/SKILL.md). [MIT license](LICENSE)
