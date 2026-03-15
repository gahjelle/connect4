"""Blocker auto-player strategy for Connect 4."""

import random

from connect4.core.board import BoardState
from connect4.core.auto_players.protocol import opponent, valid_columns, would_win


class BlockerPlayer:
    """Auto-player that blocks the opponent's imminent win, otherwise plays randomly."""

    default_name: str = "Computer (Blocker)"

    def choose_column(self, state: BoardState) -> int:
        """Block opponent if one move from winning; otherwise play randomly."""
        opp = opponent(state.current_player)
        for col in valid_columns(state):
            if would_win(state.grid, opp, col):
                return col
        return random.choice(valid_columns(state))
