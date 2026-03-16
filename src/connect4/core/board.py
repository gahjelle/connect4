"""Board state for Connect 4 — pure logic, no I/O."""

from __future__ import annotations

from dataclasses import dataclass, field

from connect4.core.players import PLAYER_A, PLAYER_B, Player

ROWS = 6
COLUMNS = 7

type CellPosition = tuple[int, int]
type Grid = dict[CellPosition, Player | None]


@dataclass(frozen=True)
class BoardState:
    """Immutable game board tracking cell ownership and the current player."""

    grid: Grid = field(
        default_factory=lambda: {
            (r, c): None for r in range(ROWS) for c in range(COLUMNS)
        }
    )
    current_player: Player = PLAYER_A
    last_move: int | None = None

    @classmethod
    def from_grid(
        cls, grid: Grid, current_player: Player, last_move: int | None
    ) -> BoardState:
        """Construct a BoardState with the given grid, player, and last move."""
        return cls(grid=grid, current_player=current_player, last_move=last_move)

    def drop(self, column: int) -> BoardState | None:
        """Drop the current player's token into *column* (0-based).

        Returns a new `BoardState` with the token placed at the lowest empty row
        and `current_player` advanced. Returns `None` if the column is full.
        """
        for row in range(ROWS - 1, -1, -1):
            if self.grid[row, column] is None:
                next_player = PLAYER_B if self.current_player == PLAYER_A else PLAYER_A
                return self.from_grid(
                    self.grid | {(row, column): self.current_player},
                    next_player,
                    column,
                )
        return None
