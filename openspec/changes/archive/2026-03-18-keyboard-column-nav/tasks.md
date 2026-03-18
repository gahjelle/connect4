## 1. Tests — column cursor state

- [x] 1.1 Write a failing test: cursor defaults to column 3 on app start
- [x] 1.2 Write a failing test: ← moves cursor left (mid-board)
- [x] 1.3 Write a failing test: ← wraps from column 0 to column 6
- [x] 1.4 Write a failing test: → moves cursor right (mid-board)
- [x] 1.5 Write a failing test: → wraps from column 6 to column 0
- [x] 1.6 Write a failing test: ← is ignored when game is over
- [x] 1.7 Write a failing test: → is ignored when game is over

## 2. Tests — Enter to drop

- [x] 2.1 Write a failing test: Enter drops into the cursor column
- [x] 2.2 Write a failing test: Enter is ignored when cursor column is full
- [x] 2.3 Write a failing test: Enter is ignored when game is over

## 3. Tests — number key syncs cursor

- [x] 3.1 Write a failing test: successful number key press updates cursor to that column
- [x] 3.2 Write a failing test: ignored number key press (full column) does not move cursor

## 4. Tests — cursor resets on new game

- [x] 4.1 Write a failing test: cursor resets to column 3 after pressing `n`

## 5. Implementation — app state and actions

- [x] 5.1 Add `_cursor_col: int = 3` attribute to `Connect4App`
- [x] 5.2 Add `action_move_cursor_left()` method with wrap-around and guards
- [x] 5.3 Add `action_move_cursor_right()` method with wrap-around and guards
- [x] 5.4 Add `action_drop_cursor()` method that calls `action_drop(self._cursor_col)`
- [x] 5.5 Register `left`, `right`, and `enter` in `Connect4App.BINDINGS`
- [x] 5.6 Update `action_drop()` to set `self._cursor_col = column` on a successful drop
- [x] 5.7 Reset `self._cursor_col = 3` in `action_new_game()`

## 6. Implementation — cursor highlight

- [x] 6.1 Add `_update_cursor_highlight()` helper to `Connect4App` (mirrors `_update_last_played_highlight`)
- [x] 6.2 Call `_update_cursor_highlight()` from `action_move_cursor_left/right`, `action_drop()`, and `action_new_game()`
- [x] 6.3 Add `.cursor-col` CSS rule to `connect4.tcss`

## 7. Snapshot tests

- [x] 7.1 Run `uv run pytest --snapshot-update` to regenerate SVG baselines
- [x] 7.2 Copy updated `.raw` files to `tests/__snapshots-preview__/` as `.svg`
- [x] 7.3 Run full test suite to confirm only expected snapshot tests changed

## 8. Verification

- [x] 8.1 Run `uv run pytest --cov` and confirm 100% coverage (add `# pragma: no cover` with justification where needed)
- [x] 8.2 Run `uv run ruff check` and `uv run ruff format --check` — fix any issues
- [x] 8.3 Run `uv run ty check` — fix any type errors
