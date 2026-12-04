import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";

const skillRoot = process.env.STATECHART_TEST_ROOT ??
  path.resolve(import.meta.dirname, "../skills/mc-statechart");
const entry = path.join(skillRoot, "scripts/statechart.ts");
const regionModule = pathToFileURL(path.join(skillRoot, "scripts/passes/region-check.ts")).href;
const { regionsLie } = await import(regionModule);
const key = (value) => JSON.stringify([String(value)]);

const withFixture = (run) => {
  const directory = fs.mkdtempSync(path.join(os.tmpdir(), "statechart-regression-"));
  try {
    const facts = {
      format: 1, lean: "v4.36.0", file: "Proof.lean", module: "Proof", target: "sample",
      targetSpan: { line: 1, column: 1, endLine: 1, endColumn: 50 },
      axioms: [], outside: [], messages: [],
      decls: [{ name: "sample", userName: "sample", kind: "theorem", visible: true,
        isUserDef: false, module: "Proof", statement: "True", group: [], uses: [], sorries: [] }],
    };
    const replay = path.join(directory, "facts.json");
    const output = path.join(directory, "output");
    const invoke = (view) => {
      fs.writeFileSync(replay, JSON.stringify(facts));
      const args = ["--experimental-strip-types", entry,
        path.join(directory, "Proof.lean"), "sample", "--out", output];
      if (view) args.push("--view", view);
      return spawnSync(process.execPath, args, {
        env: { ...process.env, STATECHART_LEAN_REPLAY: replay },
        encoding: "utf8", timeout: 30_000, windowsHide: true,
      });
    };
    run({ directory, output, facts, invoke });
  } finally {
    fs.rmSync(directory, { recursive: true, force: true });
  }
};

test("CLI writes a clean result to a new output directory", () => {
  withFixture(({ output, invoke }) => {
    const result = invoke();
    assert.equal(result.status, 0, result.stderr);
    assert.match(fs.readFileSync(path.join(output, "report.md"), "utf8"), /Clean/);
  });
});

test("CLI publishes into an existing empty output directory", () => {
  withFixture(({ output, invoke }) => {
    fs.mkdirSync(output);
    const result = invoke();
    assert.equal(result.status, 0, result.stderr);
    assert.ok(fs.existsSync(path.join(output, "lemmas.mmd")));
  });
});

test("CLI preserves a nonempty output directory", () => {
  withFixture(({ output, invoke }) => {
    fs.mkdirSync(output);
    fs.writeFileSync(path.join(output, "keep.txt"), "Keep");
    assert.equal(invoke().status, 2);
    assert.equal(fs.readFileSync(path.join(output, "keep.txt"), "utf8"), "Keep");
  });
});

test("CLI preserves content added to an empty output directory during verification", () => {
  withFixture(({ directory, output, invoke }) => {
    fs.mkdirSync(output);
    const view = path.join(directory, "view.mjs");
    fs.writeFileSync(view, `import fs from "node:fs";
      fs.writeFileSync(${JSON.stringify(path.join(output, "keep.txt"))}, "Keep");
      export const title = "Proof";`);
    assert.equal(invoke(view).status, 2);
    assert.equal(fs.readFileSync(path.join(output, "keep.txt"), "utf8"), "Keep");
    assert.ok(!fs.existsSync(path.join(output, "report.md")));
  });
});

test("CLI leaves an empty output directory intact when verification fails", () => {
  withFixture(({ output, facts, invoke }) => {
    fs.mkdirSync(output);
    facts.format = 999;
    assert.equal(invoke().status, 2);
    assert.deepEqual(fs.readdirSync(output), []);
  });
});

test("CLI publishes an audit finding with exit one into an empty output directory", () => {
  withFixture(({ output, facts, invoke }) => {
    fs.mkdirSync(output);
    facts.decls[0].kind = "axiom";
    facts.axioms = ["sample"];
    const result = invoke();
    assert.equal(result.status, 1, result.stderr);
    assert.match(fs.readFileSync(path.join(output, "report.md"), "utf8"), /Audit findings/);
  });
});

