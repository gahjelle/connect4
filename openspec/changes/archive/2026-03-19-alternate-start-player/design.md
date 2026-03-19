## Context

`Connect4App` tracks game state in a `BoardState` dataclass. `BoardState` has a `current_player` field that defaults to `PLAYER_A`, meaning every new game always starts with Player A. The `action_new_game` method creates a fresh `BoardState()` (using that default) and hard-codes the status bar update to `self._player_a_name`.

`BoardState` already accepts `current_player` as a constructor argument, so no changes to the functional core are required.

## Goals / Non-Goals

**Goals:**
- After the first game, each call to `action_new_game` starts with the player who did _not_ start the previous game.
- The status bar and auto-player scheduling both respect the new start player.

**Non-Goals:**
- Persisting the alternation across sessions (app restart always starts with Player A).
- Changing who starts when new player names are entered (name re-entry counts as a fresh session).
- Any UI element explicitly labelling "this player starts next".

## Decisions

### Track game count as an instance attribute

Add `_game_count: int` to `Connect4App.__init__`, initialised to `0`. The start player for game `n` is derived as:

```python
start_player = PLAYER_A if self._game_count % 2 == 0 else PLAYER_B
```

On each `action_new_game` call, increment the counter before deriving the start player:

```python
self._game_count += 1
start_player = PLAYER_A if self._game_count % 2 == 0 else PLAYER_B
self.state = BoardState(current_player=start_player)
```

This makes the game number the single source of truth: game 0 (initial), 2, 4, … → Player A starts; game 1, 3, 5, … → Player B starts.

**Alternative considered — plain `_start_player: Player` toggle**: Toggling a `Player` attribute also works, but the integer counter is more transparent for debugging (e.g. logging `_game_count` immediately tells you how many games have been played) and makes the alternation rule explicit via `% 2`.

**Alternative considered — store in `BoardState`**: `BoardState` is a pure-core dataclass with no knowledge of sessions. Encoding session-level alternation there would violate the functional-core / imperative-shell separation.

### Reset `_game_count` on name re-entry

When `_receive_names` fires (the player names are re-entered), `_game_count` should reset to `0` so the new session begins consistently with Player A. This matches the "fresh session" semantic.

## Risks / Trade-offs

- **Snapshot tests will fail**: The status bar after a new game will show Player B's name on the second game. Snapshots covering `action_new_game` must be regenerated. → Acceptable; regeneration is a documented step in CLAUDE.md.
- **Auto-player chain on new game**: `_maybe_schedule_auto_move` already uses `self.state.current_player`, so it will naturally pick up the new start player with no additional changes.

## Open Questions

None — the design is straightforward given the existing architecture.
