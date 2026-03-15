"""Auto-player strategies for Connect 4 — pure logic, no I/O."""

import random
from typing import Protocol, runtime_checkable

from connect4.core.board import BoardState, COLUMNS, ROWS
from connect4.core.players import PLAYER_A, PLAYER_B, Player
from connect4.core.win import check_winner


@runtime_checkable
class AutoPlayer(Protocol):
    """Protocol for automated Connect 4 players."""

    default_name: str

    def choose_column(self, state: BoardState) -> int:
        """Return the 0-based column index to drop a token into."""
        ...


def valid_columns(state: BoardState) -> list[int]:
    """Return 0-based indices of columns that have at least one empty cell."""
    return [col for col in range(COLUMNS) if state.grid[0][col] is None]


def _opponent(player: Player) -> Player:
    return PLAYER_B if player == PLAYER_A else PLAYER_A


def _would_win(grid: list[list[Player | None]], player: Player, column: int) -> bool:
    """Return True if dropping *player*'s token into *column* wins the game.

    Operates on a copy of the grid without mutating any BoardState.
    """
    copy = [row[:] for row in grid]
    for row in range(ROWS - 1, -1, -1):
        if copy[row][column] is None:
            copy[row][column] = player
            return check_winner(copy, player)
    return False  # pragma: no cover — only called on valid (non-full) columns


class RandomPlayer:
    """Auto-player that picks a uniformly random valid column."""

    default_name: str = "Computer (Random)"

    def choose_column(self, state: BoardState) -> int:
        """Return a random valid column."""
        return random.choice(valid_columns(state))


class BlockerPlayer:
    """Auto-player that blocks the opponent's imminent win, otherwise plays randomly."""

    default_name: str = "Computer (Blocker)"

    def choose_column(self, state: BoardState) -> int:
        """Block opponent if one move from winning; otherwise play randomly."""
        opponent = _opponent(state.current_player)
        for col in valid_columns(state):
            if _would_win(state.grid, opponent, col):
                return col
        return random.choice(valid_columns(state))


class MirrorPlayer:
    """Auto-player that mirrors the opponent's last column across the board's centre."""

    default_name: str = "Computer (Mirror)"

    def choose_column(self, state: BoardState) -> int:
        """Return the mirror of the opponent's last column, or fall back to random."""
        valid = valid_columns(state)
        if state.last_move is not None:
            mirror = COLUMNS - 1 - state.last_move
            if mirror in valid:
                return mirror
        return random.choice(valid)


PLAYER_TYPES: dict[str, type[AutoPlayer] | None] = {
    "Human": None,
    RandomPlayer.default_name: RandomPlayer,
    BlockerPlayer.default_name: BlockerPlayer,
    MirrorPlayer.default_name: MirrorPlayer,
}
