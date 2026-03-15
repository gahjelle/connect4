# Cell Position

## Purpose

Defines the canonical type for addressing individual cells on the Connect 4 board. Replaces two-level list indexing with an explicit `(row, col)` tuple, making position semantics self-documenting across all modules.

## Requirements

### Requirement: CellPosition type alias is defined in core board module
`connect4.core.board` SHALL define `type CellPosition = tuple[int, int]` as a module-level type alias using Python 3.12+ syntax. All modules that address individual board cells SHALL import and use `CellPosition` rather than spelling out the full type inline.

#### Scenario: CellPosition alias is importable
- **WHEN** any module imports `CellPosition` from `connect4.core.board`
- **THEN** the import succeeds and the alias resolves to `tuple[int, int]`

### Requirement: Grid type alias uses CellPosition as the key
`connect4.core.board` SHALL define `type Grid = dict[CellPosition, Player | None]`. The `Grid` alias SHALL be importable from `connect4.core.board` and SHALL resolve to `dict[tuple[int, int], Player | None]`.

#### Scenario: Grid alias is importable with dict type
- **WHEN** any module imports `Grid` from `connect4.core.board`
- **THEN** the import succeeds and the alias resolves to `dict[CellPosition, Player | None]`

### Requirement: All 42 cells are present in a freshly created grid
A `BoardState` grid SHALL contain exactly `ROWS × COLUMNS` entries — one for every `(row, col)` pair where `0 <= row < ROWS` and `0 <= col < COLUMNS`. No key SHALL be missing from a valid grid.

#### Scenario: All valid positions are addressable without KeyError
- **WHEN** any module accesses `grid[(row, col)]` for every valid row and column
- **THEN** no `KeyError` is raised and the value is either a `Player` or `None`
