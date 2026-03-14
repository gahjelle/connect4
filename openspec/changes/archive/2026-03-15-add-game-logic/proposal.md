## Why

The game currently allows players to drop tokens and switches turns, but never detects a winner — the game goes on forever with no outcome. Adding win detection completes the core gameplay loop and makes the game actually playable.

## What Changes

- Introduce a win-detection function in the functional core that checks for four consecutive tokens (horizontal, vertical, diagonal) belonging to the same player
- After each token is dropped, evaluate the board and transition to a "game over" state when a winner is found
- Display the winner announcement in the TUI status bar

## Capabilities

### New Capabilities

- `win-detection`: Pure function that checks whether a given player has four in a row on the current board (horizontal, vertical, and both diagonals)

### Modified Capabilities

- `tui-app`: The app must react to a win condition — show the winner and stop accepting moves

## Impact

- New module or function in `src/connect4/core/` (win detection logic)
- Changes to `src/connect4/app.py` (handle win state, update status bar)
- New unit tests for win detection in `tests/`
- Updated TUI snapshot tests for the winner-announced state
