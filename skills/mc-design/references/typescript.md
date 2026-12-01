# TypeScript modeling

Use discriminated unions for meaningful variants and exhaust their cases. Brand primitives whose semantic meanings differ. Create the brand at a validating boundary.

Use `unknown` for raw external data. Reuse an authoritative runtime schema and infer the TypeScript type when the project already has such a schema. Prefer a minimal type that supports the required operations. Use a stronger type when it removes an otherwise necessary runtime assumption.

Adapted from pstack's [TypeScript best practices](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/typescript-best-practices/SKILL.md). [MIT license](../LICENSE)
