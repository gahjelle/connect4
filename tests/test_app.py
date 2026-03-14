"""Tests for the Connect 4 TUI app."""

from textual.widgets import Label

from connect4.app import BoardCell, Connect4App


def test_board_cell_is_empty_by_default() -> None:
    cell = BoardCell()
    assert cell.owner is None


async def test_board_has_42_cells() -> None:
    app = Connect4App()
    async with app.run_test():
        cells = app.query(BoardCell)
        assert len(cells) == 42


async def test_status_bar_shows_player_a_initially() -> None:
    app = Connect4App()
    async with app.run_test():
        label = app.query_one("#status-bar", Label)
        assert "Player A" in str(label.content)
