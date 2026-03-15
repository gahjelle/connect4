## MODIFIED Requirements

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
When a new game is started, the auto-player assignments configured at session start SHALL be preserved. If player A is an auto-player, the app SHALL automatically schedule their first move after the board resets, using the current `auto_move_delay`.

#### Scenario: Auto-player still active after new game
- **WHEN** the user starts a new game and a player is configured as an auto-player
- **THEN** that player continues to move automatically in the new game

#### Scenario: Auto-player A fires first move after new game
- **WHEN** player A is an auto-player and the user starts a new game
- **THEN** player A's first move fires automatically after approximately `auto_move_delay` seconds

### Requirement: Status bar shows draw message when the board is full with no winner
After a move that fills the last empty cell without creating a winning four-in-a-row, the app SHALL display "Draw!" in the status bar. Column key presses SHALL be silently ignored in this state, the same as after a win.

#### Scenario: Column keys are ignored after a draw
- **WHEN** a draw has been announced and the user presses any column key
- **THEN** the board does not change and the status bar continues to show "Draw!"
