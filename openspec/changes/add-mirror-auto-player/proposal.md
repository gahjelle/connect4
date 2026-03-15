## Why

The game currently offers two auto-player strategies (Random and Blocker), providing limited variety for solo play. A MirrorPlayer adds a fun, pattern-based opponent that exploits board symmetry — it's easy to reason about yet creates interesting asymmetric counter-play, enriching the single-player experience.

## What Changes

- Add a new `MirrorPlayer` class to `connect4.core.auto_players` that mirrors the opponent's last column choice across the board's vertical axis of symmetry.
- Extend `BoardState` with a `last_move: int | None` field so auto-players can observe the most recently played column.
- Register `MirrorPlayer` in the `PLAYER_TYPES` dictionary so it is available in the TUI player-selection UI.

## Capabilities

### New Capabilities
- `mirror-player`: A new auto-player strategy that mirrors the opponent's most recent column (column `c` → column `COLUMNS - 1 - c`). Falls back to random if no prior move exists or the mirror column is full.

### Modified Capabilities
- `auto-players`: The `PLAYER_TYPES` registry gains a fourth entry for `MirrorPlayer`.
- `board-state`: `BoardState` gains a `last_move: int | None` field, updated by `drop()` on every successful drop.

## Impact

- `src/connect4/core/board.py` — add `last_move` field and update it in `drop()`
- `src/connect4/core/auto_players.py` — add `MirrorPlayer` class and update `PLAYER_TYPES`
- `tests/` — new unit tests for `MirrorPlayer` and for `last_move` tracking; snapshot tests unaffected (no visual change)
- No breaking changes to the `AutoPlayer` protocol or existing strategies
