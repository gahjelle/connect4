## 1. Draw Detection (Core)

- [x] 1.1 Write failing tests for `is_draw` in `tests/test_draw.py` covering full board → True, any empty cell → False, empty board → False
- [x] 1.2 Create `src/connect4/core/draw.py` with `is_draw(grid: list[list[Player | None]]) -> bool`
- [x] 1.3 Confirm all draw detection tests pass with 100% coverage of the new module

## 2. Player Names (Shell — Name-Entry Screen)

- [x] 2.1 Write snapshot test for the name-entry screen in the initial state (defaults pre-filled)
- [x] 2.2 Create `NameEntryScreen(Screen)` in `app.py` with two `Input` widgets (defaults "Player A" / "Player B") and a confirm button/binding
- [x] 2.3 Push `NameEntryScreen` at app startup via `on_mount`; receive confirmed names via `pop_screen` result and store on `Connect4App`
- [x] 2.4 Update `compose` to use stored player names in the status bar initial text
- [x] 2.5 Regenerate and commit snapshots for the name-entry screen (`pytest --snapshot-update`)

## 3. New Game Action (Shell)

- [x] 3.1 Write snapshot test verifying mid-game `n` press resets the board to all-empty with the first player's name in the status bar
- [x] 3.2 Add `Binding("n", "new_game", "New Game")` to `Connect4App.BINDINGS`
- [x] 3.3 Implement `action_new_game` that resets `self.state = BoardState()`, clears `self._winner` and `self._is_draw`, re-renders all `BoardCell` widgets, and updates the status bar
- [x] 3.4 Regenerate and commit snapshots for the new-game state

## 4. Draw Detection in Shell

- [x] 4.1 Write snapshot test verifying that filling the board without a winner shows "Draw!" in the status bar
- [x] 4.2 Add `self._is_draw: bool = False` to `Connect4App.__init__`
- [x] 4.3 In `action_drop`, after a successful move with no winner, call `is_draw(self.state.grid)`; if True set `self._is_draw = True` and update the status bar to "Draw!"
- [x] 4.4 Add `self._is_draw` guard alongside `self._winner` guard at the top of `action_drop`
- [x] 4.5 Regenerate and commit snapshots for draw state

## 5. Code Quality

- [x] 5.1 Run `uv run ruff check --fix` and `uv run ruff format`; resolve any issues
- [x] 5.2 Run `uv run ty check`; resolve any type errors
- [x] 5.3 Run `uv run pytest --cov` and confirm 100% coverage; add `# pragma: no cover` with justification for any intentionally excluded lines
