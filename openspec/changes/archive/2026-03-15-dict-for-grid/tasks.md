## 1. Update Type Aliases and BoardState

- [x] 1.1 In `src/connect4/core/board.py`, add `type CellPosition = tuple[int, int]` and change `type Grid = list[list[Player | None]]` to `type Grid = dict[CellPosition, Player | None]`
- [x] 1.2 Update `BoardState.grid` default factory to `{(r, c): None for r in range(ROWS) for c in range(COLUMNS)}`
- [x] 1.3 Update `BoardState.drop()` to use `self.grid[(row, column)]` instead of `self.grid[row][column]`

## 2. Update Game Logic

- [x] 2.1 Update `check_winner` in `src/connect4/core/game_logic.py` to iterate over `range(ROWS)` and `range(COLUMNS)` and access cells via `grid[(row, col)]`
- [x] 2.2 Update `_run_of_four` in `game_logic.py` to access cells via `grid[(r, c)]`
- [x] 2.3 Update `is_draw` in `game_logic.py` to use `grid.values()` instead of nested row iteration

## 3. Update Auto-Players

- [x] 3.1 Update `_drop_copy` in `src/connect4/core/auto_players/minimax_player.py` to use `grid.copy()` and set `copy[(row, column)] = player`
- [x] 3.2 Update `_evaluate` in `minimax_player.py` to access cells via `grid[(row, col)]` tuples for all window and centre-column checks
- [x] 3.3 Update `_minimax` in `minimax_player.py` to check top-row availability via `grid[(0, c)]`
- [x] 3.4 Update `valid_columns` in `src/connect4/core/auto_players/protocol.py` to check `state.grid[(0, col)]`
- [x] 3.5 Update `would_win` in `protocol.py` to import and use the `Grid` type alias, use `grid.copy()`, and access cells via tuple keys

## 4. Update App Shell

- [x] 4.1 Update `src/connect4/app/main.py` to access board cells via `self.state.grid[(row_idx, col_idx)]`

## 5. Update Tests

- [x] 5.1 Update `tests/core/test_board.py` — replace any grid constructions using nested lists with dict constructions; update assertions that inspect `state.grid[row][col]` to use `state.grid[(row, col)]`
- [x] 5.2 Update `tests/core/test_game_logic.py` — replace any inline `list[list[...]]` grid fixtures with dict grids
- [x] 5.3 Update `tests/core/test_auto_players.py` — replace any inline grid constructions with dict grids
- [x] 5.4 Update `tests/app/test_game_flow.py` and `tests/app/test_win_draw.py` if they construct or inspect grids directly

## 6. Code Quality

- [x] 6.1 Run `uv run ruff check --fix` and resolve any remaining issues
- [x] 6.2 Run `uv run ty check` and resolve any type errors
- [x] 6.3 Run `uv run pytest --cov` and confirm 100% coverage and all tests pass
