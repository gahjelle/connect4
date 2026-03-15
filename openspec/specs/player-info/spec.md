# Player Info

## Purpose

A structured dataclass for carrying player setup data (name and auto-player strategy) through the app, replacing ad-hoc tuple index arithmetic.

## Requirements

### Requirement: PlayerInfo dataclass carries player setup data
The app SHALL define a `PlayerInfo` dataclass in `connect4.app.player_info` with fields `name: str` and `auto_type: type[AutoPlayer] | None`. `auto_type` SHALL be `None` when the player is human.

#### Scenario: Human player info
- **WHEN** a human player is configured
- **THEN** `PlayerInfo.auto_type` is `None` and `PlayerInfo.name` holds the entered name

#### Scenario: Auto player info
- **WHEN** an auto-player strategy is selected
- **THEN** `PlayerInfo.auto_type` is the selected `AutoPlayer` subclass and `PlayerInfo.name` holds the display name

### Requirement: NameEntryScreen dismisses with PlayerInfo pair
`NameEntryScreen` SHALL call `self.dismiss(tuple[PlayerInfo, PlayerInfo])` instead of the previous `tuple[str, type[AutoPlayer] | None, str, type[AutoPlayer] | None]`.

#### Scenario: Dismiss payload contains both players
- **WHEN** the user confirms player names and strategies
- **THEN** `NameEntryScreen` dismisses with a two-element tuple of `PlayerInfo` instances, first for Player A and second for Player B

### Requirement: Connect4App receives PlayerInfo on mount
The `_receive_names` callback inside `Connect4App.on_mount` SHALL accept `tuple[PlayerInfo, PlayerInfo]` (no `| None`) and read `player.name` and `player.auto_type` from each item. The `if config is not None` guard SHALL be removed as `NameEntryScreen` has no dismiss-without-value path.

#### Scenario: App unpacks PlayerInfo correctly
- **WHEN** the `NameEntryScreen` dismiss callback fires
- **THEN** the app reads player names and auto-player types from the `PlayerInfo` fields without index arithmetic
