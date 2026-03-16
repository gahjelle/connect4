"""Tests for auto-player strategies — pure core logic."""

from connect4.core.auto_players import (
    AutoPlayer,
    BlockerPlayer,
    MinimaxPlayer,
    PLAYER_TYPES,
    RandomPlayer,
    valid_columns,
)
from connect4.core.board import BoardState, COLUMNS, ROWS
from connect4.core.players import PLAYER_A, PLAYER_B


# ---------------------------------------------------------------------------
# valid_columns
# ---------------------------------------------------------------------------


def test_valid_columns_returns_all_on_empty_board() -> None:
    state = BoardState()
    assert valid_columns(state) == list(range(COLUMNS))


def test_valid_columns_excludes_full_column() -> None:
    state = BoardState()
    for _ in range(ROWS):
        result = state.drop(3)
        assert result is not None
        state = result
    # column 3 is now full
    assert 3 not in valid_columns(state)


def test_valid_columns_returns_empty_when_board_full() -> None:
    state = BoardState()
    for col in range(COLUMNS):
        for _ in range(ROWS):
            result = state.drop(col)
            assert result is not None
            state = result
    assert valid_columns(state) == []


def test_valid_columns_returns_list_of_ints() -> None:
    state = BoardState()
    result = valid_columns(state)
    assert isinstance(result, list)
    assert all(isinstance(c, int) for c in result)


# ---------------------------------------------------------------------------
# RandomPlayer
# ---------------------------------------------------------------------------


def test_random_player_default_name() -> None:
    assert RandomPlayer.default_name == "Computer (Random)"


def test_random_player_returns_valid_column() -> None:
    state = BoardState()
    player = RandomPlayer()
    col = player.choose_column(state)
    assert col in valid_columns(state)


def test_random_player_returns_int() -> None:
    state = BoardState()
    col = RandomPlayer().choose_column(state)
    assert isinstance(col, int)


def test_random_player_satisfies_auto_player_protocol() -> None:
    assert isinstance(RandomPlayer(), AutoPlayer)


def test_random_player_returns_valid_column_on_partial_board() -> None:
    state = BoardState()
    # fill column 0 completely
    for _ in range(ROWS):
        result = state.drop(0)
        assert result is not None
        state = result
    col = RandomPlayer().choose_column(state)
    assert col != 0
    assert col in valid_columns(state)


# ---------------------------------------------------------------------------
# BlockerPlayer
# ---------------------------------------------------------------------------


def test_blocker_player_default_name() -> None:
    assert BlockerPlayer.default_name == "Computer (Blocker)"


def test_blocker_player_satisfies_auto_player_protocol() -> None:
    assert isinstance(BlockerPlayer(), AutoPlayer)


def test_blocker_player_returns_valid_column() -> None:
    state = BoardState()
    col = BlockerPlayer().choose_column(state)
    assert col in valid_columns(state)


def test_blocker_blocks_horizontal_win() -> None:
    """Opponent (PLAYER_A) has 3 in a row horizontally — blocker must fill col 3."""
    state = BoardState()
    # Place PLAYER_A tokens at columns 0, 1, 2 (all land at row 5)
    # Use PLAYER_B tokens in between to keep current_player on PLAYER_B when we test
    state.grid[5, 0] = PLAYER_A
    state.grid[5, 1] = PLAYER_A
    state.grid[5, 2] = PLAYER_A
    # column 3 is empty — blocking it prevents a win for PLAYER_A
    state = BoardState.from_grid(state.grid, PLAYER_B, state.last_move)
    col = BlockerPlayer().choose_column(state)
    assert col == 3


def test_blocker_blocks_vertical_win() -> None:
    """Opponent (PLAYER_A) has 3 stacked in column 4 — blocker must play column 4."""
    state = BoardState()
    state.grid[5, 4] = PLAYER_A
    state.grid[4, 4] = PLAYER_A
    state.grid[3, 4] = PLAYER_A
    state = BoardState.from_grid(state.grid, PLAYER_B, state.last_move)
    col = BlockerPlayer().choose_column(state)
    assert col == 4


