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
        "Computer (Minimax Easy)",
        "Computer (Minimax Medium)",
        "Computer (Minimax Hard)",
        "Computer (Minimax Expert)",
    }


def test_strategy_options_human_maps_to_none() -> None:
    assert STRATEGY_OPTIONS["Human"] is None


def test_strategy_options_random_maps_to_random_strategy() -> None:
    factory = STRATEGY_OPTIONS["Computer (Random)"]
    assert factory is not None
    assert isinstance(factory(), RandomStrategy)


def test_strategy_options_blocker_maps_to_blocker_strategy() -> None:
    factory = STRATEGY_OPTIONS["Computer (Blocker)"]
    assert factory is not None
    assert isinstance(factory(), BlockerStrategy)


def test_strategy_options_mirror_maps_to_mirror_strategy() -> None:
    factory = STRATEGY_OPTIONS["Computer (Mirror)"]
    assert factory is not None
    assert isinstance(factory(), MirrorStrategy)


def test_strategy_options_does_not_contain_plain_minimax() -> None:
    assert "Computer (Minimax)" not in STRATEGY_OPTIONS


def test_strategy_options_has_exactly_eight_entries() -> None:
    assert len(STRATEGY_OPTIONS) == 8


def test_minimax_easy_returns_minimax_strategy() -> None:
    factory = STRATEGY_OPTIONS["Computer (Minimax Easy)"]
    assert factory is not None
    assert isinstance(factory(), MinimaxStrategy)


def test_minimax_medium_returns_minimax_strategy() -> None:
    factory = STRATEGY_OPTIONS["Computer (Minimax Medium)"]
    assert factory is not None
    assert isinstance(factory(), MinimaxStrategy)


def test_minimax_hard_returns_minimax_strategy() -> None:
    factory = STRATEGY_OPTIONS["Computer (Minimax Hard)"]
    assert factory is not None
    assert isinstance(factory(), MinimaxStrategy)


def test_minimax_expert_returns_minimax_strategy() -> None:
    factory = STRATEGY_OPTIONS["Computer (Minimax Expert)"]
    assert factory is not None
    assert isinstance(factory(), MinimaxStrategy)


def test_minimax_easy_depth_is_1() -> None:
    factory = STRATEGY_OPTIONS["Computer (Minimax Easy)"]
    assert factory is not None
    assert factory()._depth == 1  # type: ignore[attr-defined]


def test_minimax_medium_depth_is_3() -> None:
    factory = STRATEGY_OPTIONS["Computer (Minimax Medium)"]
    assert factory is not None
    assert factory()._depth == 3  # type: ignore[attr-defined]


def test_minimax_hard_depth_is_5() -> None:
    factory = STRATEGY_OPTIONS["Computer (Minimax Hard)"]
    assert factory is not None
    assert factory()._depth == 5  # type: ignore[attr-defined]


def test_minimax_expert_depth_is_7() -> None:
    factory = STRATEGY_OPTIONS["Computer (Minimax Expert)"]
    assert factory is not None
    assert factory()._depth == 7  # type: ignore[attr-defined]
