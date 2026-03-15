## Why

The three existing auto-players (Random, Blocker, Mirror) are all reactive or random — none of them plan ahead. A minimax-based player with alpha-beta pruning will look several moves into the future and give players a genuinely challenging computer opponent.

## What Changes

- Add `MinimaxPlayer` to `connect4.core.auto_players` — a new `AutoPlayer` implementation that uses minimax search with alpha-beta pruning and a positional heuristic to choose moves.
- Register `MinimaxPlayer` in the `PLAYER_TYPES` dict so it appears in the TUI player-selection screen.

## Capabilities

### New Capabilities
- `minimax-player`: A computer player that uses depth-limited minimax search with alpha-beta pruning and a heuristic board evaluator to select moves.

### Modified Capabilities
- `auto-players`: The `PLAYER_TYPES` registry grows from four to five entries to include `MinimaxPlayer`.

## Impact

- New file: `src/connect4/core/auto_players/minimax_player.py`
- Modified: `src/connect4/core/auto_players/__init__.py` (registry)
- Modified: `openspec/specs/auto-players/spec.md` (registry count and new entry)
- New tests in `tests/core/test_auto_players.py`
- No new third-party dependencies
