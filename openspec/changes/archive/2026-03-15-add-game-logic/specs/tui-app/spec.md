## MODIFIED Requirements

### Requirement: Status bar shows current player
The app SHALL display a status bar indicating whose turn it is. On launch the status bar SHALL show "Player A". The status bar SHALL update after every valid move to reflect the new current player. When a player wins, the status bar SHALL display "&lt;Player Name&gt; wins!" and SHALL NOT update further.

#### Scenario: Initial status shows Player A
- **WHEN** the app launches
- **THEN** the status bar contains the text "Player A"

#### Scenario: Status bar updates after a move
- **WHEN** the current player makes a valid move and the game is not yet won
- **THEN** the status bar switches to show the other player's name

#### Scenario: Status bar shows winner after a winning move
- **WHEN** the current player's move completes four in a row
- **THEN** the status bar displays "&lt;Player Name&gt; wins!"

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
