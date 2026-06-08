"""Strategy protocol and shared helpers for column-picking strategies."""

from typing import Protocol, runtime_checkable

from connect4.core.board import BoardState, COLUMNS
from connect4.core.game_logic import check_winner
from connect4.core.side import Side


@runtime_checkable
class Strategy(Protocol):
    """Protocol for automated column-picking strategies."""

    def choose_column(self, state: BoardState) -> int:
        """Return the 0-based column index to drop a token into."""
        ...


def valid_columns(state: BoardState) -> list[int]:
    """Return 0-based indices of columns that have at least one empty cell."""
    return [col for col in range(COLUMNS) if state.grid[0, col] is None]


def opponent(side: Side) -> Side:
    """Return the other Side."""
    return Side.B if side == Side.A else Side.A


def would_win(state: BoardState, side: Side, column: int) -> bool:
    """Return True if dropping *side*'s token into *column* wins the game."""
    next_state = BoardState.from_grid(state.grid, side, state.last_column).drop(column)
    if next_state is None:
        return False  # pragma: no cover — only called on valid (non-full) columns
    return check_winner(next_state.grid, side) is not None
