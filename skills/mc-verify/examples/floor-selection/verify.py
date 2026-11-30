"""Check a Lean model and replay its floor-selection traces in TypeScript."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


EXAMPLE = Path(__file__).resolve().parent
SOURCE = EXAMPLE / "floor-selection.ts"
GUARDED_UPDATE = "    if (requestId === this.latestRequestId) {\n      this.currentFloor = floor;\n    }"
STALE_MISMATCH = "Mismatch: stale response while latest pending, step 3 (resolve)\nExpected L2, got L3"


def prove_and_generate_traces(lean):
    result = subprocess.run(
        [lean, "-DwarningAsError=true", "--run", "FloorSelection.lean"],
        cwd=EXAMPLE, check=True, capture_output=True, text=True, timeout=60,
    )
    return result.stdout


def check_typescript(tsc, node, source, output, traces):
    subprocess.run(
        [tsc, "--strict", "--target", "ES2022", "--module", "commonjs", "--noEmitOnError",
         "--outDir", str(output), str(source)],
        cwd=EXAMPLE, check=True, capture_output=True, text=True, timeout=60,
    )
    return subprocess.run(
        [node, str(EXAMPLE / "conformance.mjs"), str(output / "floor-selection.js")],
        cwd=EXAMPLE, input=traces, capture_output=True, text=True, timeout=30,
    )


def demonstrate_regression(lean, tsc, node, scratch, traces):
    original = SOURCE.read_text(encoding="utf-8")
    if original.count(GUARDED_UPDATE) != 1:
        raise RuntimeError("Expected one request ID guard in the TypeScript entry point")
    broken = scratch / SOURCE.name
    broken.write_text(original.replace(GUARDED_UPDATE, "    this.currentFloor = floor;"), encoding="utf-8")

    rerun_traces = prove_and_generate_traces(lean)
    if rerun_traces != traces:
        raise RuntimeError("Lean generated different traces with unchanged model inputs")
    print("Lean model proof with broken TypeScript: PASS (same model and traces)")

    outcome = check_typescript(tsc, node, broken, scratch / "broken", rerun_traces)
    if outcome.returncode != 1 or STALE_MISMATCH not in outcome.stderr:
        raise RuntimeError(f"Expected the stale-response mismatch, got exit {outcome.returncode}\n"
                           f"{outcome.stdout}{outcome.stderr}")
    print(f"TypeScript conformance with broken source: FAIL (expected)\n{STALE_MISMATCH}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demonstrate-regression", action="store_true",
                        help="Remove the request guard in a scratch copy and check that conformance fails")
    options = parser.parse_args()

    lean, tsc, node = (shutil.which(tool) for tool in ("lean", "tsc", "node"))
    if not all((lean, tsc, node)):
        parser.error("Install the pinned Lean toolchain, TypeScript (tsc), and Node.js 22+ on PATH")

    expected_version = (EXAMPLE / "lean-toolchain").read_text().strip().split(":v", 1)[1]
    observed_version = subprocess.check_output([lean, "--short-version"], cwd=EXAMPLE, text=True, timeout=60).strip()
    if observed_version != expected_version:
        parser.error(f"Expected Lean {expected_version}, got {observed_version}")

    traces = prove_and_generate_traces(lean)
    cases = json.loads(traces)
    steps = sum(len(case["steps"]) for case in cases)
    if not cases or not steps:
        raise RuntimeError("Lean emitted no traces to replay")
    print("Lean model proof: PASS (staleSuccessKeepsDisplayedFloor)")

    with TemporaryDirectory(prefix="floor-selection-") as directory:
        scratch = Path(directory)
        outcome = check_typescript(tsc, node, SOURCE, scratch / "baseline", traces)
        summary = f"{len(cases)} traces, {steps} observed steps"
        if outcome.returncode or outcome.stdout.strip() != summary:
            raise RuntimeError(f"TypeScript conformance failed or ended early (exit {outcome.returncode})\n"
                               f"{outcome.stdout}{outcome.stderr}")
        print(f"TypeScript conformance: PASS ({summary})")

        if options.demonstrate_regression:
            demonstrate_regression(lean, tsc, node, scratch, traces)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.stderr or error.stdout or str(error))
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit(str(error))
