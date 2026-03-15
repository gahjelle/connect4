"""Draw detection for Connect 4 — pure logic, no I/O."""

from connect4.core.players import Player


def is_draw(grid: list[list[Player | None]]) -> bool:
    """Return ``True`` if every cell in *grid* is occupied (a drawn game)."""
    return all(cell is not None for row in grid for cell in row)
