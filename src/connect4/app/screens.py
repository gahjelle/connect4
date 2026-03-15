"""Screens for the Connect 4 TUI."""

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Button, Input, Label, Select

from connect4.core.auto_players import AutoPlayer, PLAYER_TYPES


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
