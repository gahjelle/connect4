## Why

The game description promises play against the computer, but only human-vs-human is currently supported. Adding pluggable auto-players unlocks solo play and lays the foundation for future AI improvements.

## What Changes

- Introduce an `AutoPlayer` Protocol in the functional core so new AI strategies can be added without touching the shell.
- Add two concrete implementations: `RandomPlayer` (picks a random valid column) and `BlockerPlayer` (blocks the opponent if they are one move from winning, otherwise plays randomly).
- Extend the name-entry screen with a player-type selector (`Select`) per player so either or both players can be set to an auto-player.
- Auto-players fire with a 0.5 s delay after each move, giving the human time to see what happened.
- Auto-player types carry a `default_name` class attribute (e.g. `"Computer (Random)"`) that pre-fills the name input when the type is selected; the user can still override it.

## Capabilities

### New Capabilities

- `auto-players`: The `AutoPlayer` Protocol, `valid_columns` helper, `RandomPlayer`, `BlockerPlayer`, and the `PLAYER_TYPES` registry in the functional core.

### Modified Capabilities

- `player-names`: The name-entry screen gains a player-type `Select` widget per player and reactive name auto-fill when the type changes.
- `tui-app`: The app must schedule and execute auto-player moves with a 0.5 s delay, handle computer-vs-computer, and correctly reset auto-player state on new game.

## Impact

- New module: `src/connect4/core/auto_players.py`
- New test file: `tests/test_auto_players.py`
- Modified: `src/connect4/app.py` — `NameEntryScreen`, `Connect4App.__init__`, `on_mount`, `action_drop`, `action_new_game`
- Snapshot tests for the name-entry screen must be regenerated
- No new dependencies (uses `random` from stdlib and Textual's existing `Select` widget)
