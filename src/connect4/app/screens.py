"""Screens for the Connect 4 TUI."""

from dataclasses import dataclass
from functools import partial
from typing import Callable

from textual import on
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Button, Input, Label, Select

from connect4.core.player import Player
from connect4.core.side import Side
from connect4.core.strategies import (
    BlockerStrategy,
    MinimaxStrategy,
    MirrorStrategy,
    RandomStrategy,
    Strategy,
)

@dataclass(frozen=True)
class PlayerConfig:
    """Shell-only bundle of name, strategy choice, and display color for one player."""

    name: str
    strategy: Strategy | None
    color: str


COLOR_OPTIONS: list[str] = ["Red", "Yellow", "Blue", "Green", "Orange", "Purple"]
DEFAULT_COLORS: dict[Side, str] = {Side.A: "Red", Side.B: "Yellow"}

# Default participant display names, by Side. Presentation lives in the shell
# (the functional core carries no display text — see ADR 0002).
DEFAULT_NAMES: dict[Side, str] = {Side.A: "Player A", Side.B: "Player B"}

# Human-facing label → factory callable (None for a Human Player).
STRATEGY_OPTIONS: dict[str, Callable[[], Strategy] | None] = {
    "Human": None,
    "Computer (Random)": RandomStrategy,
    "Computer (Blocker)": BlockerStrategy,
    "Computer (Mirror)": MirrorStrategy,
    "Computer (Minimax Easy)": partial(MinimaxStrategy, depth=1),
    "Computer (Minimax Medium)": partial(MinimaxStrategy, depth=3),
    "Computer (Minimax Hard)": partial(MinimaxStrategy, depth=5),
    "Computer (Minimax Expert)": partial(MinimaxStrategy, depth=7),
}


_COLOR_SELECT_OPTIONS: list[tuple[str, str]] = [(c, c) for c in COLOR_OPTIONS]


class NameEntryScreen(Screen[tuple[PlayerConfig, PlayerConfig]]):
    """Screen for entering player names and types before the game starts."""

    BINDINGS = [
        Binding("enter", "confirm", "Start Game", show=True),
    ]

    _SELECT_OPTIONS: list[tuple[str, str]] = [(key, key) for key in STRATEGY_OPTIONS]

    def __init__(self) -> None:
        super().__init__()
        self._last_auto_name_a: str = DEFAULT_NAMES[Side.A]
        self._last_auto_name_b: str = DEFAULT_NAMES[Side.B]

    def compose(self) -> ComposeResult:
        with Vertical(id="name-entry"):
            yield Label("Connect 4 — Enter Player Names", id="name-entry-title")
            yield Label("Player 1 name:")
            yield Input(value=DEFAULT_NAMES[Side.A], id="name-a")
            yield Label("Player 1 type:")
            yield Select(self._SELECT_OPTIONS, value="Human", id="select-a")
            yield Label("Player 1 color:")
            yield Select(_COLOR_SELECT_OPTIONS, value=DEFAULT_COLORS[Side.A], id="color-a")
            yield Label("Player 2 name:")
            yield Input(value=DEFAULT_NAMES[Side.B], id="name-b")
            yield Label("Player 2 type:")
            yield Select(self._SELECT_OPTIONS, value="Human", id="select-b")
            yield Label("Player 2 color:")
            yield Select(_COLOR_SELECT_OPTIONS, value=DEFAULT_COLORS[Side.B], id="color-b")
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
            # The Select value is itself the human-facing label for a Strategy.
            new_name = (
                new_value if STRATEGY_OPTIONS[new_value] is not None else fallback_name
            )
            input_widget.value = new_name
            return new_name
        return last_auto_name

    @on(Select.Changed, "#select-a")
    def _select_a_changed(self, event: Select.Changed) -> None:
        """Auto-fill Player A's name input when the player type changes."""
        self._last_auto_name_a = self._apply_select_change(
            "#name-a", self._last_auto_name_a, str(event.value), DEFAULT_NAMES[Side.A]
        )

    @on(Select.Changed, "#select-b")
    def _select_b_changed(self, event: Select.Changed) -> None:
        """Auto-fill Player B's name input when the player type changes."""
        self._last_auto_name_b = self._apply_select_change(
            "#name-b", self._last_auto_name_b, str(event.value), DEFAULT_NAMES[Side.B]
        )

    def _build_player_config(
        self, name_id: str, select_id: str, color_id: str, fallback_name: str
    ) -> PlayerConfig:
        """Construct a PlayerConfig from name Input, type Select, and color Select."""
        name = self.query_one(name_id, Input).value.strip() or fallback_name
        strategy_factory = STRATEGY_OPTIONS[str(self.query_one(select_id, Select).value)]
        strategy = strategy_factory() if strategy_factory is not None else None
        color = str(self.query_one(color_id, Select).value)
        return PlayerConfig(name=name, strategy=strategy, color=color)

    def _confirm(self) -> None:
        config_a = self._build_player_config("#name-a", "#select-a", "#color-a", DEFAULT_NAMES[Side.A])
        config_b = self._build_player_config("#name-b", "#select-b", "#color-b", DEFAULT_NAMES[Side.B])
        if config_a.color == config_b.color:
            self.notify("Players must have different colors", severity="error")
            return
        self.dismiss((config_a, config_b))

    def action_confirm(
        self,
    ) -> None:  # pragma: no cover — Enter is always consumed by Input or Button before reaching this binding
        self._confirm()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self._confirm()

    @on(Button.Pressed, "#confirm-btn")
    def _confirm_pressed(self) -> None:
        self._confirm()
