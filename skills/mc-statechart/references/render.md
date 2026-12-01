# Render a chart

Use a renderer available in the current environment when the user asks for a visual. Render the generated Mermaid file and check that labels are readable and the marks for broken rules, open goals, axioms, and counterexample paths remain distinguishable. Preserve the Mermaid source and report alongside the visual.

When a chart exceeds the renderer's limits, show the supported slice and retain its path to the full evidence. Use the report to identify proofs or model-checking results that the rendering leaves out. Follow the current interface's visual and attachment instructions.

Adapted from pstack's [rendering guide](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/statechart/references/render.md). [MIT license](../LICENSE)
