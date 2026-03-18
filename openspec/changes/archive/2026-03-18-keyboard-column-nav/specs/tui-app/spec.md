## ADDED Requirements

### Requirement: ← / → / Enter key bindings are registered in the app
The app SHALL register `left`, `right`, and `enter` as key bindings alongside the existing `1`–`7`, `n`, and `q` bindings. These bindings SHALL delegate to the column-cursor actions defined in the `column-cursor` capability.

#### Scenario: Left arrow is bound
- **WHEN** the app is running and the user presses ←
- **THEN** the column cursor moves left (or wraps) as defined in the column-cursor spec

#### Scenario: Right arrow is bound
- **WHEN** the app is running and the user presses →
- **THEN** the column cursor moves right (or wraps) as defined in the column-cursor spec

#### Scenario: Enter is bound
- **WHEN** the app is running and the user presses Enter
- **THEN** a token is dropped into the cursor column as defined in the column-cursor spec
