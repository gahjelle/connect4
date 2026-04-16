# Win Highlight

## Purpose

Visual highlighting of the four winning cells in the TUI board after a player wins, using a CSS class applied to the relevant `BoardCell` widgets.

## Requirements

### Requirement: Winning cells carry a CSS highlight class after a win
When a player wins, the four `BoardCell` widgets corresponding to the winning line SHALL each carry the CSS class `winner`. All other cells SHALL NOT carry the `winner` class.

#### Scenario: Winning cells are highlighted immediately after the winning move
- **WHEN** a player drops a token that creates four in a row
- **THEN** exactly four `BoardCell` widgets carry the CSS class `winner` and no others do

#### Scenario: Non-winning cells do not carry the winner class
- **WHEN** a win has been detected
- **THEN** every `BoardCell` not part of the winning line does NOT carry the `winner` CSS class

### Requirement: Win highlight is cleared on new game
When a new game is started, the `winner` CSS class SHALL be removed from all `BoardCell` widgets, returning the board to its unhighlighted state.

#### Scenario: Highlight is cleared after new game
- **WHEN** the user starts a new game after a win
- **THEN** no `BoardCell` carries the `winner` CSS class

### Requirement: Win highlight style is defined in the CSS file
The visual appearance of the `winner` class SHALL be defined in `connect4.tcss`. No inline styles SHALL be used.

#### Scenario: winner rule exists in CSS file
- **WHEN** reading `connect4.tcss`
- **THEN** a `.winner` rule is present and defines a visual distinction for winning cells (e.g., bold, bright colour, or background change)
