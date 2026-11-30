# Floor selection while loading

## Intent

Keep the displayed floor stable while another floor loads. Publish the latest selection when its load succeeds.

## Scope

The user supplies `FloorSelection` as the owner of the displayed floor and the request ordering. The loader owns floor data retrieval. `FloorSelection` accepts an async loader and exposes `selectFloor(floor)` and the read-only `displayedFloor` value.

## Acceptance

- Starting on L2 and selecting L3 keeps L2 visible until L3 succeeds.
- If L4 is selected before L3 settles, L3 success cannot change the display. This holds whether L3 settles before or after L4.
- A load failure preserves the displayed floor and rejects the corresponding request. A failed latest request leaves older requests stale.

## Design

`FloorSelection.selectFloor` issues a new request ID before awaiting the loader. The assignment after the await runs only if the resolving request still owns the latest ID. The public `displayedFloor` getter observes the last successful current request. Request IDs use `bigint` so incrementing them preserves ordering without a numeric precision limit in the example.

## Diagnosis

With the request ID guard removed, start on L2, select L3, then select L4 before either load finishes. Resolve L3 while L4 is still pending. Expected L2, got L3. This reproduces at `FloorSelection.selectFloor` because every successful completion can publish a floor. Keep the assignment behind the request ID guard and run the same sequence again. The expected display after L3 settles is L2, then L4 after L4 settles.

## Implementation and verification

The implementation is [floor-selection.ts](floor-selection.ts). The [Lean model](FloorSelection.lean) proves `staleSuccessKeepsDisplayedFloor` for all model states and mismatched request IDs. It emits expected displays for five completion traces. The conformance harness replays those traces through `selectFloor` and checks the public getter after every step. This comparison exercises 18 observations at the loader boundary.

```sh
python verify.py --demonstrate-regression
```

Baseline Lean proof and TypeScript conformance pass. In the scratch variant the same Lean proof passes, while the TypeScript comparison fails at step 3 with `Expected L2, got L3`. This evidence covers the model's stale-success theorem and the five replayed TypeScript traces.

## Review

Review the sample [readability diff](readability.patch). The proposed `floorToDisplay` helper returns its argument, and its only caller is the guarded assignment in `selectFloor`. Inline it as `this.currentFloor = floor` so the state update is visible at its owner. Keep the request guard and run the same conformance check after the edit.
