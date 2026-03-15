## ADDED Requirements

### Requirement: MinimaxPlayer implements the AutoPlayer protocol
`MinimaxPlayer` SHALL implement the `AutoPlayer` protocol and be importable from `connect4.core.auto_players`. Its `default_name` class attribute SHALL be `"Computer (Minimax)"`.

#### Scenario: Protocol check passes
- **WHEN** `isinstance(MinimaxPlayer(), AutoPlayer)` is evaluated
- **THEN** the result is `True`

#### Scenario: default_name is correct
- **WHEN** `MinimaxPlayer.default_name` is read
- **THEN** it equals `"Computer (Minimax)"`

### Requirement: MinimaxPlayer returns a valid column
`MinimaxPlayer.choose_column` SHALL always return an integer that is present in `valid_columns(state)`.

#### Scenario: Returns a valid column on a non-full board
- **WHEN** `MinimaxPlayer().choose_column(state)` is called on a board with at least one valid column
- **THEN** the returned integer is in `valid_columns(state)`

### Requirement: MinimaxPlayer wins immediately when possible
If any valid column creates an immediate four-in-a-row for the current player, `MinimaxPlayer.choose_column` SHALL return one such column.

#### Scenario: Wins rather than plays elsewhere
- **WHEN** `current_player` has three in a row with exactly one open valid column completing four-in-a-row
- **THEN** `MinimaxPlayer().choose_column(state)` returns that winning column

### Requirement: MinimaxPlayer blocks an imminent opponent win
If the opponent would win on their next turn and `MinimaxPlayer` cannot itself win immediately, `choose_column` SHALL return a column that prevents the opponent's win.

#### Scenario: Blocks horizontal threat
- **WHEN** the opponent has three consecutive tokens in a row with an open column at one end and `MinimaxPlayer` has no immediate win
- **THEN** `MinimaxPlayer().choose_column(state)` returns the blocking column

#### Scenario: Blocks vertical threat
- **WHEN** the opponent has three stacked tokens in a column with the top cell open and `MinimaxPlayer` has no immediate win
- **THEN** `MinimaxPlayer().choose_column(state)` returns that column

### Requirement: MinimaxPlayer does not mutate the board state
`MinimaxPlayer.choose_column` SHALL leave `state.grid`, `state.current_player`, and `state.last_move` unchanged after it returns.

#### Scenario: State is identical before and after
- **WHEN** `choose_column` is called on a `BoardState` with a recorded snapshot of the state
- **THEN** `state.grid`, `state.current_player`, and `state.last_move` are identical to the snapshot after the call returns
