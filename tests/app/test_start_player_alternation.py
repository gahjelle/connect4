"""Tests for start-player alternation: game counter, start player derivation, reset."""

from textual.widgets import Label

from connect4.app import Connect4App
from connect4.app.player_info import PlayerInfo
from connect4.core.auto_players import RandomPlayer
from connect4.core.players import PLAYER_A, PLAYER_B


async def test_game_count_starts_at_zero() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        assert app._game_count == 0


async def test_game_count_increments_on_new_game() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("n")
        assert app._game_count == 1
        await pilot.press("n")
        assert app._game_count == 2


async def test_game_count_resets_on_name_reentry() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("n")
        await pilot.press("n")
        assert app._game_count == 2
        player_a = PlayerInfo(name="Alice", auto_type=None)
        player_b = PlayerInfo(name="Bob", auto_type=None)
        app._on_names_received((player_a, player_b))
        assert app._game_count == 0


async def test_player_b_starts_after_first_new_game() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("n")
        assert app.state.current_player == PLAYER_B


async def test_player_a_starts_after_second_new_game() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("n")
        await pilot.press("n")
        assert app.state.current_player == PLAYER_A


async def test_status_bar_shows_player_b_name_after_first_new_game() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("n")
        label = app.query_one("#status-bar", Label)
        assert "Player B" in str(label.content)


async def test_status_bar_shows_player_a_name_after_second_new_game() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("n")
        await pilot.press("n")
        label = app.query_one("#status-bar", Label)
        assert "Player A" in str(label.content)


async def test_auto_player_b_fires_first_move_when_player_b_starts() -> None:
    """When Player B is an auto-player and starts, they fire their first move automatically."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("n")  # game_count=1 → Player B starts → auto B fires
        await pilot.pause(0.1)
        label = app.query_one("#status-bar", Label)
        assert "Player A" in str(label.content)


async def test_game_count_zero_after_name_reentry_and_player_a_starts() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("n")  # game_count=1, Player B starts
        assert app._game_count == 1
        player_a = PlayerInfo(name="Player A", auto_type=None)
        player_b = PlayerInfo(name="Player B", auto_type=None)
        app._on_names_received((player_a, player_b))
        assert app._game_count == 0
        assert app.state.current_player == PLAYER_A
