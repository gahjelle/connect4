## MODIFIED Requirements

### Requirement: PLAYER_TYPES registry maps labels to implementation classes
The module SHALL expose `PLAYER_TYPES: dict[str, type[AutoPlayer] | None]` with exactly four entries:
- `"Human"` → `None`
- `RandomPlayer.default_name` → `RandomPlayer`
- `BlockerPlayer.default_name` → `BlockerPlayer`
- `MirrorPlayer.default_name` → `MirrorPlayer`

#### Scenario: Registry contains Human, Random, Blocker, Mirror
- **WHEN** `PLAYER_TYPES` is inspected
- **THEN** it contains keys `"Human"`, `"Computer (Random)"`, `"Computer (Blocker)"`, and `"Computer (Mirror)"`

#### Scenario: Human maps to None
- **WHEN** `PLAYER_TYPES["Human"]` is read
- **THEN** the value is `None`

#### Scenario: Mirror maps to MirrorPlayer
- **WHEN** `PLAYER_TYPES["Computer (Mirror)"]` is read
- **THEN** the value is `MirrorPlayer`
