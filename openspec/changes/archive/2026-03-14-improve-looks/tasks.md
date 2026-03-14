## 1. Branch Setup

- [x] 1.1 Create feature branch `chore/improve-looks` from `main`

## 2. External CSS File

- [x] 2.1 Write failing test asserting `Connect4App` has no `DEFAULT_CSS` attribute (or it is empty)
- [x] 2.2 Create `src/connect4/connect4.tcss` with all existing styles migrated from `DEFAULT_CSS` strings in `app.py`
- [x] 2.3 Set `CSS_PATH = "connect4.tcss"` on `Connect4App` and remove `DEFAULT_CSS` from `Connect4App`, `Board`, and `BoardCell`

## 3. Player Colors

- [x] 3.1 Write failing test asserting `.player-a` color resolves to red and `.player-b` resolves to light-blue (or that the CSS file contains the correct color values)
- [x] 3.2 Update `connect4.tcss`: set `.player-a { color: red; }` and `.player-b { color: lightblue; }`

## 4. Wider Cells

- [x] 4.1 Write failing test asserting `BoardCell` width is at least 7 and renders `⬤` (U+2B24, BLACK LARGE CIRCLE)
- [x] 4.2 Change `BoardCell.render()` to return `"⬤"` instead of `"●"`
- [x] 4.3 Update `connect4.tcss`: set `BoardCell { width: 7; }` and adjust `Board { width: 49; }` accordingly

## 5. Column Labels

- [x] 5.1 Write failing tests: assert a `ColumnLabels` widget exists in the composed app and contains exactly 7 label children with text "1"–"7"
- [x] 5.2 Implement `ColumnLabels` widget in `app.py`: a `Horizontal` container yielding `Label` widgets for "1" through "7"
- [x] 5.3 Add `ColumnLabels` to `Connect4App.compose()` above the `Board`
- [x] 5.4 Add CSS for `ColumnLabels` and its child `Label` widgets to `connect4.tcss` (width matching cell width, centered text)

## 6. Board Centering

- [x] 6.1 Write failing test asserting the app layout centers the board horizontally
- [x] 6.2 Wrap `ColumnLabels` and `Board` in a `Vertical` container in `compose()` if needed; ensure `Connect4App` CSS has `align: center middle`

## 7. Verification

- [x] 7.1 Run `uv run pytest --cov` and confirm 100% coverage (add `# pragma: no cover` with justification where needed)
- [x] 7.2 Run `uv run ruff check` and `uv run ruff format` — fix any issues
- [x] 7.3 Run `uv run ty check` — fix any type errors
- [x] 7.4 Launch the app manually (`uv run connect4`) and verify all visual changes look correct
