## Context

The app currently renders a static empty board. The shell (`app.py`) has no concept of game state — `BoardCell.owner` is always `None` and the current player is a hardcoded label.

This change wires up the game loop: a pure core `BoardState` tracks which cells are occupied and by whom, the shell reads from it to render colours, and key presses drive the loop forward.

## Goals / Non-Goals

**Goals:**
- `BoardState` in the core: a 7×6 grid tracking cell ownership, a `drop(column)` method applying gravity, and a `current_player` that switches after each move
- Key bindings `1`–`7` in the shell trigger `drop()` and refresh the board display
- `BoardCell` renders with a player-specific colour (CSS class) when occupied
- Status bar updates reactively to always show the active player's name

**Non-Goals:**
- Win detection (next change)
- Full column handling (column-full silently ignored for now — keeps scope minimal)
- Draw detection, AI opponent, animations

## Decisions

### `BoardState` as a pure dataclass in the core
`BoardState` holds a `grid: list[list[Player | None]]` (rows × columns) and a `current_player: Player`. `drop(column: int) -> bool` applies gravity (finds the lowest empty row in the column), places the token, switches `current_player`, and returns `True`. Returns `False` if the column is full (no state change). No Textual imports.

**Alternative considered**: Using a flat `dict[tuple[int,int], Player]` — rejected for being less readable when indexing by row/column.

### Cell ownership communicated via CSS classes on `BoardCell`
`BoardCell` gains a `owner: Player | None` attribute. When set, the shell adds CSS classes `player-a` or `player-b` to style the circle differently (colour). The shell iterates all cells after each move and refreshes their owner from `BoardState.grid`.

**Alternative considered**: Reactive attribute on `BoardCell` — cleaner long-term but adds complexity before win detection is needed. CSS class approach is simpler and fully testable.

### Shell owns the `BoardState` instance; core is stateless except for `BoardState`
`Connect4App` holds one `BoardState`. Key press handlers call `state.drop(col)` then repaint. This keeps all I/O in the shell and all logic in the core.

### Column-full moves silently ignored
Pressing a key for a full column does nothing (no error, no message). Win detection (next change) will also handle the end-of-game case, so adding a full-column message now would be premature.

## Risks / Trade-offs

- **`BoardState` mutation is in-place** → straightforward for now; if we later need undo or AI look-ahead, we'll revisit immutability. Acceptable trade-off at this stage.
- **Repainting all 42 cells after every move** → trivially fast; Textual batches DOM updates anyway.
- **No full-column feedback** → users may be confused. Acceptable until win detection adds proper end-state messaging.
