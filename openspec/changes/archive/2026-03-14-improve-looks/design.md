## Context

The TUI is currently a single `app.py` file with all Textual CSS embedded in `DEFAULT_CSS` class attributes on `BoardCell`, `Board`, and `Connect4App`. The board (35×18 chars) is centered via `align: center middle` on the app. Player colors use Textual theme variables (`$error` for Player A, `$warning` for Player B). There are no column labels, and the cell size is 5×3.

## Goals / Non-Goals

**Goals:**
- Move all CSS into `src/connect4/connect4.tcss` and load it via `CSS_PATH` on the app
- Center the board horizontally (vertically centered is already working)
- Add a row of `Label` widgets above the board showing "1" through "7"
- Change Player A color to red (`red`) and Player B to light-blue (`lightblue` / `#87CEEB`)
- Increase disk visual size if feasible within a single-character-per-cell model

**Non-Goals:**
- Changing game logic or core data structures
- Adding animations or sounds
- Changing the status bar layout beyond player-color theming

## Decisions

### Decision: External CSS via `CSS_PATH`

Textual supports `CSS_PATH` as a class attribute on `App` (and on any `Widget`) pointing to a `.tcss` file relative to the module. This is the canonical Textual approach and avoids the boilerplate of `DEFAULT_CSS` strings scattered across classes. All style blocks migrate verbatim, then refined.

**Alternative considered**: Keep `DEFAULT_CSS` but deduplicate via a shared constant — rejected because it still keeps styles in Python and doesn't improve maintainability.

### Decision: Column labels as a `Horizontal` container of `Label` widgets

A row of seven `Label` widgets in a `Horizontal` container, each sized to match the cell width (5 columns), sits directly above the `Board`. This is the simplest approach and keeps the label row in sync with column widths automatically when widths are changed in CSS.

**Alternative considered**: A single `Label` with pre-formatted text — rejected because it couples label spacing to font metrics and breaks if cell width changes.

### Decision: Board centering via a wrapper `Vertical`

Wrapping `Board` and the label row in a `Vertical` (or `ContentSwitcher`) and centering the app with `align: center middle` already works. The `Board` itself needs an explicit `width` so it doesn't stretch to fill. Current implementation already does this; no structural change needed beyond confirming CSS.

**Alternative considered**: Using `align-horizontal: center` on the `Board` directly — same effect, but the wrapper approach keeps the label row aligned automatically.

### Decision: Player colors — named CSS colors

Use `red` for Player A and `lightblue` for Player B. These are standard CSS named colors supported by Textual's Rich backend and are visually distinct on both dark and light terminal themes.

**Alternative considered**: Textual theme variables (`$error`, `$warning`) — already in use, but theme-dependent and not the specific colors requested.

### Decision: Larger disks — BLACK LARGE CIRCLE + wider cell

Replace `●` (U+25CF, BLACK CIRCLE) with `⬤` (U+2B24, BLACK LARGE CIRCLE) in `BoardCell.render()`, and widen the cell from `width: 5` to `width: 7` in CSS. The larger character is visually more prominent; the wider cell gives it room to breathe and makes the board easier to read.

**Alternative considered**: True double-width CJK characters — rejected due to inconsistent terminal support. Height increase from 3 to 5 — possible but makes the board very tall; width-only increase is a better trade-off.

## Risks / Trade-offs

- [Terminal font support] Wider cells assume a monospace font with consistent character width — standard for terminal apps; low risk.
- [Snapshot test breakage] Any existing Textual snapshot tests will need regeneration after visual changes — expected and acceptable.
- [CSS_PATH resolution] Textual resolves `CSS_PATH` relative to the module file; the `.tcss` file must live alongside `app.py` in `src/connect4/`. This is straightforward.
