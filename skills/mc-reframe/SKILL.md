---
name: mc-reframe
description: Turn an unclear project description into grounded domain terms and a clearer task prompt.
---

# Reframe the problem

Teach the operator the expert words for what they are building. Start from their own files, code, and description. If the description fits several problems, give two or three interpretations and the observation that distinguishes each. Explain the most likely one and the evidence for it.

1. Give up to twelve useful terms, ranked by how much each would change what gets built. Give each term's meaning, the user's wording it describes, a real source that uses it, and what it helps the user ask for.
2. Pick neighboring fields with a relevant solution to the same problem shape. Say what carries over and where the analogy breaks.
3. Name any missing detail that would change the design. Leave unresolved product decisions to the user.
4. Rewrite their description with the new words. Keep the user's intent, requested scope, and constraints.

Open every cited link and confirm its usage. Return the vocabulary and rewritten prompt in chat.

Adapted from pstack's [reframe](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/reframe/SKILL.md). [MIT license](LICENSE)
