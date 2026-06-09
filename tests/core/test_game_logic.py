"""Tests for game-outcome logic — pure functional core."""

from connect4.core.board import COLUMNS, ROWS, CellPosition, Grid
from connect4.core.game_logic import check_winner, is_draw
from connect4.core.side import Side


def empty_grid() -> Grid:
    return {(r, c): None for r in range(ROWS) for c in range(COLUMNS)}


def _full_board() -> Grid:
    """Return a 6×7 board with every cell occupied (no winner pattern)."""
    # Fill in column pairs, alternating each row — max run length 2 in all directions
    # Row 0: A A B B A A B
    # Row 1: B B A A B B A
    # ... etc.
    return {
        (row, col): (Side.A if (col // 2 + row) % 2 == 0 else Side.B)
        for row in range(ROWS)
        for col in range(COLUMNS)
    }


# ---------------------------------------------------------------------------
# check_winner
# ---------------------------------------------------------------------------


def test_no_win_on_empty_grid() -> None:
    grid = empty_grid()
    assert check_winner(grid, Side.A) is None


def test_no_win_with_fewer_than_four_in_a_row() -> None:
    grid = empty_grid()
    for col in range(3):
        grid[5, col] = Side.A
    assert check_winner(grid, Side.A) is None


def test_horizontal_win_row_bottom() -> None:
    grid = empty_grid()
    for col in range(4):
        grid[5, col] = Side.A
    assert check_winner(grid, Side.A) is not None


def test_horizontal_win_middle_row() -> None:
    grid = empty_grid()
    for col in range(3, 7):
        grid[2, col] = Side.A
    assert check_winner(grid, Side.A) is not None


def test_horizontal_win_not_triggered_for_opponent() -> None:
    grid = empty_grid()
    for col in range(4):
        grid[5, col] = Side.A
    assert check_winner(grid, Side.B) is None


def test_vertical_win_rows_2_to_5() -> None:
    grid = empty_grid()
    for row in range(2, 6):
        grid[row, 3] = Side.A
    assert check_winner(grid, Side.A) is not None


def test_vertical_win_rows_0_to_3() -> None:
    grid = empty_grid()
    for row in range(4):
        grid[row, 0] = Side.B
    assert check_winner(grid, Side.B) is not None


def test_vertical_not_triggered_for_opponent() -> None:
    grid = empty_grid()
    for row in range(2, 6):
        grid[row, 3] = Side.A
    assert check_winner(grid, Side.B) is None


def test_diagonal_bottom_left_to_top_right() -> None:
    # ↗ diagonal: (5,0), (4,1), (3,2), (2,3)
    grid = empty_grid()
    for i in range(4):
        grid[5 - i, i] = Side.A
    assert check_winner(grid, Side.A) is not None


def test_diagonal_top_left_to_bottom_right() -> None:
    # ↘ diagonal: (0,0), (1,1), (2,2), (3,3)
    grid = empty_grid()
    for i in range(4):
        grid[i, i] = Side.B
    assert check_winner(grid, Side.B) is not None


def test_diagonal_top_left_to_bottom_right_not_triggered_for_opponent() -> None:
    grid = empty_grid()
    for i in range(4):
        grid[i, i] = Side.B
    assert check_winner(grid, Side.A) is None


def test_opponent_token_breaks_horizontal_run() -> None:
    grid = empty_grid()
    grid[5, 0] = Side.A
    grid[5, 1] = Side.A
    grid[5, 2] = Side.B  # breaks the run
    grid[5, 3] = Side.A
    grid[5, 4] = Side.A
    assert check_winner(grid, Side.A) is None


def test_opponent_token_breaks_vertical_run() -> None:
    grid = empty_grid()
    grid[2, 3] = Side.A
    grid[3, 3] = Side.A
    grid[4, 3] = Side.B  # breaks the run
    grid[5, 3] = Side.A
    assert check_winner(grid, Side.A) is None


def test_player_b_horizontal_win() -> None:
    grid = empty_grid()
    for col in range(4):
        grid[0, col] = Side.B
    assert check_winner(grid, Side.B) is not None


def test_exactly_four_vertical_is_a_win() -> None:
    grid = empty_grid()
    for row in range(4):
        grid[row, 6] = Side.A
    assert check_winner(grid, Side.A) is not None


def test_five_in_a_row_is_also_a_win() -> None:
    grid = empty_grid()
    for col in range(5):
        grid[5, col] = Side.A
    assert check_winner(grid, Side.A) is not None


def test_horizontal_win_returns_exactly_four_cells() -> None:
    grid = empty_grid()
    for col in range(4):
        grid[5, col] = Side.A
    result = check_winner(grid, Side.A)
    assert result is not None
    assert len(result) == 4


def test_horizontal_win_returns_correct_cells() -> None:
    grid = empty_grid()
    for col in range(4):
        grid[5, col] = Side.A
    result = check_winner(grid, Side.A)
    assert result is not None
    assert set(result) == {(5, 0), (5, 1), (5, 2), (5, 3)}


def test_vertical_win_returns_correct_cells() -> None:
    grid = empty_grid()
    for row in range(2, 6):
        grid[row, 3] = Side.A
    result = check_winner(grid, Side.A)
    assert result is not None
    assert set(result) == {(2, 3), (3, 3), (4, 3), (5, 3)}


def test_diagonal_win_returns_correct_cells() -> None:
    # ↗ diagonal: (5,0), (4,1), (3,2), (2,3)
    grid = empty_grid()
    for i in range(4):
        grid[5 - i, i] = Side.A
    result = check_winner(grid, Side.A)
    assert result is not None
    assert set(result) == {(5, 0), (4, 1), (3, 2), (2, 3)}


def _winning_cells(result: list[CellPosition] | None) -> set[CellPosition]:
    """Unwrap a check_winner result for set comparison."""
    assert result is not None
    return set(result)


# ---------------------------------------------------------------------------
# is_draw
# ---------------------------------------------------------------------------


def test_full_board_is_draw() -> None:
    assert is_draw(_full_board()) is True


def test_empty_board_is_not_draw() -> None:
    grid: Grid = {(r, c): None for r in range(ROWS) for c in range(COLUMNS)}
    assert is_draw(grid) is False


def test_board_with_one_empty_cell_is_not_draw() -> None:
    grid = _full_board()
    grid[0, 0] = None
    assert is_draw(grid) is False


def test_board_with_all_empty_cells_in_top_row_is_not_draw() -> None:
    grid = _full_board()
    for col in range(7):
        grid[0, col] = None
    assert is_draw(grid) is False


def test_board_with_single_token_is_not_draw() -> None:
    grid: Grid = {(r, c): None for r in range(ROWS) for c in range(COLUMNS)}
    grid[5, 0] = Side.A
    assert is_draw(grid) is False
