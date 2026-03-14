## Context

This is the initial implementation of the Connect 4 TUI. There is no existing codebase to integrate with — the project starts here. The TUI must be built with Textual (as mandated by the project) and follow the `src` layout under `src/connect4/`.

The scope is deliberately narrow: display the board and status bar, allow quitting. No game logic is implemented yet.

## Goals / Non-Goals

**Goals:**
- Render a 7-column × 6-row Connect 4 board as a grid of circular cells
- Show a status bar indicating the current player ("Player A" or "Player B")
- Allow the user to quit the app with `q` or `Ctrl+C`
- Establish the `src/connect4/` package structure following Functional Core, Imperative Shell

**Non-Goals:**
- Game logic (turn progression, win detection, move input)
- AI / computer player
- Persistent state or configuration
- Animations or advanced styling

## Decisions

### Functional Core, Imperative Shell split
The project mandates FCIS. Even in this initial change — which has no game logic — the module split must be established correctly so future changes slot in without restructuring.

- **Core** (`src/connect4/core/`): Pure Python. This change introduces `src/connect4/core/players.py` with a `Player` named tuple (or dataclass) holding a player's display name. No Textual imports allowed here.
- **Shell** (`src/connect4/app.py`): The Textual app, `BoardCell` widget, and `Board` widget. Reads from the core; performs all I/O.

**Alternative considered**: Putting `Player` directly in `app.py` — rejected because it entangles a pure data concept with the shell, violating FCIS from day one.

### Textual as the TUI framework
Textual is mandated by CLAUDE.md. It provides a reactive widget model well-suited to a grid-based game board.

### Board rendered as a CSS Grid of custom widgets
Each cell is a `BoardCell` widget that renders as a coloured circle using Unicode (e.g., `●`). The board container uses Textual's `Grid` layout with 7 columns and 6 rows. This keeps each cell self-contained and easy to style/extend later.

**Alternative considered**: Using `rich` tables directly — rejected because Textual widgets give us reactive updates for free when game logic is added.

### Status bar as a Textual `Footer`-style Static widget
A `Label` in the app's footer area displays the current player. Using a `Static` widget below the board (rather than a real `Footer`) keeps it simple and visually separate.

### Entry point via `__main__.py`
`python -m connect4` runs the app. A `connect4` console script in `pyproject.toml` will also be provided.

### No game state in this change
`current_player` is a fixed attribute on the app ("Player A") — it is not wired to any logic. This is intentional: game logic is out of scope.

## Risks / Trade-offs

- **Textual API churn** → Mitigation: pin the Textual version in `pyproject.toml` and use Context7 to verify the current API before writing code.
- **Cell sizing / terminal font** → Mitigation: use a simple Unicode circle and let Textual handle sizing; document that a monospace font is assumed.
- **100% coverage requirement** → Mitigation: TUI code that requires a running event loop will be marked `# pragma: no cover` with an explanation; all pure logic is fully covered.
