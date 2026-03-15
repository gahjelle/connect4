"""Tests for BoardState core logic."""

import connect4.core.board as board_module
from connect4.core.board import BoardState
from connect4.core.players import PLAYER_A, PLAYER_B


def test_grid_type_alias_is_importable() -> None:
    assert hasattr(board_module, "Grid")


def test_current_player_defaults_to_player_a() -> None:
    state = BoardState()
    assert state.current_player == PLAYER_A


def test_board_all_cells_none_on_creation() -> None:
    state = BoardState()
    for row in state.grid:
        for cell in row:
            assert cell is None


def test_board_has_6_rows() -> None:
    state = BoardState()
    assert len(state.grid) == 6


def test_board_has_7_columns() -> None:
    state = BoardState()
    for row in state.grid:
        assert len(row) == 7


def test_drop_places_token_in_lowest_empty_row() -> None:
    state = BoardState()
    state.drop(0)
    # Lowest row (index 5) should be occupied
    assert state.grid[5][0] is not None


def test_drop_first_token_lands_at_row_5() -> None:
    state = BoardState()
    state.drop(3)
    assert state.grid[5][3] == PLAYER_A


def test_drop_second_token_stacks_at_row_4() -> None:
    state = BoardState()
    state.drop(3)
    state.drop(3)
    assert state.grid[4][3] == PLAYER_B


def test_drop_full_column_returns_false() -> None:
    state = BoardState()
    for _ in range(6):
        state.drop(0)
    result = state.drop(0)
    assert result is False


def test_drop_full_column_state_unchanged() -> None:
    state = BoardState()
    for _ in range(6):
        state.drop(0)
    state_before = [row[:] for row in state.grid]
    state.drop(0)
    assert state.grid == state_before


def test_drop_switches_current_player() -> None:
    state = BoardState()
    assert state.current_player == PLAYER_A
    state.drop(0)
    assert state.current_player == PLAYER_B


def test_drop_current_player_unchanged_after_rejected() -> None:
    state = BoardState()
    for _ in range(6):
        state.drop(0)
    player_before = state.current_player
    state.drop(0)
    assert state.current_player == player_before


def test_last_move_is_none_on_fresh_board() -> None:
    state = BoardState()
    assert state.last_move is None


def test_last_move_equals_column_after_successful_drop() -> None:
    state = BoardState()
    state.drop(3)
    assert state.last_move == 3


def test_last_move_unchanged_after_rejected_drop() -> None:
    state = BoardState()
    for _ in range(6):
        state.drop(0)
    last_move_before = state.last_move
    state.drop(0)
    assert state.last_move == last_move_before
