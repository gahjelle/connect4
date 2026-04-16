## Context

The current `check_winner` function in `connect4.core.game_logic` returns a plain `bool`. The TUI shell detects wins but has no way to know _which_ four cells form the winning line. Without that information it cannot apply a visual distinction to those cells. The board remains visually unchanged after a win — the only feedback is the status bar message.

## Goals / Non-Goals

**Goals:**
- Expose the four winning cell positions from the functional core.
- Apply a CSS class to exactly the four winning `BoardCell` widgets when a win is detected.
- Clear the highlight when a new game starts.

**Non-Goals:**
- Animations or flashing effects on the winning cells.
- Highlighting near-wins or threats.
- Changing the existing `is_draw` signature.

## Decisions

### Merge winning-cells location into `check_winner`

`check_winner` is changed from `-> bool` to `-> list[CellPosition] | None`. It returns the four positions of the winning line when one exists, and `None` otherwise. Call sites that only need a boolean use `bool(check_winner(...))` or `check_winner(...) is not None`.

Considered alternative: keeping `check_winner` as `-> bool` and adding a separate `find_winning_cells`. Rejected by the user because two functions doing nearly the same board scan is redundant — the merged form is cleaner and the caller-side adaptation (`bool(...)`) is trivial.

### Apply the highlight in the app shell, not the core

`check_winner` returns positions; the shell loops over them and adds a CSS class to each `BoardCell`. This keeps the core free of UI concepts and follows the Functional Core / Imperative Shell principle already established in the codebase.

### Use a `.winner` CSS class on `BoardCell`, consistent with `.player-a` / `.player-b`

The existing pattern for cell state is CSS classes. Adding `.winner` means no new widget API is needed — the CSS file gains one rule, and the shell toggles the class on the relevant cells. Removing the class on new game mirrors how `last-played` is cleared from column labels.

### `check_winner` scans all four directions and returns the first winning line found

On a valid Connect 4 board a position can only have one winning line (two lines sharing a cell cannot both be exactly four long without one player having five-in-a-row, which the drop logic prevents). Returning the first found line is therefore correct and avoids complicating the return type.

## Risks / Trade-offs

- **Breaking API change**: All existing `check_winner` call sites must be updated to handle `list[CellPosition] | None` instead of `bool`. The project is self-contained with no external consumers, so this is a controlled change.
- **CSS class left on cells if game ends without new game**: The `.winner` class persists on cells until a new game is started, which is the intended behaviour (the winning state should remain visible). No extra cleanup path is needed.

## Migration Plan

Update all `check_winner` call sites in `src/` and `tests/` to use the new return type. Sites that only need a truth value should use `check_winner(...) is not None`. Snapshot tests will need regeneration after the CSS rule is added.
