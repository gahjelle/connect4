"""Game-outcome logic for Connect 4 — pure logic, no I/O."""

from connect4.core.players import Player

_DIRECTIONS: list[tuple[int, int]] = [
    (0, 1),  # horizontal →
    (1, 0),  # vertical ↓
    (1, 1),  # diagonal ↘
    (-1, 1),  # diagonal ↗
]


def check_winner(grid: list[list[Player | None]], player: Player) -> bool:
    """Return ``True`` if *player* has four consecutive tokens on *grid*."""
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] != player:
                continue
            for dr, dc in _DIRECTIONS:
                if _run_of_four(grid, player, row, col, dr, dc, rows, cols):
                    return True
    return False


def _run_of_four(
    grid: list[list[Player | None]],
    player: Player,
    row: int,
    col: int,
    dr: int,
    dc: int,
    rows: int,
    cols: int,
) -> bool:
    """Return True if there are four consecutive *player* tokens starting at (row, col) in direction (dr, dc)."""
    for step in range(1, 4):
        r = row + dr * step
        c = col + dc * step
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return False
        if grid[r][c] != player:
            return False
    return True


def is_draw(grid: list[list[Player | None]]) -> bool:
    """Return ``True`` if every cell in *grid* is occupied (a drawn game)."""
    return all(cell is not None for row in grid for cell in row)
