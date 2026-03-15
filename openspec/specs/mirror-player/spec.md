# Mirror Player

## Purpose

A computer-controlled player that mirrors the opponent's last move to the symmetrically opposite column. Falls back to a random valid column when the mirror column is unavailable or no prior move exists.

## Requirements

### Requirement: MirrorPlayer mirrors opponent's last column
`MirrorPlayer` SHALL implement `AutoPlayer`. Its `default_name` class attribute SHALL be `"Computer (Mirror)"`. Its `choose_column` SHALL:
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
