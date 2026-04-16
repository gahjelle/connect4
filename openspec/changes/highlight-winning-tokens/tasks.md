## 1. Core: find_winning_cells function

- [ ] 1.1 Write failing tests for `find_winning_cells` covering horizontal, vertical, diagonal wins, and the no-win (`None`) case
- [ ] 1.2 Implement `find_winning_cells(grid, player) -> list[CellPosition] | None` in `connect4/core/game_logic.py`
- [ ] 1.3 Verify 100% coverage on `game_logic.py` (run `uv run pytest --cov`)

## 2. Shell: pass winning cells to the board on win

- [ ] 2.1 In the app's win-detection path, call `find_winning_cells` and store the result
- [ ] 2.2 Add a method/property to the board widget (or individual `BoardCell`) that accepts a list of winning positions and adds the `winner` CSS class to each matching cell
- [ ] 2.3 Clear the `winner` CSS class from all cells when a new game starts

## 3. CSS: style the winning cells

- [ ] 3.1 Add a `.winner` rule to `connect4.tcss` that visually distinguishes winning cells (e.g. bright/bold foreground)

## 4. Tests and snapshots

- [ ] 4.1 Write a unit/integration test confirming that `winner` CSS class is present on exactly the four winning cells after a win
- [ ] 4.2 Write a unit/integration test confirming that `winner` CSS class is absent from all cells after a new game
- [ ] 4.3 Regenerate snapshot baselines (`uv run pytest --snapshot-update`) and verify only win-state snapshots changed
- [ ] 4.4 Copy updated `.raw` snapshot files to `tests/__snapshots-preview__/` with `.svg` extension
- [ ] 4.5 Run full test suite and confirm it passes with no regressions
