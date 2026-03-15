## Context

The app currently has a single screen with no way to restart or name players. `BoardState` and `check_winner` live in the core; the Textual shell in `app.py` is already thin. The four new user-facing features map cleanly onto two pure-core additions and two shell extensions.

## Goals / Non-Goals

**Goals:**
- Add `is_draw` pure function to the functional core.
- Add a name-entry screen that collects player names before the first move.
- Add a single "new game" action (`n`) that works both as an abandon-and-restart and as a post-game replay trigger.
- Show a draw message in the status bar on a full board with no winner.

**Non-Goals:**
- Persistent score tracking across sessions.
- Network or AI opponents.
- Mid-game name changes.

## Decisions

### Draw detection lives in `core/draw.py`

A draw occurs when every cell is occupied and no player has won. The function signature is:

```python
def is_draw(grid: list[list[Player | None]]) -> bool
```

**Rationale**: Matches the pattern of `core/win.py` — one file, one focused pure function. Avoids growing `win.py` into a grab-bag. The caller (shell) is responsible for checking win first, then draw.

*Alternative considered*: Add to `win.py`. Rejected — mixing draw detection with win detection muddles the module's single responsibility.

### Name entry via a Textual `Screen`

A dedicated `NameEntryScreen(Screen)` is pushed onto the screen stack at startup. It displays two `Input` widgets (one per player) with defaults "Player A" and "Player B". Pressing Enter/Submit pops the screen and passes the names back to `Connect4App` via `app.pop_screen(result)`.

**Rationale**: Textual's screen stack is the idiomatic way to show transient UI before the main view. It keeps name-gathering code isolated and easy to snapshot-test independently.

*Alternative considered*: Modal overlay on top of the board. Rejected — the board isn't relevant yet and showing it underneath adds visual noise.

### Single `n` key for "new game" (abandon + replay)

Pressing `n` at any point — mid-game or after a game ends — resets the board and status bar as if the app had restarted. It does **not** re-show the name-entry screen; names persist across games in the same session.

**Rationale**: "Abandon" and "start over after win/draw" are the same operation from the app's perspective. A single binding is simpler to learn and implement.

*Alternative considered*: Separate keys for abandon vs. new game. Rejected — unnecessary complexity; player names don't need re-entering on every game.

### Game-over state blocks column keys but not `n`

The existing `_winner` guard is extended to also block column keys when a draw is detected. The `n` key is always active.

## Risks / Trade-offs

- [Snapshot tests will break] The name-entry screen and post-game status changes alter the visual output of the app. → Snapshots must be regenerated after implementation (`pytest --snapshot-update`).
- [Players accidentally press `n`] Pressing `n` during a close game destroys board state with no confirmation. → Acceptable for a casual local game; a confirmation dialog would add more complexity than it is worth.

## Migration Plan

No external state or data format changes. The change is self-contained to the Python source and CSS. No migration required.
