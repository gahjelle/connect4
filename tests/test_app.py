"""Tests for the Connect 4 TUI app."""

from collections.abc import Callable
from pathlib import Path

from textual.pilot import Pilot
from textual.widgets import Label

from connect4.app import Board, BoardCell, ColumnLabels, Connect4App


TCSS_PATH = Path(__file__).parent.parent / "src" / "connect4" / "connect4.tcss"


def test_no_inline_default_css_on_app_classes() -> None:
    """Styles must live in connect4.tcss, not in DEFAULT_CSS on each class."""
    assert "DEFAULT_CSS" not in Connect4App.__dict__
    assert "DEFAULT_CSS" not in Board.__dict__
    assert "DEFAULT_CSS" not in BoardCell.__dict__


def test_board_cell_renders_black_large_circle() -> None:
    assert BoardCell().render() == "⬤"


def test_css_file_has_wide_board_cell() -> None:
    css = TCSS_PATH.read_text()
    assert "width: 7;" in css


def test_css_file_uses_red_and_lightblue_for_players() -> None:
    css = TCSS_PATH.read_text()
    assert "color: red;" in css
    assert "color: cornflowerblue;" in css


def test_app_snapshot(snap_compare: Callable[..., bool]) -> None:
    assert snap_compare(Connect4App(), terminal_size=(120, 34))


async def test_column_labels_widget_exists_in_app() -> None:
    app = Connect4App()
    async with app.run_test():
        labels_widget = app.query_one(ColumnLabels)
        assert labels_widget is not None


async def test_column_labels_has_seven_labels_numbered_1_to_7() -> None:
    app = Connect4App()
    async with app.run_test():
        labels = list(app.query(ColumnLabels).first().query(Label))
        texts = [str(label.content) for label in labels]
        assert texts == ["1", "2", "3", "4", "5", "6", "7"]


def test_css_file_centers_screen_content() -> None:
    css = TCSS_PATH.read_text()
    assert "Screen" in css
    assert "align: center middle;" in css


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


async def test_status_bar_shows_winner_after_winning_move() -> None:
    # A wins horizontally in bottom row: cols 0-3
    # Sequence: A→col0, B→col4, A→col1, B→col4, A→col2, B→col4, A→col3 (win)
    app = Connect4App()
    async with app.run_test() as pilot:
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        label = app.query_one("#status-bar", Label)
        assert "Player A wins!" in str(label.content)


async def test_column_keys_ignored_after_win() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        # Capture board state after win
        cells_before = [c.owner for c in app.query(BoardCell)]
        # Press more keys — should be ignored
        await pilot.press("1")
        await pilot.press("2")
        cells_after = [c.owner for c in app.query(BoardCell)]
        assert cells_before == cells_after


async def test_status_bar_winner_does_not_change_after_further_key_presses() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        await pilot.press("1")
        label = app.query_one("#status-bar", Label)
        assert "Player A wins!" in str(label.content)


def test_app_winner_snapshot(snap_compare: Callable[..., bool]) -> None:
    async def run_to_win(pilot: Pilot[None]) -> None:
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)

    assert snap_compare(Connect4App(), terminal_size=(120, 34), run_before=run_to_win)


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
