"""Tests for the Side core identity."""

from enum import Enum

from connect4.core.side import Side


def test_side_is_an_enum() -> None:
    assert issubclass(Side, Enum)


def test_side_has_exactly_two_members() -> None:
    assert set(Side) == {Side.A, Side.B}


def test_sides_are_distinct() -> None:
    assert Side.A is not Side.B


def test_side_carries_no_display_text() -> None:
    """Side is a pure identity — no participant display name lives on it."""
    assert not hasattr(Side.A, "display_name")
