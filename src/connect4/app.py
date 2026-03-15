"""Imperative shell — Textual TUI for Connect 4."""

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import Screen
from textual.timer import Timer
from textual.widget import Widget
from textual.widgets import Button, Input, Label, Select

from connect4.core.auto_players import AutoPlayer, PLAYER_TYPES
from connect4.core.board import BoardState
from connect4.core.draw import is_draw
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


class NameEntryScreen(
    Screen[tuple[str, type[AutoPlayer] | None, str, type[AutoPlayer] | None]]
):
    """Screen for entering player names and types before the game starts."""

    BINDINGS = [
        Binding("enter", "confirm", "Start Game", show=True),
    ]

    _SELECT_OPTIONS: list[tuple[str, str]] = [(key, key) for key in PLAYER_TYPES]

    def __init__(self) -> None:
        super().__init__()
        self._last_auto_name_a: str = "Player A"
        self._last_auto_name_b: str = "Player B"

    def compose(self) -> ComposeResult:
        with Vertical(id="name-entry"):
            yield Label("Connect 4 — Enter Player Names", id="name-entry-title")
            yield Label("Player 1 name:")
            yield Input(value="Player A", id="name-a")
            yield Label("Player 1 type:")
            yield Select(self._SELECT_OPTIONS, value="Human", id="select-a")
            yield Label("Player 2 name:")
            yield Input(value="Player B", id="name-b")
            yield Label("Player 2 type:")
            yield Select(self._SELECT_OPTIONS, value="Human", id="select-b")
            yield Button("Start Game", variant="primary", id="confirm-btn")

    def on_mount(self) -> None:
        self.query_one("#name-a", Input).focus()

    def on_select_changed(self, event: Select.Changed) -> None:
        """Auto-fill the name input when the player type changes."""
        if event.select.id == "select-a":
            input_widget = self.query_one("#name-a", Input)
            last_auto = self._last_auto_name_a
            if input_widget.value == last_auto:
                cls = PLAYER_TYPES[str(event.value)]
                new_name = cls.default_name if cls is not None else "Player A"
                input_widget.value = new_name
                self._last_auto_name_a = new_name
        elif event.select.id == "select-b":
            input_widget = self.query_one("#name-b", Input)
            last_auto = self._last_auto_name_b
            if input_widget.value == last_auto:
                cls = PLAYER_TYPES[str(event.value)]
                new_name = cls.default_name if cls is not None else "Player B"
                input_widget.value = new_name
                self._last_auto_name_b = new_name

    def _confirm(self) -> None:
        name_a = self.query_one("#name-a", Input).value.strip() or "Player A"
        name_b = self.query_one("#name-b", Input).value.strip() or "Player B"
        type_a = PLAYER_TYPES[str(self.query_one("#select-a", Select).value)]
        type_b = PLAYER_TYPES[str(self.query_one("#select-b", Select).value)]
        self.dismiss((name_a, type_a, name_b, type_b))

    def action_confirm(
        self,
    ) -> None:  # pragma: no cover — Enter is always consumed by Input or Button before reaching this binding
        self._confirm()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self._confirm()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "confirm-btn":
            self._confirm()


class Connect4App(App[None]):
    """The main Connect 4 Textual application."""

    CSS_PATH = "connect4.tcss"
    auto_move_delay: float = 0.5

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("n", "new_game", "New Game"),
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
        self._is_draw: bool = False
        self._player_a_name: str = PLAYER_A.name
        self._player_b_name: str = PLAYER_B.name
        self._auto_player_a: AutoPlayer | None = None
        self._auto_player_b: AutoPlayer | None = None
        self._auto_move_pending: bool = False
        self._auto_move_timer: Timer | None = None

    def compose(self) -> ComposeResult:
        with Vertical(id="game-area"):
            yield ColumnLabels()
            yield Board()
        yield Label(self._player_a_name, id="status-bar")

    def on_mount(self) -> None:
        def _receive_names(
            config: tuple[str, type[AutoPlayer] | None, str, type[AutoPlayer] | None]
            | None,
        ) -> None:
            if config is not None:
                name_a, auto_cls_a, name_b, auto_cls_b = config
                self._player_a_name = name_a
                self._player_b_name = name_b
                self._auto_player_a = auto_cls_a() if auto_cls_a is not None else None
                self._auto_player_b = auto_cls_b() if auto_cls_b is not None else None
                self.query_one("#status-bar", Label).update(self._player_a_name)
                self._maybe_schedule_auto_move()

        self.push_screen(NameEntryScreen(), _receive_names)

    def _maybe_schedule_auto_move(self) -> None:
        """Schedule an auto-player move if the current player is an auto-player."""
        if self._auto_move_pending:
            return  # pragma: no cover — _fire_auto_move clears this before calling action_drop, which is the only caller
        auto = (
            self._auto_player_a
            if self.state.current_player == PLAYER_A
            else self._auto_player_b
        )
        if auto is not None:
            self._auto_move_pending = True
            self._auto_move_timer = self.set_timer(
                self.auto_move_delay, lambda a=auto: self._fire_auto_move(a)
            )

    def _fire_auto_move(self, auto: AutoPlayer) -> None:
        """Execute the auto-player's chosen move."""
        self._auto_move_pending = False
        self.action_drop(auto.choose_column(self.state))

    def _update_last_played_highlight(self) -> None:
        """Apply the last-played CSS class to the column label matching state.last_move."""
        labels = list(self.query(ColumnLabels).first().query(Label))
        for idx, label in enumerate(labels):
            if self.state.last_move == idx:
                label.add_class("last-played")
            else:
                label.remove_class("last-played")

    def action_drop(self, column: int) -> None:
        """Drop the current player's token into *column*."""
        if self._winner is not None or self._is_draw:
            return
        if self._auto_move_pending:
            return
        last_player = self.state.current_player
        if self.state.drop(column):
            cells = list(self.query(BoardCell))
            for row_idx in range(6):
                for col_idx in range(7):
                    cells[row_idx * 7 + col_idx].set_owner(
                        self.state.grid[row_idx][col_idx]
                    )
            self._update_last_played_highlight()
            if check_winner(self.state.grid, last_player):
                self._winner = last_player
                winner_name = (
                    self._player_a_name
                    if last_player == PLAYER_A
                    else self._player_b_name
                )
                self.query_one("#status-bar", Label).update(f"{winner_name} wins!")
            elif is_draw(self.state.grid):
                self._is_draw = True
                self.query_one("#status-bar", Label).update("Draw!")
            else:
                current_name = (
                    self._player_a_name
                    if self.state.current_player == PLAYER_A
                    else self._player_b_name
                )
                self.query_one("#status-bar", Label).update(current_name)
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
