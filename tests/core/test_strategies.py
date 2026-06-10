"""Tests for column-picking strategies — pure core logic."""

from connect4.core.strategies import (
    BlockerStrategy,
    MinimaxStrategy,
    MirrorStrategy,
    RandomStrategy,
    Strategy,
    valid_columns,
)
from connect4.core.board import BoardState, COLUMNS, ROWS
from connect4.core.side import Side


# ---------------------------------------------------------------------------
# valid_columns
# ---------------------------------------------------------------------------


def test_valid_columns_returns_all_on_empty_board() -> None:
    state = BoardState()
    assert valid_columns(state) == list(range(COLUMNS))


def test_valid_columns_excludes_full_column() -> None:
    state = BoardState()
    for _ in range(ROWS):
        result = state.drop(3)
        assert result is not None
        state = result
    # column 3 is now full
    assert 3 not in valid_columns(state)


def test_valid_columns_returns_empty_when_board_full() -> None:
    state = BoardState()
    for col in range(COLUMNS):
        for _ in range(ROWS):
            result = state.drop(col)
            assert result is not None
            state = result
    assert valid_columns(state) == []


def test_valid_columns_returns_list_of_ints() -> None:
    state = BoardState()
    result = valid_columns(state)
    assert isinstance(result, list)
    assert all(isinstance(c, int) for c in result)


# ---------------------------------------------------------------------------
# RandomStrategy
# ---------------------------------------------------------------------------


def test_random_strategy_returns_valid_column() -> None:
    state = BoardState()
    strategy = RandomStrategy()
    col = strategy.choose_column(state)
    assert col in valid_columns(state)


def test_random_strategy_returns_int() -> None:
    state = BoardState()
    col = RandomStrategy().choose_column(state)
    assert isinstance(col, int)


def test_random_strategy_satisfies_strategy_protocol() -> None:
    assert isinstance(RandomStrategy(), Strategy)


def test_random_strategy_returns_valid_column_on_partial_board() -> None:
    state = BoardState()
    # fill column 0 completely
    for _ in range(ROWS):
        result = state.drop(0)
        assert result is not None
        state = result
    col = RandomStrategy().choose_column(state)
    assert col != 0
    assert col in valid_columns(state)


def test_strategies_carry_no_display_name() -> None:
    """Strategies hold no presentation text (labels live in the shell)."""
    for strategy in (RandomStrategy, BlockerStrategy, MirrorStrategy, MinimaxStrategy):
        assert not hasattr(strategy, "default_name")


# ---------------------------------------------------------------------------
# BlockerStrategy
# ---------------------------------------------------------------------------


def test_blocker_strategy_satisfies_strategy_protocol() -> None:
    assert isinstance(BlockerStrategy(), Strategy)


def test_blocker_strategy_returns_valid_column() -> None:
    state = BoardState()
    col = BlockerStrategy().choose_column(state)
    assert col in valid_columns(state)


def test_blocker_blocks_horizontal_win() -> None:
    """Opponent (Side.A) has 3 in a row horizontally — blocker must fill col 3."""
    state = BoardState()
    state.grid[5, 0] = Side.A
    state.grid[5, 1] = Side.A
    state.grid[5, 2] = Side.A
    # column 3 is empty — blocking it prevents a win for Side.A
    state = BoardState.from_grid(state.grid, Side.B, state.last_column)
    col = BlockerStrategy().choose_column(state)
    assert col == 3


def test_blocker_blocks_vertical_win() -> None:
    """Opponent (Side.A) has 3 stacked in column 4 — blocker must play column 4."""
    state = BoardState()
    state.grid[5, 4] = Side.A
    state.grid[4, 4] = Side.A
    state.grid[3, 4] = Side.A
    state = BoardState.from_grid(state.grid, Side.B, state.last_column)
    col = BlockerStrategy().choose_column(state)
    assert col == 4


def test_blocker_falls_back_to_random_when_no_threat() -> None:
    state = BoardState()
    col = BlockerStrategy().choose_column(state)
    assert col in valid_columns(state)


def test_blocker_does_not_mutate_state() -> None:
    """BlockerStrategy must not mutate the live BoardState."""
    state = BoardState()
    state.grid[5, 0] = Side.A
    state.grid[5, 1] = Side.A
    state.grid[5, 2] = Side.A
    state = BoardState.from_grid(state.grid, Side.B, state.last_column)
    grid_before = dict(state.grid)
    current_side_before = state.current_side
    BlockerStrategy().choose_column(state)
    assert state.grid == grid_before
    assert state.current_side == current_side_before


# ---------------------------------------------------------------------------
# MirrorStrategy
# ---------------------------------------------------------------------------


