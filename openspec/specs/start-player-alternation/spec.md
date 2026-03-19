# Start Player Alternation

## Purpose

TBD — tracks game count to alternate which player starts each new game.

## Requirements

### Requirement: App tracks a game counter
`Connect4App` SHALL maintain a `_game_count: int` instance attribute initialised to `0`. The counter SHALL increment by 1 at the start of each new game (i.e. on each `action_new_game` call). The counter SHALL reset to `0` when new player names are entered via `NameEntryScreen`.

#### Scenario: Counter starts at zero
- **WHEN** `Connect4App` is first launched
- **THEN** `_game_count` equals `0`

#### Scenario: Counter increments on new game
- **WHEN** the user presses `n` to start a new game
- **THEN** `_game_count` increases by 1

#### Scenario: Counter resets on name re-entry
- **WHEN** a new set of player names is confirmed via `NameEntryScreen`
- **THEN** `_game_count` resets to `0`

### Requirement: Start player alternates based on game count
The start player for each game SHALL be derived from `_game_count`: even values (`0`, `2`, `4`, …) → Player A starts; odd values (`1`, `3`, `5`, …) → Player B starts. The initial `BoardState` for each game SHALL be constructed with `current_player` set to the derived start player.

#### Scenario: Player A starts on even game count
- **WHEN** `_game_count` is even (including the first game)
- **THEN** the board is initialised with `current_player = PLAYER_A`

#### Scenario: Player B starts on odd game count
- **WHEN** `_game_count` is odd
- **THEN** the board is initialised with `current_player = PLAYER_B`

#### Scenario: Alternation continues across multiple new games
- **WHEN** the user starts three consecutive new games
- **THEN** the start players follow the sequence B, A, B (given the first game was A)
