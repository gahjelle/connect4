## 1. Branch Setup

- [x] 1.1 Create `feature/add-moves` branch from `main`

## 2. TDD — Core: BoardState

- [x] 2.1 Write failing tests for `BoardState`: all cells `None` on creation
- [x] 2.2 Write failing tests for `drop()`: token placed in lowest empty row of column
- [x] 2.3 Write failing tests for `drop()`: first token lands at row 5
- [x] 2.4 Write failing tests for `drop()`: second token stacks at row 4
- [x] 2.5 Write failing tests for `drop()`: full column returns `False`, state unchanged
- [x] 2.6 Write failing tests for `drop()`: `current_player` switches after valid move
- [x] 2.7 Write failing tests for `drop()`: `current_player` unchanged after rejected move
- [x] 2.8 Verify all new tests fail (red)

## 3. Core Implementation: BoardState

- [x] 3.1 Create `src/connect4/core/board.py` with `BoardState` dataclass: `grid: list[list[Player | None]]` (6 rows × 7 cols), `current_player: Player`, initialised to all `None` / `PLAYER_A`
- [x] 3.2 Implement `drop(column: int) -> bool`: find lowest empty row, place token, switch player, return `True`; return `False` if column full

## 4. TDD — Shell: Key Bindings and Cell Rendering

- [x] 4.1 Write failing test: pressing key `1` places a token in column 0 (bottom row occupied after press)
- [x] 4.2 Write failing test: after a valid move, status bar shows the other player's name
- [x] 4.3 Write failing test: cell with `owner` set has CSS class `player-a` or `player-b`
- [x] 4.4 Write failing test: cell with `owner=None` has neither player CSS class
- [x] 4.5 Verify all new shell tests fail (red)

## 5. Shell Implementation: Key Bindings and Cell Rendering

- [x] 5.1 Add `BINDINGS` entries for keys `1`–`7` in `Connect4App`, each calling `action_drop(column)` with the zero-based column index
- [x] 5.2 Implement `action_drop(column: int)`: call `self.state.drop(column)`; if `True`, repaint all `BoardCell` widgets from `state.grid` and update the status bar label
- [x] 5.3 Update `BoardCell` to apply CSS class `player-a` or `player-b` when `owner` is set (remove both classes when `owner` is `None`)
- [x] 5.4 Add CSS rules for `.player-a` and `.player-b` colours in `Connect4App.DEFAULT_CSS`
- [x] 5.5 Initialise `Connect4App` with a `BoardState` instance (`self.state`) using `PLAYER_A` and `PLAYER_B`

## 6. Verify & Polish

- [x] 6.1 Run `pytest --cov` and confirm 100% coverage
- [x] 6.2 Run `ruff check` and `ruff format` — fix any issues
- [x] 6.3 Run `ty check` — fix any type errors
- [x] 6.4 Commit all changes to the `feature/add-moves` branch
