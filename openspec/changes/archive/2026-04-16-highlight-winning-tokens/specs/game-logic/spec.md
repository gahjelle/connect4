## MODIFIED Requirements

### Requirement: check_winner detects four in a row for a player
The system SHALL provide a pure function `check_winner(grid: list[list[Player | None]], player: Player) -> list[CellPosition] | None` in `connect4.core.game_logic`. It SHALL return the list of exactly four `CellPosition` values forming the winning line if `player` has four consecutive tokens in a row, column, or diagonal on `grid`, and `None` otherwise.

#### Scenario: Horizontal win returns four positions
- **WHEN** four of the same player's tokens occupy columns 0–3 in the same row
- **THEN** `check_winner` returns a list containing the four `CellPosition` values for those cells

#### Scenario: Vertical win returns four positions
- **WHEN** four of the same player's tokens occupy rows 2–5 in the same column
- **THEN** `check_winner` returns a list containing the four `CellPosition` values for those cells

#### Scenario: Diagonal win returns four positions
- **WHEN** four of the same player's tokens form a ↗ or ↘ diagonal
- **THEN** `check_winner` returns a list containing the four `CellPosition` values for that diagonal

#### Scenario: No win returns None
- **WHEN** no four consecutive tokens exist for the player
- **THEN** `check_winner` returns `None`

#### Scenario: Opponent tokens do not count
- **WHEN** a run of four is broken by an opponent token
- **THEN** `check_winner` returns `None` for the queried player

#### Scenario: Returns exactly four positions when a win exists
- **WHEN** `check_winner` returns a non-`None` result
- **THEN** the returned list has length 4
