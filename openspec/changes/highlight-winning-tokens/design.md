## Context

The current `check_winner` function in `connect4.core.game_logic` returns a plain `bool`. The TUI shell detects wins but has no way to know _which_ four cells form the winning line. Without that information it cannot apply a visual distinction to those cells. The board remains visually unchanged after a win — the only feedback is the status bar message.

## Goals / Non-Goals

**Goals:**
- Expose the four winning cell positions from the functional core without breaking the existing `check_winner` API.
- Apply a CSS class to exactly the four winning `BoardCell` widgets when a win is detected.
- Clear the highlight when a new game starts.

**Non-Goals:**
- Animations or flashing effects on the winning cells.
- Highlighting near-wins or threats.
- Changing the existing `check_winner` or `is_draw` signatures.

## Decisions

### Add `find_winning_cells` alongside `check_winner` rather than replacing it

`check_winner` is called in game-flow checks (auto-player, draw detection) where only the boolean matters. Changing its return type would force every call site to unpack a result. A separate `find_winning_cells(grid, player) -> list[CellPosition] | None` function keeps those call sites clean while giving the shell exactly what it needs.

Considered alternative: returning `list[CellPosition] | None` from `check_winner` directly and deriving the boolean with `bool(check_winner(...))`. Rejected because it changes the public API, breaks existing tests, and adds noise at every non-highlighting call site.

### Apply the highlight in the app shell, not the core

`find_winning_cells` returns positions; the shell loops over them and adds a CSS class to each `BoardCell`. This keeps the core free of UI concepts and follows the Functional Core / Imperative Shell principle already established in the codebase.

### Use a `.winner` CSS class on `BoardCell`, consistent with `.player-a` / `.player-b`

The existing pattern for cell state is CSS classes. Adding `.winner` means no new widget API is needed — the CSS file gains one rule, and the shell toggles the class on the relevant cells. Removing the class on new game mirrors how `last-played` is cleared from column labels.

### `find_winning_cells` scans all four directions and returns the first winning line found

On a valid Connect 4 board a position can only have one winning line (two lines sharing a cell cannot both be exactly four long without one player having five-in-a-row, which the drop logic prevents). Returning the first found line is therefore correct and avoids complicating the return type.

## Risks / Trade-offs

- **Minor board scan duplication**: `check_winner` and `find_winning_cells` both scan the board. Given a 7×6 grid this is negligible. Sharing an internal helper is possible but would add abstraction complexity for no practical benefit.
- **CSS class left on cells if game ends without new game**: The `.winner` class persists on cells until a new game is started, which is the intended behaviour (the winning state should remain visible). No extra cleanup path is needed.

## Migration Plan

No data migration required. The change is additive on the core side and a UI addition on the shell side. Snapshot tests will need regeneration after the CSS rule is added.
