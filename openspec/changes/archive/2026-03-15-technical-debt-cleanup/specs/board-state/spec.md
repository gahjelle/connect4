## MODIFIED Requirements

### Requirement: Board state tracks cell ownership
The `BoardState` SHALL maintain a 7-column × 6-row grid recording which `Player` occupies each cell, or `None` if empty. The grid SHALL be initialised with all cells empty. The grid type SHALL be expressed using the `Grid` type alias (`type Grid = list[list[Player | None]]`) defined in `connect4.core.board`.

#### Scenario: All cells empty on creation
- **WHEN** a `BoardState` is created
- **THEN** every cell in the 7×6 grid is `None`

## ADDED Requirements

### Requirement: Grid type alias is defined in core board module
`connect4.core.board` SHALL define `type Grid = list[list[Player | None]]` as a module-level type alias using Python 3.12+ syntax. All modules that annotate board grid values SHALL import and use `Grid` rather than spelling out the full type inline.

#### Scenario: Grid alias is importable
- **WHEN** any module imports `Grid` from `connect4.core.board`
- **THEN** the import succeeds and the alias resolves to `list[list[Player | None]]`

### Requirement: Board dimensions are defined once
`ROWS` and `COLUMNS` SHALL be defined only in `connect4.core.board`. No other module SHALL define its own copy of these constants; all modules that need them SHALL import from `connect4.core.board`.

#### Scenario: App widgets use core constants
- **WHEN** `connect4.app.widgets` needs the number of rows or columns
- **THEN** it imports `ROWS` and `COLUMNS` from `connect4.core.board` rather than redeclaring them
