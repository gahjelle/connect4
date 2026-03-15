## Why

When playing against another human or a fast auto-player, it can be hard to track which column was just played — especially after the opponent's move. The `BoardState` already records `last_move`, but the TUI does not use this information.

## What Changes

- Add a new `last-column-highlight` TUI capability that visually marks the column of the most recently played token, keeping the board readable between turns.

## Capabilities

### New Capabilities

- `last-column-highlight`: Highlight the column header (or a per-column indicator) of the last-played column in the board UI so players can instantly identify the most recent move.

### Modified Capabilities

- `tui-app`: The board rendering SHALL use `BoardState.last_move` to apply a visual highlight to the last-played column. New game resets the highlight.

## Impact

- `src/connect4/app.py` and `connect4.tcss` — add highlight CSS class and apply it to the correct column after each move.
- No changes to the functional core; `last_move` is already maintained by `BoardState`.
- Snapshot tests will need regeneration as the board's visual output changes.
