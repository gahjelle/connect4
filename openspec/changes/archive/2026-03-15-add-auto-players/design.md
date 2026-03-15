## Context

The game currently only supports two human players. The `Player` type is a pure data value (frozen dataclass with a `name` field) with no concept of move strategy. All turn progression runs through `Connect4App.action_drop`, which is synchronous and event-driven via Textual key bindings.

## Goals / Non-Goals

**Goals:**
- Define a pluggable `AutoPlayer` Protocol in the functional core so new strategies can be added without touching the shell.
- Implement `RandomPlayer` and `BlockerPlayer` as the first two strategies.
- Extend `NameEntryScreen` to let either or both players be set to an auto-player.
- Trigger auto-player moves with a 0.5 s delay so the human can see the board update.

**Non-Goals:**
- Look-ahead / minimax AI — out of scope for this change.
- Persisting player type across sessions.
- Mouse-based column selection.

## Decisions

### D1: AutoPlayer as a structural Protocol, not ABC

`AutoPlayer` is a `@runtime_checkable Protocol` with a single method `choose_column(self, state: BoardState) -> int` and a class attribute `default_name: str`. Protocol is preferred over ABC because:
- It keeps the contract lightweight and avoids mandatory inheritance.
- `@runtime_checkable` allows `isinstance` checks in tests without importing the protocol in implementation code.
- Future strategies only need to implement `choose_column` — no boilerplate.

Alternative considered: `ABC` with abstract methods. Rejected because it requires inheriting from the abstract base, adding coupling where none is needed.

### D2: PLAYER_TYPES registry in core

A module-level `dict[str, type[AutoPlayer] | None]` named `PLAYER_TYPES` maps display labels to implementation classes (`None` = human). The `NameEntryScreen` reads this dict to populate its `Select` widgets. Benefits:
- Adding a new AI type requires exactly one change: add a class and one dict entry.
- The shell never hard-codes AI type names.

### D3: Auto-player move triggered via set_timer in the shell

After a valid, non-terminal `action_drop`, the shell checks whether the next player is an auto-player. If so, it calls `self.set_timer(0.5, callback)` where the callback calls `action_drop` with the column chosen by `auto.choose_column(self.state)`. This reuses 100% of existing move, win, draw, and render logic with zero duplication.

Alternative considered: A separate `auto_move` method or Textual worker. Rejected — `set_timer` is the correct Textual primitive for a one-shot delayed callback and keeps the code simple.

### D4: _auto_move_pending flag to prevent double-scheduling

If the human presses a key while the auto-player timer is still counting down, a second timer would be queued on top of the first. A boolean `_auto_move_pending` flag on `Connect4App` prevents this: `action_drop` returns early for human-initiated calls when the flag is set. The flag is cleared at the start of the timer callback.

Alternative considered: A `_game_id` counter that invalidates stale callbacks. Rejected — adds more state and complexity for the same outcome.

### D5: BlockerPlayer simulates without mutating BoardState

`BlockerPlayer.choose_column` must test whether dropping into a column would let the opponent win — without affecting the live `BoardState`. The implementation copies the grid as `[row[:] for row in state.grid]`, computes the landing row manually, sets the cell to the opponent token, and calls `check_winner(copy, opponent)`. `BoardState.drop()` is never called on a speculative board.

### D6: default_name as a class attribute on each implementation

Each auto-player class carries `default_name: str` (e.g. `"Computer (Random)"`). The `PLAYER_TYPES` registry is keyed by these names. The `NameEntryScreen` auto-fills the name `Input` when the player type `Select` changes — only if the user has not manually edited the field away from its current default.

### D7: NameEntryScreen dismiss type widens to a 4-tuple

`NameEntryScreen` becomes `Screen[tuple[str, type[AutoPlayer] | None, str, type[AutoPlayer] | None]]`. The shell unpacks this in `_receive_names` and constructs auto-player instances there (`auto_cls()` if not `None`). Passing classes rather than instances keeps `NameEntryScreen` free of instantiation responsibility.

## Risks / Trade-offs

- **Stale timer after New Game** → Mitigated by `_auto_move_pending = False` in `action_new_game`; the guard at the top of `action_drop` (`if self._winner or self._is_draw`) also prevents moves on a just-reset board with no moves taken. Additionally, Player A auto-player must be re-triggered at the end of `action_new_game` if player A is an auto-player.
- **Computer-vs-computer infinite loop** → Not possible: every move either ends the game or schedules exactly one timer. The `_auto_move_pending` flag ensures only one timer is live at any time.
- **BlockerPlayer mis-identifies opponent** → The opponent is `PLAYER_A if state.current_player == PLAYER_B else PLAYER_B`. This is deterministic from `BoardState.current_player` — no shell state needed.
- **Snapshot tests break on NameEntryScreen change** → Expected; snapshots must be regenerated and committed after the shell change.

## Open Questions

None — all design decisions resolved.
