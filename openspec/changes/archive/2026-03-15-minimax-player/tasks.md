## 1. Tests (write failing tests first — TDD)

- [ ] 1.1 Add `MinimaxPlayer` tests: `default_name`, protocol compliance, returns valid column
- [ ] 1.2 Add test: `MinimaxPlayer` wins immediately when a winning column is available
- [ ] 1.3 Add test: `MinimaxPlayer` blocks horizontal opponent threat
- [ ] 1.4 Add test: `MinimaxPlayer` blocks vertical opponent threat
- [ ] 1.5 Add test: `MinimaxPlayer` does not mutate `BoardState`
- [ ] 1.6 Update `PLAYER_TYPES` registry tests: five entries, `"Computer (Minimax)"` key, `MinimaxPlayer` value

## 2. Core Implementation

- [ ] 2.1 Create `src/connect4/core/auto_players/minimax_player.py` with `MinimaxPlayer` class skeleton (fails type checks until complete)
- [ ] 2.2 Implement centre-first column ordering constant `_COLUMN_ORDER = [3, 2, 4, 1, 5, 0, 6]`
- [ ] 2.3 Implement `_drop_copy(grid, player, column) -> Grid` helper — deep-copies grid, drops token, returns copy
- [ ] 2.4 Implement `_score_window(window, player) -> int` — evaluates a 4-cell window using the scoring table from the design doc
- [ ] 2.5 Implement `_evaluate(grid, player) -> int` — scans all horizontal, vertical, and diagonal windows plus centre-column bonus
- [ ] 2.6 Implement `_minimax(grid, player, depth, maximising, alpha, beta) -> int` — recursive minimax with alpha-beta pruning; uses `check_winner`, `is_draw`, `_evaluate` for terminal/leaf states
- [ ] 2.7 Implement `MinimaxPlayer.choose_column` — iterates valid columns in `_COLUMN_ORDER`, calls `_minimax` for each, returns column with highest score

## 3. Registry

- [ ] 3.1 Import `MinimaxPlayer` in `src/connect4/core/auto_players/__init__.py`
- [ ] 3.2 Add `MinimaxPlayer.default_name: MinimaxPlayer` entry to `PLAYER_TYPES`

## 4. Code Quality

- [ ] 4.1 Run `uv run ruff check --fix src/ tests/` and resolve any remaining issues
- [ ] 4.2 Run `uv run ruff format src/ tests/`
- [ ] 4.3 Run `uv run ty check` and fix all type errors
- [ ] 4.4 Run `uv run pytest --cov` and confirm 100% coverage (add `# pragma: no cover` with justification for any genuinely untestable lines)
