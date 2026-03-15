# Auto Players

## Purpose

Defines the AutoPlayer protocol and built-in computer-controlled player implementations.

## Requirements

### Requirement: AutoPlayer Protocol defines the strategy interface
The system SHALL define a `@runtime_checkable` Protocol named `AutoPlayer` in `connect4.core.auto_players` (the package `__init__.py` or an internal `protocol` module re-exported from it). It SHALL declare one method `choose_column(self, state: BoardState) -> int` and one class attribute `default_name: str`. Any class that implements these is structurally compatible with `AutoPlayer`.

#### Scenario: Protocol is runtime-checkable
- **WHEN** an instance of `RandomPlayer` or `BlockerPlayer` is tested with `isinstance(instance, AutoPlayer)`
- **THEN** the result is `True`

### Requirement: valid_columns returns non-full column indices
The package SHALL expose a pure function `valid_columns(state: BoardState) -> list[int]` importable from `connect4.core.auto_players`. It SHALL return the 0-based indices of all columns that have at least one empty cell (i.e., the top cell is `None`).

#### Scenario: All columns valid on empty board
- **WHEN** `valid_columns` is called on a fresh `BoardState`
- **THEN** it returns `[0, 1, 2, 3, 4, 5, 6]`

#### Scenario: Full column is excluded
- **WHEN** column 3 is full and `valid_columns` is called
- **THEN** `3` is not in the returned list

#### Scenario: Empty list when board is full
- **WHEN** all columns are full and `valid_columns` is called
- **THEN** it returns `[]`

### Requirement: RandomPlayer chooses a random valid column
`RandomPlayer` SHALL implement `AutoPlayer` and be importable from `connect4.core.auto_players`. Its `choose_column` SHALL return a uniformly random element from `valid_columns(state)`. Its `default_name` class attribute SHALL be `"Computer (Random)"`.

#### Scenario: Returns a valid column
- **WHEN** `RandomPlayer().choose_column(state)` is called on a non-full board
- **THEN** the returned integer is in `valid_columns(state)`

#### Scenario: default_name is correct
- **WHEN** `RandomPlayer.default_name` is read
- **THEN** it equals `"Computer (Random)"`

### Requirement: BlockerPlayer blocks an imminent opponent win
`BlockerPlayer` SHALL implement `AutoPlayer` and be importable from `connect4.core.auto_players`. Its `default_name` SHALL be `"Computer (Blocker)"`. Its `choose_column` SHALL:
1. Identify the opponent as the player who is NOT `state.current_player`.
2. For each valid column (left to right), simulate a drop for the opponent into that column on a copy of the grid (without mutating `state`).
3. If that speculative drop would give the opponent four-in-a-row, return that column index immediately (blocking the win).
4. If no blocking move is found, fall back to `RandomPlayer` behaviour.

#### Scenario: Blocks opponent one move from winning
- **WHEN** the opponent has three in a row with one open end and `BlockerPlayer().choose_column(state)` is called
- **THEN** the returned column is the blocking column

#### Scenario: Falls back to random when no immediate threat
- **WHEN** no opponent has three-in-a-row with an open end and `BlockerPlayer().choose_column(state)` is called
- **THEN** the returned column is in `valid_columns(state)`

#### Scenario: default_name is correct
- **WHEN** `BlockerPlayer.default_name` is read
- **THEN** it equals `"Computer (Blocker)"`

### Requirement: PLAYER_TYPES registry maps labels to implementation classes
The package SHALL expose `PLAYER_TYPES: dict[str, type[AutoPlayer] | None]` importable from `connect4.core.auto_players`, with exactly five entries:
- `"Human"` → `None`
- `RandomPlayer.default_name` → `RandomPlayer`
- `BlockerPlayer.default_name` → `BlockerPlayer`
- `MirrorPlayer.default_name` → `MirrorPlayer`
- `MinimaxPlayer.default_name` → `MinimaxPlayer`

#### Scenario: Registry contains Human, Random, Blocker, Mirror, Minimax
- **WHEN** `PLAYER_TYPES` is inspected
- **THEN** it contains keys `"Human"`, `"Computer (Random)"`, `"Computer (Blocker)"`, `"Computer (Mirror)"`, and `"Computer (Minimax)"`

#### Scenario: Human maps to None
- **WHEN** `PLAYER_TYPES["Human"]` is read
- **THEN** the value is `None`

#### Scenario: Mirror maps to MirrorPlayer
- **WHEN** `PLAYER_TYPES["Computer (Mirror)"]` is read
- **THEN** the value is `MirrorPlayer`

#### Scenario: Minimax maps to MinimaxPlayer
- **WHEN** `PLAYER_TYPES["Computer (Minimax)"]` is read
- **THEN** the value is `MinimaxPlayer`

#### Scenario: Registry has exactly five entries
- **WHEN** `len(PLAYER_TYPES)` is evaluated
- **THEN** it equals `5`

### Requirement: MirrorPlayer mirrors opponent's last column
`MirrorPlayer` SHALL implement `AutoPlayer` and be importable from `connect4.core.auto_players`. Its `default_name` class attribute SHALL be `"Computer (Mirror)"`. Its `choose_column` SHALL:
1. Read `state.last_move` to obtain the column the opponent just played (0-based).
2. Compute the mirror column as `COLUMNS - 1 - last_move`.
3. If the mirror column is in `valid_columns(state)`, return it.
4. Otherwise fall back to a uniformly random valid column.

#### Scenario: Mirrors opponent's last move when mirror column is free
- **WHEN** the opponent last played column 2 and column 4 is valid
- **THEN** `MirrorPlayer().choose_column(state)` returns `4`

#### Scenario: Centre column mirrors to itself
- **WHEN** the opponent last played column 3 (centre) and column 3 is still valid
- **THEN** `MirrorPlayer().choose_column(state)` returns `3`

#### Scenario: Falls back to random when mirror column is full
- **WHEN** the opponent last played column 1 and column 5 is full
- **THEN** the returned column is in `valid_columns(state)` (but not necessarily `5`)

#### Scenario: Falls back to random when no prior move exists
- **WHEN** `state.last_move` is `None` (first move of the game)
- **THEN** the returned column is in `valid_columns(state)`

#### Scenario: default_name is correct
- **WHEN** `MirrorPlayer.default_name` is read
- **THEN** it equals `"Computer (Mirror)"`

#### Scenario: Protocol check passes
- **WHEN** an instance of `MirrorPlayer` is tested with `isinstance(instance, AutoPlayer)`
- **THEN** the result is `True`
