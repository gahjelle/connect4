"""Tests for win detection — pure functional core."""

from connect4.core.players import PLAYER_A, PLAYER_B, Player
from connect4.core.win import check_winner

ROWS = 6
COLS = 7


def empty_grid() -> list[list[Player | None]]:
    return [[None] * COLS for _ in range(ROWS)]


def test_no_win_on_empty_grid() -> None:
    grid = empty_grid()
    assert check_winner(grid, PLAYER_A) is False


def test_no_win_with_fewer_than_four_in_a_row() -> None:
    grid = empty_grid()
    for col in range(3):
        grid[5][col] = PLAYER_A
    assert check_winner(grid, PLAYER_A) is False


def test_horizontal_win_row_bottom() -> None:
    grid = empty_grid()
    for col in range(4):
        grid[5][col] = PLAYER_A
    assert check_winner(grid, PLAYER_A) is True


def test_horizontal_win_middle_row() -> None:
    grid = empty_grid()
    for col in range(3, 7):
        grid[2][col] = PLAYER_A
    assert check_winner(grid, PLAYER_A) is True


def test_horizontal_win_not_triggered_for_opponent() -> None:
    grid = empty_grid()
    for col in range(4):
        grid[5][col] = PLAYER_A
    assert check_winner(grid, PLAYER_B) is False


def test_vertical_win_rows_2_to_5() -> None:
    grid = empty_grid()
    for row in range(2, 6):
        grid[row][3] = PLAYER_A
    assert check_winner(grid, PLAYER_A) is True


def test_vertical_win_rows_0_to_3() -> None:
    grid = empty_grid()
    for row in range(4):
        grid[row][0] = PLAYER_B
    assert check_winner(grid, PLAYER_B) is True


def test_vertical_not_triggered_for_opponent() -> None:
    grid = empty_grid()
    for row in range(2, 6):
        grid[row][3] = PLAYER_A
    assert check_winner(grid, PLAYER_B) is False


def test_diagonal_bottom_left_to_top_right() -> None:
    # ↗ diagonal: (5,0), (4,1), (3,2), (2,3)
    grid = empty_grid()
    for i in range(4):
        grid[5 - i][i] = PLAYER_A
    assert check_winner(grid, PLAYER_A) is True


def test_diagonal_top_left_to_bottom_right() -> None:
    # ↘ diagonal: (0,0), (1,1), (2,2), (3,3)
    grid = empty_grid()
    for i in range(4):
        grid[i][i] = PLAYER_B
    assert check_winner(grid, PLAYER_B) is True


def test_diagonal_top_left_to_bottom_right_not_triggered_for_opponent() -> None:
    grid = empty_grid()
    for i in range(4):
        grid[i][i] = PLAYER_B
    assert check_winner(grid, PLAYER_A) is False


def test_opponent_token_breaks_horizontal_run() -> None:
    grid = empty_grid()
    grid[5][0] = PLAYER_A
    grid[5][1] = PLAYER_A
    grid[5][2] = PLAYER_B  # breaks the run
    grid[5][3] = PLAYER_A
    grid[5][4] = PLAYER_A
    assert check_winner(grid, PLAYER_A) is False


def test_opponent_token_breaks_vertical_run() -> None:
    grid = empty_grid()
    grid[2][3] = PLAYER_A
    grid[3][3] = PLAYER_A
    grid[4][3] = PLAYER_B  # breaks the run
    grid[5][3] = PLAYER_A
    assert check_winner(grid, PLAYER_A) is False


def test_player_b_horizontal_win() -> None:
    grid = empty_grid()
    for col in range(4):
        grid[0][col] = PLAYER_B
    assert check_winner(grid, PLAYER_B) is True


def test_exactly_four_vertical_is_a_win() -> None:
    grid = empty_grid()
    for row in range(4):
        grid[row][6] = PLAYER_A
    assert check_winner(grid, PLAYER_A) is True


def test_five_in_a_row_is_also_a_win() -> None:
    grid = empty_grid()
    for col in range(5):
        grid[5][col] = PLAYER_A
    assert check_winner(grid, PLAYER_A) is True
