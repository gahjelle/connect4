## Why

The board grid is currently represented as `list[list[Player | None]]`, requiring two-dimensional index chaining (`grid[row][col]`) and manual bounds checking. Switching to a flat dictionary keyed by `(row, col)` tuples makes position-based lookups explicit, eliminates nested-list iteration patterns, and aligns the data model with the `CellPosition` type alias already implied by the Connect 4 domain.

## What Changes

- **BREAKING** Replace `type Grid = list[list[Player | None]]` with `type Grid = dict[CellPosition, Player | None]` in `connect4.core.board`.
- **BREAKING** Add `type CellPosition = tuple[int, int]` as a new module-level type alias in `connect4.core.board`.
- Update `BoardState.grid` initialisation to build a `dict` keyed by `(row, col)` tuples covering all 42 cells, all initialised to `None`.
- Update `BoardState.drop()` to iterate over rows using dict key lookups instead of list indexing.
- Update `game_logic.check_winner`, `_run_of_four`, and `is_draw` to use dict access.
- Update `minimax_player._drop_copy`, `_evaluate`, and `_minimax` to use dict access and copying.
- Update `protocol.valid_columns` and `protocol.would_win` to use dict access and the `Grid` type alias.
- Update `app/main.py` grid cell access to use `(row, col)` tuple keys.

## Capabilities

### New Capabilities
- `cell-position`: Introduces the `CellPosition` type alias (`tuple[int, int]`) as the canonical way to address a cell on the board, and redefines `Grid` as `dict[CellPosition, Player | None]`.

### Modified Capabilities
- `board-state`: The `Grid` type alias changes from `list[list[Player | None]]` to `dict[CellPosition, Player | None]`; the `BoardState` initialisation and `drop()` internals change accordingly.

## Impact

- `src/connect4/core/board.py` — type aliases and `BoardState` implementation
- `src/connect4/core/game_logic.py` — all grid traversal logic
- `src/connect4/core/auto_players/minimax_player.py` — `_drop_copy`, `_evaluate`, `_minimax`
- `src/connect4/core/auto_players/protocol.py` — `valid_columns`, `would_win`
- `src/connect4/app/main.py` — grid cell access
- `openspec/specs/board-state/spec.md` — updated Grid type requirement
- All tests that construct or inspect grids directly