def test_blocker_falls_back_to_random_when_no_threat() -> None:
    state = BoardState()
    # No threat — just check result is valid
    col = BlockerPlayer().choose_column(state)
    assert col in valid_columns(state)


def test_blocker_does_not_mutate_state() -> None:
    """BlockerPlayer must not mutate the live BoardState."""
    state = BoardState()
    state.grid[5, 0] = PLAYER_A
    state.grid[5, 1] = PLAYER_A
    state.grid[5, 2] = PLAYER_A
    state = BoardState.from_grid(state.grid, PLAYER_B, state.last_move)
    grid_before = dict(state.grid)
    current_player_before = state.current_player
    BlockerPlayer().choose_column(state)
    assert state.grid == grid_before
    assert state.current_player == current_player_before


# ---------------------------------------------------------------------------
# PLAYER_TYPES registry
# ---------------------------------------------------------------------------


def test_player_types_contains_human() -> None:
    assert "Human" in PLAYER_TYPES


def test_player_types_contains_random() -> None:
    assert RandomPlayer.default_name in PLAYER_TYPES


def test_player_types_contains_blocker() -> None:
    assert BlockerPlayer.default_name in PLAYER_TYPES


def test_player_types_human_maps_to_none() -> None:
    assert PLAYER_TYPES["Human"] is None


def test_player_types_random_maps_to_random_player_class() -> None:
    assert PLAYER_TYPES[RandomPlayer.default_name] is RandomPlayer


def test_player_types_blocker_maps_to_blocker_player_class() -> None:
    assert PLAYER_TYPES[BlockerPlayer.default_name] is BlockerPlayer


def test_player_types_has_exactly_five_entries() -> None:
    assert len(PLAYER_TYPES) == 5


# ---------------------------------------------------------------------------
# MirrorPlayer
# ---------------------------------------------------------------------------


def test_mirror_player_mirrors_last_move_when_valid() -> None:
    """Opponent last played column 2 → mirror is column 4 (COLUMNS-1-2=4)."""
    from connect4.core.auto_players import MirrorPlayer

    state = BoardState.from_grid(BoardState().grid, PLAYER_A, 2)
    col = MirrorPlayer().choose_column(state)
    assert col == 4


def test_mirror_player_centre_mirrors_to_itself() -> None:
    """Centre column 3 mirrors to 3."""
    from connect4.core.auto_players import MirrorPlayer

    state = BoardState.from_grid(BoardState().grid, PLAYER_A, 3)
    col = MirrorPlayer().choose_column(state)
    assert col == 3


def test_mirror_player_falls_back_when_mirror_column_full() -> None:
    """Mirror column is full → fall back to any valid column."""
    from connect4.core.auto_players import MirrorPlayer

    state = BoardState()
    # Fill column 5
    for row in range(6):
        state.grid[row, 5] = state.current_player
    state = BoardState.from_grid(state.grid, state.current_player, 1)
    col = MirrorPlayer().choose_column(state)
    assert col in valid_columns(state)


def test_mirror_player_falls_back_when_no_prior_move() -> None:
    """last_move is None (first move) → fall back to any valid column."""
    from connect4.core.auto_players import MirrorPlayer

    state = BoardState()
    assert state.last_move is None
    col = MirrorPlayer().choose_column(state)
    assert col in valid_columns(state)


def test_mirror_player_default_name() -> None:
    from connect4.core.auto_players import MirrorPlayer

    assert MirrorPlayer.default_name == "Computer (Mirror)"


def test_mirror_player_satisfies_auto_player_protocol() -> None:
    from connect4.core.auto_players import MirrorPlayer

    assert isinstance(MirrorPlayer(), AutoPlayer)


