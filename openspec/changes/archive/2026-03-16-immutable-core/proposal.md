## Why

`BoardState` is a mutable dataclass whose `drop()` method modifies the board in-place, forcing auto-player strategies to maintain their own grid-copy helpers (`_drop_copy`, `would_win`) to simulate moves without side effects. Making `BoardState` a frozen dataclass with a `drop()` that returns a new `BoardState` eliminates this duplication and makes the core genuinely immutable — easier to reason about, test, and extend.

## What Changes

- **BREAKING** `BoardState` becomes a frozen dataclass (`@dataclass(frozen=True)`)
- **BREAKING** `BoardState.drop(column)` changes signature: instead of mutating and returning `bool`, it returns a new `BoardState` on success or `None` if the column is full
- New `BoardState.from_grid(grid, current_player, last_move)` class-method factory for constructing updated states
- `_drop_copy()` in `minimax_player.py` is removed — replaced by `BoardState.drop()`
- `would_win()` in `protocol.py` is simplified to use `BoardState.drop()` instead of a manual grid copy
- All callers in the shell (`app.py`) updated to handle the new `BoardState | None` return

## Capabilities

### New Capabilities

_(none — this is a refactor, not a new user-facing feature)_

### Modified Capabilities

- `board-state`: Drop mechanics change from in-place mutation returning `bool` to returning `BoardState | None`

## Impact

- `src/connect4/core/board.py` — `BoardState` frozen, `drop()` rewritten, `from_grid()` added
- `src/connect4/core/auto_players/minimax_player.py` — `_drop_copy()` removed; callers use `BoardState.drop()`
- `src/connect4/core/auto_players/protocol.py` — `would_win()` simplified
- `src/connect4/app.py` (shell) — drop call-sites updated to unwrap `BoardState | None`
- All tests that call `drop()` or construct `BoardState` updated to match new API
