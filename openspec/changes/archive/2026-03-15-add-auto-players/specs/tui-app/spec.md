## ADDED Requirements

### Requirement: Auto-player fires automatically after each move
When the current player's turn belongs to an auto-player, the app SHALL automatically call `choose_column` on that auto-player and execute the resulting move. The move SHALL be delayed by 0.5 seconds after the preceding move completes, so the board update is visible before the auto-player responds. Only one auto-player move SHALL be scheduled at a time.

#### Scenario: Auto-player moves after human move
- **WHEN** a human player makes a valid move and the next player is an auto-player
- **THEN** after approximately 0.5 seconds the auto-player's token appears on the board

#### Scenario: Auto-player moves after auto-player move (computer vs computer)
- **WHEN** both players are configured as auto-players and a move is made
- **THEN** the game continues automatically until a win or draw is reached

#### Scenario: No double-scheduling during delay window
- **WHEN** an auto-player move is pending and the human presses a column key
- **THEN** the key press is ignored and only the scheduled auto-player move fires

### Requirement: Auto-player chain stops on game end
When an auto-player move results in a win or draw, no further auto-player moves SHALL be scheduled.

#### Scenario: Chain stops on win
- **WHEN** an auto-player's move creates four-in-a-row
- **THEN** the status bar shows the winner and no further moves are made automatically

#### Scenario: Chain stops on draw
- **WHEN** an auto-player's move fills the last cell with no winner
- **THEN** the status bar shows "Draw!" and no further moves are made automatically

### Requirement: New game preserves auto-player configuration
When a new game is started, the auto-player assignments configured at session start SHALL be preserved. If player A is an auto-player, the app SHALL automatically schedule their first move after the board resets.

#### Scenario: Auto-player still active after new game
- **WHEN** the user starts a new game and a player is configured as an auto-player
- **THEN** that player continues to move automatically in the new game

#### Scenario: Auto-player A fires first move after new game
- **WHEN** player A is an auto-player and the user starts a new game
- **THEN** player A's first move fires automatically after approximately 0.5 seconds
