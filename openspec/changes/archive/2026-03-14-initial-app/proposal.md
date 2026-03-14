## Why

The Connect 4 project needs a starting point: a runnable terminal TUI that displays the game board and tracks whose turn it is, so that subsequent changes have a concrete foundation to build game logic on top of.

## What Changes

- Introduce a Textual-based TUI application entry point
- Render a 7×6 Connect 4 board using circular cell widgets
- Display a status bar showing the active player's name ("Player A" or "Player B")
- Support quitting the application (only user action for now)

## Capabilities

### New Capabilities

- `tui-app`: The main Textual application window with board display and player status bar

### Modified Capabilities

<!-- None — this is the initial change -->

## Impact

- Adds `textual` and `rich` as runtime dependencies
- Creates `src/connect4/` package with the TUI app module
- No breaking changes (greenfield)
