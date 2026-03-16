## ADDED Requirements

### Requirement: BoardState is immutable
`BoardState` SHALL be a frozen dataclass (`@dataclass(frozen=True)`). Any attempt to assign to a field after construction SHALL raise `FrozenInstanceError`.

#### Scenario: Field assignment raises after construction
- **WHEN** code attempts to set `state.current_player` or any other field on an existing `BoardState`
- **THEN** `FrozenInstanceError` is raised

### Requirement: BoardState provides a factory constructor
`BoardState` SHALL expose a `from_grid(grid, current_player, last_move)` classmethod that constructs and returns a new `BoardState` with the given field values. This is the canonical way to build a post-move state.

#### Scenario: from_grid produces correct state
- **WHEN** `BoardState.from_grid(grid=g, current_player=p, last_move=3)` is called
- **THEN** the returned `BoardState` has `grid == g`, `current_player == p`, and `last_move == 3`

## MODIFIED Requirements

### Requirement: Dropping a token applies gravity
`BoardState.drop(column)` SHALL place the current player's token in the lowest unoccupied row of the given column, record `column` as `last_move`, switch `current_player` to the other player, and return a new `BoardState` representing the resulting game state. If the column is already full it SHALL return `None` and leave the original state unchanged.

#### Scenario: Token lands in lowest empty row
- **WHEN** `drop(column)` is called on a column with empty cells
- **THEN** the returned state has the token in the row with the highest index (bottom-most) that was `None`

#### Scenario: First token in column lands at the bottom
- **WHEN** `drop(column)` is called on a completely empty column
- **THEN** the returned state has the token in row 5 (the bottom row)

#### Scenario: Second token stacks above the first
- **WHEN** `drop(column)` is called twice on the same column
- **THEN** the second call returns a state with the token in row 4, directly above the first

#### Scenario: Full column returns None
- **WHEN** `drop(column)` is called on a column where all 6 rows are occupied
- **THEN** the method returns `None` and no cell in the original state changes

#### Scenario: last_move is updated in the returned state
- **WHEN** `drop(column)` returns a new `BoardState`
- **THEN** `new_state.last_move` equals `column`

#### Scenario: last_move is unchanged on the original state after a rejected drop
- **WHEN** `drop(column)` returns `None`
- **THEN** the original `state.last_move` is unchanged

### Requirement: Current player switches after a successful move
After a successful `drop()` call the returned `BoardState.current_player` SHALL be the other player. After a rejected drop (full column, returns `None`) the original `current_player` SHALL remain unchanged.

#### Scenario: Player switches in the returned state after valid move
- **WHEN** `drop(column)` returns a new `BoardState` and the original `current_player` was Player A
- **THEN** `new_state.current_player` is Player B

#### Scenario: Player does not switch after full-column rejection
- **WHEN** `drop(column)` returns `None`
- **THEN** the original `current_player` is unchanged
