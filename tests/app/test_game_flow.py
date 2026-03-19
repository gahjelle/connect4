"""Tests for Connect 4 TUI game flow: name entry, moves, status bar, new game."""

from textual.widgets import Input, Label, Select

from connect4.app import BoardCell, Connect4App
from connect4.core.auto_players import RandomPlayer


async def test_confirm_button_click_dismisses_name_entry_screen() -> None:
    app = Connect4App()
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.click("#confirm-btn")
        await pilot.press("1")
        label = app.query_one("#status-bar", Label)
        assert "Player B" in str(label.content)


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


async def test_new_game_resets_all_cells_to_empty() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("1")
        await pilot.press("n")
        cells = list(app.query(BoardCell))
        assert all(c.owner is None for c in cells)


async def test_new_game_resets_status_bar_to_alternate_start_player() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.press("1")
        await pilot.press("n")  # game_count=1 → Player B starts
        label = app.query_one("#status-bar", Label)
        assert "Player B" in str(label.content)


async def test_new_game_after_win_allows_further_play() -> None:
    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        for key in ("1", "5", "2", "5", "3", "5", "4"):
            await pilot.press(key)
        await pilot.press("n")  # game_count=1 → Player B starts
        await pilot.press("1")  # Player B drops → Player A's turn
        label = app.query_one("#status-bar", Label)
        assert "Player A" in str(label.content)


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


async def test_drop_into_full_column_does_not_change_board() -> None:
    """Dropping into a full column is silently ignored — board state unchanged."""
    from connect4.core.players import PLAYER_A, PLAYER_B

    app = Connect4App()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        # Fill column 0 directly in state (alternating players — no 4-in-a-row)
        for row, player in enumerate(
            [PLAYER_A, PLAYER_B, PLAYER_A, PLAYER_B, PLAYER_A, PLAYER_B]
        ):
            app.state.grid[row, 0] = player
        # Take snapshot; drop into the full column; board must be unchanged
        cells_before = [cell.owner for cell in app.query(BoardCell)]
        await pilot.press("1")
        cells_after = [cell.owner for cell in app.query(BoardCell)]
        assert cells_before == cells_after
