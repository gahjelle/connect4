## ADDED Requirements

### Requirement: Pressing n starts a new game at any time
The app SHALL bind the `n` key to a "new game" action. When pressed — regardless of game state — the board SHALL be reset to its initial empty state and the status bar SHALL show the first player's name. Player names are not affected.

#### Scenario: New game resets board mid-game
- **WHEN** the user presses `n` during an active game
- **THEN** all cells return to empty and the status bar shows the first player's name

#### Scenario: New game resets board after a win
- **WHEN** the user presses `n` after a winner has been announced
- **THEN** all cells return to empty and the status bar shows the first player's name

#### Scenario: New game resets board after a draw
- **WHEN** the user presses `n` after a draw has been announced
- **THEN** all cells return to empty and the status bar shows the first player's name

### Requirement: Status bar shows draw message when the board is full with no winner
After a move that fills the last empty cell without creating a winning four-in-a-row, the app SHALL display "Draw!" in the status bar. Column key presses SHALL be silently ignored in this state, the same as after a win.

#### Scenario: Draw is announced when board fills without a winner
- **WHEN** the last empty cell is filled and neither player has four in a row
- **THEN** the status bar displays "Draw!"

#### Scenario: Column keys are ignored after a draw
- **WHEN** a draw has been announced and the user presses any column key
- **THEN** the board does not change and the status bar continues to show "Draw!"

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

#### Scenario: Status bar shows draw after the board fills
- **WHEN** the last empty cell is filled and no player has won
- **THEN** the status bar displays "Draw!"
