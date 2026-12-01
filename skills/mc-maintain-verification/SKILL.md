---
name: mc-maintain-verification
description: Update project verification files and distinguish drift in the checks from regressions in the product.
---

# Maintain verification

Use `formal` for proofs, models, and conformance harnesses. Use `behavior` for a feature map and its runtime harness. Infer the mode from the verification files when the target makes it clear.

## Find the checks

For each check, collect the property or behavior, the code it covers, the bounds and assumptions, the command that runs it, and the commit where it was last confirmed to describe the code. Run it as it is and record the result. Read the covered changes since that point, including code that moved and new callers that reach the same state.

## Update and rerun

Work within the verification files and harness. For `formal`, update the model or harness from the code and cite explicit evidence for changes to a property. For `behavior`, inspect each affected feature and exercise it on its real surface. Keep the original invariant or observed behavior as the basis for evaluating a regression.

Rerun the affected checks and replay counterexamples against the current code. Test a controlled failing case when practical so the repaired check still catches the failure it guards against. Record in sync, updated, bug, or blocked for each check, with commands, scopes, and concrete observations.

Leave the verification changes local and report product bugs as findings. Open a pull request or change product code when the user separately requests that work.

Adapted from pstack's [formal maintenance](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/maintain-formal-verification-skill/SKILL.md) and [behavior maintenance](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/maintain-verification-skill/SKILL.md). [MIT license](LICENSE)
