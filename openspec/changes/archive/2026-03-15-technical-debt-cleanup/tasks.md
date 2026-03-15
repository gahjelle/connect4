## 1. Core — Board Constants and Grid Type Alias

- [x] 1.1 Write tests asserting `Grid` is importable from `connect4.core.board` and equals `list[list[Player | None]]`
- [x] 1.2 Add `type Grid = list[list[Player | None]]` to `connect4.core.board`
- [x] 1.3 Update `BoardState.grid` annotation to use `Grid`
- [x] 1.4 Write a test asserting `BoardState.current_player` defaults to `PLAYER_A` without using a lambda factory (confirm `field(default=PLAYER_A)` works)
- [x] 1.5 Replace `default_factory=lambda: PLAYER_A` with `default=PLAYER_A` in `BoardState`

## 2. Core — Remove Redundant Dimension Parameters from `_run_of_four`

- [x] 2.1 Write tests for `check_winner` that exercise all four directions — ensuring they still pass after refactor
- [x] 2.2 Remove `rows` and `cols` parameters from `_run_of_four`; import `ROWS` and `COLUMNS` from `connect4.core.board` inside `game_logic.py`
- [x] 2.3 Update all call sites of `_run_of_four` within `game_logic.py`

## 3. Core — Remove Unnecessary Type Annotations

- [x] 3.1 Remove explicit `: Player` annotations from `PLAYER_A` and `PLAYER_B` in `connect4.core.players`

## 4. App — Unify Board Dimension Constants

- [x] 4.1 Write tests (or confirm existing tests cover) that `connect4.app.widgets.Board` renders correct row/column counts
- [x] 4.2 Remove `ROWS` and `COLUMNS` class attributes from `connect4.app.widgets.Board`; import from `connect4.core.board` instead
- [x] 4.3 Update `ColumnLabels.compose` to use `range(1, COLUMNS + 1)` from the imported constant instead of the hardcoded `range(1, 8)`
- [x] 4.4 Replace any magic numbers `6` / `7` in `connect4.app.main` with `ROWS` / `COLUMNS` imported from `connect4.core.board`

## 5. App — `PlayerInfo` Dataclass

- [x] 5.1 Write tests for `PlayerInfo`: construction, field access, default `auto_type=None`
- [x] 5.2 Create `src/connect4/app/player_info.py` with `@dataclass PlayerInfo(name: str, auto_type: type[AutoPlayer] | None)`
- [x] 5.3 Update `NameEntryScreen` to build and dismiss `tuple[PlayerInfo, PlayerInfo]` instead of the four-element tuple
- [x] 5.4 Update the `_receive_names` callback inside `Connect4App.on_mount`: keep `| None` to satisfy Textual's type system, replace the defensive `if config is not None` guard with `assert config is not None`, then unpack via field access

## 6. App — Deduplicate `NameEntryScreen.on_select_changed`

- [x] 6.1 Extract a helper method (e.g. `_apply_select_change`) in `NameEntryScreen` that handles the shared player-select logic for a single player slot
- [x] 6.2 Rewrite `on_select_changed` to call the helper for each player branch

## 7. App — `action_drop` Early Return

- [x] 7.1 Invert the `if self.state.drop(column):` guard in `Connect4App.action_drop` to `if not self.state.drop(column): return`; un-indent the remaining body

## 8. App — Player Name Helper

- [x] 8.1 Write a test for `Connect4App._player_name(player)` returning the correct name for each player
- [x] 8.2 Add `_player_name(self, player: Player) -> str` to `Connect4App`
- [x] 8.3 Replace all inline `_player_a_name if player == PLAYER_A else _player_b_name` conditionals in `main.py` with calls to `_player_name`

## 9. Code Quality

- [x] 9.1 Run `uv run ruff check --fix` and `uv run ruff format` and commit any changes
- [x] 9.2 Run `uv run ty check` and resolve all type errors
- [x] 9.3 Run `uv run pytest --cov` and confirm 100% coverage; add `# pragma: no cover` with justification for any intentionally uncovered lines
