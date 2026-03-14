## Why

The app currently shows an empty board with no interactivity. This change adds the core gameplay loop: players take turns dropping tokens into columns, the board renders the placed tokens, and the status bar tracks whose turn it is.

## What Changes

- Introduce a pure-core `BoardState` that tracks which cells are occupied and by whom
- Implement gravity: a dropped token falls to the lowest unoccupied row in the chosen column
- Bind keys `1`–`7` to drop the current player's token into the corresponding column
- Render placed tokens with a distinct visual per player (different colour or symbol)
- Switch the active player after each valid move and update the status bar

## Capabilities

### New Capabilities

- `board-state`: Pure core — the game board grid, dropping tokens with gravity, and tracking the current player

### Modified Capabilities

- `tui-app`: Board cells now render player tokens (coloured by owner); key bindings 1–7 trigger moves; status bar updates reactively on each turn switch

## Impact

- New module `src/connect4/core/board.py`
- `src/connect4/app.py` updated: `BoardCell` gains owner-aware rendering, `Connect4App` gains key bindings and reactive player state
- No new runtime dependencies
- Existing tests for board dimensions and initial status bar remain valid
