# Design principles

## Foundational thinking

Get the data shape right before writing logic. Define core types early, trace every access pattern, and choose structures that match the dominant paths. Plan shared types and verification scaffolding first when later phases depend on them. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-foundational-thinking/SKILL.md)

## Model the domain

The right structure makes invalid states unrepresentable and deletes branches. Consider a state machine for related flags, a typed model for related parameters, or a table for repeated dispatch. Keep simple local code when its shape already makes the behavior clear. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-model-the-domain/SKILL.md)

## Boundary discipline

Validate, narrow types, and handle errors where data crosses a system boundary. Parse raw data into domain types at the boundary, and keep transport and framework types out of the public surface. Identify which callers receive validated data and which operations can remain pure. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-boundary-discipline/SKILL.md)

## Type system discipline

Make the compiler reject impossible states, mismatched primitives, and unhandled variants. Brand semantic primitives where mixing them would be an error. Parse raw external data once and derive types from authoritative schemas. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-type-system-discipline/SKILL.md)

## Make operations idempotent

Design every state-changing operation to converge to the correct state however many times it runs and wherever the previous run stopped. Read the current state, compare it to the goal, and apply only the difference. Plan how a retry recognizes and reconciles partial work. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-make-operations-idempotent/SKILL.md)

## Separate before serializing shared state

When concurrent actors might write the same file, branch, key, or object, first ask whether they need one shared object or are publishing independent facts. Prefer separate write targets when the facts are independent. When a shared target is required, enforce serialization in the storage or execution design. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md)

## Experience first

The user is whoever consumes the work. For a UI that is the end user. For a library or an internal API it is the colleague who imports it. Explain the design's impact on the central workflow and the person who maintains it. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-experience-first/SKILL.md)

## Exhaust the design space

Look for an established pattern in the repository first. For a novel UI interaction or architectural decision with no precedent, build two or three competing prototypes and compare them side by side before selecting a design. This includes product decisions where the user experience depends on feel.

Build the smallest runnable version of each prototype in an isolated local scratch directory. Keep the product source untouched. Give every option the same inputs, acceptance examples, and constraints. Exercise the real point of difference, such as interaction feel, runtime behavior, or the proposed caller contract. Record each observed result and what the prototype leaves untested. Recommend a design from the evidence and give the user the commands to rerun the comparison. Leave the prototypes local for review. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-exhaust-the-design-space/SKILL.md)

## Redesign from first principles

Read the affected boundaries and callers, then ask what you would build from scratch with the new requirement. Trace the recommendation through the affected types, callers, docs, and examples. Think about the whole redesign, then propose incremental changes with checks for their callers.

When the recommendation conflicts with a class, interface, or responsibility the user specified, describe the current boundary, the proposed replacement, and its consequences. Keep the proposal separate from the agreed design, including when editing a spec at the user's request. Apply the boundary change to the design only after the user approves it. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-redesign-from-first-principles/SKILL.md)
