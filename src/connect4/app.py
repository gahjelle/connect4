"""Imperative shell — Textual TUI for Connect 4."""

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.widget import Widget
from textual.widgets import Label

from connect4.core.board import BoardState
from connect4.core.players import PLAYER_A, PLAYER_B, Player


class BoardCell(Widget):
    """A single cell on the Connect 4 board."""

    DEFAULT_CSS = """
    BoardCell {
        width: 5;
        height: 3;
        content-align: center middle;
        background: $surface;
    }
    """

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

    def render(
        self,
    ) -> (
        str
    ):  # pragma: no cover — Textual rendering callback, not invoked in headless tests
        return "●"


class Board(Widget):
    """The 7×6 Connect 4 board."""

    COLUMNS: int = 7
    ROWS: int = 6

    DEFAULT_CSS = """
    Board {
        layout: grid;
        grid-size: 7 6;
        width: 35;
        height: 18;
    }
    """

    def compose(self) -> ComposeResult:
        for _ in range(self.COLUMNS * self.ROWS):
            yield BoardCell()


class Connect4App(App[None]):
    """The main Connect 4 Textual application."""

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("1", "drop(0)", "Column 1", show=False),
        Binding("2", "drop(1)", "Column 2", show=False),
        Binding("3", "drop(2)", "Column 3", show=False),
        Binding("4", "drop(3)", "Column 4", show=False),
        Binding("5", "drop(4)", "Column 5", show=False),
        Binding("6", "drop(5)", "Column 6", show=False),
        Binding("7", "drop(6)", "Column 7", show=False),
    ]

    DEFAULT_CSS = """
    Connect4App {
        align: center middle;
    }
    #status-bar {
        width: 100%;
        content-align: center middle;
        height: 1;
    }
    .player-a {
        color: $error;
    }
    .player-b {
        color: $warning;
    }
    """

    def __init__(self) -> None:
        super().__init__()
        self.state: BoardState = BoardState()

    def compose(self) -> ComposeResult:
        yield Board()
        yield Label(PLAYER_A.name, id="status-bar")

    def action_drop(self, column: int) -> None:
        """Drop the current player's token into *column*."""
        if self.state.drop(column):
            cells = list(self.query(BoardCell))
            for row_idx in range(6):
                for col_idx in range(7):
                    cells[row_idx * 7 + col_idx].set_owner(
                        self.state.grid[row_idx][col_idx]
                    )
            self.query_one("#status-bar", Label).update(self.state.current_player.name)
