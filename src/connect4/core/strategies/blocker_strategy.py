"""Blocker column-picking strategy for Connect 4."""

import random

from connect4.core.board import BoardState
from connect4.core.strategies.protocol import opponent, valid_columns, would_win


class BlockerStrategy:
    """Strategy that blocks the opponent's imminent win, otherwise plays randomly."""

    def choose_column(self, state: BoardState) -> int:
        """Block opponent if one move from winning; otherwise play randomly."""
        opp = opponent(state.current_side)
        for col in valid_columns(state):
            if would_win(state, opp, col):
                return col
        return random.choice(valid_columns(state))
