## MODIFIED Requirements

### Requirement: Board cells render the owning player's colour
Each `BoardCell` SHALL display a visual distinction when owned by a player. Empty cells SHALL use a neutral colour; Player A cells SHALL use red and Player B cells SHALL use light-blue. Colour definitions SHALL reside in the external CSS file `connect4.tcss`, not in inline Python strings.

#### Scenario: Empty cell has neutral appearance
- **WHEN** a cell has no owner
- **THEN** the cell does not carry a player CSS class

#### Scenario: Player A cell shows red
- **WHEN** a cell is owned by Player A
- **THEN** the cell carries the CSS class `player-a`, which applies a red foreground color

#### Scenario: Player B cell shows light-blue
- **WHEN** a cell is owned by Player B
- **THEN** the cell carries the CSS class `player-b`, which applies a light-blue foreground color

## ADDED Requirements

### Requirement: App styles are defined in an external CSS file
All Textual CSS rules for the app SHALL be stored in `src/connect4/connect4.tcss`. The Python source files SHALL NOT contain `DEFAULT_CSS` strings with style rules.

#### Scenario: No inline DEFAULT_CSS in app source
- **WHEN** reading `app.py`
- **THEN** no `DEFAULT_CSS` class attribute with style content is present on `Connect4App`, `Board`, or `BoardCell`

### Requirement: Board is centered horizontally on screen
The board (including column labels) SHALL be centered horizontally within the terminal window at all supported terminal widths.

#### Scenario: Board appears in horizontal center
- **WHEN** the app is running in a terminal wider than the board
- **THEN** the board widget is horizontally centered on screen

### Requirement: Board cells are wider than the minimum
Each board cell SHALL have a width of at least 7 characters to make the disk token visually larger than the default single-character rendering.

#### Scenario: Cell width is at least 7
- **WHEN** the app is running
- **THEN** each `BoardCell` renders with a width of 7 or more characters
