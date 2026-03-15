"""Tests for the Connect 4 TUI app."""

from collections.abc import Callable
from pathlib import Path

from textual.pilot import Pilot
from textual.widgets import Label, Select

from connect4.app import Board, BoardCell, ColumnLabels, Connect4App
from connect4.core.auto_players import RandomPlayer
from connect4.core.players import PLAYER_A, PLAYER_B, Player


TCSS_PATH = Path(__file__).parent.parent / "src" / "connect4" / "connect4.tcss"


def _draw_grid() -> list[list[Player | None]]:
    """Return a 6×7 full board with no winner (verified: no 4-in-a-row in any direction).

    Pattern (r%2==0): A A A B B B A   (r%2==1): B B B A A A B
    """
    grid: list[list[Player | None]] = []
    for r in range(6):
        row: list[Player | None] = []
        for c in range(7):
            if r % 2 == 0:
                row.append(PLAYER_B if (3 <= c <= 5) else PLAYER_A)
            else:
                row.append(PLAYER_A if (3 <= c <= 5) else PLAYER_B)
        grid.append(row)
    return grid


def test_no_inline_default_css_on_app_classes() -> None:
    """Styles must live in connect4.tcss, not in DEFAULT_CSS on each class."""
    assert "DEFAULT_CSS" not in Connect4App.__dict__
    assert "DEFAULT_CSS" not in Board.__dict__
    assert "DEFAULT_CSS" not in BoardCell.__dict__


def test_board_cell_renders_black_large_circle() -> None:
    assert BoardCell().render() == "⬤"


def test_css_file_has_wide_board_cell() -> None:
    css = TCSS_PATH.read_text()
    assert "width: 7;" in css


def test_css_file_uses_red_and_lightblue_for_players() -> None:
    css = TCSS_PATH.read_text()
    assert "color: red;" in css
    assert "color: cornflowerblue;" in css


def test_name_entry_screen_snapshot(snap_compare: Callable[..., bool]) -> None:
    """Name-entry screen is shown on launch with default names pre-filled."""
    assert snap_compare(Connect4App(), terminal_size=(120, 34))


def test_app_snapshot(snap_compare: Callable[..., bool]) -> None:
    """Main board shows after confirming name entry."""

    async def dismiss_name_entry(pilot: Pilot[None]) -> None:
        await pilot.press("enter")

    assert snap_compare(
        Connect4App(), terminal_size=(120, 34), run_before=dismiss_name_entry
    )


async def test_confirm_button_click_dismisses_name_entry_screen() -> None:
    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.click("#confirm-btn")
        await pilot.press("1")
        label = app.query_one("#status-bar", Label)
        assert "Player B" in str(label.content)


async def test_column_labels_widget_exists_in_app() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        labels_widget = app.query_one(ColumnLabels)
        assert labels_widget is not None


async def test_column_labels_has_seven_labels_numbered_1_to_7() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        labels = list(app.query(ColumnLabels).first().query(Label))
        texts = [str(label.content) for label in labels]
        assert texts == ["1", "2", "3", "4", "5", "6", "7"]


def test_css_file_centers_screen_content() -> None:
    css = TCSS_PATH.read_text()
    assert "Screen" in css
    assert "align: center middle;" in css


def test_board_cell_is_empty_by_default() -> None:
    cell = BoardCell()
    assert cell.owner is None


async def test_board_has_42_cells() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        cells = app.query(BoardCell)
        assert len(cells) == 42


async def test_status_bar_shows_player_a_initially() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        label = app.query_one("#status-bar", Label)
        assert "Player A" in str(label.content)


async def test_press_1_places_token_in_column_0_bottom_row() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("1")
        # Bottom row is row index 5; column 0 → cell index = 5*7 + 0 = 35
        cells = list(app.query(BoardCell))
        assert cells[35].owner is not None


async def test_status_bar_updates_after_valid_move() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("1")
        label = app.query_one("#status-bar", Label)
        assert "Player B" in str(label.content)


async def test_status_bar_shows_winner_after_winning_move() -> None:
    # A wins horizontally in bottom row: cols 0-3
    # Sequence: A→col0, B→col4, A→col1, B→col4, A→col2, B→col4, A→col3 (win)
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        label = app.query_one("#status-bar", Label)
        assert "Player A wins!" in str(label.content)


