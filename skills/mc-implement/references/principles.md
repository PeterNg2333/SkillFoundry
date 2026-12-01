# Implementation principles

## Laziness protocol

Consolidate decisions. Put each choice behind one source of truth and pass its result to callers. Make the smallest change that solves the problem. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-laziness-protocol/SKILL.md)

## Subtract before you add

When evolving a system, remove complexity first, then build. Simplify redundant layers in the requested scope. Design for observed usage and the spec. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-subtract-before-you-add/SKILL.md)

## Sequence work into verifiable units

Order work as small units that each end in a state you can check. In a sweep, migration, or run of similar edits, establish a known-good state, make one change, and run the relevant check before advancing. Apply this order to commits when the user requests them. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-sequence-verifiable-units/SKILL.md)

## Migrate callers then delete legacy APIs

For an approved internal API migration, identify all callers and verify that they can move together. Migrate them to the new contract, update behavior tests, then remove the old internal path. Account for external consumers and compatibility commitments during design. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)

## Verify migration phase boundaries

Converge on the target architecture and prove correctness at explicit verification boundaries. Intermediate breakage is acceptable only when planned, reversible, and confined to an isolated local phase the user approved. Before starting the phase, identify the local isolation, expected failures, recovery path, and required gate checks. Keep running relevant checks on the touched areas. Investigate unexpected failures as they appear.

At the gate, restore the expected behavior and run the required checks. If one fails, keep dependent work paused. Fix the failure and rerun the checks within the approved phase, or safely reverse the phase and report it incomplete. Keep broken states inside the isolated local phase. Run the full agreed static and runtime verification at plan completion. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-outcome-oriented-execution/SKILL.md)

## Build the tool that does or proves the work

For complex work, build the smallest rerunnable script or check that does or proves the job. Add it to the deliverable or extend the project's existing check so it covers the new behavior. For repeatable edits, do the first unit by hand, then build the tool and prove it by rerunning it on that unit. For a verification check, capture the baseline and run it on the final artifact. Make the command safe to rerun. Hand back its path, invocation, and observed result. [Original](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-build-the-lever/SKILL.md)
