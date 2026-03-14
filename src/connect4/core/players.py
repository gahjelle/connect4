"""Player types for Connect 4 — pure data, no I/O."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Player:
    """A Connect 4 player, identified by display name."""

    name: str


PLAYER_A: Player = Player(name="Player A")
PLAYER_B: Player = Player(name="Player B")
