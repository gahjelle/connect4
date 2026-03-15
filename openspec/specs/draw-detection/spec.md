# Draw Detection

## Purpose

Pure-function logic to detect when the board is full with no winner, resulting in a draw.

## Requirements

### Requirement: is_draw detects a full board with no winner
The system SHALL provide a pure function `is_draw(grid: list[list[Player | None]]) -> bool` in `connect4.core.draw`. It SHALL return `True` if every cell in `grid` is occupied (non-`None`) and `False` otherwise. Win detection is the caller's responsibility; `is_draw` does not consult `check_winner`.

#### Scenario: Full board returns True
- **WHEN** every cell in the 7×6 grid is occupied by a `Player`
- **THEN** `is_draw` returns `True`

#### Scenario: Board with at least one empty cell returns False
- **WHEN** at least one cell in `grid` is `None`
- **THEN** `is_draw` returns `False`

#### Scenario: Empty board returns False
- **WHEN** all 42 cells are `None`
- **THEN** `is_draw` returns `False`
