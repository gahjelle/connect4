## MODIFIED Requirements

### Requirement: PLAYER_TYPES registry maps labels to implementation classes
The package SHALL expose `PLAYER_TYPES: dict[str, type[AutoPlayer] | None]` importable from `connect4.core.auto_players`, with exactly five entries:
- `"Human"` → `None`
- `RandomPlayer.default_name` → `RandomPlayer`
- `BlockerPlayer.default_name` → `BlockerPlayer`
- `MirrorPlayer.default_name` → `MirrorPlayer`
- `MinimaxPlayer.default_name` → `MinimaxPlayer`

#### Scenario: Registry contains Human, Random, Blocker, Mirror, Minimax
- **WHEN** `PLAYER_TYPES` is inspected
- **THEN** it contains keys `"Human"`, `"Computer (Random)"`, `"Computer (Blocker)"`, `"Computer (Mirror)"`, and `"Computer (Minimax)"`

#### Scenario: Human maps to None
- **WHEN** `PLAYER_TYPES["Human"]` is read
- **THEN** the value is `None`

#### Scenario: Minimax maps to MinimaxPlayer
- **WHEN** `PLAYER_TYPES["Computer (Minimax)"]` is read
- **THEN** the value is `MinimaxPlayer`

#### Scenario: Registry has exactly five entries
- **WHEN** `len(PLAYER_TYPES)` is evaluated
- **THEN** it equals `5`
