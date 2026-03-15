## MODIFIED Requirements

### Requirement: Pressing n starts a new game at any time
The app SHALL bind the `n` key to a "new game" action. When pressed — regardless of game state — the board SHALL be reset to its initial empty state, the last-column highlight SHALL be cleared, and the status bar SHALL show the first player's name. Player names are not affected.

#### Scenario: New game resets board mid-game
- **WHEN** the user presses `n` during an active game
- **THEN** all cells return to empty and the status bar shows the first player's name

#### Scenario: New game resets board after a win
- **WHEN** the user presses `n` after a winner has been announced
- **THEN** all cells return to empty and the status bar shows the first player's name

#### Scenario: New game resets board after a draw
- **WHEN** the user presses `n` after a draw has been announced
- **THEN** all cells return to empty and the status bar shows the first player's name

#### Scenario: New game clears the last-column highlight
- **WHEN** the user presses `n` after at least one move has been made
- **THEN** no column label carries the `last-played` CSS class
