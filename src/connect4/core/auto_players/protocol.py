"""AutoPlayer protocol and shared helpers for auto-player strategies."""

from typing import Protocol, runtime_checkable

from connect4.core.board import BoardState, COLUMNS
from connect4.core.game_logic import check_winner
from connect4.core.players import PLAYER_A, PLAYER_B, Player


@runtime_checkable
class AutoPlayer(Protocol):
    """Protocol for automated Connect 4 players."""

    default_name: str

    def choose_column(self, state: BoardState) -> int:
        """Return the 0-based column index to drop a token into."""
        ...


def valid_columns(state: BoardState) -> list[int]:
    """Return 0-based indices of columns that have at least one empty cell."""
    return [col for col in range(COLUMNS) if state.grid[0, col] is None]


def opponent(player: Player) -> Player:
    """Return the other player."""
    return PLAYER_B if player == PLAYER_A else PLAYER_A


def would_win(state: BoardState, player: Player, column: int) -> bool:
    """Return True if dropping *player*'s token into *column* wins the game."""
    next_state = BoardState.from_grid(state.grid, player, state.last_move).drop(column)
    if next_state is None:
        return False  # pragma: no cover — only called on valid (non-full) columns
    return check_winner(next_state.grid, player) is not None
