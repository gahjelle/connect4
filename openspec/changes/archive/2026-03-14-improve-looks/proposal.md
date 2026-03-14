## Why

The current TUI uses hardcoded inline styles, making the visual design difficult to maintain and iterate on. The board layout and cell rendering also leave room for improvement in terms of readability and player experience.

## What Changes

- Extract all Textual CSS into a dedicated `.tcss` file, removing inline style strings from Python source
- Center the game board horizontally within the terminal window
- Display column numbers 1–7 above each column as a visual mnemonic for players
- Change player token colors: Player A → red, Player B → light-blue
- Increase token/disk size by using a wider cell rendering (double-width characters or larger cell dimensions), if achievable without excessive complexity

## Capabilities

### New Capabilities

- `column-labels`: A row of column-number labels (1–7) displayed above the board to help players identify which key drops into which column

### Modified Capabilities

- `tui-app`: Visual presentation changes — new player colors, centered board layout, external CSS file, and enlarged disk rendering change how the board is displayed

## Impact

- `src/connect4/app.py`: Remove inline CSS; load external `.tcss` file; add column-label widget
- `src/connect4/connect4.tcss` (new): Receives all extracted and new styles
- Tests for `BoardCell` CSS class assignment remain valid; snapshot tests (if any) will need updating
- No changes to `core/` — pure UI concern
