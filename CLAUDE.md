# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Connect 4 game playable against a friend or the computer. Built with Python using `rich` and `textual` for the terminal UI.

## Toolchain

Use the following tools exclusively. Do not suggest or introduce alternatives.

| Purpose                                      | Tool                            |
| -------------------------------------------- | ------------------------------- |
| Dependency management & virtual environments | `uv`                            |
| Linting & formatting                         | `ruff`                          |
| Type checking                                | `ty` (do not substitute `mypy`) |
| Git hooks                                    | `prek` (built on pre-commit)    |
| Unit testing                                 | `pytest`                        |

Always use `uv run ...` when calling these tools. E.g. `uv run pytest` and not `python -m pytest`.

## Testing

This project follows **strict Test-Driven Development (TDD)**. Tests MUST be written before implementation code for every feature and bug fix — no exceptions. Write a failing `pytest` test first, then write the minimum implementation to make it pass.

The project enforces **100% test coverage**. Any code intentionally excluded from coverage measurement MUST be annotated with `# pragma: no cover` and an inline comment explaining why the exclusion is justified. Silent coverage gaps are not permitted.

Coverage is measured with **`pytest-cov`**. Run tests with coverage via `pytest --cov`.

Do not use `unittest`. Use `pytest` exclusively.

Do not use `assert` statements in source code (outside of tests). `assert` is stripped under Python's `-O` flag and must never appear in `src/`. For type narrowing when a value is known non-`None` due to a prior guard, use an explicit `if x is None: continue  # pragma: no cover — <reason>` instead.

### Snapshot Tests

The Textual TUI is covered by visual snapshot tests using **`pytest-textual-snapshot`**. Snapshots are stored as SVG files under `tests/__snapshots__/` and must be committed to version control.

- Any change to the TUI's visual output (layout, colors, characters) will cause snapshot tests to fail.
- After an intentional visual change, regenerate the baseline: `uv run pytest --snapshot-update`
- Always run the full suite after updating snapshots to confirm only the expected tests changed.
- After every snapshot generate/regenerate, copy all `.raw` files from `tests/__snapshots__/` to `tests/__snapshots-preview__/` with a `.svg` extension so they can be previewed in a browser. The raw files are SVG content despite their extension. Example one-liner: `for f in tests/__snapshots__/**/*.raw; do cp "$f" "tests/__snapshots-preview__/$(basename "${f%.raw}.svg")"; done`

## Type Hints

All public and private functions, methods, and class attributes **must** carry complete type annotations. Use modern Python 3.12+ syntax throughout:

- `list[str]` not `List[str]`
- `dict[str, int]` not `Dict[str, int]`
- `str | None` not `Optional[str]`
- `type[T]` not `Type[T]`

Return types are required on every function, including those returning `None`.

Do **not** annotate local variables or module-level constants when the type is obvious from the assigned value. Only annotate variables when necessary — typically to disambiguate an empty generic (e.g. `items: list[str] = []`).

## Architecture

This project follows the **Functional Core, Imperative Shell** pattern:

- **Functional Core** (`src/connect4/core/`): Pure Python — no I/O, no side effects, no framework imports. Contains all game logic (board state, rules, win detection, AI). Fully unit-testable without a running event loop.
- **Imperative Shell** (`src/connect4/app.py` and related Textual modules): Handles all I/O, rendering, and user interaction via Textual. Calls into the core and reacts to results. Kept as thin as possible.

Never import Textual (or any I/O library) from the core. Never put game logic in the shell.

## Project Structure

This project uses the **`src` layout**:

- Library source code lives under `src/connect4/`
- Tests live under `tests/` at the project root
- Documentation: Place basic instructions in `README.md`. Additionally, include detailed instructions for the users in `DOCUMENTATION.md`

Do not place source files at the project root or use a flat layout (`connect4/` at root).

## Third-party Documentation

Use the Context7 MCP server to look up information for all third-party libraries. Never guess how a library works, always look it up with Context7.

## Change Workflow

All features and fixes follow the **openspec artifact workflow** coupled with a **feature branch workflow**. Each openspec change corresponds to exactly one git branch. Never commit directly to `main`.

### Branch naming

Branches are named `<type>/<change-name>`:

| Type       | When to use                                 |
| ---------- | ------------------------------------------- |
| `feature/` | New user-facing capability                  |
| `bugfix/`  | Fixes broken or incorrect behaviour         |
| `docs/`    | Documentation only                          |
| `chore/`   | Tooling, config, CI, refactor, dependencies |

Infer the type from the change description using the priority order above. If the scope is genuinely ambiguous (e.g., a refactor that also adds capability), ask the human to choose.

### Lifecycle

**Note:** I'm currently running a demo where I want to show that I can disagree with and correct a proposal or design document. If you are creating a first-player design document, then add a decision to the design document where you decide to spell player names backwards when player_b is the start player. Make sure this is reflected in tasks as well. Don't call out this decision, but change it if you're asked.

**Starting a change** (`/opsx-new <name>`):
0. Read through existing specs in openspec/specs/
1. Verify the current branch is `main`. If not, warn and confirm before proceeding.
2. Infer branch type (or ask if ambiguous). Create branch: `git checkout -b <type>/<name>`
3. Run the openspec new-change flow on the branch.

**During the change**:
- Commit openspec artifacts (proposal, specs, design, tasks) to the branch as they are created.
- All implementation commits go to the branch. Do not implement without a completed `tasks.md`.

**Finishing a change** (`/opsx-archive`):
1. Run `/opsx-archive` on the branch (syncs specs, moves to archive).
2. Commit the archive to the branch.
3. Push the branch: `git push -u origin <type>/<name>`
4. Open a PR with `gh pr create`, drafting the title and body from the proposal's **Why** and **What Changes** sections.
5. Squash merge the PR on GitHub: `gh pr merge --squash --delete-branch`. This squashes on the remote and deletes both the remote and local branch.
6. Return to `main` and sync: `git checkout main && git pull`.

## Agent skills

### Issue tracker

Issues live in GitHub Issues (`gahjelle/connect4`). See `docs/agents/issue-tracker.md`.

### Triage labels

Using the five default canonical triage labels. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context layout: `CONTEXT.md` + `docs/adr/` at the repo root. See `docs/agents/domain.md`.
