## 1. Tests: BoardState (TDD first)

- [x] 1.1 Rewrite `tests/core/test_board.py` — update all `drop()` call-sites to use the new `BoardState | None` return value; assert immutability (assignment raises `FrozenInstanceError`); add tests for `from_grid()` factory
- [x] 1.2 Confirm new tests fail (`uv run pytest tests/core/test_board.py`)

## 2. Core: Freeze BoardState and rewrite drop()

- [x] 2.1 Add `@dataclass(frozen=True)` to `BoardState` in `src/connect4/core/board.py`
- [x] 2.2 Add `from_grid(cls, grid, current_player, last_move)` classmethod to `BoardState`
- [x] 2.3 Rewrite `BoardState.drop(column)` to return `BoardState | None` — use `self.from_grid(self.grid | {(row, column): self.current_player}, next_player, column)` on success, `None` on full column
- [x] 2.4 Confirm `tests/core/test_board.py` now passes (`uv run pytest tests/core/test_board.py`)

## 3. Tests: Auto-players (TDD first)

- [x] 3.1 Update `tests/core/test_auto_players.py` — update all `drop()` call-sites to chain new states (`state = state.drop(col)`)
- [x] 3.2 Confirm updated auto-player tests fail or need fixing (`uv run pytest tests/core/test_auto_players.py`)

## 4. Core: Simplify auto-player helpers

- [x] 4.1 Rewrite `would_win()` in `src/connect4/core/auto_players/protocol.py` to use `BoardState.drop()` instead of a manual `grid.copy()`
- [x] 4.2 Delete `_drop_copy()` from `src/connect4/core/auto_players/minimax_player.py`
- [x] 4.3 Update `_minimax()` in `minimax_player.py` to accept and pass `BoardState` (or use `BoardState.drop()`) instead of `Grid`
- [x] 4.4 Update `MinimaxPlayer.choose_column()` accordingly
- [x] 4.5 Confirm auto-player tests pass (`uv run pytest tests/core/test_auto_players.py`)

## 5. Shell: Update app call-sites

- [x] 5.1 Update `drop()` call-site in `src/connect4/app/main.py` to handle `BoardState | None` return (e.g. `if (new_state := self.state.drop(column)) is None: return; self.state = new_state`)
- [x] 5.2 Confirm app tests pass (`uv run pytest tests/app/`)

## 6. Full test suite

- [x] 6.1 Run full suite with coverage: `uv run pytest --cov`
- [x] 6.2 Confirm 100% coverage (add `# pragma: no cover` with justification for any intentional gaps)

## 7. Code Quality

- [x] 7.1 Run `uv run ruff check --fix` and resolve any remaining issues
- [x] 7.2 Run `uv run ruff format`
- [x] 7.3 Run `uv run ty check` and resolve all type errors
