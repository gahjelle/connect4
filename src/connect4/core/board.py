"""Board state for Connect 4 — pure logic, no I/O."""

from dataclasses import dataclass, field

from connect4.core.players import PLAYER_A, PLAYER_B, Player

ROWS = 6
COLUMNS = 7

type CellPosition = tuple[int, int]
type Grid = dict[CellPosition, Player | None]


@dataclass
class BoardState:
    """Mutable game board tracking cell ownership and the current player."""

    grid: Grid = field(
        default_factory=lambda: {(r, c): None for r in range(ROWS) for c in range(COLUMNS)}
    )
    current_player: Player = PLAYER_A
    last_move: int | None = None

    def drop(self, column: int) -> bool:
        """Drop the current player's token into *column* (0-based).

        The token falls to the lowest empty row. Returns `True` on success
        and switches `current_player`. Returns `False` if the column is
        full; state is left unchanged.
        """
        for row in range(ROWS - 1, -1, -1):
            if self.grid[row, column] is None:
                self.grid[row, column] = self.current_player
                self.current_player = (
                    PLAYER_B if self.current_player == PLAYER_A else PLAYER_A
                )
                self.last_move = column
                return True
        return False
