"""Main Connect 4 Textual application."""

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.timer import Timer
from textual.widgets import Label

from connect4.core.auto_players import AutoPlayer
from connect4.core.board import COLUMNS, ROWS, CellPosition, BoardState
from connect4.core.game_logic import check_winner, is_draw
from connect4.core.players import PLAYER_A, PLAYER_B, Player
from connect4.app.player_info import PlayerInfo
from connect4.app.screens import NameEntryScreen
from connect4.app.widgets import Board, BoardCell, ColumnLabels


class Connect4App(App[None]):
    """The main Connect 4 Textual application."""

    CSS_PATH = "connect4.tcss"
    auto_move_delay: float = 0.5

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("n", "new_game", "New Game"),
        Binding("left", "move_cursor_left", "Left", show=False),
        Binding("right", "move_cursor_right", "Right", show=False),
        Binding("enter", "drop_cursor", "Drop", show=False),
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
        self._game_count: int = 0
        self._player_a_name: str = PLAYER_A.name
        self._player_b_name: str = PLAYER_B.name
        self._auto_player_a: AutoPlayer | None = None
        self._auto_player_b: AutoPlayer | None = None
        self._auto_move_pending: bool = False
        self._auto_move_timer: Timer | None = None
        self._cursor_col: int = COLUMNS // 2

    def compose(self) -> ComposeResult:
        with Vertical(id="game-area"):
            yield ColumnLabels()
            yield Board()
        yield Label(self._player_a_name, id="status-bar")

    def on_mount(self) -> None:
        self.push_screen(NameEntryScreen(), self._on_names_received)  # type: ignore[no-matching-overload]

    def _on_names_received(self, config: tuple[PlayerInfo, PlayerInfo]) -> None:
        """Handle name-entry dismissal: reset session state and start the first game."""
        self._game_count = 0
        self.state = BoardState()
        player_a, player_b = config
        self._player_a_name = player_a.name
        self._player_b_name = player_b.name
        self._auto_player_a = (
            player_a.auto_type() if player_a.auto_type is not None else None
        )
        self._auto_player_b = (
            player_b.auto_type() if player_b.auto_type is not None else None
        )
        self.query_one("#status-bar", Label).update(self._player_a_name)
        self._update_cursor_highlight()
        self._maybe_schedule_auto_move()

    def _player_name(self, player: Player) -> str:
        """Return the display name for *player*."""
        return self._player_a_name if player == PLAYER_A else self._player_b_name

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

    def _highlight_winning_cells(self, winning_cells: list[CellPosition]) -> None:
        """Apply the winner CSS class to exactly the four winning BoardCell widgets."""
        winning_set = set(winning_cells)
        cells = list(self.query(BoardCell))
        for row_idx in range(ROWS):
            for col_idx in range(COLUMNS):
                cell = cells[row_idx * COLUMNS + col_idx]
                if (row_idx, col_idx) in winning_set:
                    cell.add_class("winner")

    def _update_last_played_highlight(self) -> None:
        """Apply the last-played CSS class to the column label matching state.last_move."""
        labels = list(self.query(ColumnLabels).first().query(Label))
        for idx, label in enumerate(labels):
            if self.state.last_move == idx:
                label.add_class("last-played")
            else:
                label.remove_class("last-played")

    def _update_cursor_highlight(self) -> None:
        """Update column label text to show '< N >' at the cursor column, 'N' elsewhere."""
        labels = list(self.query(ColumnLabels).first().query(Label))
        for idx, label in enumerate(labels):
            col_num = idx + 1
            if self._cursor_col == idx:
                label.update(f"< {col_num} >")
            else:
                label.update(str(col_num))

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
        self._cursor_col = column
        cells = list(self.query(BoardCell))
        for row_idx in range(ROWS):
            for col_idx in range(COLUMNS):
                cells[row_idx * COLUMNS + col_idx].set_owner(
                    self.state.grid[row_idx, col_idx]
                )
        self._update_last_played_highlight()
        self._update_cursor_highlight()
        if (winning_cells := check_winner(self.state.grid, last_player)) is not None:
            self._winner = last_player
            self._highlight_winning_cells(winning_cells)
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
        """Reset board and start a fresh game, alternating the start player."""
        if self._auto_move_timer is not None:
            self._auto_move_timer.stop()
            self._auto_move_timer = None
        self._game_count += 1
        start_player = PLAYER_A if self._game_count % 2 == 0 else PLAYER_B
        self.state = BoardState(current_player=start_player)
        self._winner = None
        self._is_draw = False
        self._auto_move_pending = False
        self._cursor_col = COLUMNS // 2
        cells = list(self.query(BoardCell))
        for cell in cells:
            cell.set_owner(None)
            cell.remove_class("winner")
        self._update_last_played_highlight()
        self._update_cursor_highlight()
        self.query_one("#status-bar", Label).update(self._player_name(start_player))
        self._maybe_schedule_auto_move()

    def action_move_cursor_left(self) -> None:
        """Move the cursor one column left, wrapping from 0 to 6."""
        if self._winner is not None or self._is_draw:
            return
        if self._auto_move_pending:
            return  # pragma: no cover — Textual's key queue drains synchronously in tests; racing a pending auto-move is not reliably exercisable
        self._cursor_col = (self._cursor_col - 1) % COLUMNS
        self._update_cursor_highlight()

    def action_move_cursor_right(self) -> None:
        """Move the cursor one column right, wrapping from 6 to 0."""
        if self._winner is not None or self._is_draw:
            return
        if self._auto_move_pending:
            return  # pragma: no cover — same as action_move_cursor_left: auto-move race not exercisable in sync tests
        self._cursor_col = (self._cursor_col + 1) % COLUMNS
        self._update_cursor_highlight()

    def action_drop_cursor(self) -> None:
        """Drop a token into the currently selected cursor column."""
        self.action_drop(self._cursor_col)