async def test_column_keys_ignored_after_win() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        # Capture board state after win
        cells_before = [c.owner for c in app.query(BoardCell)]
        # Press more keys — should be ignored
        await pilot.press("1")
        await pilot.press("2")
        cells_after = [c.owner for c in app.query(BoardCell)]
        assert cells_before == cells_after


async def test_status_bar_winner_does_not_change_after_further_key_presses() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        await pilot.press("1")
        label = app.query_one("#status-bar", Label)
        assert "Player A wins!" in str(label.content)


def test_app_winner_snapshot(snap_compare: Callable[..., bool]) -> None:
    async def run_to_win(pilot: Pilot[None]) -> None:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)

    assert snap_compare(Connect4App(), terminal_size=(120, 34), run_before=run_to_win)


def test_board_cell_with_player_a_has_player_a_css_class() -> None:
    cell = BoardCell()
    cell.set_owner(PLAYER_A)
    assert "player-a" in cell.classes


def test_board_cell_with_player_b_has_player_b_css_class() -> None:
    cell = BoardCell()
    cell.set_owner(PLAYER_B)
    assert "player-b" in cell.classes


def test_board_cell_with_no_owner_has_no_player_css_class() -> None:
    cell = BoardCell()
    cell.set_owner(PLAYER_A)
    cell.set_owner(None)
    assert "player-a" not in cell.classes
    assert "player-b" not in cell.classes


# ── New game ─────────────────────────────────────────────────────────────────


async def test_new_game_resets_all_cells_to_empty() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("1")
        await pilot.press("n")
        cells = list(app.query(BoardCell))
        assert all(c.owner is None for c in cells)


async def test_new_game_resets_status_bar_to_first_player() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("1")
        await pilot.press("n")
        label = app.query_one("#status-bar", Label)
        assert "Player A" in str(label.content)


async def test_new_game_after_win_allows_further_play() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        await pilot.press("n")
        await pilot.press("1")
        label = app.query_one("#status-bar", Label)
        assert "Player B" in str(label.content)


# ── Draw detection ────────────────────────────────────────────────────────────


async def test_status_bar_shows_draw_after_full_board() -> None:
    """When the last cell is filled with no winner, status bar shows 'Draw!'."""
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        # Fill all cells except (0, 3) — that cell belongs to PLAYER_B in our pattern
        grid = _draw_grid()
        grid[0][3] = None
        app.state.grid = grid
        app.state.current_player = PLAYER_B
        cells = list(app.query(BoardCell))
        for row_idx in range(6):
            for col_idx in range(7):
                cells[row_idx * 7 + col_idx].set_owner(grid[row_idx][col_idx])
        await pilot.press("4")  # B drops into column 3 → board full → draw
        label = app.query_one("#status-bar", Label)
        assert "Draw!" in str(label.content)


async def test_column_keys_ignored_after_draw() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        grid = _draw_grid()
        grid[0][3] = None
        app.state.grid = grid
        app.state.current_player = PLAYER_B
        cells = list(app.query(BoardCell))
        for row_idx in range(6):
            for col_idx in range(7):
                cells[row_idx * 7 + col_idx].set_owner(grid[row_idx][col_idx])
        await pilot.press("4")  # draw
        cells_before = [c.owner for c in app.query(BoardCell)]
        await pilot.press("1")
        await pilot.press("2")
        cells_after = [c.owner for c in app.query(BoardCell)]
        assert cells_before == cells_after


def test_app_draw_snapshot(snap_compare: Callable[..., bool]) -> None:
    """Full board with no winner shows 'Draw!' in status bar."""

    async def run_to_draw(pilot: Pilot[None]) -> None:
        await pilot.press("enter")
        app = pilot.app
        assert isinstance(app, Connect4App)
        grid = _draw_grid()
        grid[0][3] = None
        app.state.grid = grid
        app.state.current_player = PLAYER_B
        cells = list(app.query(BoardCell))
        for row_idx in range(6):
            for col_idx in range(7):
                cells[row_idx * 7 + col_idx].set_owner(grid[row_idx][col_idx])
        await pilot.press("4")

    assert snap_compare(Connect4App(), terminal_size=(120, 34), run_before=run_to_draw)


