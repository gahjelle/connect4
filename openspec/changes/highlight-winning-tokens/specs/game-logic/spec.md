## ADDED Requirements

### Requirement: find_winning_cells returns the four winning cell positions for a player
The system SHALL provide a pure function `find_winning_cells(grid: list[list[Player | None]], player: Player) -> list[CellPosition] | None` in `connect4.core.game_logic`. It SHALL return a list of exactly four `CellPosition` values representing the cells that form the winning line for `player`, or `None` if no winning line exists for that player.

#### Scenario: Horizontal win returns four positions
- **WHEN** four of the same player's tokens occupy columns 0–3 in row 2
- **THEN** `find_winning_cells` returns a list containing `(2, 0)`, `(2, 1)`, `(2, 2)`, `(2, 3)` (in any order)

#### Scenario: Vertical win returns four positions
- **WHEN** four of the same player's tokens occupy rows 2–5 in column 4
- **THEN** `find_winning_cells` returns a list containing `(2, 4)`, `(3, 4)`, `(4, 4)`, `(5, 4)` (in any order)

#### Scenario: Diagonal win returns four positions
- **WHEN** four of the same player's tokens form a winning diagonal
- **THEN** `find_winning_cells` returns a list of exactly four `CellPosition` values covering that diagonal

#### Scenario: No win returns None
- **WHEN** no four consecutive tokens exist for the player
- **THEN** `find_winning_cells` returns `None`

#### Scenario: Returns exactly four positions
- **WHEN** `find_winning_cells` returns a non-None result
- **THEN** the returned list has length 4
