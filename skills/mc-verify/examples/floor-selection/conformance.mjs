import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

const { FloorSelection } = await import(pathToFileURL(process.argv[2]).href);
const traces = JSON.parse(readFileSync(0, "utf8"));
let stepsChecked = 0;

for (const trace of traces) {
  const requests = [];
  const selection = new FloorSelection(trace.initialFloor, (floor) => {
    const pending = Promise.withResolvers();
    requests.push({ floor, ...pending });
    return pending.promise;
  });

  const actions = {
    select({ floor }) {
      const previousCount = requests.length;
      const selectionResult = selection.selectFloor(floor);
      assert.equal(requests.length, previousCount + 1);
      const request = requests[previousCount];
      assert.equal(request.floor, floor);
      request.selectionResult = selectionResult;
    },
    async resolve({ requestId }) {
      const request = requests[requestId - 1];
      request.resolve();
      await request.selectionResult;
    },
    async reject({ requestId }) {
      const request = requests[requestId - 1];
      const failure = new Error(`Floor L${request.floor} failed to load`);
      const observedRejection = assert.rejects(request.selectionResult, (error) => error === failure);
      request.reject(failure);
      await observedRejection;
    },
  };

  for (const [index, step] of trace.steps.entries()) {
    await actions[step.action](step);
    const observedFloor = selection.displayedFloor;
    assert.equal(observedFloor, step.displayedFloor,
      `Mismatch: ${trace.name}, step ${index + 1} (${step.action})\n` +
      `Expected L${step.displayedFloor}, got L${observedFloor}`);
    stepsChecked += 1;
  }
}

console.log(`${traces.length} traces, ${stepsChecked} observed steps`);
