# Strategies

## Purpose

Defines the Strategy protocol and the built-in column-picking strategy implementations.

## Requirements

### Requirement: Strategy Protocol defines the column-picking interface
The system SHALL define a `@runtime_checkable` Protocol named `Strategy` in `connect4.core.strategies` (the package `__init__.py` or an internal `protocol` module re-exported from it). It SHALL declare one method `choose_column(self, state: BoardState) -> int`. It SHALL NOT declare any display-name attribute — Strategies carry no human-facing label. Any class that implements `choose_column` is structurally compatible with `Strategy`.

#### Scenario: Protocol is runtime-checkable
- **WHEN** an instance of `RandomStrategy` or `BlockerStrategy` is tested with `isinstance(instance, Strategy)`
- **THEN** the result is `True`

### Requirement: valid_columns returns non-full column indices
The package SHALL expose a pure function `valid_columns(state: BoardState) -> list[int]` importable from `connect4.core.strategies`. It SHALL return the 0-based indices of all columns that have at least one empty cell (i.e., the top cell is `None`).

#### Scenario: All columns valid on empty board
- **WHEN** `valid_columns` is called on a fresh `BoardState`
- **THEN** it returns `[0, 1, 2, 3, 4, 5, 6]`

#### Scenario: Full column is excluded
- **WHEN** column 3 is full and `valid_columns` is called
- **THEN** `3` is not in the returned list

#### Scenario: Empty list when board is full
- **WHEN** all columns are full and `valid_columns` is called
- **THEN** it returns `[]`

### Requirement: RandomStrategy chooses a random valid column
`RandomStrategy` SHALL implement `Strategy` and be importable from `connect4.core.strategies`. Its `choose_column` SHALL return a uniformly random element from `valid_columns(state)`. It SHALL carry no display-name attribute.

#### Scenario: Returns a valid column
- **WHEN** `RandomStrategy().choose_column(state)` is called on a non-full board
- **THEN** the returned integer is in `valid_columns(state)`

### Requirement: BlockerStrategy blocks an imminent opponent win
`BlockerStrategy` SHALL implement `Strategy` and be importable from `connect4.core.strategies`. It SHALL carry no display-name attribute. Its `choose_column` SHALL:
1. Identify the opponent as the Side that is NOT `state.current_side`.
2. For each valid column (left to right), simulate a drop for the opponent into that column on a copy of the grid (without mutating `state`).
3. If that speculative drop would give the opponent four-in-a-row, return that column index immediately (blocking the win).
4. If no blocking move is found, fall back to `RandomStrategy` behaviour.

#### Scenario: Blocks opponent one move from winning
- **WHEN** the opponent has three in a row with one open end and `BlockerStrategy().choose_column(state)` is called
- **THEN** the returned column is the blocking column

#### Scenario: Falls back to random when no immediate threat
- **WHEN** no opponent has three-in-a-row with an open end and `BlockerStrategy().choose_column(state)` is called
- **THEN** the returned column is in `valid_columns(state)`

### Requirement: STRATEGY_OPTIONS registry maps labels to Strategy classes
The shell SHALL expose `STRATEGY_OPTIONS: dict[str, type[Strategy] | None]` in `connect4.app` (next to `NameEntryScreen`), with exactly five entries mapping a human-facing label to the Strategy class to instantiate (or `None` for Human):
- `"Human"` → `None`
- `"Computer (Random)"` → `RandomStrategy`
- `"Computer (Blocker)"` → `BlockerStrategy`
- `"Computer (Mirror)"` → `MirrorStrategy`
- `"Computer (Minimax)"` → `MinimaxStrategy`

The labels are presentation and SHALL NOT live on the core Strategy classes.

#### Scenario: Registry contains Human, Random, Blocker, Mirror, Minimax
- **WHEN** `STRATEGY_OPTIONS` is inspected
- **THEN** it contains keys `"Human"`, `"Computer (Random)"`, `"Computer (Blocker)"`, `"Computer (Mirror)"`, and `"Computer (Minimax)"`

#### Scenario: Human maps to None
- **WHEN** `STRATEGY_OPTIONS["Human"]` is read
- **THEN** the value is `None`

#### Scenario: Mirror maps to MirrorStrategy
- **WHEN** `STRATEGY_OPTIONS["Computer (Mirror)"]` is read
- **THEN** the value is `MirrorStrategy`

#### Scenario: Minimax maps to MinimaxStrategy
- **WHEN** `STRATEGY_OPTIONS["Computer (Minimax)"]` is read
- **THEN** the value is `MinimaxStrategy`

#### Scenario: Registry has exactly five entries
- **WHEN** `len(STRATEGY_OPTIONS)` is evaluated
- **THEN** it equals `5`

### Requirement: MirrorStrategy mirrors opponent's last column
`MirrorStrategy` SHALL implement `Strategy` and be importable from `connect4.core.strategies`. It SHALL carry no display-name attribute. Its `choose_column` SHALL:
1. Read `state.last_column` to obtain the column the opponent just played (0-based).
2. Compute the mirror column as `COLUMNS - 1 - last_column`.
3. If the mirror column is in `valid_columns(state)`, return it.
4. Otherwise fall back to a uniformly random valid column.

#### Scenario: Mirrors opponent's last move when mirror column is free
- **WHEN** the opponent last played column 2 and column 4 is valid
- **THEN** `MirrorStrategy().choose_column(state)` returns `4`

#### Scenario: Centre column mirrors to itself
- **WHEN** the opponent last played column 3 (centre) and column 3 is still valid
- **THEN** `MirrorStrategy().choose_column(state)` returns `3`

#### Scenario: Falls back to random when mirror column is full
- **WHEN** the opponent last played column 1 and column 5 is full
- **THEN** the returned column is in `valid_columns(state)` (but not necessarily `5`)

#### Scenario: Falls back to random when no prior move exists
- **WHEN** `state.last_column` is `None` (first move of the game)
- **THEN** the returned column is in `valid_columns(state)`

#### Scenario: Protocol check passes
- **WHEN** an instance of `MirrorStrategy` is tested with `isinstance(instance, Strategy)`
- **THEN** the result is `True`
