"""Tests for the PlayerInfo dataclass."""

from connect4.app.player_info import PlayerInfo
from connect4.core.auto_players.mirror_player import MirrorPlayer


def test_player_info_stores_name() -> None:
    info = PlayerInfo(name="Alice", auto_type=None)
    assert info.name == "Alice"


def test_player_info_stores_auto_type() -> None:
    info = PlayerInfo(name="Bot", auto_type=MirrorPlayer)
    assert info.auto_type is MirrorPlayer


def test_player_info_auto_type_defaults_to_none() -> None:
    info = PlayerInfo(name="Human")
    assert info.auto_type is None


def test_player_info_with_no_auto_type_is_human() -> None:
    info = PlayerInfo(name="Dave", auto_type=None)
    assert info.auto_type is None


def test_player_info_auto_type_holds_the_given_class() -> None:
    info = PlayerInfo(name="Mirror", auto_type=MirrorPlayer)
    assert info.auto_type is MirrorPlayer
