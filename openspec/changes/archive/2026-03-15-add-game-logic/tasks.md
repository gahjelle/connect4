## 1. Win Detection Core

- [x] 1.1 Write failing tests for `check_winner` covering horizontal, vertical, both diagonal directions, no-win, and opponent-token cases
- [x] 1.2 Create `src/connect4/core/win.py` with `check_winner(grid, player) -> bool`
- [x] 1.3 Confirm all `check_winner` tests pass with 100% coverage on the new module

## 2. TUI Integration

- [x] 2.1 Update `action_drop` in `app.py` to capture the current player before calling `drop()`, then call `check_winner` on the updated grid
- [x] 2.2 When a winner is detected, update the status bar to `"<Player Name> wins!"` and set an internal `_winner` flag
- [x] 2.3 Guard `action_drop` to silently return early when `_winner` is set

## 3. Tests & Snapshots

- [x] 3.1 Write or update Textual pilot tests that verify column keys are ignored after a win
- [x] 3.2 Add a snapshot test for the winner-announced state (status bar shows winner text)
- [x] 3.3 Run `uv run pytest --snapshot-update` to regenerate baselines, then run the full suite to confirm only expected snapshots changed
- [x] 3.4 Run `uv run pytest --cov` and confirm 100% coverage across the project

## 4. Code Quality

- [x] 4.1 Run `uv run ruff check --fix` and `uv run ruff format` — resolve any remaining issues
- [x] 4.2 Run `uv run ty check` — resolve all type errors
