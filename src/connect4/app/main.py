"""Main Connect 4 Textual application."""

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.timer import Timer
from textual.widgets import Label

from connect4.core.board import COLUMNS, ROWS, CellPosition, BoardState
from connect4.core.game_logic import check_winner, is_draw
from connect4.core.player import Player
from connect4.core.side import Side
from connect4.core.strategies import Strategy
from connect4.app.screens import DEFAULT_NAMES, NameEntryScreen, PlayerConfig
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

    _PALETTE_TO_CSS: dict[str, str] = {
        "Red": "red",
        "Yellow": "yellow",
        "Blue": "blue",
        "Green": "green",
        "Orange": "orange",
        "Purple": "purple",
    }

    def __init__(self) -> None:
        super().__init__()
        self.state: BoardState = BoardState()
        self._winner: Side | None = None
        self._is_draw: bool = False
        self._game_count: int = 0
        self._player_a_name: str = DEFAULT_NAMES[Side.A]
        self._player_b_name: str = DEFAULT_NAMES[Side.B]
        self._strategy_a: Strategy | None = None
        self._strategy_b: Strategy | None = None
        self._auto_move_pending: bool = False
        self._auto_move_timer: Timer | None = None
        self._cursor_col: int = COLUMNS // 2
        self._color_a: str = "red"
        self._color_b: str = "yellow"

    def get_css_variables(self) -> dict[str, str]:
        base = super().get_css_variables()
        return {
            **base,
            "player-a-color": getattr(self, "_color_a", "red"),
            "player-b-color": getattr(self, "_color_b", "yellow"),
        }

    def compose(self) -> ComposeResult:
        with Vertical(id="game-area"):
            yield ColumnLabels()
            yield Board()
        yield Label(self._player_a_name, id="status-bar")

    def on_mount(self) -> None:
        self.push_screen(NameEntryScreen(), self._on_names_received)  # type: ignore[no-matching-overload]

    def _on_names_received(self, config: tuple[PlayerConfig, PlayerConfig]) -> None:
        """Handle name-entry dismissal: reset session state and start the first game."""
        self._game_count = 0
        self.state = BoardState()
        player_a, player_b = config
        self._player_a_name = player_a.name
        self._player_b_name = player_b.name
        self._strategy_a = player_a.strategy
        self._strategy_b = player_b.strategy
        self._color_a = self._PALETTE_TO_CSS[player_a.color]
        self._color_b = self._PALETTE_TO_CSS[player_b.color]
        self.refresh_css()
        self.query_one("#status-bar", Label).update(self._player_a_name)
        self._update_cursor_highlight()
        self._maybe_schedule_auto_move()

    def _side_name(self, side: Side) -> str:
        """Return the display name for *side*."""
        return self._player_a_name if side == Side.A else self._player_b_name

    def _maybe_schedule_auto_move(self) -> None:
        """Schedule a Computer move if the current Side is played by a Strategy."""
        if self._auto_move_pending:
            return  # pragma: no cover — _fire_auto_move clears this before calling action_drop, which is the only caller
        strategy = (
            self._strategy_a if self.state.current_side == Side.A else self._strategy_b
        )
        if strategy is not None:
            self._auto_move_pending = True
            self._auto_move_timer = self.set_timer(
                self.auto_move_delay, lambda s=strategy: self._fire_auto_move(s)
            )

    def _fire_auto_move(self, strategy: Strategy) -> None:
        """Execute the Strategy's chosen move."""
        self._auto_move_pending = False
        self.action_drop(strategy.choose_column(self.state))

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
        """Apply the last-played CSS class to the column label matching state.last_column."""
        labels = list(self.query(ColumnLabels).first().query(Label))
        for idx, label in enumerate(labels):
            if self.state.last_column == idx:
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
        """Drop the current Side's token into *column*."""
        if self._winner is not None or self._is_draw:
            return
        if self._auto_move_pending:
            return
        last_side = self.state.current_side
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
        if (winning_cells := check_winner(self.state.grid, last_side)) is not None:
            self._winner = last_side
            self._highlight_winning_cells(winning_cells)
            self.query_one("#status-bar", Label).update(
                f"{self._side_name(last_side)} wins!"
            )
        elif is_draw(self.state.grid):
            self._is_draw = True
            self.query_one("#status-bar", Label).update("Draw!")
        else:
            self.query_one("#status-bar", Label).update(
                self._side_name(self.state.current_side)
            )
            self._maybe_schedule_auto_move()

    def action_new_game(self) -> None:
        """Reset board and start a fresh game, alternating the start Side."""
        if self._auto_move_timer is not None:
            self._auto_move_timer.stop()
            self._auto_move_timer = None
        self._game_count += 1
        start_side = Side.A if self._game_count % 2 == 0 else Side.B
        self.state = BoardState(current_side=start_side)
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
        self.query_one("#status-bar", Label).update(self._side_name(start_side))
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
