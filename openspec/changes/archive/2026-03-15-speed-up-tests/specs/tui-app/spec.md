## MODIFIED Requirements

### Requirement: Auto-player fires automatically after each move
When the current player's turn belongs to an auto-player, the app SHALL automatically call `choose_column` on that auto-player and execute the resulting move. The move SHALL be delayed by `auto_move_delay` seconds (an instance attribute on `ConnectFourApp`, defaulting to `0.5`) after the preceding move completes, so the board update is visible before the auto-player responds. Only one auto-player move SHALL be scheduled at a time.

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
`ConnectFourApp` SHALL expose a class-level attribute `auto_move_delay: float` with a default value of `0.5`. The attribute SHALL be used wherever the app schedules an auto-player move, so that tests (or other callers) can override it to a shorter value without changing production behaviour.

#### Scenario: Default delay is 0.5 seconds
- **WHEN** `ConnectFourApp` is instantiated without overriding `auto_move_delay`
- **THEN** `auto_move_delay` equals `0.5`

#### Scenario: Delay can be overridden for testing
- **WHEN** a subclass or instance sets `auto_move_delay = 0.01`
- **THEN** auto-player moves are scheduled with a 0.01 second delay

### Requirement: New game preserves auto-player configuration
When a new game is started, the auto-player assignments configured at session start SHALL be preserved. If player A is an auto-player, the app SHALL automatically schedule their first move after the board resets, using the current `auto_move_delay`.

#### Scenario: Auto-player still active after new game
- **WHEN** the user starts a new game and a player is configured as an auto-player
- **THEN** that player continues to move automatically in the new game

#### Scenario: Auto-player A fires first move after new game
- **WHEN** player A is an auto-player and the user starts a new game
- **THEN** player A's first move fires automatically after approximately `auto_move_delay` seconds
