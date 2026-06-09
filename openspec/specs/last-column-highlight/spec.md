# Last Column Highlight

## Purpose

Visual indicator in the column labels row showing which column was most recently played.

## Requirements

### Requirement: Column label highlights the last-played column
After a successful drop, the `ColumnLabels` widget SHALL apply the CSS class `last-played` to the label corresponding to the column that was just played (`BoardState.last_column`). All other column labels SHALL NOT carry the `last-played` class.

#### Scenario: Label for last-played column carries the highlight class
- **WHEN** a token is successfully dropped into column `c`
- **THEN** the `c`-th label in `ColumnLabels` carries the CSS class `last-played` and no other label does

#### Scenario: No label is highlighted on a fresh board
- **WHEN** the app launches and no move has been made yet
- **THEN** no label in `ColumnLabels` carries the CSS class `last-played`

### Requirement: Last-column highlight is cleared on new game
When a new game is started, the `last-played` CSS class SHALL be removed from all column labels, matching the reset of `BoardState.last_column` to `None`.

#### Scenario: Highlight is cleared after new game
- **WHEN** the user starts a new game
- **THEN** no label in `ColumnLabels` carries the CSS class `last-played`

### Requirement: Last-column highlight style is defined in the CSS file
The visual appearance of the `last-played` class (background, colour, or other style) SHALL be defined in `connect4.tcss`. No inline styles SHALL be used.

#### Scenario: last-played rule exists in CSS file
- **WHEN** reading `connect4.tcss`
- **THEN** a `.last-played` rule is present