def test_mirror_strategy_mirrors_last_column_when_valid() -> None:
    """Opponent last played column 2 → mirror is column 4 (COLUMNS-1-2=4)."""
    state = BoardState.from_grid(BoardState().grid, Side.A, 2)
    col = MirrorStrategy().choose_column(state)
    assert col == 4


def test_mirror_strategy_centre_mirrors_to_itself() -> None:
    """Centre column 3 mirrors to 3."""
    state = BoardState.from_grid(BoardState().grid, Side.A, 3)
    col = MirrorStrategy().choose_column(state)
    assert col == 3


def test_mirror_strategy_falls_back_when_mirror_column_full() -> None:
    """Mirror column is full → fall back to any valid column."""
    state = BoardState()
    # Fill column 5
    for row in range(6):
        state.grid[row, 5] = state.current_side
    state = BoardState.from_grid(state.grid, state.current_side, 1)
    col = MirrorStrategy().choose_column(state)
    assert col in valid_columns(state)


def test_mirror_strategy_falls_back_when_no_prior_move() -> None:
    """last_column is None (first move) → fall back to any valid column."""
    state = BoardState()
    assert state.last_column is None
    col = MirrorStrategy().choose_column(state)
    assert col in valid_columns(state)


def test_mirror_strategy_satisfies_strategy_protocol() -> None:
    assert isinstance(MirrorStrategy(), Strategy)


# ---------------------------------------------------------------------------
# MinimaxStrategy
# ---------------------------------------------------------------------------


def test_minimax_strategy_satisfies_strategy_protocol() -> None:
    assert isinstance(MinimaxStrategy(depth=5), Strategy)


def test_minimax_strategy_depth_1_satisfies_strategy_protocol() -> None:
    assert isinstance(MinimaxStrategy(depth=1), Strategy)


def test_minimax_strategy_depth_1_wins_immediately() -> None:
    """MinimaxStrategy(depth=1) (Side.B) has 3 in a row — must play the winning column."""
    state = BoardState()
    state.grid[5, 0] = Side.B
    state.grid[5, 1] = Side.B
    state.grid[5, 2] = Side.B
    state = BoardState.from_grid(state.grid, Side.B, state.last_column)
    col = MinimaxStrategy(depth=1).choose_column(state)
    assert col == 3


def test_minimax_strategy_returns_valid_column() -> None:
    state = BoardState()
    col = MinimaxStrategy(depth=5).choose_column(state)
    assert col in valid_columns(state)


def test_minimax_strategy_returns_int() -> None:
    state = BoardState()
    col = MinimaxStrategy(depth=5).choose_column(state)
    assert isinstance(col, int)


def test_minimax_strategy_wins_immediately() -> None:
    """MinimaxStrategy (Side.B) has 3 in a row — must play the winning column."""
    state = BoardState()
    state.grid[5, 0] = Side.B
    state.grid[5, 1] = Side.B
    state.grid[5, 2] = Side.B
    state = BoardState.from_grid(state.grid, Side.B, state.last_column)
    col = MinimaxStrategy(depth=5).choose_column(state)
    assert col == 3


def test_minimax_strategy_blocks_horizontal_threat() -> None:
    """Opponent (Side.A) has 3 in a row — MinimaxStrategy (Side.B) must block."""
    state = BoardState()
    state.grid[5, 0] = Side.A
    state.grid[5, 1] = Side.A
    state.grid[5, 2] = Side.A
    state = BoardState.from_grid(state.grid, Side.B, state.last_column)
    col = MinimaxStrategy(depth=5).choose_column(state)
    assert col == 3


def test_minimax_strategy_blocks_vertical_threat() -> None:
    """Opponent (Side.A) has 3 stacked in column 4 — MinimaxStrategy must block."""
    state = BoardState()
    state.grid[5, 4] = Side.A
    state.grid[4, 4] = Side.A
    state.grid[3, 4] = Side.A
    state = BoardState.from_grid(state.grid, Side.B, state.last_column)
    col = MinimaxStrategy(depth=5).choose_column(state)
    assert col == 4


def test_minimax_strategy_does_not_mutate_state() -> None:
    """MinimaxStrategy must not mutate the live BoardState."""
    state = BoardState()
    state.grid[5, 0] = Side.A
    state.grid[5, 1] = Side.A
    state.grid[5, 2] = Side.A
    state = BoardState.from_grid(state.grid, Side.B, state.last_column)
    grid_before = dict(state.grid)
    current_side_before = state.current_side
    last_column_before = state.last_column
    MinimaxStrategy(depth=5).choose_column(state)
    assert state.grid == grid_before
    assert state.current_side == current_side_before
    assert state.last_column == last_column_before
