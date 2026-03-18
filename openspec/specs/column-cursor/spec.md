# Column Cursor

## Purpose

Provides keyboard-driven column selection via a visible cursor. The cursor highlights the currently selected column and allows the player to navigate with ← / → and drop a token with Enter.

## Requirements

### Requirement: A column cursor highlights the currently selected column
The app SHALL maintain a cursor column index (0–6) and apply the CSS class `cursor-col` to the corresponding label in `ColumnLabels`. All other labels SHALL NOT carry the `cursor-col` class. The cursor SHALL default to column 3 (the centre column) at app start and on every new game.

#### Scenario: Centre column is highlighted on launch
- **WHEN** the game starts and the first player is human
- **THEN** column label 4 (index 3) carries the CSS class `cursor-col` and no other label does

#### Scenario: Centre column is highlighted after new game
- **WHEN** the user starts a new game
- **THEN** column label 4 (index 3) carries the CSS class `cursor-col` and no other label does

### Requirement: ← moves the cursor one column to the left with wrap-around
Pressing the left arrow key SHALL decrement the cursor column by 1. If the cursor is already at column 0 it SHALL wrap to column 6. The cursor move SHALL be ignored when it is an auto-player's turn or the game is over.

#### Scenario: Cursor moves left from a mid-board column
- **WHEN** the cursor is on column 3 and the user presses ←
- **THEN** the cursor moves to column 2 and column label 3 carries `cursor-col`

#### Scenario: Cursor wraps from column 0 to column 6
- **WHEN** the cursor is on column 0 and the user presses ←
- **THEN** the cursor moves to column 6 and column label 7 carries `cursor-col`

#### Scenario: ← is ignored when auto-player is active
- **WHEN** it is the auto-player's turn and the user presses ←
- **THEN** the cursor does not move

#### Scenario: ← is ignored when game is over
- **WHEN** the game has ended (win or draw) and the user presses ←
- **THEN** the cursor does not move

### Requirement: → moves the cursor one column to the right with wrap-around
Pressing the right arrow key SHALL increment the cursor column by 1. If the cursor is already at column 6 it SHALL wrap to column 0. The cursor move SHALL be ignored when it is an auto-player's turn or the game is over.

#### Scenario: Cursor moves right from a mid-board column
- **WHEN** the cursor is on column 3 and the user presses →
- **THEN** the cursor moves to column 4 and column label 5 carries `cursor-col`

#### Scenario: Cursor wraps from column 6 to column 0
- **WHEN** the cursor is on column 6 and the user presses →
- **THEN** the cursor moves to column 0 and column label 1 carries `cursor-col`

#### Scenario: → is ignored when auto-player is active
- **WHEN** it is the auto-player's turn and the user presses →
- **THEN** the cursor does not move

#### Scenario: → is ignored when game is over
- **WHEN** the game has ended (win or draw) and the user presses →
- **THEN** the cursor does not move

### Requirement: Enter drops a token into the cursor column
Pressing Enter SHALL drop the current player's token into the cursor column. The behaviour SHALL be identical to pressing the number key corresponding to that column. Enter SHALL be silently ignored if the cursor column is full, if it is an auto-player's turn, or if the game is over.

#### Scenario: Enter drops into the cursor column
- **WHEN** the cursor is on column 2 and the user presses Enter
- **THEN** the current player's token appears in the lowest empty row of column 2

#### Scenario: Enter is ignored when cursor column is full
- **WHEN** the cursor column is full and the user presses Enter
- **THEN** the board does not change and it remains the same player's turn

#### Scenario: Enter is ignored when game is over
- **WHEN** the game has ended and the user presses Enter
- **THEN** the board does not change

#### Scenario: Enter is ignored when auto-player is active
- **WHEN** it is the auto-player's turn and the user presses Enter
- **THEN** the board does not change

### Requirement: Number key press moves the cursor to the selected column
When a player presses a number key `1`–`7` to drop a token, the cursor SHALL update to reflect that column. If the drop is ignored (full column, game over, auto-player turn), the cursor SHALL NOT move.

#### Scenario: Successful number key drop updates cursor
- **WHEN** the cursor is on column 0 and the user presses `4` (column 3) successfully
- **THEN** after the drop the cursor is on column 3

#### Scenario: Ignored number key press does not move cursor
- **WHEN** the user presses a number key for a full column
- **THEN** the cursor does not change

### Requirement: Cursor column label shows bracket notation
The column label at the cursor position SHALL display `< N >` (where N is the 1-based column number) instead of the plain digit. All other labels SHALL display the plain digit. No CSS background class is used for the cursor.

#### Scenario: Cursor label shows bracket notation
- **WHEN** the cursor is on column index C
- **THEN** the label at position C displays `< N >` where N = C + 1, and all other labels display their plain digit
