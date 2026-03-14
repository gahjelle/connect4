"""Tests for the Player core type."""

from connect4.core.players import PLAYER_A, PLAYER_B, Player


def test_player_has_name() -> None:
    player = Player(name="Test")
    assert player.name == "Test"


def test_player_a_name() -> None:
    assert PLAYER_A.name == "Player A"


def test_player_b_name() -> None:
    assert PLAYER_B.name == "Player B"
