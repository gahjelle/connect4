# Player Names

## Purpose

Allow players to enter custom names before the game begins. Names are shown in the status bar and persist across games within a session.

## Requirements

### Requirement: Name-entry screen is shown before the first move
The app SHALL display a name-entry screen on startup, before any game play, where each player can configure a custom name and player type. The screen SHALL provide one text input and one player-type selector per player. Default names SHALL be "Player A" for the first player and "Player B" for the second player. Default player type SHALL be "Human" for both players.

#### Scenario: Name-entry screen appears on launch
- **WHEN** the app starts
- **THEN** a name-entry screen is shown before the main game board is visible

#### Scenario: Default names are pre-filled
- **WHEN** the name-entry screen opens
- **THEN** the first input contains "Player A" and the second contains "Player B"

#### Scenario: Player type selectors default to Human
- **WHEN** the name-entry screen opens
- **THEN** both player-type selectors show "Human" as the selected option

#### Scenario: Selecting an auto-player type pre-fills the default name
- **WHEN** the user changes a player-type selector from "Human" to an auto-player option and has not manually edited the name input
- **THEN** the name input updates to the default name for that auto-player type (e.g. "Computer (Random)")

#### Scenario: Custom name is preserved when type changes
- **WHEN** the user has manually edited the name input and then changes the player-type selector
- **THEN** the name input retains the user-entered value

### Requirement: Confirming names starts the game
The player SHALL be able to confirm the entered names and proceed to the game. The app SHALL use the confirmed names throughout the session.

#### Scenario: Confirming names dismisses the entry screen
- **WHEN** the player activates the confirm action on the name-entry screen
- **THEN** the name-entry screen is dismissed and the main game board is displayed

#### Scenario: Entered names appear in the status bar
- **WHEN** the player has confirmed custom names and the game starts
- **THEN** the status bar shows the first player's custom name on the first turn

### Requirement: Names persist across games in a session
Player names entered at startup SHALL remain in effect for all subsequent games played during the same app session, regardless of how many times a new game is started.

#### Scenario: Names are preserved after starting a new game
- **WHEN** a new game is started (via the new-game action) after a previous game ended or was abandoned
- **THEN** the status bar shows the same player names that were set at session start
