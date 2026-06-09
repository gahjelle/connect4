"""Board state for Connect 4 — pure logic, no I/O."""

from __future__ import annotations

from dataclasses import dataclass, field

from connect4.core.side import Side

ROWS = 6
COLUMNS = 7

type CellPosition = tuple[int, int]
type Grid = dict[CellPosition, Side | None]


@dataclass(frozen=True)
class BoardState:
    """Immutable game board tracking cell ownership and the current Side."""

    grid: Grid = field(
        default_factory=lambda: {
            (r, c): None for r in range(ROWS) for c in range(COLUMNS)
        }
    )
    current_side: Side = Side.A
    last_column: int | None = None

    @classmethod
    def from_grid(
        cls, grid: Grid, current_side: Side, last_column: int | None
    ) -> BoardState:
        """Construct a BoardState with the given grid, Side, and last column."""
        return cls(grid=grid, current_side=current_side, last_column=last_column)

    def drop(self, column: int) -> BoardState | None:
        """Drop the current Side's token into *column* (0-based).

        Returns a new `BoardState` with the token placed at the lowest empty row
        and `current_side` advanced. Returns `None` if the column is full.
        """
        for row in range(ROWS - 1, -1, -1):
            if self.grid[row, column] is None:
                next_side = Side.B if self.current_side == Side.A else Side.A
                return self.from_grid(
                    self.grid | {(row, column): self.current_side},
                    next_side,
                    column,
                )
        return None
