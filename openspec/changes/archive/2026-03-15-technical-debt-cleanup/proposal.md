## Why

The codebase has accumulated technical debt: board dimensions are duplicated and hardcoded in multiple places, type annotations are inconsistently applied, and several methods contain avoidable logic duplication. Addressing these now reduces friction for future development and improves long-term maintainability.

## What Changes

- **Board dimensions unified**: `ROWS` and `COLUMNS` constants are defined once in `connect4.core.board` and imported everywhere else — removing duplicates from `connect4.app.widgets.Board` and any magic numbers in `connect4.app.main` and `connect4.core.game_logic`
- **`Grid` type alias introduced**: Replace the verbose `list[list[Player | None]]` annotation with a `type Grid = list[list[Player | None]]` alias defined in `connect4.core.board`
- **Unnecessary type hints removed**: Drop explicit type annotations on `PLAYER_A` and `PLAYER_B` in `connect4.core.players` where the type is obvious from the initialiser
- **`action_drop` early return**: Invert the guard in `Connect4App.action_drop` so the failure path returns early instead of wrapping the success path in a deep `if` block
- **`on_select_changed` deduplication**: Extract shared logic in `NameEntryScreen.on_select_changed` into a helper so the two player branches don't repeat themselves
- **`PlayerInfo` dataclass**: Replace the opaque `tuple[str, type[AutoPlayer] | None, str, type[AutoPlayer] | None]` passed from `NameEntryScreen` to `Connect4App.on_mount` with a typed `PlayerInfo` dataclass carrying `name` and `auto_type` fields
- **`default_factory` lambda removed**: `BoardState.current_player` uses `field(default=PLAYER_A)` instead of an unnecessary `lambda`
- **Player name lookup helper**: Extract the repeated `_player_a_name if player == PLAYER_A else _player_b_name` conditional in `Connect4App` into a small helper method

## Capabilities

### New Capabilities

- `player-info`: Typed dataclass `PlayerInfo` carrying player setup information (name and auto-player type) passed between screens and the main app

### Modified Capabilities

- `board-state`: `Grid` type alias added; `ROWS`/`COLUMNS` remain the source of truth but the alias becomes part of the public interface
- `column-labels`: Widget now reads column count from `ROWS`/`COLUMNS` constants rather than hardcoding `range(1, 8)`

## Impact

- `src/connect4/core/board.py` — add `Grid` type alias; confirm `ROWS`/`COLUMNS` are the sole definition
- `src/connect4/core/players.py` — remove redundant type annotations
- `src/connect4/core/game_logic.py` — remove `rows`/`cols` parameters from `_run_of_four`; import from `board`
- `src/connect4/app/widgets.py` — remove duplicate `ROWS`/`COLUMNS`; fix `ColumnLabels` range
- `src/connect4/app/main.py` — add player-name helper; refactor `action_drop`; use `PlayerInfo`; remove magic numbers
- `src/connect4/app/screens.py` — add `PlayerInfo`; deduplicate `on_select_changed`; use `PlayerInfo` in dismiss
- New file `src/connect4/app/player_info.py` (or inline in `screens.py`) — `PlayerInfo` dataclass
- No external API or dependency changes; no breaking changes to game behaviour
