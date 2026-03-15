"""Random auto-player strategy for Connect 4."""

import random

from connect4.core.board import BoardState
from connect4.core.auto_players.protocol import valid_columns


class RandomPlayer:
    """Auto-player that picks a uniformly random valid column."""

    default_name: str = "Computer (Random)"

    def choose_column(self, state: BoardState) -> int:
        """Return a random valid column."""
        return random.choice(valid_columns(state))
