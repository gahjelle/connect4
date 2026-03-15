## MODIFIED Requirements

### Requirement: Dropping a token applies gravity
`BoardState.drop(column)` SHALL place the current player's token in the lowest unoccupied row of the given column, record `column` in `state.last_move`, and return `True`. If the column is already full it SHALL return `False` and leave the state unchanged (including `last_move`).

#### Scenario: Token lands in lowest empty row
- **WHEN** `drop(column)` is called on a column with empty cells
- **THEN** the token is placed in the row with the highest index (bottom-most) that is still `None`

#### Scenario: First token in column lands at the bottom
- **WHEN** `drop(column)` is called on a completely empty column
- **THEN** the token is placed in row 5 (the bottom row)

#### Scenario: Second token stacks above the first
- **WHEN** `drop(column)` is called twice on the same column
- **THEN** the second token is placed in row 4, directly above the first

#### Scenario: Full column is rejected
- **WHEN** `drop(column)` is called on a column where all 6 rows are occupied
- **THEN** the method returns `False` and no cell changes

#### Scenario: last_move is updated after a successful drop
- **WHEN** `drop(column)` returns `True`
- **THEN** `state.last_move` equals `column`

#### Scenario: last_move is not changed after a rejected drop
- **WHEN** `drop(column)` returns `False`
- **THEN** `state.last_move` is unchanged

## ADDED Requirements

### Requirement: BoardState records the last successfully played column
`BoardState` SHALL expose a `last_move: int | None` field. It SHALL default to `None` on creation and be updated to the column index on every successful `drop()` call.

#### Scenario: last_move is None on fresh board
- **WHEN** a `BoardState` is created
- **THEN** `state.last_move` is `None`

#### Scenario: last_move reflects the most recent column
- **WHEN** `drop(3)` is called and succeeds
- **THEN** `state.last_move` is `3`
