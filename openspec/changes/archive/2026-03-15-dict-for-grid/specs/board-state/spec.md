## MODIFIED Requirements

### Requirement: Board state tracks cell ownership
The `BoardState` SHALL maintain a 7-column × 6-row grid recording which `Player` occupies each cell, or `None` if empty. The grid SHALL be initialised with all cells empty. The grid type SHALL be expressed using the `Grid` type alias (`type Grid = dict[CellPosition, Player | None]`) defined in `connect4.core.board`.

#### Scenario: All cells empty on creation
- **WHEN** a `BoardState` is created
- **THEN** every cell in the 7×6 grid has value `None`

#### Scenario: Grid is a flat dictionary with tuple keys
- **WHEN** a `BoardState` is created
- **THEN** `state.grid` is a `dict` with 42 entries whose keys are `(row, col)` tuples

### Requirement: Grid type alias is defined in core board module
`connect4.core.board` SHALL define `type Grid = dict[CellPosition, Player | None]` as a module-level type alias using Python 3.12+ syntax. All modules that annotate board grid values SHALL import and use `Grid` rather than spelling out the full type inline.

#### Scenario: Grid alias is importable
- **WHEN** any module imports `Grid` from `connect4.core.board`
- **THEN** the import succeeds and the alias resolves to `dict[CellPosition, Player | None]`
