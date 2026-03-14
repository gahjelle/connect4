## Context

The game board and turn-switching logic already exist in `src/connect4/core/board.py`. After each `BoardState.drop()` call, the app has no way to know if the move just won the game. The TUI (`app.py`) simply cycles to the next player unconditionally.

Win detection belongs in the functional core — it is a pure function of board state with no I/O.

## Goals / Non-Goals

**Goals:**
- Add a pure `check_winner` function to the functional core that returns the winning `Player` (or `None`)
- Call `check_winner` from `action_drop` after every successful drop
- Show the winner's name in the status bar and disable further moves when the game is won

**Non-Goals:**
- Draw detection (full board with no winner)
- AI opponent
- Game restart after win

## Decisions

### Where to put win detection

**Decision**: New file `src/connect4/core/win.py` exporting `check_winner(grid, player) -> bool`.

Alternatives considered:
- Add a method to `BoardState`: couples state and logic more tightly; harder to unit-test in isolation.
- Add a free function in `board.py`: the board module is already clean; keeping win logic separate respects single-responsibility and makes it easier to test.

The function signature takes the grid and the *last player who moved* (before the switch) rather than the full `BoardState`, so it is a pure data-in/data-out function.

### Win detection algorithm

**Decision**: Check all four directions (horizontal, vertical, diagonal ↗, diagonal ↘) for a run of 4 from each cell. Iterate over all cells; for each cell that matches `player`, try to extend a run of 4 in all four directions. Stop as soon as one is found.

This is O(rows × columns × 4 × 4) ≈ 672 operations — trivially fast for a 6×7 board.

### Game-over state in the TUI

**Decision**: Add a `_winner: Player | None` attribute on `Connect4App`. When set, key presses that would drop a token are ignored (early return in `action_drop`). The status bar is updated to display e.g. `"Player A wins!"`.

Alternative: disable bindings dynamically via Textual's `check_action` — more idiomatic Textual, but adds complexity. Simple early return is simpler and fully testable.

## Risks / Trade-offs

- Snapshot tests will need regeneration after the status bar message format changes for the winner state.
- The `check_winner` function receives the player *before* the switch in `drop()`. The caller (app) must pass `state.current_player` *before* calling `drop`, or extract the last player differently. **Chosen approach**: call `check_winner` after `drop()` succeeds, passing the cell value that was just placed (which is the *previous* `current_player`). Since `drop()` switches players after placing, the winner is `state.grid[row][col]` — easier to just scan the whole grid for the last-moved player. The app will track `last_player` before calling `drop()`.

## Open Questions

None — scope is small and well-defined.
