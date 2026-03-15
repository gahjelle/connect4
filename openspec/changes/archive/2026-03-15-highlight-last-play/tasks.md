## 1. TDD — Tests First

- [x] 1.1 Write a unit test asserting that after `action_drop(c)`, the `c`-th `ColumnLabels` label has CSS class `last-played` and no other label does
- [x] 1.2 Write a unit test asserting that on app launch (no moves), no column label carries `last-played`
- [x] 1.3 Write a unit test asserting that after `action_new_game()`, no column label carries `last-played`
- [x] 1.4 Run the new tests and confirm they fail (red)

## 2. Implementation

- [x] 2.1 Add a `_update_last_played_highlight()` helper method to `Connect4App` that reads `self.state.last_move` and updates the `last-played` CSS class on `ColumnLabels` labels accordingly
- [x] 2.2 Call `_update_last_played_highlight()` at the end of the successful-drop branch in `action_drop`
- [x] 2.3 Call `_update_last_played_highlight()` at the end of `action_new_game`
- [x] 2.4 Add a `.last-played` CSS rule to `connect4.tcss` (e.g. a distinct background colour for the label)

## 3. Snapshot Tests

- [x] 3.1 Run the full test suite and confirm the new unit tests pass and existing snapshot tests fail due to the visual change
- [x] 3.2 Regenerate snapshots: `uv run pytest --snapshot-update`
- [x] 3.3 Copy updated `.raw` files to `tests/__snapshots-preview__/` with `.svg` extension for browser preview
- [x] 3.4 Run the full suite again and confirm all tests pass

## 4. Code Quality

- [x] 4.1 Run `uv run ruff check --fix` and `uv run ruff format` and resolve any issues
- [x] 4.2 Run `uv run ty check` and resolve any type errors
- [x] 4.3 Run `uv run pytest --cov` and confirm 100% coverage (add `# pragma: no cover` with justification for any intentionally excluded lines)
