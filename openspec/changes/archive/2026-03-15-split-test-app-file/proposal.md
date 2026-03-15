## Why

`tests/test_app.py` has grown to nearly 500 lines across many unrelated concerns (core widgets, game flow, win/draw detection, auto-players), making it slow to navigate and hard to maintain. Splitting it into focused modules improves readability and makes it easier to run targeted test subsets.

## What Changes

- Delete `tests/test_app.py`
- Create `tests/test_widgets.py` — widget unit tests (`BoardCell`, `ColumnLabels`, CSS assertions)
- Create `tests/test_game_flow.py` — move handling, status bar updates, new-game resets
- Create `tests/test_win_draw.py` — win detection, draw detection, post-game key blocking
- Create `tests/test_auto_players.py` — auto-player triggering, timing, computer-vs-computer
- Create `tests/test_snapshots.py` — all `snap_compare` visual snapshot tests

## Capabilities

### New Capabilities
<!-- none -->

### Modified Capabilities
<!-- none — this is a pure refactor; no requirements change -->

## Impact

- `tests/test_app.py` is removed; all tests move to the five new files above
- Test IDs change (file prefix changes) — snapshot baselines remain valid because `snap_compare` keys on test name, not file path
- No changes to `src/` code
