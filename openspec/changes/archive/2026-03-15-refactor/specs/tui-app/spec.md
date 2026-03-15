## MODIFIED Requirements

### Requirement: App styles are defined in an external CSS file
All Textual CSS rules for the app SHALL be stored in `src/connect4/app/connect4.tcss` (co-located with `Connect4App` inside the `app` package). The Python source files SHALL NOT contain `DEFAULT_CSS` strings with style rules.

#### Scenario: No inline DEFAULT_CSS in app source
- **WHEN** reading the app source files under `src/connect4/app/`
- **THEN** no `DEFAULT_CSS` class attribute with style content is present on `Connect4App`, `Board`, or `BoardCell`

#### Scenario: CSS file exists in app package
- **WHEN** the repository is checked out
- **THEN** `src/connect4/app/connect4.tcss` SHALL exist and contain all style rules for the TUI
