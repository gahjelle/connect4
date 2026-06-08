"""The two fixed Side identities for Connect 4 — pure data, no I/O."""

from enum import Enum


class Side(Enum):
    """One of the two fixed identities in a game.

    A Side owns cells, takes turns, and can win. It carries no display text —
    participant names live in the shell (see ADR 0002).
    """

    A = "A"
    B = "B"
