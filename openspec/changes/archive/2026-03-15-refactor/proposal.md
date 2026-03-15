## Why

As the project grows with new auto-player strategies and TUI features, the current flat module layout creates maintenance friction: unrelated concerns share files, and the test directory no longer mirrors the source tree. Restructuring now establishes clean boundaries so future additions slot in without touching existing modules.

## What Changes

- `src/connect4/app.py` and `src/connect4/connect4.tcss` are moved into a new `src/connect4/app/` package, with `app.py` split into focused sub-modules (widgets, screens, main app).
- `src/connect4/core/win.py` and `src/connect4/core/draw.py` are merged into a single `src/connect4/core/game_logic.py` module.
- `src/connect4/core/auto_players.py` is split into a `src/connect4/core/auto_players/` package with one module per strategy (protocol + helpers, random, blocker, mirror) and a public `__init__.py`.
- The `tests/` directory is reorganised to mirror the `src/` layout, with `tests/core/` and `tests/app/` sub-directories and test files redistributed accordingly.
- All internal imports and public re-exports are updated so no consumer-visible API changes occur.

## Capabilities

### New Capabilities

None — this is a pure restructuring; no new user-facing behaviour is introduced.

### Modified Capabilities

- `game-logic`: Module path changes from `connect4.core.win` / `connect4.core.draw` to `connect4.core.game_logic`; the public functions `check_winner` and `is_draw` are unchanged.
- `auto-players`: Module path changes from `connect4.core.auto_players` to the `connect4.core.auto_players` package; all public names (`AutoPlayer`, `RandomPlayer`, `BlockerPlayer`, `MirrorPlayer`, `PLAYER_TYPES`, `valid_columns`) remain importable from `connect4.core.auto_players`.
- `tui-app`: Module path changes from `connect4.app` to `connect4.app` (package); `Connect4App` remains importable from `connect4.app`.
- `test-organisation`: Test files are reorganised into `tests/core/` and `tests/app/` sub-directories to mirror the source tree.

## Impact

- **Source files changed**: `src/connect4/app.py`, `src/connect4/connect4.tcss`, `src/connect4/core/win.py`, `src/connect4/core/draw.py`, `src/connect4/core/auto_players.py`, `src/connect4/__main__.py`
- **New source files/directories**: `src/connect4/app/` package, `src/connect4/core/auto_players/` package, `src/connect4/core/game_logic.py`
- **Test files reorganised**: All files under `tests/` redistributed to `tests/core/` and `tests/app/`
- **No dependency changes**: All existing third-party dependencies remain the same
- **No public API changes**: All imports used by external callers (if any) are preserved via `__init__.py` re-exports
