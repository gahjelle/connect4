"""Game-outcome logic for Connect 4 — pure logic, no I/O."""

from connect4.core.board import COLUMNS, ROWS, CellPosition, Grid
from connect4.core.players import Player

# horizontal →, vertical ↓, diagonal ↘, diagonal ↗
_DIRECTIONS = [(0, 1), (1, 0), (1, 1), (-1, 1)]


def check_winner(grid: Grid, player: Player) -> list[CellPosition] | None:
    """Return the four winning cell positions if *player* has four in a row, else ``None``."""
    for row in range(ROWS):
        for col in range(COLUMNS):
            if grid[row, col] != player:
                continue
            for dr, dc in _DIRECTIONS:
                cells = _run_of_four(grid, player, row, col, dr, dc)
                if cells is not None:
                    return cells
    return None


def _run_of_four(
    grid: Grid, player: Player, row: int, col: int, dr: int, dc: int
) -> list[CellPosition] | None:
    """Return the four cell positions if there are four consecutive *player* tokens starting at (row, col) in direction (dr, dc), else None."""
    cells: list[CellPosition] = [(row, col)]
    for step in range(1, 4):
        r = row + dr * step
        c = col + dc * step
        if r < 0 or r >= ROWS or c < 0 or c >= COLUMNS:
            return None
        if grid[r, c] != player:
            return None
        cells.append((r, c))
    return cells


def is_draw(grid: Grid) -> bool:
    """Return True if every cell in *grid* is occupied (a drawn game)."""
    return all(cell is not None for cell in grid.values())