test("initial region combinations stop at a missing state without exponential input visits", () => {
  const count = 16;
  let visits = 0;
  const regions = Array.from({ length: count }, (_, r) => ({
    name: `r${r}`, arrows: [], states: [0, 1].map((value) => ({
      path: [String(value)],
      get start() {
        assert.ok(++visits <= count * 8, "Region validation revisits an exponential product");
        return true;
      },
    })),
  }));
  const keys = regions.map((_, r) => Array.from({ length: count + 1 }, (_, i) => key(i === r + 1 ? 1 : 0)));
  const starts = Array.from({ length: count + 1 }, (_, i) => i);
  const result = regionsLie(regions, { names: regions.map((r) => r.name), keys,
    sorted: [], drawnLabels: [], together: new Set() }, { from: [], to: [], starts }, starts);
  assert.match(result, /where the model never starts/);
});

test("simultaneous region moves reject a missing transition within a bounded heap", () => {
  const source = `
    import { regionsLie } from ${JSON.stringify(regionModule)};
    const key = (v) => JSON.stringify([String(v)]);
    const count = 26;
    const regions = Array.from({ length: count }, (_, r) => ({
      name: 'r' + r, states: [{ path: ['0'], start: true }],
      arrows: [1, 2].map((v) => ({ from: key(0), to: key(v), label: 'Move',
        condition: { kind: 'and', otherKeys: Array.from({ length: count - 1 }, () => new Set([key(0)])) } }))
    }));
    const result = regionsLie(regions, { names: regions.map((r) => r.name),
      keys: regions.map(() => [key(0)]), sorted: [], drawnLabels: [], together: new Set(['Move']) },
      { from: [], to: [], starts: [0] }, [0]);
    if (!result?.includes('which the model never does')) process.exit(1);
  `;
  const result = spawnSync(process.execPath, ["--max-old-space-size=64", "--experimental-strip-types",
    "--input-type=module", "--eval", source], { encoding: "utf8", timeout: 15_000, windowsHide: true });
  assert.equal(result.status, 0, result.stderr.slice(-3000));
});

test("valid independent initial states remain accepted", () => {
  const regions = [0, 1].map((r) => ({ name: `r${r}`, arrows: [],
    states: [0, 1].map((value) => ({ path: [String(value)], start: true })) }));
  const starts = [0, 1, 2, 3];
  const keys = [[0, 0, 1, 1], [0, 1, 0, 1]].map((values) => values.map(key));
  assert.equal(regionsLie(regions, { names: ['r0', 'r1'], keys, sorted: [], drawnLabels: [],
    together: new Set() }, { from: [], to: [], starts }, starts), undefined);
});

test("simultaneous move validation preserves valid, extra, and missing transitions", () => {
  const regions = [0, 1].map((r) => ({ name: `r${r}`,
    states: [0, 1, 2].map((value) => ({ path: [String(value)], start: value === 0 })),
    arrows: [1, 2].map((value) => ({ from: key(0), to: key(value), label: "Move",
      condition: { kind: "and", otherKeys: [new Set([key(0)])] } })),
  }));
  const keys = [[0, 1, 1, 2, 2], [0, 1, 2, 1, 2]].map((values) => values.map(key));
  const labels = { names: ['r0', 'r1'], keys, sorted: [0, 1, 2, 3],
    drawnLabels: Array(4).fill("Move"), together: new Set(["Move"]) };
  const walked = { from: [0, 0, 0, 0], to: [1, 2, 3, 4], starts: [0] };
  const order = [0, 1, 2, 3, 4];
  assert.equal(regionsLie(regions, labels, walked, order), undefined);
  assert.match(regionsLie(regions, { ...labels, sorted: [0, 1, 2] }, walked, order),
    /which the model never does/);
  regions[1].arrows.pop();
  assert.match(regionsLie(regions, labels, walked, order), /which the regions chart cannot show/);
});

test("a region with no initial state does not invent an initial combination", () => {
  const regions = [0, 1].map((r) => ({ name: `r${r}`, arrows: [],
    states: [{ path: ["0"], start: r === 0 }] }));
  assert.equal(regionsLie(regions, { names: ['r0', 'r1'], keys: [[], []], sorted: [],
    drawnLabels: [], together: new Set() }, { from: [], to: [], starts: [] }, []), undefined);
});
