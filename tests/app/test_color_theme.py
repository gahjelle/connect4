"""Tests for F17 color-theme: PlayerConfig, palette constants, color selects, validation, CSS wiring."""

import pytest

from connect4.app.screens import COLOR_OPTIONS, DEFAULT_COLORS, PlayerConfig
from connect4.core.side import Side
from connect4.core.strategies import RandomStrategy


def test_player_config_stores_name() -> None:
    config = PlayerConfig(name="Alice", strategy=None, color="Red")
    assert config.name == "Alice"


def test_player_config_stores_strategy() -> None:
    strategy = RandomStrategy()
    config = PlayerConfig(name="Bot", strategy=strategy, color="Blue")
    assert config.strategy is strategy


def test_player_config_stores_color() -> None:
    config = PlayerConfig(name="Alice", strategy=None, color="Green")
    assert config.color == "Green"


def test_player_config_is_immutable() -> None:
    config = PlayerConfig(name="Alice", strategy=None, color="Red")
    with pytest.raises(Exception):
        config.color = "Blue"  # type: ignore[misc]


def test_color_options_has_no_duplicates() -> None:
    assert len(COLOR_OPTIONS) == len(set(COLOR_OPTIONS))


def test_default_color_a_is_in_palette() -> None:
    assert DEFAULT_COLORS[Side.A] in COLOR_OPTIONS


def test_default_color_b_is_in_palette() -> None:
    assert DEFAULT_COLORS[Side.B] in COLOR_OPTIONS


def test_default_color_a_is_red() -> None:
    assert DEFAULT_COLORS[Side.A] == "Red"


def test_default_color_b_is_yellow() -> None:
    assert DEFAULT_COLORS[Side.B] == "Yellow"


from connect4.app import Connect4App  # noqa: E402
from textual.widgets import Select  # noqa: E402


async def test_name_entry_screen_has_color_select_for_player_a() -> None:
    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.pause()
        select = app.screen.query_one("#color-a", Select)
        assert select.value == "Red"


async def test_name_entry_screen_has_color_select_for_player_b() -> None:
    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.pause()
        select = app.screen.query_one("#color-b", Select)
        assert select.value == "Yellow"


async def test_confirm_passes_player_a_default_color_red() -> None:
    received: list[tuple[PlayerConfig, PlayerConfig]] = []

    def capture(result: tuple[PlayerConfig, PlayerConfig]) -> None:
        received.append(result)

    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.pause()
        app.screen.dismiss = capture  # type: ignore[method-assign]
        await pilot.click("#confirm-btn")
        await pilot.pause()
    assert received[0][0].color == "Red"


async def test_confirm_passes_player_b_default_color_yellow() -> None:
    received: list[tuple[PlayerConfig, PlayerConfig]] = []

    def capture(result: tuple[PlayerConfig, PlayerConfig]) -> None:
        received.append(result)

    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.pause()
        app.screen.dismiss = capture  # type: ignore[method-assign]
        await pilot.click("#confirm-btn")
        await pilot.pause()
    assert received[0][1].color == "Yellow"


async def test_same_color_does_not_dismiss_screen() -> None:
    received: list[tuple[PlayerConfig, PlayerConfig]] = []

    def capture(result: tuple[PlayerConfig, PlayerConfig]) -> None:
        received.append(result)

    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.pause()
        screen = app.screen
        screen.query_one("#color-b", Select).value = "Red"
        screen.dismiss = capture  # type: ignore[method-assign]
        await pilot.click("#confirm-btn")
        await pilot.pause()
    assert len(received) == 0


async def test_same_color_emits_error_notification() -> None:
    from textual.notifications import Notification

    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.pause()
        screen = app.screen
        screen.query_one("#color-b", Select).value = "Red"
        await pilot.click("#confirm-btn")
        await pilot.pause()
        notifications = list(app._notifications)  # type: ignore[attr-defined]
        assert any(
            "color" in str(n.message).lower() and n.severity == "error"
            for n in notifications
        )


async def test_non_default_colors_set_css_variables() -> None:
    """Choosing Blue/Green updates the app's CSS variables for player colors."""
    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.pause()
        screen = app.screen
        screen.query_one("#color-a", Select).value = "Blue"
        screen.query_one("#color-b", Select).value = "Green"
        await pilot.click("#confirm-btn")
        await pilot.pause()
    css_vars = app.get_css_variables()
    assert css_vars.get("player-a-color") == "blue"
    assert css_vars.get("player-b-color") == "green"


async def test_default_colors_set_red_and_yellow_css_variables() -> None:
    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.press("enter")
        await pilot.pause()
    css_vars = app.get_css_variables()
    assert css_vars.get("player-a-color") == "red"
    assert css_vars.get("player-b-color") == "yellow"
