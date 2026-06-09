"""Tests for win detection, draw detection, and post-game key blocking."""

from textual.widgets import Label

from connect4.app import BoardCell, Connect4App
from connect4.core.board import BoardState, COLUMNS, Grid, ROWS
from connect4.core.side import Side


def _draw_grid() -> Grid:
    """Return a 6×7 full board with no winner (verified: no 4-in-a-row in any direction).

    Pattern (r%2==0): A A A B B B A   (r%2==1): B B B A A A B
    """
    return {
        (r, c): (Side.B if (3 <= c <= 5) else Side.A)
        if r % 2 == 0
        else (Side.A if (3 <= c <= 5) else Side.B)
        for r in range(ROWS)
        for c in range(COLUMNS)
    }


async def test_status_bar_shows_winner_after_winning_move() -> None:
    # A wins horizontally in bottom row: cols 0-3
    # Sequence: A→col0, B→col4, A→col1, B→col4, A→col2, B→col4, A→col3 (win)
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        label = app.query_one("#status-bar", Label)
        assert "Player A wins!" in str(label.content)


async def test_column_keys_ignored_after_win() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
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
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        await pilot.press("1")
        label = app.query_one("#status-bar", Label)
        assert "Player A wins!" in str(label.content)


async def test_status_bar_shows_draw_after_full_board() -> None:
    """When the last cell is filled with no winner, status bar shows 'Draw!'."""
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        # Fill all cells except (0, 3) — that cell belongs to Side.B in our pattern
        grid = _draw_grid()
        grid[0, 3] = None
        app.state = BoardState.from_grid(grid, Side.B, None)
        cells = list(app.query(BoardCell))
        for row_idx in range(ROWS):
            for col_idx in range(COLUMNS):
                cells[row_idx * COLUMNS + col_idx].set_owner(grid[row_idx, col_idx])
        await pilot.press("4")  # B drops into column 3 → board full → draw
        label = app.query_one("#status-bar", Label)
        assert "Draw!" in str(label.content)


async def test_winning_cells_carry_winner_class_after_win() -> None:
    # A wins horizontally in bottom row: cols 0-3 → cells at (5,0),(5,1),(5,2),(5,3)
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        cells = list(app.query(BoardCell))
        winning_indices = {5 * COLUMNS + c for c in range(4)}  # row 5, cols 0-3
        for idx, cell in enumerate(cells):
            if idx in winning_indices:
                assert cell.has_class("winner"), f"cell {idx} should have .winner"
            else:
                assert not cell.has_class("winner"), (
                    f"cell {idx} should NOT have .winner"
                )


async def test_winner_class_cleared_after_new_game() -> None:
    # Win first, then start a new game — no cells should carry .winner
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        await pilot.press("n")  # new game
        cells = list(app.query(BoardCell))
        assert all(not cell.has_class("winner") for cell in cells)


async def test_column_keys_ignored_after_draw() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        grid = _draw_grid()
        grid[0, 3] = None
        app.state = BoardState.from_grid(grid, Side.B, None)
        cells = list(app.query(BoardCell))
        for row_idx in range(ROWS):
            for col_idx in range(COLUMNS):
                cells[row_idx * COLUMNS + col_idx].set_owner(grid[row_idx, col_idx])
        await pilot.press("4")  # draw
        cells_before = [c.owner for c in app.query(BoardCell)]
        await pilot.press("1")
        await pilot.press("2")
        cells_after = [c.owner for c in app.query(BoardCell)]
        assert cells_before == cells_after
