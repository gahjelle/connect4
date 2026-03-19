"""Tests for auto-player triggering in the TUI: timing, delays, computer-vs-computer."""

from connect4.app import BoardCell, Connect4App
from connect4.core.auto_players import RandomPlayer


async def test_auto_player_fires_after_human_move() -> None:
    """Player B configured as RandomPlayer should place a token after human's move."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("1")
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) == 2


async def test_auto_player_does_not_fire_when_human_configured() -> None:
    """With no auto-player, only one token should be placed per key press."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("1")
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) == 1


async def test_key_press_ignored_while_auto_move_pending() -> None:
    """Human key press while auto-player timer is pending should be ignored."""
    app = Connect4App()
    app.auto_move_delay = 0.2  # long enough that both presses land before timer fires
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("1")  # human A plays; auto B timer scheduled
        # Immediately press another key — should be blocked by _auto_move_pending
        await pilot.press("2")
        await pilot.pause(0.4)  # let auto-player fire
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        # Only 2 tokens: human A's col 1 + auto B's choice (not a 3rd from col 2)
        assert len(occupied) == 2


async def test_computer_vs_computer_places_multiple_tokens() -> None:
    """Both players as RandomPlayer should place tokens automatically."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_a = RandomPlayer()
        app._auto_player_b = RandomPlayer()
        await pilot.press("n")  # new game triggers _maybe_schedule_auto_move for A
        await pilot.pause(0.1)  # enough time for ~3-4 moves at 0.01s each
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) >= 3


async def test_new_game_preserves_auto_player_config() -> None:
    """After new game, auto-player B should still fire when human A plays."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("n")  # game_count=1 → Player B starts; auto B fires first
        await pilot.press("n")  # game_count=2 → Player A starts; human A can play
        await pilot.press("1")  # human A plays → auto B fires
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) == 2


async def test_new_game_cancels_in_flight_timer() -> None:
    """Pressing n while an auto-player timer is pending must not fire a stale move."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("1")  # human A plays; auto B timer starts
        await pilot.press("n")  # new game before timer fires
        # After new game, board should be empty — stale timer must not have played
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        # Only auto B (if player A is human) may have played its first scheduled move
        # The stale timer from before new-game must NOT add an extra token
        assert len(occupied) <= 1


async def test_auto_player_a_fires_on_new_game() -> None:
    """If player A is an auto-player, the first move fires after new game where A starts."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_a = RandomPlayer()
        await pilot.press("n")  # game_count=1 → Player B starts; auto A does NOT fire
        await pilot.press("n")  # game_count=2 → Player A starts → auto A fires
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) >= 1


def test_auto_move_delay_default() -> None:
    """auto_move_delay should default to 0.5 seconds."""
    assert Connect4App.auto_move_delay == 0.5


async def test_auto_move_delay_respected() -> None:
    """Setting a short auto_move_delay lets tests verify auto-player fires quickly."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("1")
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) == 2
