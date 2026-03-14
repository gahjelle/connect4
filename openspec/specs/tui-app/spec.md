# TUI App

## Purpose

The terminal user interface for Connect 4, built with Textual. Provides the full-screen game board, status bar, and user input handling.

## Requirements

### Requirement: App launches and displays main window
The system SHALL launch a full-screen Textual TUI application when invoked via `python -m connect4` or the `connect4` console script.

#### Scenario: App starts successfully
- **WHEN** the user runs `connect4` (or `python -m connect4`)
- **THEN** the terminal displays the Connect 4 TUI with the board and status bar visible

### Requirement: Board displays 7 columns and 6 rows of cells
The app SHALL render a Connect 4 board with exactly 7 columns and 6 rows. Each cell SHALL be displayed as a circular symbol. All cells start empty (no player colour).

#### Scenario: Board has correct dimensions
- **WHEN** the app is running
- **THEN** the board widget contains exactly 42 cells arranged in 7 columns and 6 rows

#### Scenario: All cells start empty
- **WHEN** the app first launches
- **THEN** every cell displays the empty state (no player colour applied)

### Requirement: Keys 1–7 drop a token into the corresponding column
The app SHALL bind keys `1` through `7` to drop the current player's token into columns 0 through 6 respectively. If the column is full the key press SHALL be silently ignored. If the game has already been won, all column key presses SHALL be silently ignored.

#### Scenario: Valid move places a token
- **WHEN** the user presses key `1` and column 0 has at least one empty cell and no winner exists
- **THEN** the current player's token appears in the lowest empty row of column 0

#### Scenario: Full column key press is ignored
- **WHEN** the user presses a column key for a column that is full
- **THEN** the board does not change and it remains the same player's turn

#### Scenario: Key press after game won is ignored
- **WHEN** a winner has been announced and the user presses any column key
- **THEN** the board does not change and the status bar continues to show the winner message

### Requirement: Board cells render the owning player's colour
Each `BoardCell` SHALL display a visual distinction when owned by a player. Empty cells SHALL use a neutral colour; Player A cells SHALL use red and Player B cells SHALL use light-blue. Colour definitions SHALL reside in the external CSS file `connect4.tcss`, not in inline Python strings.

#### Scenario: Empty cell has neutral appearance
- **WHEN** a cell has no owner
- **THEN** the cell does not carry a player CSS class

#### Scenario: Player A cell shows red
- **WHEN** a cell is owned by Player A
- **THEN** the cell carries the CSS class `player-a`, which applies a red foreground color

#### Scenario: Player B cell shows light-blue
- **WHEN** a cell is owned by Player B
- **THEN** the cell carries the CSS class `player-b`, which applies a light-blue foreground color

### Requirement: Status bar shows current player
The app SHALL display a status bar indicating whose turn it is. On launch the status bar SHALL show "Player A". The status bar SHALL update after every valid move to reflect the new current player. When a player wins, the status bar SHALL display "<Player Name> wins!" and SHALL NOT update further.

#### Scenario: Initial status shows Player A
- **WHEN** the app launches
- **THEN** the status bar contains the text "Player A"

#### Scenario: Status bar updates after a move
- **WHEN** the current player makes a valid move and the game is not yet won
- **THEN** the status bar switches to show the other player's name

#### Scenario: Status bar shows winner after a winning move
- **WHEN** the current player's move completes four in a row
- **THEN** the status bar displays "<Player Name> wins!"

### Requirement: App styles are defined in an external CSS file
All Textual CSS rules for the app SHALL be stored in `src/connect4/connect4.tcss`. The Python source files SHALL NOT contain `DEFAULT_CSS` strings with style rules.

#### Scenario: No inline DEFAULT_CSS in app source
- **WHEN** reading `app.py`
- **THEN** no `DEFAULT_CSS` class attribute with style content is present on `Connect4App`, `Board`, or `BoardCell`

### Requirement: Board is centered horizontally on screen
The board (including column labels) SHALL be centered horizontally within the terminal window at all supported terminal widths.

#### Scenario: Board appears in horizontal center
- **WHEN** the app is running in a terminal wider than the board
- **THEN** the board widget is horizontally centered on screen

### Requirement: Board cells are wider than the minimum
Each board cell SHALL have a width of at least 7 characters to make the disk token visually larger than the default single-character rendering.

#### Scenario: Cell width is at least 7
- **WHEN** the app is running
- **THEN** each `BoardCell` renders with a width of 7 or more characters

### Requirement: User can quit the app
The user SHALL be able to quit the application by pressing `q`. The app SHALL also exit on `Ctrl+C`.

#### Scenario: Quit with q key
- **WHEN** the user presses the `q` key
- **THEN** the application exits cleanly

#### Scenario: Quit with Ctrl+C
- **WHEN** the user presses `Ctrl+C`
- **THEN** the application exits cleanly
