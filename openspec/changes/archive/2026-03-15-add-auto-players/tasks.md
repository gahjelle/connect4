## 1. Core: Auto-Player Tests (TDD — write first)

- [x] 1.1 Write `tests/test_auto_players.py`: tests for `valid_columns` (empty board, full column, full board)
- [x] 1.2 Write tests for `RandomPlayer`: returns valid column, satisfies `AutoPlayer` Protocol, `default_name`
- [x] 1.3 Write tests for `BlockerPlayer`: blocks opponent one move from winning, falls back to random when no threat, satisfies `AutoPlayer` Protocol, `default_name`
- [x] 1.4 Write tests for `PLAYER_TYPES` registry: contains correct keys, `"Human"` maps to `None`, others map to correct classes

## 2. Core: Auto-Player Implementation

- [x] 2.1 Create `src/connect4/core/auto_players.py` with `AutoPlayer` Protocol (`@runtime_checkable`, `default_name: str`, `choose_column`)
- [x] 2.2 Implement `valid_columns(state: BoardState) -> list[int]`
- [x] 2.3 Implement `RandomPlayer` with `default_name = "Computer (Random)"` and `choose_column` using `random.choice`
- [x] 2.4 Implement `BlockerPlayer` with `default_name = "Computer (Blocker)"` and `choose_column` with speculative grid copy (no `state.drop()` mutation)
- [x] 2.5 Add `PLAYER_TYPES: dict[str, type[AutoPlayer] | None]` registry
- [x] 2.6 Run `uv run pytest tests/test_auto_players.py --cov=connect4.core.auto_players` — all tests pass, 100% coverage

## 3. Shell: Name-Entry Screen Tests (TDD — write first)

- [x] 3.1 Write test: name-entry screen has two `Select` widgets
- [x] 3.2 Write test: both selects default to `"Human"`
- [x] 3.3 Write test: selecting an auto-player type auto-fills the name input with `default_name` when name is still default
- [x] 3.4 Write test: manually edited name is preserved when type changes

## 4. Shell: Name-Entry Screen Implementation

- [x] 4.1 Add `Select` import to `app.py`; add `AutoPlayer`, `PLAYER_TYPES` import from `connect4.core.auto_players`
- [x] 4.2 Widen `NameEntryScreen` generic to `Screen[tuple[str, type[AutoPlayer] | None, str, type[AutoPlayer] | None]]`
- [x] 4.3 Add two `Select` widgets (ids `select-a`, `select-b`) to `NameEntryScreen.compose`, populated from `PLAYER_TYPES`
- [x] 4.4 Add `on_select_changed` to `NameEntryScreen` to auto-fill name when type changes (only if name is still the current default)
- [x] 4.5 Update `_confirm` to read both `Select` values and dismiss the 4-tuple
- [x] 4.6 Update `Connect4App.__init__` to add `_auto_player_a: AutoPlayer | None`, `_auto_player_b: AutoPlayer | None`, `_auto_move_pending: bool`
- [x] 4.7 Update `_receive_names` callback in `on_mount` to unpack the 4-tuple and instantiate auto-player classes
- [x] 4.8 Run shell name-entry tests — all pass

## 5. Shell: Auto-Player Triggering Tests (TDD — write first)

- [x] 5.1 Write test: auto-player fires after human move (player B set to `RandomPlayer`, press column key, `await pilot.pause(1.0)`, assert second token placed)
- [x] 5.2 Write test: human key press during pending auto-move is ignored (`_auto_move_pending` guard)
- [x] 5.3 Write test: computer-vs-computer runs to completion (both `RandomPlayer`, game reaches win or draw)
- [x] 5.4 Write test: new game preserves auto-player config and auto-player A fires on new game

## 6. Shell: Auto-Player Triggering Implementation

- [x] 6.1 Add `_maybe_schedule_auto_move` helper to `Connect4App` that checks `_auto_move_pending` and schedules `set_timer(0.5, ...)` if next player is auto
- [x] 6.2 Call `_maybe_schedule_auto_move` at the tail of the non-terminal branch in `action_drop` (after status bar update)
- [x] 6.3 Add `_auto_move_pending` guard at the start of `action_drop` (return early when pending and move is human-initiated)
- [x] 6.4 Update `action_new_game`: reset `_auto_move_pending = False`, then call `_maybe_schedule_auto_move` (for auto player A)
- [x] 6.5 Run all shell auto-player tests — all pass

## 7. Snapshots and Full Suite

- [x] 7.1 Regenerate snapshots: `uv run pytest --snapshot-update`
- [x] 7.2 Copy `.raw` files to preview: `for f in tests/__snapshots__/**/*.raw; do cp "$f" "tests/__snapshots-preview__/$(basename "${f%.raw}.svg")"; done`
- [x] 7.3 Run full suite: `uv run pytest --cov` — all pass, 100% coverage

## 8. Code Quality

- [x] 8.1 Run `uv run ruff check src tests` and fix any issues
- [x] 8.2 Run `uv run ruff format src tests`
- [x] 8.3 Run `uv run ty check src` and fix any type errors
