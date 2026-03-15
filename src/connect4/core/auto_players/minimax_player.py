"""Minimax auto-player for Connect 4 with alpha-beta pruning."""

from connect4.core.auto_players.protocol import opponent
from connect4.core.board import BoardState, COLUMNS, Grid, ROWS
from connect4.core.game_logic import check_winner, is_draw
from connect4.core.players import Player

# Search depth — 5 half-moves ahead balances strength vs. response time
_DEPTH = 5

# Heuristic window scores
_WIN_SCORE = 6_000  # exceeds max heuristic score (69 windows × 80 = 5 520 after negation)
_THREE_OPEN = 50
_TWO_OPEN = 10
_THREE_OPP = -80

# Centre-column positional bonus
_CENTRE_COL = COLUMNS // 2
_CENTRE_BONUS = 3

# Centre-outward column order for better alpha-beta pruning
_COLUMN_ORDER = sorted(range(COLUMNS), key=lambda c: abs(c - _CENTRE_COL))

# Sentinel used as ±infinity for alpha-beta initialisation; larger than any reachable score
_INF = _WIN_SCORE + _DEPTH + 1


def _drop_copy(grid: Grid, player: Player, column: int) -> Grid:
    """Return a deep copy of *grid* with *player*'s token dropped into *column*."""
    copy = [row[:] for row in grid]
    for row in range(ROWS - 1, -1, -1):
        if copy[row][column] is None:
            copy[row][column] = player
            break
    return copy


def _score_window(window: list[Player | None], player: Player) -> int:
    """Score a 4-cell window from *player*'s perspective."""
    opp = opponent(player)
    own = window.count(player)
    opp_count = window.count(opp)
    empty = window.count(None)

    if own == 3 and empty == 1:
        return _THREE_OPEN
    if own == 2 and empty == 2:
        return _TWO_OPEN
    if opp_count == 3 and empty == 1:
        return _THREE_OPP
    return 0


def _evaluate(grid: Grid, player: Player) -> int:
    """Heuristic board score for *player* on *grid*."""
    score = 0

    # Centre-column positional bonus
    for row in range(ROWS):
        if grid[row][_CENTRE_COL] == player:
            score += _CENTRE_BONUS

    # Horizontal windows
    for row in range(ROWS):
        for col in range(COLUMNS - 3):
            window = [grid[row][col + i] for i in range(4)]
            score += _score_window(window, player)

    # Vertical windows
    for col in range(COLUMNS):
        for row in range(ROWS - 3):
            window = [grid[row + i][col] for i in range(4)]
            score += _score_window(window, player)

    # Diagonal ↘
    for row in range(ROWS - 3):
        for col in range(COLUMNS - 3):
            window = [grid[row + i][col + i] for i in range(4)]
            score += _score_window(window, player)

    # Diagonal ↗
    for row in range(3, ROWS):
        for col in range(COLUMNS - 3):
            window = [grid[row - i][col + i] for i in range(4)]
            score += _score_window(window, player)

    return score


def _minimax(grid: Grid, current: Player, depth: int, alpha: int, beta: int) -> int:
    """Return the value of *grid* for *current* using negamax with alpha-beta pruning.

    Scores are always from *current*'s perspective; callers negate the result.
    *depth* counts down to 0; larger values mean a terminal was found sooner.
    """
    opp = opponent(current)
    if check_winner(grid, opp):
        return -_WIN_SCORE - depth  # opponent just won — prefer delaying losses
    if is_draw(grid) or depth == 0:
        return _evaluate(grid, current)

    best = -_INF
    for col in [c for c in _COLUMN_ORDER if grid[0][c] is None]:
        child = _drop_copy(grid, current, col)
        val = -_minimax(child, opp, depth - 1, -beta, -alpha)
        best = max(best, val)
        alpha = max(alpha, val)
        if alpha >= beta:
            break
    return best


class MinimaxPlayer:
    """Computer player using minimax search with alpha-beta pruning.

    Searches *_DEPTH* half-moves ahead, evaluating positions with a window-based
    heuristic. Columns are explored centre-outward to maximise alpha-beta pruning.
    """

    default_name: str = "Computer (Minimax)"

    def choose_column(self, state: BoardState) -> int:
        """Return the best column according to depth-limited minimax search."""
        me = state.current_player
        opp = opponent(me)
        valid = [c for c in _COLUMN_ORDER if state.grid[0][c] is None]
        best_col = valid[0]
        best_score = -_INF

        for col in valid:
            child = _drop_copy(state.grid, me, col)
            score = -_minimax(child, opp, _DEPTH - 1, -_INF, _INF)
            if score > best_score:
                best_score = score
                best_col = col

        return best_col
