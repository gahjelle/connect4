# Board State

## Purpose

The functional core representation of the Connect 4 board. Tracks cell ownership, enforces gravity when tokens are dropped, and manages which player's turn it is.

## Requirements

### Requirement: Board state tracks cell ownership
The `BoardState` SHALL maintain a 7-column × 6-row grid recording which `Side` occupies each cell, or `None` if empty. The grid SHALL be initialised with all cells empty. The grid type SHALL be expressed using the `Grid` type alias (`type Grid = dict[CellPosition, Side | None]`) defined in `connect4.core.board`.

#### Scenario: All cells empty on creation
- **WHEN** a `BoardState` is created
- **THEN** every cell in the 7×6 grid has value `None`

#### Scenario: Grid is a flat dictionary with tuple keys
- **WHEN** a `BoardState` is created
- **THEN** `state.grid` is a `dict` with 42 entries whose keys are `(row, col)` tuples

### Requirement: Grid type alias is defined in core board module
`connect4.core.board` SHALL define `type Grid = dict[CellPosition, Side | None]` as a module-level type alias using Python 3.12+ syntax. All modules that annotate board grid values SHALL import and use `Grid` rather than spelling out the full type inline.

#### Scenario: Grid alias is importable
- **WHEN** any module imports `Grid` from `connect4.core.board`
- **THEN** the import succeeds and the alias resolves to `dict[CellPosition, Side | None]`

### Requirement: Board dimensions are defined once
`ROWS` and `COLUMNS` SHALL be defined only in `connect4.core.board`. No other module SHALL define its own copy of these constants; all modules that need them SHALL import from `connect4.core.board`.

#### Scenario: App widgets use core constants
- **WHEN** `connect4.app.widgets` needs the number of rows or columns
- **THEN** it imports `ROWS` and `COLUMNS` from `connect4.core.board` rather than redeclaring them

### Requirement: BoardState is immutable
`BoardState` SHALL be a frozen dataclass (`@dataclass(frozen=True)`). Any attempt to assign to a field after construction SHALL raise `FrozenInstanceError`.

#### Scenario: Field assignment raises after construction
- **WHEN** code attempts to set `state.current_side` or any other field on an existing `BoardState`
- **THEN** `FrozenInstanceError` is raised

### Requirement: BoardState provides a factory constructor
`BoardState` SHALL expose a `from_grid(grid, current_side, last_column)` classmethod that constructs and returns a new `BoardState` with the given field values. This is the canonical way to build a post-move state.

#### Scenario: from_grid produces correct state
- **WHEN** `BoardState.from_grid(grid=g, current_side=s, last_column=3)` is called
- **THEN** the returned `BoardState` has `grid == g`, `current_side == s`, and `last_column == 3`

### Requirement: Dropping a token applies gravity
`BoardState.drop(column)` SHALL place the current Side's token in the lowest unoccupied row of the given column, record `column` as `last_column`, switch `current_side` to the other Side, and return a new `BoardState` representing the resulting game state. If the column is already full it SHALL return `None` and leave the original state unchanged.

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

#### Scenario: last_column is updated in the returned state
- **WHEN** `drop(column)` returns a new `BoardState`
- **THEN** `new_state.last_column` equals `column`

#### Scenario: last_column is unchanged on the original state after a rejected drop
- **WHEN** `drop(column)` returns `None`
- **THEN** the original `state.last_column` is unchanged

### Requirement: Current side switches after a successful move
After a successful `drop()` call the returned `BoardState.current_side` SHALL be the other Side. After a rejected drop (full column, returns `None`) the original `current_side` SHALL remain unchanged.

#### Scenario: Side switches in the returned state after valid move
- **WHEN** `drop(column)` returns a new `BoardState` and the original `current_side` was `Side.A`
- **THEN** `new_state.current_side` is `Side.B`

#### Scenario: Side does not switch after full-column rejection
- **WHEN** `drop(column)` returns `None`
- **THEN** the original `current_side` is unchanged

### Requirement: BoardState records the last successfully played column
`BoardState` SHALL expose a `last_column: int | None` field. It SHALL default to `None` on creation and be updated to the column index on every successful `drop()` call.

#### Scenario: last_column is None on fresh board
- **WHEN** a `BoardState` is created
- **THEN** `state.last_column` is `None`

