## Why

When a player wins, the status bar announces the winner but the four winning tokens are not visually distinguished from the rest of the board. Highlighting the winning cells makes the outcome immediately obvious and gives the game a satisfying conclusion.

## What Changes

- Add a pure function to `game-logic` that locates the four cells forming a win, returning their positions rather than just a boolean.
- When a win is detected, apply a CSS highlight class to the four winning `BoardCell` widgets.
- Clear the highlight on new game.

## Capabilities

### New Capabilities

- `win-highlight`: Visual CSS highlight applied to the four winning `BoardCell` widgets when a player wins. Cleared when a new game starts.

### Modified Capabilities

- `game-logic`: Add a `find_winning_cells` function that returns the `CellPosition` list of the four winning cells for a player, or `None` if no win exists. This extends the module without changing the existing `check_winner` or `is_draw` signatures.

## Impact

- `src/connect4/core/game_logic.py` — new `find_winning_cells` function
- `src/connect4/app/` — board widget passes winning cells to `BoardCell` when a win is detected; CSS adds a `.winner` rule
- Tests for `find_winning_cells` in `tests/core/`; snapshot tests updated to reflect new visual state
