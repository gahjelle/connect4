## MODIFIED Requirements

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

### Requirement: New game preserves auto-player configuration
When a new game is started, the auto-player assignments configured at session start SHALL be preserved. The app SHALL automatically schedule the first move after the board resets if the start player for the new game is an auto-player, using the current `auto_move_delay`.

#### Scenario: Auto-player still active after new game
- **WHEN** the user starts a new game and a player is configured as an auto-player
- **THEN** that player continues to move automatically in the new game

#### Scenario: Auto-player fires first move after new game when they are the start player
- **WHEN** the start player for the new game is an auto-player
- **THEN** that player's first move fires automatically after approximately `auto_move_delay` seconds