# ---------------------------------------------------------------------------
# PLAYER_TYPES registry — MirrorPlayer entries
# ---------------------------------------------------------------------------


def test_player_types_contains_mirror() -> None:
    from connect4.core.auto_players import MirrorPlayer

    assert MirrorPlayer.default_name in PLAYER_TYPES


def test_player_types_mirror_maps_to_mirror_player_class() -> None:
    from connect4.core.auto_players import MirrorPlayer

    assert PLAYER_TYPES[MirrorPlayer.default_name] is MirrorPlayer


# ---------------------------------------------------------------------------
# MinimaxPlayer
# ---------------------------------------------------------------------------


def test_minimax_player_default_name() -> None:
    assert MinimaxPlayer.default_name == "Computer (Minimax)"


def test_minimax_player_satisfies_auto_player_protocol() -> None:
    assert isinstance(MinimaxPlayer(), AutoPlayer)


def test_minimax_player_returns_valid_column() -> None:
    state = BoardState()
    col = MinimaxPlayer().choose_column(state)
    assert col in valid_columns(state)


def test_minimax_player_returns_int() -> None:
    state = BoardState()
    col = MinimaxPlayer().choose_column(state)
    assert isinstance(col, int)


def test_minimax_player_wins_immediately() -> None:
    """MinimaxPlayer (PLAYER_B) has 3 in a row — must play the winning column."""
    state = BoardState()
    # Place PLAYER_B tokens at columns 0, 1, 2 at the bottom row
    state.grid[5, 0] = PLAYER_B
    state.grid[5, 1] = PLAYER_B
    state.grid[5, 2] = PLAYER_B
    state = BoardState.from_grid(state.grid, PLAYER_B, state.last_move)
    col = MinimaxPlayer().choose_column(state)
    assert col == 3


def test_minimax_player_blocks_horizontal_threat() -> None:
    """Opponent (PLAYER_A) has 3 in a row — MinimaxPlayer (PLAYER_B) must block."""
    state = BoardState()
    state.grid[5, 0] = PLAYER_A
    state.grid[5, 1] = PLAYER_A
    state.grid[5, 2] = PLAYER_A
    state = BoardState.from_grid(state.grid, PLAYER_B, state.last_move)
    col = MinimaxPlayer().choose_column(state)
    assert col == 3


def test_minimax_player_blocks_vertical_threat() -> None:
    """Opponent (PLAYER_A) has 3 stacked in column 4 — MinimaxPlayer must block."""
    state = BoardState()
    state.grid[5, 4] = PLAYER_A
    state.grid[4, 4] = PLAYER_A
    state.grid[3, 4] = PLAYER_A
    state = BoardState.from_grid(state.grid, PLAYER_B, state.last_move)
    col = MinimaxPlayer().choose_column(state)
    assert col == 4


def test_minimax_player_does_not_mutate_state() -> None:
    """MinimaxPlayer must not mutate the live BoardState."""
    state = BoardState()
    state.grid[5, 0] = PLAYER_A
    state.grid[5, 1] = PLAYER_A
    state.grid[5, 2] = PLAYER_A
    state = BoardState.from_grid(state.grid, PLAYER_B, state.last_move)
    grid_before = dict(state.grid)
    current_player_before = state.current_player
    last_move_before = state.last_move
    MinimaxPlayer().choose_column(state)
    assert state.grid == grid_before
    assert state.current_player == current_player_before
    assert state.last_move == last_move_before


# ---------------------------------------------------------------------------
# PLAYER_TYPES registry — MinimaxPlayer entries
# ---------------------------------------------------------------------------


def test_player_types_contains_minimax() -> None:
    assert MinimaxPlayer.default_name in PLAYER_TYPES


def test_player_types_minimax_maps_to_minimax_player_class() -> None:
    assert PLAYER_TYPES[MinimaxPlayer.default_name] is MinimaxPlayer
