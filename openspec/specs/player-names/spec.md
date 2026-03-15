# Player Names

## Purpose

Allow players to enter custom names before the game begins. Names are shown in the status bar and persist across games within a session.

## Requirements

### Requirement: Name-entry screen is shown before the first move
The app SHALL display a name-entry screen on startup, before any game play, where each player can type a custom name. The screen SHALL provide one text input per player. Default values SHALL be "Player A" for the first player and "Player B" for the second player.

#### Scenario: Name-entry screen appears on launch
- **WHEN** the app starts
- **THEN** a name-entry screen is shown before the main game board is visible

#### Scenario: Default names are pre-filled
- **WHEN** the name-entry screen opens
- **THEN** the first input contains "Player A" and the second contains "Player B"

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
