"""Tests for the shell-side strategy registry and default participant names."""

from connect4.app.screens import DEFAULT_NAMES, STRATEGY_OPTIONS
from connect4.core.side import Side
from connect4.core.strategies import (
    BlockerStrategy,
    MinimaxStrategy,
    MirrorStrategy,
    RandomStrategy,
)


def test_default_names_keyed_by_side() -> None:
    assert DEFAULT_NAMES[Side.A] == "Player A"
    assert DEFAULT_NAMES[Side.B] == "Player B"


def test_strategy_options_contains_all_labels() -> None:
    assert set(STRATEGY_OPTIONS) == {
        "Human",
        "Computer (Random)",
        "Computer (Blocker)",
        "Computer (Mirror)",
        "Computer (Minimax)",
    }


def test_strategy_options_human_maps_to_none() -> None:
    assert STRATEGY_OPTIONS["Human"] is None


def test_strategy_options_random_maps_to_random_strategy() -> None:
    assert STRATEGY_OPTIONS["Computer (Random)"] is RandomStrategy


def test_strategy_options_blocker_maps_to_blocker_strategy() -> None:
    assert STRATEGY_OPTIONS["Computer (Blocker)"] is BlockerStrategy


def test_strategy_options_mirror_maps_to_mirror_strategy() -> None:
    assert STRATEGY_OPTIONS["Computer (Mirror)"] is MirrorStrategy


def test_strategy_options_minimax_maps_to_minimax_strategy() -> None:
    assert STRATEGY_OPTIONS["Computer (Minimax)"] is MinimaxStrategy


def test_strategy_options_has_exactly_five_entries() -> None:
    assert len(STRATEGY_OPTIONS) == 5
