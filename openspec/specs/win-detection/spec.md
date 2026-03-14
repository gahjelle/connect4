# Win Detection

## Purpose

Pure function for detecting whether a player has won the game by placing four consecutive tokens in a row, column, or diagonal on the Connect 4 grid.

## Requirements

### Requirement: check_winner detects four in a row for a player
The system SHALL provide a pure function `check_winner(grid: list[list[Player | None]], player: Player) -> bool` in `connect4.core.win`. It SHALL return `True` if `player` has four consecutive tokens in a row, column, or diagonal on `grid`, and `False` otherwise.

#### Scenario: Horizontal win detected
- **WHEN** four of the same player's tokens occupy columns 0–3 in the same row
- **THEN** `check_winner` returns `True` for that player

#### Scenario: Vertical win detected
- **WHEN** four of the same player's tokens occupy rows 2–5 in the same column
- **THEN** `check_winner` returns `True` for that player

#### Scenario: Diagonal win detected (bottom-left to top-right)
- **WHEN** four of the same player's tokens form a ↗ diagonal
- **THEN** `check_winner` returns `True` for that player

#### Scenario: Diagonal win detected (top-left to bottom-right)
- **WHEN** four of the same player's tokens form a ↘ diagonal
- **THEN** `check_winner` returns `True` for that player

#### Scenario: No win returns False
- **WHEN** no four consecutive tokens exist for a player
- **THEN** `check_winner` returns `False` for that player

#### Scenario: Opponent tokens do not count
- **WHEN** a run of four is broken by an opponent token
- **THEN** `check_winner` returns `False` for the queried player
