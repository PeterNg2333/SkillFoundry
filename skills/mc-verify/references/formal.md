# Verify a model and its implementation

Formal verification checks every case in a stated scope. Establish whether that scope is every order of steps in a model, every input up to a bound, or every input. Name the observations and the scheduling assumptions that define the scope.

## Choose the target from the code

Answer from the codebase, and ask the user only what you cannot observe. If the user named an area or a bug, start there.

A good target is a promise the code makes, where a break harms users and tests rarely reach the case that breaks it. Pick one property and name the public entry point, files, and symbols it covers.

## Let the question choose the tool

Pick the tool that answers the question at the lowest cost. Reuse the project's existing formal tooling when available. Event ordering can suit a model checker over a small model, while a property that must hold at every size can need a proof. Prefer a proof on the implementation when a verifier supports it. For a reference model, generate expected outputs or traces and replay them at the real public entry point.

## What makes it good

- **True to the code.** Every part of the model or proof points to code that a reviewer can open. What the verification treats as one indivisible step is one indivisible step in the code. Names come from this repo.
- **Able to fail.** Show each property failing on a broken variant of the code it guards, such as a removed check or a reordered step. Make the variant in a scratch copy and preserve the original implementation and model.
- **Findings stay findings.** When the current code breaks the property, report it with the counterexample in the code's terms. Keep the original requirement as the basis for the report.
- **Honest about scope.** Say what is verified, under which bounds and assumptions, and what is left out.
- **Readable without the tool.** State the property and the harm in one plain sentence each. Tell a counterexample as a short sequence of steps in the code's words.
- **Cheap to rerun.** Give the command, tool version, and files or functions the check covers.

## Hand off

Return a report with the exact theorem or invariant, command, result, bounds, and remaining gaps. Report the model result and implementation result separately. A conformance pass establishes agreement on the exercised inputs. Stop after reporting the verification.

## Runnable floor-selection example

The [walkthrough](../examples/floor-selection/floor-selection.spec) follows the same change through all six shortcuts. The Lean model proves that a stale success preserves the displayed floor and emits five async completion traces. The TypeScript harness drives `FloorSelection.selectFloor` through its normal loader boundary and reads `displayedFloor` after every step.

The example uses Python 3.10+, Node.js 22+, TypeScript `tsc` (tested with 5.8.3), and Lean 4.36.0 pinned by `lean-toolchain`. With those tools on PATH, run from the skill directory.

```sh
python examples/floor-selection/verify.py --demonstrate-regression
```

The baseline must pass both checks. The scratch variant removes the request ID guard, so the same Lean proof passes and TypeScript conformance reports `Expected L2, got L3`. The command treats that exact failure as a successful demonstration. Run without `--demonstrate-regression` to check the baseline only. [Lean installation](https://lean-lang.org/install/manual/)

Adapted from pstack's [formal verification skill](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/create-formal-verification-skill/SKILL.md). [MIT license](../LICENSE)
