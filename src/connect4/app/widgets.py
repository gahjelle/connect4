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
