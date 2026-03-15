## Context

The codebase currently has a flat module layout: one `app.py` file handles all TUI concerns, two tiny single-function modules (`win.py`, `draw.py`) sit alongside each other in `core/`, and `auto_players.py` bundles the protocol, helpers, and all strategies in one file. Tests live in a flat `tests/` directory regardless of whether they test core logic or the TUI shell. This is fine for a small project but creates friction as more auto-player strategies and TUI features are added.

## Goals / Non-Goals

**Goals:**
- Split `app.py` into focused sub-modules inside a `connect4.app` package.
- Merge `win.py` and `draw.py` into `connect4.core.game_logic`.
- Break `auto_players.py` into a `connect4.core.auto_players` package with one module per strategy.
- Mirror the `src/` layout in `tests/` (`tests/core/` and `tests/app/`).
- Zero behavioural changes — all public APIs remain importable from their current import paths.

**Non-Goals:**
- Changing any game logic or TUI behaviour.
- Renaming public symbols (`check_winner`, `is_draw`, `AutoPlayer`, `Connect4App`, etc.).
- Adding new features or tests beyond what is needed to verify correct file moves.

## Decisions

### Decision 1: `connect4.app` becomes a package, not a single module

**Chosen:** Create `src/connect4/app/__init__.py` that re-exports `Connect4App`. Split `app.py` into:
- `widgets.py` — `BoardCell`, `Board`, `ColumnLabels`
- `screens.py` — `NameEntryScreen`
- `main.py` — `Connect4App`

The `CSS_PATH` in `Connect4App` currently points to `"connect4.tcss"` (a relative path resolved by Textual from the class's module file). After the move, the `.tcss` file must sit alongside `main.py` inside `app/`. The `CSS_PATH` value stays `"connect4.tcss"` — Textual resolves it relative to the module file, so the path remains correct as long as the file is in the same directory.

**Alternative considered:** Keep `app.py` as one file and only move it into a package. Rejected — the reason for splitting is to enable future additions without touching everything.

### Decision 2: Merge `win.py` and `draw.py` into `game_logic.py`

**Chosen:** Create `src/connect4/core/game_logic.py` containing both `check_winner` and `is_draw`. Delete the two source files.

**Alternative considered:** Keep both files and add a `game_logic.py` re-export shim. Rejected — shims add indirection without value; the spec path is the only external reference, so updating it once is cleaner.

### Decision 3: `connect4.core.auto_players` becomes a package

**Chosen:** Create `src/connect4/core/auto_players/` with:
- `__init__.py` — re-exports all public names: `AutoPlayer`, `valid_columns`, `PLAYER_TYPES`, `RandomPlayer`, `BlockerPlayer`, `MirrorPlayer`
- `protocol.py` — `AutoPlayer` protocol + `valid_columns` + `opponent` + `would_win` helpers
- `random_player.py` — `RandomPlayer`
- `blocker_player.py` — `BlockerPlayer`
- `mirror_player.py` — `MirrorPlayer`

The `PLAYER_TYPES` registry is defined in `__init__.py` since it references all four implementations.

**Alternative considered:** One file per strategy with no protocol module. Rejected — the helpers (`_would_win`, `valid_columns`) are shared and don't belong inside any single strategy class.

### Decision 4: Tests mirror the `src/` tree

**Chosen:**
- `tests/core/` — unit tests for pure-logic modules
- `tests/app/` — TUI shell tests (Textual pilot tests, snapshot tests)
- Both directories get `__init__.py` (empty) so pytest discovers them reliably with the `src` layout.
- Snapshots move from `tests/__snapshots__/` to `tests/app/__snapshots__/` and `tests/__snapshots-preview__/` to `tests/app/__snapshots-preview__/` to keep them co-located with `test_snapshots.py`.

Test file mapping (current → new):

| Current | New |
|---|---|
| `tests/test_board.py` | `tests/core/test_board.py` |
| `tests/test_players.py` | `tests/core/test_players.py` |
| `tests/test_win.py` + `tests/test_draw.py` | `tests/core/test_game_logic.py` |
| `tests/test_auto_players.py` | `tests/core/test_auto_players.py` |
| `tests/test_widgets.py` | `tests/app/test_widgets.py` |
| `tests/test_game_flow.py` | `tests/app/test_game_flow.py` |
| `tests/test_win_draw.py` | `tests/app/test_win_draw.py` |
| `tests/test_tui_auto_players.py` | `tests/app/test_tui_auto_players.py` |
| `tests/test_snapshots.py` | `tests/app/test_snapshots.py` |

## Risks / Trade-offs

- **Snapshot tests reference the snapshot directory** → Snapshots must move together with the test file. After moving, `--snapshot-update` must be run and SVGs copied to the preview directory. Risk: if the path is hard-coded anywhere in `pytest-textual-snapshot` config, tests will fail silently. Mitigation: run the full suite after moving and update `pyproject.toml` snapshot path if needed.
- **`CSS_PATH` resolution** → Textual resolves `CSS_PATH` relative to the class's source file. Moving `Connect4App` into `app/main.py` and the CSS into `app/connect4.tcss` keeps the relative reference intact. Mitigation: run a quick smoke test after the move.
- **Import churn** → Many files reference `connect4.core.win`, `connect4.core.draw`, and `connect4.core.auto_players`. All internal imports will be updated in the same PR. No external callers exist. Mitigation: `ty` and `ruff` checks will catch any missed references.

## Migration Plan

1. Create `src/connect4/core/game_logic.py` (merge win + draw); update all imports; delete `win.py` and `draw.py`.
2. Create `src/connect4/core/auto_players/` package (split strategies); update all imports; delete `auto_players.py`.
3. Create `src/connect4/app/` package (split app); move `connect4.tcss`; update `__main__.py` and all imports.
4. Create `tests/core/` and `tests/app/` with `__init__.py`; move test files; update snapshot directory references.
5. Run `uv run pytest --snapshot-update`, copy SVG previews, then run `uv run pytest` (full suite must be green).
6. Run `uv run ruff check` and `uv run ty check`.

No rollback strategy needed — the branch can simply be abandoned and the squash merge not performed.

## Open Questions

None — the restructuring is well-defined and self-contained.
