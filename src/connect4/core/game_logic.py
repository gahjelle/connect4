"""Game-outcome logic for Connect 4 — pure logic, no I/O."""

from connect4.core.board import COLUMNS, ROWS, Grid
from connect4.core.players import Player

_DIRECTIONS: list[tuple[int, int]] = [
    (0, 1),  # horizontal →
    (1, 0),  # vertical ↓
    (1, 1),  # diagonal ↘
    (-1, 1),  # diagonal ↗
]


def check_winner(grid: Grid, player: Player) -> bool:
    """Return ``True`` if *player* has four consecutive tokens on *grid*."""
    for row in range(ROWS):
        for col in range(COLUMNS):
            if grid[row][col] != player:
                continue
            for dr, dc in _DIRECTIONS:
                if _run_of_four(grid, player, row, col, dr, dc):
                    return True
    return False


def _run_of_four(
    grid: Grid,
    player: Player,
    row: int,
    col: int,
    dr: int,
    dc: int,
) -> bool:
    """Return True if there are four consecutive *player* tokens starting at (row, col) in direction (dr, dc)."""
    for step in range(1, 4):
        r = row + dr * step
        c = col + dc * step
        if r < 0 or r >= ROWS or c < 0 or c >= COLUMNS:
            return False
        if grid[r][c] != player:
            return False
    return True


def is_draw(grid: Grid) -> bool:
    """Return ``True`` if every cell in *grid* is occupied (a drawn game)."""
    return all(cell is not None for row in grid for cell in row)
