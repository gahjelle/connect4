"""Visual snapshot tests for the Connect 4 TUI."""

from collections.abc import Callable

from textual.pilot import Pilot

from connect4.app import BoardCell, Connect4App
from connect4.core.board import BoardState, COLUMNS, ROWS
from connect4.core.players import PLAYER_B
from tests.app.test_win_draw import _draw_grid


def test_name_entry_screen_snapshot(snap_compare: Callable[..., bool]) -> None:
    """Name-entry screen is shown on launch with default names pre-filled."""
    assert snap_compare(Connect4App(), terminal_size=(120, 34))


def test_app_snapshot(snap_compare: Callable[..., bool]) -> None:
    """Main board shows after confirming name entry."""

    async def dismiss_name_entry(pilot: Pilot[None]) -> None:
        await pilot.press("enter")

    assert snap_compare(
        Connect4App(), terminal_size=(120, 34), run_before=dismiss_name_entry
    )


def test_app_winner_snapshot(snap_compare: Callable[..., bool]) -> None:
    async def run_to_win(pilot: Pilot[None]) -> None:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)

    assert snap_compare(Connect4App(), terminal_size=(120, 34), run_before=run_to_win)


def test_app_draw_snapshot(snap_compare: Callable[..., bool]) -> None:
    """Full board with no winner shows 'Draw!' in status bar."""

    async def run_to_draw(pilot: Pilot[None]) -> None:
        await pilot.press("enter")
        app = pilot.app
        assert isinstance(app, Connect4App)
        grid = _draw_grid()
        grid[0, 3] = None
        app.state = BoardState.from_grid(grid, PLAYER_B, None)
        cells = list(app.query(BoardCell))
        for row_idx in range(ROWS):
            for col_idx in range(COLUMNS):
                cells[row_idx * COLUMNS + col_idx].set_owner(grid[row_idx, col_idx])
        await pilot.press("4")

    assert snap_compare(Connect4App(), terminal_size=(120, 34), run_before=run_to_draw)
