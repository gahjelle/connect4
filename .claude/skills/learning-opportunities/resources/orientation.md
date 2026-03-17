# Connect 4 — Codebase Walkthrough

*2026-03-17T21:47:21Z by Showboat 0.6.1*
<!-- showboat-id: e001eb03-b6f7-4867-9d37-fbea33ea54d2 -->

## Table of Contents

1. [What This Repo Does](#what-this-repo-does)
2. [Architecture: Functional Core, Imperative Shell](#architecture)
3. [The Data Model: Players and BoardState](#data-model)
4. [Game Rules: Win Detection and Draw](#game-rules)
5. [The Auto-Player System](#auto-players)
6. [The Minimax AI](#minimax)
7. [The TUI Shell](#tui-shell)
8. [Board Widgets](#board-widgets)
9. [Code Listings](#code-listings)
10. [Suggested Exercise Sequence](#exercises)

## What This Repo Does

This repo implements a terminal-based Connect 4 game, playable against a human or a computer AI opponent. Players choose columns 1–7 via keyboard; tokens fall to the lowest empty row under gravity. The game detects four-in-a-row wins (horizontal, vertical, diagonal) and full-board draws. Several computer difficulty levels are available, from random play up to minimax search with alpha-beta pruning.

The entry point is `src/connect4/__main__.py`, which calls `Connect4App().run()` to start the Textual event loop. The `connect4` command-line script is declared in `pyproject.toml` under `[project.scripts]`.

## Architecture: Functional Core, Imperative Shell

The codebase is split into two layers with a strict boundary between them:

**Functional Core** lives in `src/connect4/core/`. Every module here is pure Python — no I/O, no event loops, no framework imports. All game logic (board state, gravity, win detection, auto-players) lives here and is fully unit-testable in isolation.

**Imperative Shell** lives in `src/connect4/app/`. This layer owns all I/O: it renders the board, handles keystrokes, schedules timed auto-player moves, and pushes dialog screens. It calls into the core and reacts to the values it receives, but contains no game logic itself.

The direction of imports is one-way: `app/` imports from `core/`, but `core/` never imports from `app/` or from Textual. This means you can run any core test without a running terminal or event loop. This boundary is the single most important architectural fact to internalise before making changes.

## The Data Model: Players and BoardState

Everything starts with two small types in `src/connect4/core/players.py` and `src/connect4/core/board.py`.

**`Player`** is a frozen dataclass with a single field: `name: str`. Two module-level singletons, `PLAYER_A` and `PLAYER_B`, are used everywhere — the entire codebase identifies players by object identity against these two constants *([Listing 1: players.py](#listing-1))*.

**`BoardState`** is the heart of the core. It is also a frozen dataclass, carrying three fields: `grid`, `current_player`, and `last_move`. The grid is typed as `dict[CellPosition, Player | None]` where `CellPosition = tuple[int, int]` — a (row, column) pair. Freezing `BoardState` enforces the functional style: instead of mutating in place, every move produces a *new* `BoardState` via `drop(column)` *([Listing 2: board.py](#listing-2))*.

The `drop()` method scans bottom-up for the lowest empty cell in the chosen column and returns a fresh `BoardState` with the token placed and `current_player` flipped. If the column is full it returns `None`. Because `BoardState` is immutable, the AI's minimax tree can hold many board states simultaneously without any risk of cross-contamination.

## Game Rules: Win Detection and Draw

`src/connect4/core/game_logic.py` contains two pure functions *([Listing 3: game_logic.py](#listing-3))*:

**`check_winner(grid, player)`** iterates every cell that belongs to `player` and, for each of the four directions (→ ↓ ↘ ↗), checks whether a run of four consecutive tokens extends from that cell. The helper `_run_of_four` walks three steps in the direction and returns `False` immediately on any out-of-bounds or wrong-player cell — a classic early-exit scan.

**`is_draw(grid)`** is a one-liner: if every cell in the grid is non-`None`, the board is full and no winner was found, so the game is a draw.

Both functions take the raw `Grid` dict rather than the full `BoardState`. This makes them composable — the auto-player's minimax evaluator calls `check_winner` on partial states without having to construct a full `BoardState` each time.

Note: `check_winner` is called with the *previous* player (the one who just moved), not `state.current_player`. The app does this correctly in `action_drop` by saving `last_player` before updating `self.state`.

## The Auto-Player System

All computer players live in `src/connect4/core/auto_players/`. The system uses a **structural protocol** (`typing.Protocol`) rather than inheritance *([Listing 4: protocol.py](#listing-4))*. Any class that exposes `default_name: str` and `choose_column(state) -> int` satisfies `AutoPlayer` — no subclassing required.

Four strategies ship with the game, registered in `__init__.py` under the `PLAYER_TYPES` dict:

- `RandomPlayer` — picks a random valid column each turn.
- `BlockerPlayer` — wins immediately if it can; otherwise blocks the opponent's immediate wins; otherwise plays randomly.
- `MirrorPlayer` — reflects the opponent's last move across the centre column.
- `MinimaxPlayer` — full lookahead AI (described next).

The `PLAYER_TYPES` dict maps display strings (e.g. `'Human'`, `'Computer (Minimax)'`) to the corresponding class or `None` for human. The name-entry screen uses this dict to populate its player-type dropdown, so adding a new AI strategy requires only creating a class that satisfies the protocol and adding one entry to `PLAYER_TYPES`.

## The Minimax AI

`src/connect4/core/auto_players/minimax_player.py` implements the strongest computer player *([Listing 5: minimax_player.py](#listing-5))*.

The core is a **negamax** implementation (a symmetric form of minimax): `_minimax(state, depth, alpha, beta)` always returns a score from the perspective of `state.current_player`, and callers negate the result when switching sides. This avoids duplicating max/min logic.

Two key optimisations:
1. **Alpha-beta pruning** — the `alpha`/`beta` bounds prune branches that cannot improve on the best already-found score, dramatically reducing the search tree.
2. **Centre-outward column ordering** — columns are explored in order of proximity to the centre (`_COLUMN_ORDER`). Because the centre tends to be strategically strongest, this ordering generates better alpha-beta cutoffs.

At terminal or depth-0 nodes, `_evaluate` scores the board with a window-based heuristic: it scores every 4-cell horizontal, vertical, and diagonal window based on how many tokens each player has in it, plus a positional bonus for centre-column occupancy.

`MinimaxPlayer.choose_column` is a thin wrapper that iterates the top-level moves, calls `_minimax` on each child state, and returns the column with the highest negated score.

## The TUI Shell

`src/connect4/app/main.py` contains `Connect4App`, the Textual application class *([Listing 6: action_drop in main.py](#listing-6))*. It is deliberately thin: it holds only transient UI state (`self.state`, `self._winner`, `self._is_draw`, auto-player references and timers), delegates all game-logic questions to the core, and reacts to the answers.

The key method is **`action_drop(column)`**: it calls `self.state.drop(column)` to get a new `BoardState`, updates all `BoardCell` widgets to reflect the new grid, then calls `check_winner` and `is_draw` to decide whether to show a result or schedule the next auto-player move.

Auto-player moves are driven by **`_maybe_schedule_auto_move`**, which uses Textual's `set_timer` to fire `_fire_auto_move` after a configurable delay. The delay is exposed as `Connect4App.auto_move_delay` (default 0.5 s) so tests can set it to 0 to avoid real-time waits.

On startup, `on_mount` pushes a `NameEntryScreen` modal. When that screen is dismissed it returns a `(PlayerInfo, PlayerInfo)` tuple, which `on_mount`'s callback uses to configure player names and auto-player types.

## Board Widgets

`src/connect4/app/widgets.py` defines three Textual widgets *([Listing 7: widgets.py](#listing-7))*:

**`BoardCell`** renders a single ● circle character. Its `set_owner` method adds or removes the CSS classes `player-a` and `player-b`, which `connect4.tcss` maps to the red and yellow colours you see on screen. The visual state lives entirely in CSS; the widget itself holds only a Python `owner` reference.

**`Board`** composes 42 `BoardCell` instances (6 rows × 7 columns) laid out by the grid CSS in `connect4.tcss`. When `action_drop` runs in `main.py`, it queries all `BoardCell` widgets via `self.query(BoardCell)` and updates them by flat index (`row * COLUMNS + col`).

**`ColumnLabels`** renders the 1–7 labels above the board. The label for the last-played column gets the `last-played` CSS class applied by `_update_last_played_highlight` in `main.py`, giving it a distinct colour to indicate where the previous move landed.

## Code Listings

The following listings contain the actual source files referenced throughout this walkthrough.

<a id="listing-1"></a>

### Listing 1: src/connect4/core/players.py — Player dataclass and singletons

```bash
cat src/connect4/core/players.py
```

```output
"""Player types for Connect 4 — pure data, no I/O."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Player:
    """A Connect 4 player, identified by display name."""

    name: str


PLAYER_A = Player(name="Player A")
PLAYER_B = Player(name="Player B")
```

<a id="listing-2"></a>

### Listing 2: src/connect4/core/board.py — BoardState dataclass and drop()

```bash
cat src/connect4/core/board.py
```

```output
"""Board state for Connect 4 — pure logic, no I/O."""

from __future__ import annotations

from dataclasses import dataclass, field

from connect4.core.players import PLAYER_A, PLAYER_B, Player

ROWS = 6
COLUMNS = 7

type CellPosition = tuple[int, int]
type Grid = dict[CellPosition, Player | None]


@dataclass(frozen=True)
class BoardState:
    """Immutable game board tracking cell ownership and the current player."""

    grid: Grid = field(
        default_factory=lambda: {
            (r, c): None for r in range(ROWS) for c in range(COLUMNS)
        }
    )
    current_player: Player = PLAYER_A
    last_move: int | None = None

    @classmethod
    def from_grid(
        cls, grid: Grid, current_player: Player, last_move: int | None
    ) -> BoardState:
        """Construct a BoardState with the given grid, player, and last move."""
        return cls(grid=grid, current_player=current_player, last_move=last_move)

    def drop(self, column: int) -> BoardState | None:
        """Drop the current player's token into *column* (0-based).

        Returns a new `BoardState` with the token placed at the lowest empty row
        and `current_player` advanced. Returns `None` if the column is full.
        """
        for row in range(ROWS - 1, -1, -1):
            if self.grid[row, column] is None:
                next_player = PLAYER_B if self.current_player == PLAYER_A else PLAYER_A
                return self.from_grid(
                    self.grid | {(row, column): self.current_player},
                    next_player,
                    column,
                )
        return None
```

<a id="listing-3"></a>

### Listing 3: src/connect4/core/game_logic.py — check_winner and is_draw

```bash
cat src/connect4/core/game_logic.py
```

```output
"""Game-outcome logic for Connect 4 — pure logic, no I/O."""

from connect4.core.board import COLUMNS, ROWS, Grid
from connect4.core.players import Player

# horizontal →, vertical ↓, diagonal ↘, diagonal ↗
_DIRECTIONS = [(0, 1), (1, 0), (1, 1), (-1, 1)]


def check_winner(grid: Grid, player: Player) -> bool:
    """Return ``True`` if *player* has four consecutive tokens on *grid*."""
    for row in range(ROWS):
        for col in range(COLUMNS):
            if grid[row, col] != player:
                continue
            for dr, dc in _DIRECTIONS:
                if _run_of_four(grid, player, row, col, dr, dc):
                    return True
    return False


def _run_of_four(
    grid: Grid, player: Player, row: int, col: int, dr: int, dc: int
) -> bool:
    """Return True if there are four consecutive *player* tokens starting at (row, col) in direction (dr, dc)."""
    for step in range(1, 4):
        r = row + dr * step
        c = col + dc * step
        if r < 0 or r >= ROWS or c < 0 or c >= COLUMNS:
            return False
        if grid[r, c] != player:
            return False
    return True


def is_draw(grid: Grid) -> bool:
    """Return True if every cell in *grid* is occupied (a drawn game)."""
    return all(cell is not None for cell in grid.values())
```

<a id="listing-4"></a>

### Listing 4: src/connect4/core/auto_players/protocol.py — AutoPlayer protocol and helpers

```bash
cat src/connect4/core/auto_players/protocol.py
```

```output
"""AutoPlayer protocol and shared helpers for auto-player strategies."""

from typing import Protocol, runtime_checkable

from connect4.core.board import BoardState, COLUMNS
from connect4.core.game_logic import check_winner
from connect4.core.players import PLAYER_A, PLAYER_B, Player


@runtime_checkable
class AutoPlayer(Protocol):
    """Protocol for automated Connect 4 players."""

    default_name: str

    def choose_column(self, state: BoardState) -> int:
        """Return the 0-based column index to drop a token into."""
        ...


def valid_columns(state: BoardState) -> list[int]:
    """Return 0-based indices of columns that have at least one empty cell."""
    return [col for col in range(COLUMNS) if state.grid[0, col] is None]


def opponent(player: Player) -> Player:
    """Return the other player."""
    return PLAYER_B if player == PLAYER_A else PLAYER_A


def would_win(state: BoardState, player: Player, column: int) -> bool:
    """Return True if dropping *player*'s token into *column* wins the game."""
    next_state = BoardState.from_grid(state.grid, player, state.last_move).drop(column)
    if next_state is None:
        return False  # pragma: no cover — only called on valid (non-full) columns
    return check_winner(next_state.grid, player)
```

<a id="listing-5"></a>

### Listing 5: src/connect4/core/auto_players/minimax_player.py — MinimaxPlayer

```bash
cat src/connect4/core/auto_players/minimax_player.py
```

```output
"""Minimax auto-player for Connect 4 with alpha-beta pruning."""

from connect4.core.auto_players.protocol import opponent
from connect4.core.board import BoardState, COLUMNS, ROWS
from connect4.core.game_logic import check_winner, is_draw
from connect4.core.players import Player

# Search depth — 5 half-moves ahead balances strength vs. response time
_DEPTH = 5

# Sentinel used as ±infinity for alpha-beta initialisation; larger than any reachable score
_INF = 100_000

# Heuristic window scores
_WIN_SCORE = 10_000
_THREE_OPEN = 50
_TWO_OPEN = 10
_THREE_OPP = -80

# Centre-column positional bonus
_CENTRE_COL = COLUMNS // 2
_CENTRE_BONUS = 3

# Centre-outward column order for better alpha-beta pruning
_COLUMN_ORDER = sorted(range(COLUMNS), key=lambda c: abs(c - _CENTRE_COL))


def _score_window(window: list[Player | None], player: Player) -> int:
    """Score a 4-cell window from *player*'s perspective."""
    opp = opponent(player)
    own = window.count(player)
    opp_count = window.count(opp)
    empty = window.count(None)

    if own == 3 and empty == 1:
        return _THREE_OPEN
    if own == 2 and empty == 2:
        return _TWO_OPEN
    if opp_count == 3 and empty == 1:
        return _THREE_OPP
    return 0


def _evaluate(state: BoardState, player: Player) -> int:
    """Heuristic board score for *player* on *state*."""
    grid = state.grid
    score = 0

    # Centre-column positional bonus
    for row in range(ROWS):
        if grid[row, _CENTRE_COL] == player:
            score += _CENTRE_BONUS

    # Horizontal windows
    for row in range(ROWS):
        for col in range(COLUMNS - 3):
            window = [grid[row, col + i] for i in range(4)]
            score += _score_window(window, player)

    # Vertical windows
    for col in range(COLUMNS):
        for row in range(ROWS - 3):
            window = [grid[row + i, col] for i in range(4)]
            score += _score_window(window, player)

    # Diagonal ↘
    for row in range(6 - 3):
        for col in range(COLUMNS - 3):
            window = [grid[row + i, col + i] for i in range(4)]
            score += _score_window(window, player)

    # Diagonal ↗
    for row in range(3, ROWS):
        for col in range(COLUMNS - 3):
            window = [grid[row - i, col + i] for i in range(4)]
            score += _score_window(window, player)

    return score


def _minimax(state: BoardState, depth: int, alpha: int, beta: int) -> int:
    """Return the value of *state* for `state.current_player` using negamax with alpha-beta.

    Scores are always from `current_player`'s perspective; callers negate the result.
    *depth* counts down to 0; larger values mean a terminal was found sooner.
    """
    current = state.current_player
    opp = opponent(current)
    if check_winner(state.grid, opp):
        return -_WIN_SCORE - depth  # opponent just won — prefer delaying losses
    if is_draw(state.grid) or depth == 0:
        return _evaluate(state, current)

    best = -_INF
    for col in [c for c in _COLUMN_ORDER if state.grid[0, c] is None]:
        child = state.drop(col)
        if child is None:
            continue  # pragma: no cover — col is known valid (top cell is None)
        val = -_minimax(child, depth - 1, -beta, -alpha)
        best = max(best, val)
        alpha = max(alpha, val)
        if alpha >= beta:
            break
    return best


class MinimaxPlayer:
    """Computer player using minimax search with alpha-beta pruning.

    Searches *_DEPTH* half-moves ahead, evaluating positions with a window-based
    heuristic. Columns are explored centre-outward to maximise alpha-beta pruning.
    """

    default_name: str = "Computer (Minimax)"

    def choose_column(self, state: BoardState) -> int:
        """Return the best column according to depth-limited minimax search."""
        valid = [c for c in _COLUMN_ORDER if state.grid[0, c] is None]
        best_col = valid[0]
        best_score = -_INF

        for col in valid:
            child = state.drop(col)
            if child is None:
                continue  # pragma: no cover — col is known valid (top cell is None)
            score = -_minimax(child, _DEPTH - 1, -_INF, _INF)
            if score > best_score:
                best_score = score
                best_col = col

        return best_col
```

<a id="listing-6"></a>

### Listing 6: src/connect4/app/main.py — action_drop (the core game loop in the shell)

```bash
sed -n '103,148p' src/connect4/app/main.py
```

```output
    def action_drop(self, column: int) -> None:
        """Drop the current player's token into *column*."""
        if self._winner is not None or self._is_draw:
            return
        if self._auto_move_pending:
            return
        last_player = self.state.current_player
        if (new_state := self.state.drop(column)) is None:
            return
        self.state = new_state
        cells = list(self.query(BoardCell))
        for row_idx in range(ROWS):
            for col_idx in range(COLUMNS):
                cells[row_idx * COLUMNS + col_idx].set_owner(
                    self.state.grid[row_idx, col_idx]
                )
        self._update_last_played_highlight()
        if check_winner(self.state.grid, last_player):
            self._winner = last_player
            self.query_one("#status-bar", Label).update(
                f"{self._player_name(last_player)} wins!"
            )
        elif is_draw(self.state.grid):
            self._is_draw = True
            self.query_one("#status-bar", Label).update("Draw!")
        else:
            self.query_one("#status-bar", Label).update(
                self._player_name(self.state.current_player)
            )
            self._maybe_schedule_auto_move()

    def action_new_game(self) -> None:
        """Reset board and start a fresh game."""
        if self._auto_move_timer is not None:
            self._auto_move_timer.stop()
            self._auto_move_timer = None
        self.state = BoardState()
        self._winner = None
        self._is_draw = False
        self._auto_move_pending = False
        cells = list(self.query(BoardCell))
        for cell in cells:
            cell.set_owner(None)
        self._update_last_played_highlight()
        self.query_one("#status-bar", Label).update(self._player_a_name)
        self._maybe_schedule_auto_move()
```

<a id="listing-7"></a>

### Listing 7: src/connect4/app/widgets.py — BoardCell, Board, and ColumnLabels widgets

```bash
cat src/connect4/app/widgets.py
```

```output
"""Board widgets for the Connect 4 TUI."""

from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.widget import Widget
from textual.widgets import Label

from connect4.core.board import COLUMNS, ROWS
from connect4.core.players import PLAYER_A, PLAYER_B, Player


class BoardCell(Widget):
    """A single cell on the Connect 4 board."""

    def __init__(self) -> None:
        super().__init__()
        self.owner: Player | None = None

    def set_owner(self, owner: Player | None) -> None:
        """Update the cell's owner and reflect it via CSS classes."""
        self.owner = owner
        self.remove_class("player-a", "player-b")
        if owner == PLAYER_A:
            self.add_class("player-a")
        elif owner == PLAYER_B:
            self.add_class("player-b")

    def render(self) -> str:
        return "⬤"


class Board(Widget):
    """The 7×6 Connect 4 board."""

    def compose(self) -> ComposeResult:
        for _ in range(COLUMNS * ROWS):
            yield BoardCell()


class ColumnLabels(Horizontal):
    """A row of column-number labels (1–7) above the board."""

    def compose(self) -> ComposeResult:
        for col in range(1, COLUMNS + 1):
            yield Label(str(col))
```

## Suggested Exercise Sequence

These two exercises are designed to build a high-level mental model of the repo. Read the specified file first, then answer the synthesis question. Do not guess — the goal is comprehension after reading, not prior knowledge.

---

**Exercise 1 — The immutable board**

Open `src/connect4/core/board.py` and read the full file (it is 50 lines). Pay attention to the `@dataclass(frozen=True)` decorator, the type aliases at the top, and the `drop()` method's return type.

Then close the file and explain: what does `drop()` return when it succeeds, and what does it return when the column is full? Why does the method return a new object rather than modifying the existing one? What consequence does this design have for the auto-player code that needs to explore many possible future board states?

---

**Exercise 2 — The architecture boundary in practice**

Open `src/connect4/app/main.py` and read only the `action_drop` method (lines 103–132). Notice what it calls from `connect4.core` and what it does itself.

Then close the file and describe: which parts of `action_drop` are pure game logic, and which parts are I/O or UI work? Could the win-detection check be moved into `BoardState.drop()` instead? What would be gained or lost if it were?
