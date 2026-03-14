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


async def test_press_1_places_token_in_column_0_bottom_row() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("1")
        # Bottom row is row index 5; column 0 → cell index = 5*7 + 0 = 35
        cells = list(app.query(BoardCell))
        assert cells[35].owner is not None


async def test_status_bar_updates_after_valid_move() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("1")
        label = app.query_one("#status-bar", Label)
        assert "Player B" in str(label.content)


def test_board_cell_with_player_a_has_player_a_css_class() -> None:
    from connect4.core.players import PLAYER_A

    cell = BoardCell()
    cell.set_owner(PLAYER_A)
    assert "player-a" in cell.classes


def test_board_cell_with_player_b_has_player_b_css_class() -> None:
    from connect4.core.players import PLAYER_B

    cell = BoardCell()
    cell.set_owner(PLAYER_B)
    assert "player-b" in cell.classes


def test_board_cell_with_no_owner_has_no_player_css_class() -> None:
    from connect4.core.players import PLAYER_A

    cell = BoardCell()
    cell.set_owner(PLAYER_A)
    cell.set_owner(None)
    assert "player-a" not in cell.classes
    assert "player-b" not in cell.classes
