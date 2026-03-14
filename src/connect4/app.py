"""Imperative shell — Textual TUI for Connect 4."""

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.widget import Widget
from textual.widgets import Label

from connect4.core.board import BoardState
from connect4.core.players import PLAYER_A, PLAYER_B, Player
from connect4.core.win import check_winner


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

    COLUMNS: int = 7
    ROWS: int = 6

    def compose(self) -> ComposeResult:
        for _ in range(self.COLUMNS * self.ROWS):
            yield BoardCell()


class ColumnLabels(Horizontal):
    """A row of column-number labels (1–7) above the board."""

    def compose(self) -> ComposeResult:
        for col in range(1, 8):
            yield Label(str(col))


class Connect4App(App[None]):
    """The main Connect 4 Textual application."""

    CSS_PATH = "connect4.tcss"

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

    def __init__(self) -> None:
        super().__init__()
        self.state: BoardState = BoardState()
        self._winner: Player | None = None

    def compose(self) -> ComposeResult:
        with Vertical(id="game-area"):
            yield ColumnLabels()
            yield Board()
        yield Label(PLAYER_A.name, id="status-bar")

    def action_drop(self, column: int) -> None:
        """Drop the current player's token into *column*."""
        if self._winner is not None:
            return
        last_player = self.state.current_player
        if self.state.drop(column):
            cells = list(self.query(BoardCell))
            for row_idx in range(6):
                for col_idx in range(7):
                    cells[row_idx * 7 + col_idx].set_owner(
                        self.state.grid[row_idx][col_idx]
                    )
            if check_winner(self.state.grid, last_player):
                self._winner = last_player
                self.query_one("#status-bar", Label).update(f"{last_player.name} wins!")
            else:
                self.query_one("#status-bar", Label).update(
                    self.state.current_player.name
                )
