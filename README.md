# SkillFoundry

Reusable agent skills with a standalone Rust code checker and versioned ZIP distribution. Code, comments, diagnostics and documentation are written in English.

## Source and installed copies

```text
checker/                 # One Cargo package: CLI, policy, selection, checks and reports
  config/                # Embedded defaults
  rules/                 # Embedded declarative AST rules
  tests/                 # CLI regressions and fixtures
skills/maintainable-code/ # Skill instructions and references
scripts/                 # sh build/package/install entry points
docs/                    # Architecture and current handoff
dist/                    # Generated ZIPs and SHA256SUMS; ignored by Git
```

Edit each skill at `skills/<name>/SKILL.md` in this checkout. Install updates from verified versioned ZIPs. The installer defaults to `$CODEX_HOME/skills` (`~/.codex/skills` when unset). Use `--dest` for another skill root.

In Codex, invoke SkillFoundry workflows explicitly with `$maintainable-code` or a `$mc-*` shortcut. The skills stay available in the picker. Their metadata and instructions enter the model context on invocation. Install `mc-catalog` to expose the available command names in ordinary conversations without loading the workflow instructions. Only this discovery entry allows implicit invocation; the listed workflows remain explicit-only. Its `description` holds the command list, and `agents/openai.yaml` intentionally omits a short description so discovery uses that list.

## Build and check

Use a POSIX shell, including Git Bash on Windows, Rust 1.95+ with rustfmt/Clippy, and a C toolchain for the embedded grammars. Windows MSVC builds need Visual Studio C++ Build Tools. Cargo.lock pins dependencies. No Node or Go toolchain participates in the build.

```sh
sh scripts/build.sh
skills/maintainable-code/bin/maintainable-check.exe capabilities --json
skills/maintainable-code/bin/maintainable-check.exe check --root /path/to/project --json
skills/maintainable-code/bin/maintainable-check.exe check --root /path/to/project --checks dependencies,json --json
skills/maintainable-code/bin/maintainable-check.exe check --root /path/to/project --checks file-structure
skills/maintainable-code/bin/maintainable-check.exe check --root /path/to/project --checks python -- app
skills/maintainable-code/bin/maintainable-check.exe check --root /path/to/project --rules maintainable/single-use-helper -- src/routes
skills/maintainable-code/bin/maintainable-check.exe select --root /path/to/project --json
```

The executable is named `maintainable-check` on Linux/macOS. It reads `checkignore.json` or falls back to `check.json`. Source checks apply the project policy, scoped Git ignores, the root Docker ignore and extension routing. The default run includes native checks and enforces `fileStructure` when declared. Use `--checks` to run only the needed subset.

In the skill, use `$maintainable-code /check single-use helpers in src/routes` for a scoped check and `$maintainable-code /help` for examples. Use `/add-smell` to record a rule or `/review-smells` to request contextual review. See [code smell rules and examples](skills/maintainable-code/references/smells.md).

Use `$maintainable-code /interact` to find work requests in JS/TS comments and Markdown-formatted `.spec` files, execute ready items, and open a live read-only board with test results. This workflow uses Python 3.10+, Git, and the packaged checker. [Interact directives, policy, and completion evidence](skills/maintainable-code/references/interact.md)

Native coverage includes JS/TS syntax and AST style, Python syntax, JSON/TOML syntax, manifest dependency counts, Go syntax/imports/functions, and optional comments. JavaScript, TypeScript and Python share one implementation of the helper, import, nesting, complexity, decision, literal and similar-loop rules; `capabilities --json` lists each rule's languages. Opt in to JS/TS dependency boundaries with dependency-cruiser, duplication with jscpd, Python lint with Ruff (`python-lint`), and Go formatting with gofmt. The checker reports missing tools and incomplete coverage. Run project type checking separately.

