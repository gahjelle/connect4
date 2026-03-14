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
The app SHALL bind keys `1` through `7` to drop the current player's token into columns 0 through 6 respectively. If the column is full the key press SHALL be silently ignored.

#### Scenario: Valid move places a token
- **WHEN** the user presses key `1` and column 0 has at least one empty cell
- **THEN** the current player's token appears in the lowest empty row of column 0

#### Scenario: Full column key press is ignored
- **WHEN** the user presses a column key for a column that is full
- **THEN** the board does not change and it remains the same player's turn

### Requirement: Board cells render the owning player's colour
Each `BoardCell` SHALL display a visual distinction when owned by a player. Empty cells SHALL use a neutral colour; Player A cells and Player B cells SHALL each use a distinct colour.

#### Scenario: Empty cell has neutral appearance
- **WHEN** a cell has no owner
- **THEN** the cell does not carry a player CSS class

#### Scenario: Owned cell shows player colour
- **WHEN** a cell is owned by a player
- **THEN** the cell carries the corresponding player CSS class (`player-a` or `player-b`)

### Requirement: Status bar shows current player
The app SHALL display a status bar indicating whose turn it is. On launch the status bar SHALL show "Player A". The status bar SHALL update after every valid move to reflect the new current player.

#### Scenario: Initial status shows Player A
- **WHEN** the app launches
- **THEN** the status bar contains the text "Player A"

#### Scenario: Status bar updates after a move
- **WHEN** the current player makes a valid move
- **THEN** the status bar switches to show the other player's name

### Requirement: User can quit the app
The user SHALL be able to quit the application by pressing `q`. The app SHALL also exit on `Ctrl+C`.

#### Scenario: Quit with q key
- **WHEN** the user presses the `q` key
- **THEN** the application exits cleanly

#### Scenario: Quit with Ctrl+C
- **WHEN** the user presses `Ctrl+C`
- **THEN** the application exits cleanly
