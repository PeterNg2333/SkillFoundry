---
name: mc-create-verification
description: Create a project-local verification skill and harness that exercise a real application surface.
---

# Create a verification skill

Write the generator's output for the agent who will read it cold, mid-task, and run it against the real application. Use the project surface and harness the user names when supplied.

## Interview the repository

- Identify the surface users touch, the documented way to start it, and its data and isolation requirements.
- Find an existing way to drive that surface programmatically. Prefer the project's browser, CLI, API, or integration harness when it covers the intended behavior.
- Decide which observations prove the feature worked. Capture the relevant output, exit codes, screenshots, logs, or state.
- Follow the test design rules in the generated harness: assert observable behavior (sent requests, active release/state, job status, outputs) rather than markup, CSS, hardcoded display text, or brittle selectors; parameterize data-only cases (`it.each` / `describe.each` in web tests, `subTest` in Python); and derive expected values from fixtures except for immutable domain or contract rules (such as an 18-year-old age check or fixed status codes).
- Run the existing path before generating the instructions. Report a startup or evidence blocker precisely.

## Create and exercise the files

Place the new skill and its harness in the requested project-local skill directory or the repository's established skill location. Name it with `mc-` and include Codex metadata with `allow_implicit_invocation: false`. Include a feature map with the entry point, action, expected observation, evidence to capture, and cleanup. Reuse existing project commands and keep the harness files within the verification scope.

Follow the generated skill once as a new reader. Exercise a representative feature on its real surface. Run a controlled failing case when practical to show that the check detects the failure it claims to guard against.

Report the files created, the commands run, the evidence, and any gaps. [Original pstack create-verification-skill](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/create-verification-skill/SKILL.md) · [MIT license](LICENSE)
