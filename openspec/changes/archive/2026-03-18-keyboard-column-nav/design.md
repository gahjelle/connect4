## Context

The app already handles column selection via `BINDINGS` that call `action_drop(column)` for keys `1`–`7`. Column label highlighting is done by toggling a CSS class on `ColumnLabels` child labels — the `last-played` pattern is already established. There is no concept of a "selected column" state today; each number key maps directly to an immediate drop.

Adding arrow-key navigation requires introducing a persistent cursor column and a separate visual highlight that survives between key presses.

## Goals / Non-Goals

**Goals:**
- `←` / `→` move a cursor across the 7 columns (with wrap-around).
- `Enter` drops a token into the cursor column.
- The cursor column is visually distinguished on the `ColumnLabels` row at all times during a human player's turn.
- Pressing a number key `1`–`7` continues to drop immediately AND moves the cursor to that column.
- The cursor resets to column 3 (centre) on new game.
- Cursor movement and Enter are silently ignored when it is an auto-player's turn or the game is over.

**Non-Goals:**
- Touch or mouse input.
- Animated token preview in the board grid (that is F07).
- Any change to the functional core.

## Decisions

### D1 — Cursor state lives on `Connect4App`

`Connect4App` already owns all mutable UI state (`self.state`, auto-player scheduling, status bar updates). Adding `self._cursor_col: int = 3` there is consistent and keeps `Board` / `ColumnLabels` as pure display widgets.

*Alternative considered*: reactive attribute on `Board`. Rejected — `Board` does not have access to game-state guards (auto-player turn, game-over), so the guard logic would need to leak into the widget layer.

### D2 — New CSS class `cursor-col` on `ColumnLabels`, independent of `last-played`

The cursor highlight and the last-played highlight serve different purposes and may coexist on the same column. Using a second CSS class (`.cursor-col`) keeps the two concerns separate and avoids complex class-juggling logic.

*Alternative considered*: reuse `last-played` for the cursor. Rejected — they have different semantics and different update lifecycles.

### D3 — Arrow key and Enter bindings added to `Connect4App.BINDINGS`

Consistent with how `1`–`7` and `n` / `q` are already bound. New actions: `action_move_cursor_left()`, `action_move_cursor_right()`, `action_drop_cursor()`.

### D4 — Number keys move the cursor as a side-effect

When `action_drop(column)` succeeds (not ignored), update `self._cursor_col = column` and refresh the cursor highlight. This keeps the cursor in sync when the player mixes number and arrow keys.

### D5 — Cursor highlight cleared when auto-player is active

When the auto-player fires, the cursor highlight is removed (no column carries `.cursor-col`). It is restored to `self._cursor_col` when the human player's turn begins. This avoids the confusing appearance of a cursor that does nothing.

## Risks / Trade-offs

- **Snapshot tests will break** — any visual change to the column labels row requires regenerating SVG snapshots. This is expected and handled by the standard snapshot update workflow.
- **Wrap-around may surprise some players** — wrapping is more ergonomic than clamping for a 7-column board, but is an opinionated choice. It can be changed without interface impact.
- **Cursor visible during draw/win state** — since the cursor column does not change on game over, it will remain highlighted until a new game starts. This is acceptable; column keys and Enter are already silently ignored in that state.
