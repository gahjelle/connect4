"""Main Connect 4 Textual application."""

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.timer import Timer
from textual.widgets import Label

from connect4.core.auto_players import AutoPlayer
from connect4.core.board import BoardState
from connect4.core.game_logic import check_winner, is_draw
from connect4.core.players import PLAYER_A, PLAYER_B, Player
from connect4.app.widgets import Board, BoardCell, ColumnLabels
from connect4.app.screens import NameEntryScreen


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
