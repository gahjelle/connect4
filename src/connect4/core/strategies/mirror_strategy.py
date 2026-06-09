"""Mirror column-picking strategy for Connect 4."""

import random

from connect4.core.board import BoardState, COLUMNS
from connect4.core.strategies.protocol import valid_columns


class MirrorStrategy:
    """Strategy that mirrors the opponent's last column across the board's centre."""

    def choose_column(self, state: BoardState) -> int:
        """Return the mirror of the opponent's last column, or fall back to random."""
        valid = valid_columns(state)
        if state.last_column is not None:
            mirror = COLUMNS - 1 - state.last_column
            if mirror in valid:
                return mirror
        return random.choice(valid)
