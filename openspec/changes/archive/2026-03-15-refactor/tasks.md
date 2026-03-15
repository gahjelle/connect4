## 1. Merge win.py and draw.py into game_logic.py

- [x] 1.1 Create `src/connect4/core/game_logic.py` containing `check_winner` (from `win.py`) and `is_draw` (from `draw.py`)
- [x] 1.2 Update all internal imports of `connect4.core.win` and `connect4.core.draw` to use `connect4.core.game_logic`
- [x] 1.3 Delete `src/connect4/core/win.py` and `src/connect4/core/draw.py`

## 2. Split auto_players.py into a package

- [x] 2.1 Create `src/connect4/core/auto_players/` directory
- [x] 2.2 Create `src/connect4/core/auto_players/protocol.py` with `AutoPlayer` protocol, `valid_columns`, `opponent`, and `would_win` (no leading underscore)
- [x] 2.3 Create `src/connect4/core/auto_players/random_player.py` with `RandomPlayer`
- [x] 2.4 Create `src/connect4/core/auto_players/blocker_player.py` with `BlockerPlayer`
- [x] 2.5 Create `src/connect4/core/auto_players/mirror_player.py` with `MirrorPlayer`
- [x] 2.6 Create `src/connect4/core/auto_players/__init__.py` re-exporting all public names (`AutoPlayer`, `valid_columns`, `PLAYER_TYPES`, `RandomPlayer`, `BlockerPlayer`, `MirrorPlayer`) and defining `PLAYER_TYPES`
- [x] 2.7 Delete `src/connect4/core/auto_players.py`

## 3. Split app.py into an app package

- [x] 3.1 Create `src/connect4/app/` directory
- [x] 3.2 Create `src/connect4/app/widgets.py` with `BoardCell`, `Board`, and `ColumnLabels`
- [x] 3.3 Create `src/connect4/app/screens.py` with `NameEntryScreen`
- [x] 3.4 Create `src/connect4/app/main.py` with `Connect4App`
- [x] 3.5 Move `src/connect4/connect4.tcss` to `src/connect4/app/connect4.tcss`
- [x] 3.6 Create `src/connect4/app/__init__.py` re-exporting `Connect4App`
- [x] 3.7 Update `src/connect4/__main__.py` import to use `connect4.app`
- [x] 3.8 Delete `src/connect4/app.py`

## 4. Reorganise tests to mirror source tree

- [x] 4.1 Create `tests/core/` and `tests/app/` directories, each with an empty `__init__.py`
- [x] 4.2 Move `tests/test_board.py` → `tests/core/test_board.py`
- [x] 4.3 Move `tests/test_players.py` → `tests/core/test_players.py`
- [x] 4.4 Merge `tests/test_win.py` and `tests/test_draw.py` into `tests/core/test_game_logic.py`, updating imports to `connect4.core.game_logic`
- [x] 4.5 Move `tests/test_auto_players.py` → `tests/core/test_auto_players.py`
- [x] 4.6 Move `tests/test_widgets.py` → `tests/app/test_widgets.py`
- [x] 4.7 Move `tests/test_game_flow.py` → `tests/app/test_game_flow.py`
- [x] 4.8 Move `tests/test_win_draw.py` → `tests/app/test_win_draw.py`
- [x] 4.9 Move `tests/test_tui_auto_players.py` → `tests/app/test_tui_auto_players.py`
- [x] 4.10 Move `tests/test_snapshots.py` → `tests/app/test_snapshots.py`
- [x] 4.11 Move `tests/__snapshots__/` → `tests/app/__snapshots__/` and `tests/__snapshots-preview__/` → `tests/app/__snapshots-preview__/`
- [x] 4.12 Update snapshot path configuration in `pyproject.toml` if needed

## 5. Verify and regenerate snapshots

- [x] 5.1 Run `uv run pytest --snapshot-update` to regenerate snapshot baselines
- [x] 5.2 Copy `.raw` snapshot files to preview directory: `for f in tests/app/__snapshots__/**/*.raw; do cp "$f" "tests/app/__snapshots-preview__/$(basename "${f%.raw}.svg")"; done`
- [x] 5.3 Run `uv run pytest` and confirm the full suite passes with 100% coverage

## 6. Code quality

- [x] 6.1 Run `uv run ruff check` and fix any issues
- [x] 6.2 Run `uv run ruff format` and apply formatting
- [x] 6.3 Run `uv run ty check` and resolve any type errors
