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

### Requirement: Status bar shows current player
The app SHALL display a status bar indicating whose turn it is. On launch the status bar SHALL show "Player A".

#### Scenario: Initial status shows Player A
- **WHEN** the app launches
- **THEN** the status bar contains the text "Player A"

### Requirement: User can quit the app
The user SHALL be able to quit the application by pressing `q`. The app SHALL also exit on `Ctrl+C`.

#### Scenario: Quit with q key
- **WHEN** the user presses the `q` key
- **THEN** the application exits cleanly

#### Scenario: Quit with Ctrl+C
- **WHEN** the user presses `Ctrl+C`
- **THEN** the application exits cleanly