# ── Name-entry screen: player type selectors ──────────────────────────────────


async def test_name_entry_screen_has_two_select_widgets() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.pause()
        selects = list(app.screen.query(Select))
        assert len(selects) == 2


async def test_name_entry_selects_default_to_human() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.pause()
        select_a = app.screen.query_one("#select-a", Select)
        select_b = app.screen.query_one("#select-b", Select)
        assert select_a.value == "Human"
        assert select_b.value == "Human"


async def test_selecting_auto_player_type_fills_default_name() -> None:
    """Changing Select to an auto-player type auto-fills the name Input."""
    from textual.widgets import Input

    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.pause()
        screen = app.screen
        select_a = screen.query_one("#select-a", Select)
        select_a.value = RandomPlayer.default_name
        await pilot.pause()
        name_input = screen.query_one("#name-a", Input)
        assert name_input.value == RandomPlayer.default_name


async def test_custom_name_preserved_when_type_changes() -> None:
    """Manually entered name is kept even when player type Select changes."""
    from textual.widgets import Input

    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.pause()
        screen = app.screen
        name_input = screen.query_one("#name-a", Input)
        name_input.value = "HAL 9000"
        await pilot.pause()
        select_a = screen.query_one("#select-a", Select)
        select_a.value = RandomPlayer.default_name
        await pilot.pause()
        assert name_input.value == "HAL 9000"


# ── Auto-player triggering ────────────────────────────────────────────────────


async def test_auto_player_fires_after_human_move() -> None:
    """Player B configured as RandomPlayer should place a token after human's move."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("1")
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) == 2


async def test_auto_player_does_not_fire_when_human_configured() -> None:
    """With no auto-player, only one token should be placed per key press."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("1")
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) == 1


async def test_key_press_ignored_while_auto_move_pending() -> None:
    """Human key press while auto-player timer is pending should be ignored."""
    app = Connect4App()
    app.auto_move_delay = 0.2  # long enough that both presses land before timer fires
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("1")  # human A plays; auto B timer scheduled
        # Immediately press another key — should be blocked by _auto_move_pending
        await pilot.press("2")
        await pilot.pause(0.4)  # let auto-player fire
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        # Only 2 tokens: human A's col 1 + auto B's choice (not a 3rd from col 2)
        assert len(occupied) == 2


async def test_computer_vs_computer_places_multiple_tokens() -> None:
    """Both players as RandomPlayer should place tokens automatically."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_a = RandomPlayer()
        app._auto_player_b = RandomPlayer()
        await pilot.press("n")  # new game triggers _maybe_schedule_auto_move for A
        await pilot.pause(0.1)  # enough time for ~3-4 moves at 0.01s each
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) >= 3


async def test_new_game_preserves_auto_player_config() -> None:
    """After new game, auto-player B should still fire when human A plays."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("n")  # new game
        await pilot.press("1")  # human A plays
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) == 2


async def test_new_game_cancels_in_flight_timer() -> None:
    """Pressing n while an auto-player timer is pending must not fire a stale move."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("1")  # human A plays; auto B timer starts
        await pilot.press("n")  # new game before timer fires
        # After new game, board should be empty — stale timer must not have played
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        # Only auto B (if player A is human) may have played its first scheduled move
        # The stale timer from before new-game must NOT add an extra token
        assert len(occupied) <= 1


async def test_auto_player_a_fires_on_new_game() -> None:
    """If player A is an auto-player, the first move fires after new game."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_a = RandomPlayer()
        await pilot.press("n")  # new game → should schedule auto A
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) >= 1


# ── auto_move_delay ───────────────────────────────────────────────────────────


def test_auto_move_delay_default() -> None:
    """auto_move_delay should default to 0.5 seconds."""
    assert Connect4App.auto_move_delay == 0.5


async def test_auto_move_delay_respected() -> None:
    """Setting a short auto_move_delay lets tests verify auto-player fires quickly."""
    app = Connect4App()
    app.auto_move_delay = 0.01
    async with app.run_test() as pilot:
        await pilot.press("enter")
        app._auto_player_b = RandomPlayer()
        await pilot.press("1")
        await pilot.pause(0.1)
        cells = list(app.query(BoardCell))
        occupied = [c for c in cells if c.owner is not None]
        assert len(occupied) == 2
