## 1. Core App State

- [x] 1.1 Add `_game_count: int = 0` attribute to `Connect4App.__init__`
- [x] 1.2 Write a failing test: `_game_count` starts at `0`
- [x] 1.3 Write a failing test: `_game_count` increments by 1 on each `action_new_game` call
- [x] 1.4 Write a failing test: `_game_count` resets to `0` when `_receive_names` is called

## 2. Start Player Derivation

- [x] 2.1 Write a failing test: `action_new_game` creates `BoardState(current_player=PLAYER_B)` when `_game_count` becomes odd
- [x] 2.2 Write a failing test: `action_new_game` creates `BoardState(current_player=PLAYER_A)` when `_game_count` becomes even (second new game)
- [x] 2.3 Update `action_new_game` to increment `_game_count`, derive start player via `% 2`, and pass it to `BoardState(current_player=...)`

## 3. Auto-Player Scheduling

- [x] 3.1 Write a failing test: auto-player fires after new game when Player B is the start player and is configured as an auto-player
- [x] 3.2 Verify `_maybe_schedule_auto_move` already uses `self.state.current_player` (no code change expected — confirm test passes)

## 4. Name Re-entry Reset

- [x] 4.1 Update `_receive_names` to reset `_game_count = 0`
- [x] 4.2 Write a test: after re-entering names, `_game_count` is `0` and Player A starts

## 5. Snapshot Tests

- [x] 5.1 Run `uv run pytest --snapshot-update` to regenerate affected snapshots
- [x] 5.2 Copy updated `.raw` files to `tests/__snapshots-preview__/` as `.svg` files
- [x] 5.3 Run full test suite (`uv run pytest --cov`) and confirm 100% coverage with no regressions
