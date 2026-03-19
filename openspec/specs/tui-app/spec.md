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
The app SHALL display a status bar indicating whose turn it is. On launch (after name entry) the status bar SHALL show the first player's name. The status bar SHALL update after every valid move to reflect the new current player. When a player wins, the status bar SHALL display "<Player Name> wins!" and SHALL NOT update further. When the board is full with no winner, the status bar SHALL display "Draw!" and SHALL NOT update further.

#### Scenario: Initial status shows first player
- **WHEN** the name-entry screen is confirmed and the game begins
- **THEN** the status bar contains the first player's name

#### Scenario: Status bar updates after a move
- **WHEN** the current player makes a valid move and the game is not yet won or drawn
- **THEN** the status bar switches to show the other player's name

#### Scenario: Status bar shows winner after a winning move
- **WHEN** the current player's move completes four in a row
- **THEN** the status bar displays "<Player Name> wins!"

### Requirement: Pressing n starts a new game at any time
The app SHALL bind the `n` key to a "new game" action. When pressed — regardless of game state — the board SHALL be reset to its initial empty state, the last-column highlight SHALL be cleared, and the status bar SHALL show the start player's name for the new game (determined by the game counter — see `start-player-alternation`). Player names are not affected.

#### Scenario: New game resets board mid-game
- **WHEN** the user presses `n` during an active game
- **THEN** all cells return to empty and the status bar shows the start player's name for the new game

#### Scenario: New game resets board after a win
- **WHEN** the user presses `n` after a winner has been announced
- **THEN** all cells return to empty and the status bar shows the start player's name for the new game

#### Scenario: New game resets board after a draw
- **WHEN** the user presses `n` after a draw has been announced
- **THEN** all cells return to empty and the status bar shows the start player's name for the new game

#### Scenario: New game clears the last-column highlight
- **WHEN** the user presses `n` after at least one move has been made
- **THEN** no column label carries the `last-played` CSS class

### Requirement: Status bar shows draw message when the board is full with no winner
After a move that fills the last empty cell without creating a winning four-in-a-row, the app SHALL display "Draw!" in the status bar. Column key presses SHALL be silently ignored in this state, the same as after a win.

#### Scenario: Column keys are ignored after a draw
- **WHEN** a draw has been announced and the user presses any column key
- **THEN** the board does not change and the status bar continues to show "Draw!"

### Requirement: App styles are defined in an external CSS file
All Textual CSS rules for the app SHALL be stored in `src/connect4/app/connect4.tcss` (co-located with `Connect4App` inside the `app` package). The Python source files SHALL NOT contain `DEFAULT_CSS` strings with style rules.

#### Scenario: No inline DEFAULT_CSS in app source
- **WHEN** reading the app source files under `src/connect4/app/`
- **THEN** no `DEFAULT_CSS` class attribute with style content is present on `Connect4App`, `Board`, or `BoardCell`

#### Scenario: CSS file exists in app package
- **WHEN** the repository is checked out
- **THEN** `src/connect4/app/connect4.tcss` SHALL exist and contain all style rules for the TUI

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

### Requirement: Auto-player fires automatically after each move
When the current player's turn belongs to an auto-player, the app SHALL automatically call `choose_column` on that auto-player and execute the resulting move. The move SHALL be delayed by `auto_move_delay` seconds (an instance attribute on `Connect4App`, defaulting to `0.5`) after the preceding move completes, so the board update is visible before the auto-player responds. Only one auto-player move SHALL be scheduled at a time.

#### Scenario: Auto-player moves after human move
- **WHEN** a human player makes a valid move and the next player is an auto-player
- **THEN** after approximately `auto_move_delay` seconds the auto-player's token appears on the board

#### Scenario: Auto-player moves after auto-player move (computer vs computer)
- **WHEN** both players are configured as auto-players and a move is made
- **THEN** the game continues automatically until a win or draw is reached

#### Scenario: No double-scheduling during delay window
- **WHEN** an auto-player move is pending and the human presses a column key
- **THEN** the key press is ignored and only the scheduled auto-player move fires

### Requirement: Auto-player delay is configurable per instance
`Connect4App` SHALL expose a class-level attribute `auto_move_delay: float` with a default value of `0.5`. The attribute SHALL be used wherever the app schedules an auto-player move, so that tests (or other callers) can override it to a shorter value without changing production behaviour.

#### Scenario: Default delay is 0.5 seconds
- **WHEN** `Connect4App` is instantiated without overriding `auto_move_delay`
- **THEN** `auto_move_delay` equals `0.5`

#### Scenario: Delay can be overridden for testing
- **WHEN** a subclass or instance sets `auto_move_delay = 0.01`
- **THEN** auto-player moves are scheduled with a 0.01 second delay

### Requirement: Auto-player chain stops on game end
When an auto-player move results in a win or draw, no further auto-player moves SHALL be scheduled.

#### Scenario: Chain stops on win
- **WHEN** an auto-player's move creates four-in-a-row
- **THEN** the status bar shows the winner and no further moves are made automatically

#### Scenario: Chain stops on draw
- **WHEN** an auto-player's move fills the last cell with no winner
- **THEN** the status bar shows "Draw!" and no further moves are made automatically

### Requirement: New game preserves auto-player configuration
When a new game is started, the auto-player assignments configured at session start SHALL be preserved. The app SHALL automatically schedule the first move after the board resets if the start player for the new game is an auto-player, using the current `auto_move_delay`.

#### Scenario: Auto-player still active after new game
- **WHEN** the user starts a new game and a player is configured as an auto-player
- **THEN** that player continues to move automatically in the new game

#### Scenario: Auto-player fires first move after new game when they are the start player
- **WHEN** the start player for the new game is an auto-player
- **THEN** that player's first move fires automatically after approximately `auto_move_delay` seconds

### Requirement: ← / → / Enter key bindings are registered in the app
The app SHALL register `left`, `right`, and `enter` as key bindings alongside the existing `1`–`7`, `n`, and `q` bindings. These bindings SHALL delegate to the column-cursor actions defined in the `column-cursor` capability.

#### Scenario: Left arrow is bound
- **WHEN** the app is running and the user presses ←
- **THEN** the column cursor moves left (or wraps) as defined in the column-cursor spec

#### Scenario: Right arrow is bound
- **WHEN** the app is running and the user presses →
- **THEN** the column cursor moves right (or wraps) as defined in the column-cursor spec

#### Scenario: Enter is bound
- **WHEN** the app is running and the user presses Enter
- **THEN** a token is dropped into the cursor column as defined in the column-cursor spec