Use [`checkignore.json` as the project policy declaration](skills/maintainable-code/references/checks.md#configuration-and-selection). `styleNotes` explains the conventions to agents, `rules` enforces native style, and `bypasses` records scoped exceptions with reasons. `externalChecks` adds optional checks to the project's default run. See the [architecture and limits](docs/architecture.md) and [migration notes](CHANGELOG.md).

`fileStructure` declares nested directories, accepted file types and ignored subtrees in the same policy file. Run `check --checks file-structure` to show the declared tree and report violations, or add `--json` for tooling. [File structure configuration](skills/maintainable-code/references/checks.md#file-structure)

Run `$mc-init` to set up `checkignore.json` from a project's existing conventions. Run `$mc-init questionnaire` to decide languages, style, and exclusions interactively. When both skills are installed together, `$maintainable-code /init [auto|questionnaire]` uses the same workflow. SkillFoundry's [own declaration](checkignore.json) uses the embedded and Git exclusions. Rust and shell checks run through the repository's shell entry points. Native Python checks run by default, and Ruff lint is available through `--checks python-lint`.

The repository policy preserves upstream style in the bundled `skills/mc-statechart/scripts/`: function declarations, export layout, relative imports, and single-use helpers. Four scoped rule overrides allow those conventions so upstream updates remain reviewable. The scripts stay in source selection; syntax validation, other rules, and complexity/depth/length warnings remain enabled. Other directories retain the default style rules. Runtime and formal-tool verification remain separate from static checking; the checker does not establish functional correctness.

For a cross-build, set `CHECKER_TARGET` to an installed Rust target triple and provide its linker/C toolchain. Tests and Clippy still run on the host:

```sh
CHECKER_TARGET=x86_64-unknown-linux-musl sh scripts/build.sh
```

## Package and install

Packaging and the supplied installer need Python 3.10+ with its standard library. The installed checker needs only the operating system for native checks. Optional checks use tools on PATH.

```sh
python -m unittest discover -s scripts -p 'test_*.py'
sh scripts/package.sh maintainable-code
sh scripts/install.sh dist/maintainable-code-0.3.0-windows-amd64.zip --replace
```

The ZIP includes the executable, instructions, source metadata and resolved Rust dependency notices. It contains no Node packages or legacy checker source. `distribution.json` records version/platform/source revision; `.installation.json` records the archive hash, source and time. `dist/SHA256SUMS` contains archive hashes. Package from a clean commit to identify exact source.

Each ZIP also has a `<archive>.zip.sha256` checksum file. Packaging refreshes the aggregate `dist/SHA256SUMS` atomically when all historical archives are readable. If that refresh fails, it emits a warning and retains the previous index; the current ZIP and its own checksum remain available.

Run the statechart runtime regressions separately from the native checker build with a supported Node.js version (Node 22.16 to 22.x, or 23.6 and later):

```sh
node --experimental-strip-types --test scripts/test_statechart.mjs
```

These regressions exercise CLI output publication using replayed Lean facts and validate region projections without requiring Lean or Java. Use the real Lean/TLC tools separately to verify extraction and model checking.

Instruction-only skills produce `<name>-<version>-any.zip`. The native build integration belongs to `maintainable-code`; another runtime needs an explicit build adapter.

Build each shortcut ZIP with `sh scripts/package.sh <skill-name>`. Install `maintainable-code` to supply the checker and shared references used by `mc-init`, `mc-check`, `mc-help`, `mc-add-smell`, `mc-review-smells`, and `mc-study-smells`. [Workflow shortcuts and upstream sources](docs/workflow-upstreams.md)

Get the installer scripts by cloning this repository or downloading its source ZIP. Once published, download a release asset with:

```sh
sh scripts/install.sh --github OWNER/SkillFoundry --version 0.3.0 --replace
sh scripts/install.sh --url https://example.com/maintainable-code-0.3.0-windows-amd64.zip --replace
```

Replace `OWNER` after publication. `--github` chooses the host platform and the release matching `--version`. For an instruction-only skill, also pass `--skill <name> --platform any`. `--dest <directory>` chooses a separate installation root. Replacement is staged and restores the previous copy on failure. If restoration fails, the installer reports the retained backup path.

## Publish

Set `VERSION` and the checker package version, update the changelog, commit, build/package, then push to GitHub. Create release `v<version>` and attach platform ZIPs and `SHA256SUMS`. A source ZIP contains buildable source; release ZIPs contain ready executables. See [current handoff](docs/handoff.md) for verification and remaining work.
