"""Tests for draw detection — pure core logic."""

from connect4.core.draw import is_draw
from connect4.core.players import PLAYER_A, PLAYER_B, Player


def _full_board() -> list[list[Player | None]]:
    """Return a 6×7 board with every cell occupied (no winner pattern)."""
    # Fill in column pairs, alternating each row — max run length 2 in all directions
    # Row 0: A A B B A A B
    # Row 1: B B A A B B A
    # ... etc.
    grid: list[list[Player | None]] = []
    for row in range(6):
        cells: list[Player | None] = []
        for col in range(7):
            cells.append(PLAYER_A if (col // 2 + row) % 2 == 0 else PLAYER_B)
        grid.append(cells)
    return grid


def test_full_board_is_draw() -> None:
    assert is_draw(_full_board()) is True


def test_empty_board_is_not_draw() -> None:
    grid: list[list[Player | None]] = [[None] * 7 for _ in range(6)]
    assert is_draw(grid) is False


def test_board_with_one_empty_cell_is_not_draw() -> None:
    grid = _full_board()
    grid[0][0] = None
    assert is_draw(grid) is False


def test_board_with_all_empty_cells_in_top_row_is_not_draw() -> None:
    grid = _full_board()
    for col in range(7):
        grid[0][col] = None
    assert is_draw(grid) is False


def test_board_with_single_token_is_not_draw() -> None:
    grid: list[list[Player | None]] = [[None] * 7 for _ in range(6)]
    grid[5][0] = PLAYER_A
    assert is_draw(grid) is False
