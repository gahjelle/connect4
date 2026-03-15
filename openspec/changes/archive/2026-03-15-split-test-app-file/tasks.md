## 1. Create new test modules

- [x] 1.1 Create `tests/test_widgets.py` with `BoardCell` unit tests, `ColumnLabels` tests, and CSS assertions (move from `test_app.py`: `test_no_inline_default_css_on_app_classes`, `test_board_cell_renders_black_large_circle`, `test_css_file_has_wide_board_cell`, `test_css_file_uses_red_and_lightblue_for_players`, `test_css_file_centers_screen_content`, `test_board_cell_is_empty_by_default`, `test_board_cell_with_player_a_has_player_a_css_class`, `test_board_cell_with_player_b_has_player_b_css_class`, `test_board_cell_with_no_owner_has_no_player_css_class`, `test_column_labels_widget_exists_in_app`, `test_column_labels_has_seven_labels_numbered_1_to_7`, `test_board_has_42_cells`)
- [x] 1.2 Create `tests/test_game_flow.py` with name-entry, move handling, status-bar, and new-game tests (move: `test_confirm_button_click_dismisses_name_entry_screen`, `test_press_1_places_token_in_column_0_bottom_row`, `test_status_bar_shows_player_a_initially`, `test_status_bar_updates_after_valid_move`, `test_new_game_resets_all_cells_to_empty`, `test_new_game_resets_status_bar_to_first_player`, `test_new_game_after_win_allows_further_play`, `test_name_entry_screen_has_two_select_widgets`, `test_name_entry_selects_default_to_human`, `test_selecting_auto_player_type_fills_default_name`, `test_custom_name_preserved_when_type_changes`)
- [x] 1.3 Create `tests/test_win_draw.py` with win/draw detection and post-game key blocking tests, plus the `_draw_grid` helper (move: `_draw_grid`, `test_status_bar_shows_winner_after_winning_move`, `test_column_keys_ignored_after_win`, `test_status_bar_winner_does_not_change_after_further_key_presses`, `test_status_bar_shows_draw_after_full_board`, `test_column_keys_ignored_after_draw`)
- [x] 1.4 Create `tests/test_tui_auto_players.py` with auto-player triggering and timing tests (note: `tests/test_auto_players.py` already existed for core logic; TUI tests placed in new file to avoid collision)
- [x] 1.5 Create `tests/test_snapshots.py` with all snapshot tests, importing `_draw_grid` from `test_win_draw` (move: `test_name_entry_screen_snapshot`, `test_app_snapshot`, `test_app_winner_snapshot`, `test_app_draw_snapshot`)

## 2. Remove original file

- [x] 2.1 Delete `tests/test_app.py`

## 3. Verify

- [x] 3.1 Run `uv run pytest` and confirm all tests pass with zero failures

## 4. Code Quality

- [x] 4.1 Run `uv run ruff check tests/` and fix any issues
- [x] 4.2 Run `uv run ruff format tests/` and apply formatting
- [x] 4.3 Run `uv run ty check` and resolve any type errors
