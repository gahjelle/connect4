"""Tests for the Player participant dataclass."""

from connect4.core.player import Player
from connect4.core.strategies import MirrorStrategy


def test_player_stores_name() -> None:
    player = Player(name="Alice", strategy=None)
    assert player.name == "Alice"


def test_player_stores_strategy_instance() -> None:
    strategy = MirrorStrategy()
    player = Player(name="Bot", strategy=strategy)
    assert player.strategy is strategy


def test_player_strategy_defaults_to_none() -> None:
    player = Player(name="Human")
    assert player.strategy is None


def test_player_with_no_strategy_is_human() -> None:
    player = Player(name="Dave", strategy=None)
    assert player.strategy is None


def test_player_strategy_holds_a_strategy_instance() -> None:
    player = Player(name="Mirror", strategy=MirrorStrategy())
    assert isinstance(player.strategy, MirrorStrategy)
