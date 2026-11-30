import Lean.Data.Json

open Lean

structure SelectionState where
  displayedFloor : Nat
  latestRequestId : Nat := 0

def start (state : SelectionState) : SelectionState :=
  { state with latestRequestId := state.latestRequestId + 1 }

def succeed (state : SelectionState) (requestId floor : Nat) : SelectionState :=
  if requestId = state.latestRequestId then
    { state with displayedFloor := floor }
  else
    state

theorem staleSuccessKeepsDisplayedFloor
    (state : SelectionState) (requestId floor : Nat)
    (stale : requestId ≠ state.latestRequestId) :
    (succeed state requestId floor).displayedFloor = state.displayedFloor := by
  simp [succeed, stale]

inductive Action where
  | select (floor : Nat)
  | resolve (requestId floor : Nat)
  | reject (requestId : Nat)

def runSteps (state : SelectionState) : List Action → List Json
  | [] => []
  | action :: remaining =>
    let (next, fields) := match action with
      | .select floor => (start state, [("action", toJson "select"), ("floor", toJson floor)])
      | .resolve requestId floor =>
        (succeed state requestId floor, [("action", toJson "resolve"), ("requestId", toJson requestId)])
      | .reject requestId => (state, [("action", toJson "reject"), ("requestId", toJson requestId)])
    Json.mkObj (("displayedFloor", toJson next.displayedFloor) :: fields) :: runSteps next remaining

def trace (name : String) (actions : List Action) : Json :=
  let initial : SelectionState := { displayedFloor := 2 }
  Json.mkObj [("name", toJson name), ("initialFloor", toJson initial.displayedFloor),
    ("steps", toJson (runSteps initial actions))]

def main : IO Unit := do
  let traces := [
    trace "stale response while latest pending" [.select 3, .select 4, .resolve 1 3, .resolve 2 4],
    trace "stale response after latest succeeds" [.select 3, .select 4, .resolve 2 4, .resolve 1 3],
    trace "latest failure invalidates older response" [.select 3, .select 4, .reject 2, .resolve 1 3],
    trace "stale failure leaves latest request active" [.select 3, .select 4, .reject 1, .resolve 2 4],
    trace "latest success publishes the loaded floor" [.select 3, .resolve 1 3]
  ]
  IO.println (toJson traces).compress
