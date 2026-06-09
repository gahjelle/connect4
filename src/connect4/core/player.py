"""The Player participant type for Connect 4 — pure data, no I/O."""

from dataclasses import dataclass

from connect4.core.strategies import Strategy


@dataclass(frozen=True)
class Player:
    """A configured participant: a display name and, for a Computer, a Strategy.

    ``strategy`` is ``None`` for a Human and a ready-to-use ``Strategy`` instance
    for a Computer.
    """

    name: str
    strategy: Strategy | None = None
