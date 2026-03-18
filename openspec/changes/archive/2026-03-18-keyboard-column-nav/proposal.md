## Why

Players who prefer keyboard navigation find the number-key-only input model awkward — arrow keys are a more natural way to browse columns before committing to a drop. Adding ←/→ navigation with Enter-to-confirm brings the controls in line with common TUI game conventions without removing the existing 1–7 shortcuts.

## What Changes

- ← and → arrow keys move a visible column cursor left and right across the board.
- Enter drops the current player's token into the cursor column (same effect as pressing the corresponding number key).
- The cursor wraps: pressing ← on column 0 moves to column 6, and pressing → on column 6 moves to column 0.
- The column labels row shows a visual highlight on the cursor column at all times during a human player's turn.
- The cursor is hidden (or ignored) when it is an auto-player's turn, since the auto-player does not use keyboard input.
- The cursor resets to the centre column (column 3) on new game.
- Existing 1–7 shortcuts continue to work unchanged; pressing a number key also moves the cursor to that column.

## Capabilities

### New Capabilities

- `column-cursor`: Visual cursor indicating the currently selected column, controlled by ← / → arrow keys and updated by number-key presses. Separate from the existing `last-played` highlight.

### Modified Capabilities

- `tui-app`: New requirements for ← / → / Enter key bindings and cursor-column state management.

## Impact

- `src/connect4/app/` — new key handlers (`on_key` or `action_*` bindings) and cursor state on `Connect4App` or `Board`.
- `src/connect4/app/connect4.tcss` — new CSS rule for the cursor highlight on column labels.
- `tests/` — new unit/snapshot tests for cursor movement, Enter-to-drop, and cursor reset.
- No changes to the functional core (`src/connect4/core/`).
