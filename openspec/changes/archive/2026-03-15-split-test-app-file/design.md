## Context

`tests/test_app.py` is a single 490-line file covering five distinct concerns. All tests exercise the Textual TUI shell (`app.py`); none touch the functional core directly. The file is growing with each new feature and has become harder to navigate.

## Goals / Non-Goals

**Goals:**
- Split `test_app.py` into five focused modules grouped by concern
- Preserve every existing test (no deletions, no renames)
- Keep snapshot baselines intact

**Non-Goals:**
- Changing test logic or adding new tests
- Touching `src/` code
- Reorganising the `tests/` directory structure beyond splitting the one file

## Decisions

### File grouping

| New file | Contents |
|---|---|
| `tests/test_widgets.py` | `BoardCell` unit tests, `ColumnLabels` tests, CSS assertions, `DEFAULT_CSS` guard |
| `tests/test_game_flow.py` | Name-entry screen, move handling, status-bar updates, new-game resets |
| `tests/test_win_draw.py` | Win detection, draw detection, post-game key blocking |
| `tests/test_auto_players.py` | Auto-player triggering, timing, `auto_move_delay`, computer-vs-computer |
| `tests/test_snapshots.py` | All `snap_compare` visual snapshot tests and the shared `_draw_grid` helper |

Rationale: grouping by game-state phase (setup → play → end → automation → visual) maps to how developers think about the feature areas.

### Shared helper

`_draw_grid()` is used by draw-detection tests and snapshot tests. It will live in `tests/test_win_draw.py` and be imported from there into `tests/test_snapshots.py` to avoid duplication.

### Snapshot keys

`pytest-textual-snapshot` keys snapshots by **test function name**, not by file path, so existing SVG baselines remain valid without regeneration.

## Risks / Trade-offs

- [Risk] Snapshot keys change if test function names change → Mitigation: keep all function names identical.
- [Risk] Circular import if both `test_win_draw` and `test_snapshots` define `_draw_grid` → Mitigation: import from `test_win_draw`; it's a plain helper with no pytest fixtures.
