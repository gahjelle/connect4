"""Tests for Connect 4 TUI widget classes and CSS."""

from pathlib import Path

from connect4.app import Board, BoardCell, ColumnLabels, Connect4App
from connect4.core.players import PLAYER_A, PLAYER_B
from textual.widgets import Label


TCSS_PATH = (
    Path(__file__).parent.parent.parent / "src" / "connect4" / "app" / "connect4.tcss"
)


def test_player_name_returns_player_a_name() -> None:
    app = Connect4App()
    app._player_a_name = "Alice"
    app._player_b_name = "Bob"
    assert app._player_name(PLAYER_A) == "Alice"


def test_player_name_returns_player_b_name() -> None:
    app = Connect4App()
    app._player_a_name = "Alice"
    app._player_b_name = "Bob"
    assert app._player_name(PLAYER_B) == "Bob"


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


def test_css_file_centers_screen_content() -> None:
    css = TCSS_PATH.read_text()
    assert "Screen" in css
    assert "align: center middle;" in css


def test_board_cell_is_empty_by_default() -> None:
    cell = BoardCell()
    assert cell.owner is None


def test_board_cell_with_player_a_has_player_a_css_class() -> None:
    cell = BoardCell()
    cell.set_owner(PLAYER_A)
    assert "player-a" in cell.classes


def test_board_cell_with_player_b_has_player_b_css_class() -> None:
    cell = BoardCell()
    cell.set_owner(PLAYER_B)
    assert "player-b" in cell.classes


def test_board_cell_with_no_owner_has_no_player_css_class() -> None:
    cell = BoardCell()
    cell.set_owner(PLAYER_A)
    cell.set_owner(None)
    assert "player-a" not in cell.classes
    assert "player-b" not in cell.classes


async def test_column_labels_widget_exists_in_app() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        labels_widget = app.query_one(ColumnLabels)
        assert labels_widget is not None


async def test_column_labels_has_seven_labels_numbered_1_to_7() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        labels = list(app.query(ColumnLabels).first().query(Label))
        texts = [str(label.content) for label in labels]
        # Centre column (index 3) shows cursor bracket notation on start; others are plain digits
        assert texts == ["1", "2", "3", "< 4 >", "5", "6", "7"]


async def test_board_has_42_cells() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        cells = app.query(BoardCell)
        assert len(cells) == 42


async def test_no_column_label_has_last_played_class_on_fresh_board() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        labels = list(app.query(ColumnLabels).first().query(Label))
        assert all("last-played" not in label.classes for label in labels)


async def test_drop_applies_last_played_class_to_correct_label() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("3")  # column index 2
        labels = list(app.query(ColumnLabels).first().query(Label))
        assert "last-played" in labels[2].classes
        assert all("last-played" not in labels[i].classes for i in range(7) if i != 2)


async def test_new_game_clears_last_played_class() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("4")  # make a move
        await pilot.press("n")  # new game
        labels = list(app.query(ColumnLabels).first().query(Label))
        assert all("last-played" not in label.classes for label in labels)
