"""Screens for the Connect 4 TUI."""

from textual import on
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Button, Input, Label, Select

from connect4.core.auto_players import PLAYER_TYPES
from connect4.app.player_info import PlayerInfo


class NameEntryScreen(Screen[tuple[PlayerInfo, PlayerInfo]]):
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

    def _apply_select_change(
        self,
        input_id: str,
        last_auto_name: str,
        new_value: str,
        fallback_name: str,
    ) -> str:
        """Auto-fill *input_id* if its current value matches *last_auto_name*; return the new last-auto name."""
        input_widget = self.query_one(input_id, Input)
        if input_widget.value == last_auto_name:
            cls = PLAYER_TYPES[new_value]
            new_name = cls.default_name if cls is not None else fallback_name
            input_widget.value = new_name
            return new_name
        return last_auto_name

    @on(Select.Changed, "#select-a")
    def _select_a_changed(self, event: Select.Changed) -> None:
        """Auto-fill Player A's name input when the player type changes."""
        self._last_auto_name_a = self._apply_select_change(
            "#name-a", self._last_auto_name_a, str(event.value), "Player A"
        )

    @on(Select.Changed, "#select-b")
    def _select_b_changed(self, event: Select.Changed) -> None:
        """Auto-fill Player B's name input when the player type changes."""
        self._last_auto_name_b = self._apply_select_change(
            "#name-b", self._last_auto_name_b, str(event.value), "Player B"
        )

    def _confirm(self) -> None:
        name_a = self.query_one("#name-a", Input).value.strip() or "Player A"
        name_b = self.query_one("#name-b", Input).value.strip() or "Player B"
        type_a = PLAYER_TYPES[str(self.query_one("#select-a", Select).value)]
        type_b = PLAYER_TYPES[str(self.query_one("#select-b", Select).value)]
        self.dismiss(
            (
                PlayerInfo(name=name_a, auto_type=type_a),
                PlayerInfo(name=name_b, auto_type=type_b),
            )
        )

    def action_confirm(
        self,
    ) -> None:  # pragma: no cover — Enter is always consumed by Input or Button before reaching this binding
        self._confirm()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self._confirm()

    @on(Button.Pressed, "#confirm-btn")
    def _confirm_pressed(self) -> None:
        self._confirm()
