"""Auto-player strategies for Connect 4 — pure logic, no I/O."""

from connect4.core.auto_players.protocol import AutoPlayer, valid_columns
from connect4.core.auto_players.random_player import RandomPlayer
from connect4.core.auto_players.blocker_player import BlockerPlayer
from connect4.core.auto_players.mirror_player import MirrorPlayer
from connect4.core.auto_players.minimax_player import MinimaxPlayer

PLAYER_TYPES: dict[str, type[AutoPlayer] | None] = {
    "Human": None,
    RandomPlayer.default_name: RandomPlayer,
    BlockerPlayer.default_name: BlockerPlayer,
    MirrorPlayer.default_name: MirrorPlayer,
    MinimaxPlayer.default_name: MinimaxPlayer,
}

__all__ = [
    "AutoPlayer",
    "valid_columns",
    "RandomPlayer",
    "BlockerPlayer",
    "MirrorPlayer",
    "MinimaxPlayer",
    "PLAYER_TYPES",
]
