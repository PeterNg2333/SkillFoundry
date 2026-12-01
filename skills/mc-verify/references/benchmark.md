# Benchmark verification

Write the decision before you run. Name the result that would change it, and the noise floor. Read the measurement script. Note what it times, counts, and ignores.

1. Use the same representative input, settings, and success checks for both sides. Record the baseline and candidate versions. Check that both completed the intended work and that errors, cache hits, or skipped steps did not change the measured workload.
2. Repeat and interleave runs when machine load can affect the comparison. Keep the run count, the spread, and the limiter with the number. Report a directional result only when the size of the effect can be distinguished from run-to-run variation.
3. Name the resource or code path that bounds the result, using profiling evidence or counters from a separate run. Check whether the load generator saturated. Explain how the measured path relates to what users actually do.

Report the claim, commands, environment, dataset, baseline, candidate, measurement spread, and limits. When the user asks for a quick ballpark, label a single run and check for errors and skipped work.

Adapted from pstack's [benchmark checklist](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/benchmark-checklist/SKILL.md) and [explain the number](https://github.com/cursor/plugins/blob/837719080ab799afe01f1ed142f0feb64a6302bf/pstack/skills/principle-explain-the-number/SKILL.md). [MIT license](../LICENSE)
