# Player

## Purpose

The configured participant carried through the app: a display name and an optional Strategy, replacing ad-hoc tuple index arithmetic.

## Requirements

### Requirement: Player dataclass carries participant data
The system SHALL define a `Player` dataclass in `connect4.core.player` with fields `name: str` and `strategy: Strategy | None`. `strategy` SHALL be `None` when the Player is Human and otherwise SHALL hold a ready-to-use `Strategy` instance. The dataclass SHALL be frozen and contain no display defaults of its own (default names live in the shell).

#### Scenario: Human player
- **WHEN** a Human Player is configured
- **THEN** `Player.strategy` is `None` and `Player.name` holds the entered name

#### Scenario: Computer player
- **WHEN** a Computer Player is configured with a Strategy
- **THEN** `Player.strategy` is a `Strategy` instance and `Player.name` holds the display name

### Requirement: NameEntryScreen dismisses with Player pair
`NameEntryScreen` SHALL call `self.dismiss(tuple[Player, Player])`, where each `Player` carries a `name` and an optional `Strategy` instance.

#### Scenario: Dismiss payload contains both players
- **WHEN** the user confirms player names and strategies
- **THEN** `NameEntryScreen` dismisses with a two-element tuple of `Player` instances, first for `Side.A` and second for `Side.B`

### Requirement: Connect4App receives Player pair on mount
The names-received callback inside `Connect4App.on_mount` SHALL accept `tuple[Player, Player]` (no `| None`) and read `player.name` and `player.strategy` from each item. The `if config is not None` guard SHALL remain absent, as `NameEntryScreen` has no dismiss-without-value path.

#### Scenario: App unpacks Player correctly
- **WHEN** the `NameEntryScreen` dismiss callback fires
- **THEN** the app reads each Player's name and Strategy from the `Player` fields without index arithmetic, and uses the Strategy instance directly (no class instantiation)
