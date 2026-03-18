"""Tests for keyboard column cursor: arrow key navigation, Enter-to-drop, cursor sync."""

from textual.widgets import Label

from connect4.app import BoardCell, ColumnLabels, Connect4App
from connect4.core.board import COLUMNS
from connect4.core.players import PLAYER_A, PLAYER_B


def _cursor_label_index(app: Connect4App) -> int:
    """Return the index (0-based) of the ColumnLabels child showing the '< N >' cursor."""
    labels = list(app.query(ColumnLabels).first().query(Label))
    for idx, label in enumerate(labels):
        if "<" in str(label.content):
            return idx
    return -1


# ---------------------------------------------------------------------------
# Group 1: cursor state
# ---------------------------------------------------------------------------


async def test_cursor_defaults_to_centre_column_on_app_start() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        assert app._cursor_col == COLUMNS // 2
        assert _cursor_label_index(app) == COLUMNS // 2


async def test_left_arrow_moves_cursor_left() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._cursor_col = COLUMNS // 2
        await pilot.press("left")
        assert app._cursor_col == COLUMNS // 2 - 1


async def test_left_arrow_wraps_from_column_0_to_column_6() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._cursor_col = 0
        await pilot.press("left")
        assert app._cursor_col == 6


async def test_right_arrow_moves_cursor_right() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._cursor_col = COLUMNS // 2
        await pilot.press("right")
        assert app._cursor_col == COLUMNS // 2 + 1


async def test_right_arrow_wraps_from_column_6_to_column_0() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._cursor_col = 6
        await pilot.press("right")
        assert app._cursor_col == 0


async def test_left_arrow_ignored_when_game_is_over() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        # Force a win
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        app._cursor_col = COLUMNS // 2
        await pilot.press("left")
        assert app._cursor_col == COLUMNS // 2


async def test_right_arrow_ignored_when_game_is_over() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        app._cursor_col = COLUMNS // 2
        await pilot.press("right")
        assert app._cursor_col == COLUMNS // 2


# ---------------------------------------------------------------------------
# Group 2: Enter to drop
# ---------------------------------------------------------------------------


async def test_enter_drops_into_cursor_column() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._cursor_col = 2
        await pilot.press("enter")
        # Column 2, bottom row (row 5) → cell index = 5*7 + 2 = 37
        cells = list(app.query(BoardCell))
        assert cells[37].owner is not None


async def test_enter_ignored_when_cursor_column_is_full() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        # Fill column 2 directly (alternating players so no win)
        for row, player in enumerate(
            [PLAYER_A, PLAYER_B, PLAYER_A, PLAYER_B, PLAYER_A, PLAYER_B]
        ):
            app.state.grid[row, 2] = player
        app._cursor_col = 2
        cells_before = [c.owner for c in app.query(BoardCell)]
        await pilot.press("enter")
        cells_after = [c.owner for c in app.query(BoardCell)]
        assert cells_before == cells_after


async def test_enter_ignored_when_game_is_over() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        cells_before = [c.owner for c in app.query(BoardCell)]
        app._cursor_col = 0
        await pilot.press("enter")
        cells_after = [c.owner for c in app.query(BoardCell)]
        assert cells_before == cells_after


# ---------------------------------------------------------------------------
# Group 3: number key syncs cursor
# ---------------------------------------------------------------------------


async def test_successful_number_key_drop_updates_cursor() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._cursor_col = 0
        await pilot.press("4")  # drops into column 3
        assert app._cursor_col == 3


async def test_ignored_number_key_press_does_not_move_cursor() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        # Fill column 0 (alternating, no win)
        for row, player in enumerate(
            [PLAYER_A, PLAYER_B, PLAYER_A, PLAYER_B, PLAYER_A, PLAYER_B]
        ):
            app.state.grid[row, 0] = player
        app._cursor_col = COLUMNS // 2
        await pilot.press("1")  # column 0 is full — ignored
        assert app._cursor_col == COLUMNS // 2


# ---------------------------------------------------------------------------
# Group 4: cursor resets on new game
# ---------------------------------------------------------------------------


async def test_cursor_resets_to_centre_column_after_new_game() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._cursor_col = 6
        await pilot.press("n")
        assert app._cursor_col == COLUMNS // 2
        assert _cursor_label_index(app) == COLUMNS // 2
