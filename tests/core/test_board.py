"""Tests for BoardState core logic."""

import dataclasses

import pytest

import connect4.core.board as board_module
from connect4.core.board import COLUMNS, ROWS, BoardState
from connect4.core.players import PLAYER_A, PLAYER_B


def test_grid_type_alias_is_importable() -> None:
    assert hasattr(board_module, "Grid")


def test_cell_position_type_alias_is_importable() -> None:
    assert hasattr(board_module, "CellPosition")


def test_current_player_defaults_to_player_a() -> None:
    state = BoardState()
    assert state.current_player == PLAYER_A


def test_board_all_cells_none_on_creation() -> None:
    state = BoardState()
    assert all(cell is None for cell in state.grid.values())


def test_board_has_42_cells() -> None:
    state = BoardState()
    assert len(state.grid) == ROWS * COLUMNS


def test_board_all_positions_addressable() -> None:
    state = BoardState()
    for row in range(ROWS):
        for col in range(COLUMNS):
            assert (row, col) in state.grid


def test_board_is_immutable() -> None:
    state = BoardState()
    with pytest.raises(dataclasses.FrozenInstanceError):
        state.current_player = PLAYER_B  # type: ignore[misc]


def test_drop_returns_new_board_state() -> None:
    state = BoardState()
    new_state = state.drop(0)
    assert new_state is not None
    assert new_state is not state


def test_drop_does_not_mutate_original_state() -> None:
    state = BoardState()
    state.drop(0)
    assert state.grid[5, 0] is None  # original grid dict unchanged
    assert state.current_player == PLAYER_A


def test_drop_places_token_in_lowest_empty_row() -> None:
    state = BoardState()
    new_state = state.drop(0)
    assert new_state is not None
    assert new_state.grid[5, 0] is not None


def test_drop_first_token_lands_at_row_5() -> None:
    state = BoardState()
    new_state = state.drop(3)
    assert new_state is not None
    assert new_state.grid[5, 3] == PLAYER_A


def test_drop_second_token_stacks_at_row_4() -> None:
    state = BoardState()
    state = state.drop(3)
    assert state is not None
    state = state.drop(3)
    assert state is not None
    assert state.grid[4, 3] == PLAYER_B


def test_drop_full_column_returns_none() -> None:
    state = BoardState()
    for _ in range(6):
        result = state.drop(0)
        assert result is not None
        state = result
    result = state.drop(0)
    assert result is None


def test_drop_full_column_original_state_unchanged() -> None:
    state = BoardState()
    for _ in range(6):
        result = state.drop(0)
        assert result is not None
        state = result
    state_before = dict(state.grid)
    state.drop(0)
    assert state.grid == state_before


def test_drop_switches_current_player() -> None:
    state = BoardState()
    assert state.current_player == PLAYER_A
    new_state = state.drop(0)
    assert new_state is not None
    assert new_state.current_player == PLAYER_B


def test_drop_current_player_unchanged_on_original_after_rejected() -> None:
    state = BoardState()
    for _ in range(6):
        result = state.drop(0)
        assert result is not None
        state = result
    player_before = state.current_player
    result = state.drop(0)
    assert result is None
    assert state.current_player == player_before


def test_last_move_is_none_on_fresh_board() -> None:
    state = BoardState()
    assert state.last_move is None


def test_last_move_equals_column_after_successful_drop() -> None:
    state = BoardState()
    new_state = state.drop(3)
    assert new_state is not None
    assert new_state.last_move == 3


def test_last_move_unchanged_on_original_after_rejected_drop() -> None:
    state = BoardState()
    for _ in range(6):
        result = state.drop(0)
        assert result is not None
        state = result
    last_move_before = state.last_move
    result = state.drop(0)
    assert result is None
    assert state.last_move == last_move_before


def test_from_grid_constructs_board_with_given_player() -> None:
    grid = {(r, c): None for r in range(ROWS) for c in range(COLUMNS)}
    state = BoardState.from_grid(grid, PLAYER_B, 3)
    assert state.current_player == PLAYER_B
    assert state.last_move == 3


def test_from_grid_uses_provided_grid() -> None:
    grid = {(r, c): None for r in range(ROWS) for c in range(COLUMNS)}
    grid[5, 0] = PLAYER_A
    state = BoardState.from_grid(grid, PLAYER_B, 0)
    assert state.grid[5, 0] == PLAYER_A


def test_from_grid_with_none_last_move() -> None:
    grid = {(r, c): None for r in range(ROWS) for c in range(COLUMNS)}
    state = BoardState.from_grid(grid, PLAYER_A, None)
    assert state.last_move is None
