"""Player setup information passed from NameEntryScreen to the main app."""

from dataclasses import dataclass

from connect4.core.auto_players import AutoPlayer


@dataclass
class PlayerInfo:
    """Name and optional auto-player strategy for a single player slot."""

    name: str
    auto_type: type[AutoPlayer] | None = None
