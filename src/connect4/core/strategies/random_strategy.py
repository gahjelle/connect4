"""Random column-picking strategy for Connect 4."""

import random

from connect4.core.board import BoardState
from connect4.core.strategies.protocol import valid_columns


class RandomStrategy:
    """Strategy that picks a uniformly random valid column."""

    def choose_column(self, state: BoardState) -> int:
        """Return a random valid column."""
        return random.choice(valid_columns(state))
