---
name: mc-draft-skill
description: Draft or revise a manually invoked SkillFoundry skill from sources the user explicitly names and wait for approval before writing files.
---

# Draft a skill from the user's working conventions

Turn the user's working conventions into one skill agents can follow. Use a mode for conventions that apply across tasks and a focused skill for one repeatable workflow.

## Read the named material

Use only the messages, exact thread links or IDs, and files the user names for this invocation. Use the host's exact-thread reader for named threads. In T3 Code, cite the thread links returned by that reader. Keep history searches and delegation outside this workflow. With no named material, ask for an example or source and wait.

When updating an existing skill, use the existing skill files the user identifies and preserve supported instructions outside the requested change. Ask a focused question only when a consequential choice is missing or the named material conflicts.

## Draft the skill

Group the evidence into conventions that will change what an agent does, such as verification, delegation, or communication. Treat an explicit preference as evidence. Ground inferred habits in repeated examples. Keep each rule operational and reference existing resources where they own the details. Leave uncertain inferences out of the draft and present material uncertainties as open decisions.

Propose an `mc-*` name, a narrow description, and only the sections the work needs. Include `SKILL.md` and `agents/openai.yaml` with `policy.allow_implicit_invocation: false`. Apply the host's skill-authoring guidance to the draft.

## Review before writing

Present the proposed files and their destination paths in chat. For an update, show a reviewable diff. Give the evidence for each material convention and any open decision. Wait for explicit approval before writing any files.

After approval, apply only the approved draft at the agreed paths and validate the resulting skill. Installation, commits, and pull requests require their own authorization.

Adapted from pstack's [automate-me](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/automate-me/SKILL.md). [MIT license](LICENSE)
