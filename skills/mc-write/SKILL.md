---
name: mc-write
description: Edit supplied prose for clarity, write engineering documentation, or restate material in plain language.
---

# Write and edit prose

Use `edit` to refine supplied prose, `technical` to write or review an engineering document, and `plain` to restate material for a reader who lacks its jargon. Infer the mode when the request clearly names the output. Preserve meaning and match the intended tone and language.

## Edit

Scan for vague claims, repeated framing, padding, and empty emphasis. Replace them with the specific action, result, or evidence. Preserve the original facts, uncertainty, and terminology. Keep voice and structure where they serve the reader. [Unslop original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/unslop/SKILL.md)

## Technical

Pick the document's purpose first. Teach a working first path in a tutorial, solve a named task in a how-to, give exact facts in a reference, and explain tradeoffs in an explanation. Write the real symbol, file, flag, or command name. Put conditions before the instructions they affect. Verify concrete claims and commands against the relevant repository state. For a pull request or commit, draft the intended text for the requested audience. [Technical writing original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/technical-writing/SKILL.md)

## Plain

Say the same thing in everyday language. Give the concrete mechanism or consequence first. Retain the names a person needs to act, and keep any decision and uncertainty explicit. [Bro original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/bro/SKILL.md)

Return the text directly. Edit an existing file when the request names it as the editing target. [MIT license](LICENSE)
