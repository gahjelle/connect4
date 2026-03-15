## Context

The `BoardState` already records the column of the last successful drop in `state.last_move: int | None`. The TUI renders column labels via a `ColumnLabels` widget containing 7 `Label` children (one per column). Post-move board updates are applied in `action_drop`; post-new-game resets are applied in `action_new_game`. All visual styling lives in `connect4.tcss`.

## Goals / Non-Goals

**Goals:**
- After each successful drop, visually distinguish the column header of the last-played column so opponents can instantly see where a token landed.
- Clear the highlight when a new game starts.

**Non-Goals:**
- Highlighting individual cells (rows) within the column — column-label highlighting is sufficient.
- Persisting highlight state across sessions.
- Highlighting in the name-entry screen.

## Decisions

### Decision: Highlight the column label, not individual cells

Alternatives considered:
- **Highlight all 6 cells in the last column**: More visually prominent but requires iterating 6 cells and changing their background, which risks clashing with player-a/player-b colour classes and complicates CSS specificity.
- **Highlight only the newly placed cell**: Requires computing the row from the board grid on each update; adds complexity for marginal gain since the cell's player colour already draws attention.
- **Highlight the column label** (chosen): The `ColumnLabels` row sits directly above the board. A simple CSS class on the matching `Label` (e.g. `last-played`) provides a compact, unambiguous indicator with no CSS conflicts. The column index maps directly to a child index.

### Decision: Use a CSS class `last-played` on the column label

Adding and removing a CSS class keeps the highlight logic declarative and consistent with the existing `player-a`/`player-b` pattern. No inline styles are introduced.

### Decision: Manage the class in `action_drop` and `action_new_game`

Both methods already handle post-move and post-reset UI updates. Extending them with a helper `_update_last_played_highlight()` keeps all board-state-to-UI synchronisation in the same layer.

## Risks / Trade-offs

- **Snapshot tests will fail** after this change because the column label visual output changes. → Regenerate snapshots with `uv run pytest --snapshot-update` after implementation and commit updated SVGs.
- **Column index to widget mapping**: `ColumnLabels` children are queried as a list; the index must match `state.last_move` exactly (0-based). Off-by-one would highlight the wrong column. → Cover with a unit test that verifies the CSS class is on the correct label index.

## Migration Plan

No data migration or deployment steps required. The change is purely additive to the TUI layer.
