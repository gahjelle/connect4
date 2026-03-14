"""Imperative shell — Textual TUI for Connect 4."""

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.widget import Widget
from textual.widgets import Label

from connect4.core.players import PLAYER_A, Player


class BoardCell(Widget):
    """A single cell on the Connect 4 board."""

    DEFAULT_CSS = """
    BoardCell {
        width: 5;
        height: 3;
        content-align: center middle;
    }
    """

    def __init__(self) -> None:
        super().__init__()
        self.owner: Player | None = None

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
        width: auto;
        height: auto;
    }
    """

    def compose(self) -> ComposeResult:
        for _ in range(self.COLUMNS * self.ROWS):
            yield BoardCell()


class Connect4App(App[None]):
    """The main Connect 4 Textual application."""

    BINDINGS = [
        Binding("q", "quit", "Quit"),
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
    """

    def compose(self) -> ComposeResult:
        yield Board()
        yield Label(PLAYER_A.name, id="status-bar")
