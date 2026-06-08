# Minimax Strategy

## Purpose

Defines the Minimax computer strategy: depth-limited alpha-beta search that wins when it can, blocks imminent opponent wins, and never mutates the board state.

## Requirements

### Requirement: MinimaxStrategy implements the Strategy protocol
`MinimaxStrategy` SHALL implement the `Strategy` protocol and be importable from `connect4.core.strategies`. It SHALL carry no display-name attribute.

#### Scenario: Protocol check passes
- **WHEN** `isinstance(MinimaxStrategy(), Strategy)` is evaluated
- **THEN** the result is `True`

### Requirement: MinimaxStrategy returns a valid column
`MinimaxStrategy.choose_column` SHALL always return an integer that is present in `valid_columns(state)`.

#### Scenario: Returns a valid column on a non-full board
- **WHEN** `MinimaxStrategy().choose_column(state)` is called on a board with at least one valid column
- **THEN** the returned integer is in `valid_columns(state)`

### Requirement: MinimaxStrategy wins immediately when possible
If any valid column creates an immediate four-in-a-row for the current Side, `MinimaxStrategy.choose_column` SHALL return one such column.

#### Scenario: Wins rather than plays elsewhere
- **WHEN** `current_side` has three in a row with exactly one open valid column completing four-in-a-row
- **THEN** `MinimaxStrategy().choose_column(state)` returns that winning column

### Requirement: MinimaxStrategy blocks an imminent opponent win
If the opponent would win on their next turn and `MinimaxStrategy` cannot itself win immediately, `choose_column` SHALL return a column that prevents the opponent's win.

#### Scenario: Blocks horizontal threat
- **WHEN** the opponent has three consecutive tokens in a row with an open column at one end and `MinimaxStrategy` has no immediate win
- **THEN** `MinimaxStrategy().choose_column(state)` returns the blocking column

#### Scenario: Blocks vertical threat
- **WHEN** the opponent has three stacked tokens in a column with the top cell open and `MinimaxStrategy` has no immediate win
- **THEN** `MinimaxStrategy().choose_column(state)` returns that column

### Requirement: MinimaxStrategy does not mutate the board state
`MinimaxStrategy.choose_column` SHALL leave `state.grid`, `state.current_side`, and `state.last_column` unchanged after it returns.

#### Scenario: State is identical before and after
- **WHEN** `choose_column` is called on a `BoardState` with a recorded snapshot of the state
- **THEN** `state.grid`, `state.current_side`, and `state.last_column` are identical to the snapshot after the call returns

