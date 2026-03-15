# Test Organisation

## Purpose

Define how the test suite is structured across sub-directories that mirror the source tree, with focused modules for each concern.

## Requirements

### Requirement: Test suite is split into focused modules mirroring the source tree
The test suite SHALL be organised into sub-directories that mirror the `src/connect4/` layout: `tests/core/` for pure-logic unit tests and `tests/app/` for TUI shell tests. Each directory SHALL contain an `__init__.py` so pytest discovers them reliably. No test files SHALL remain at the top-level `tests/` directory (except `__init__.py`).

#### Scenario: Core test directory exists
- **WHEN** the repository is checked out
- **THEN** `tests/core/` SHALL exist and contain an `__init__.py`

#### Scenario: App test directory exists
- **WHEN** the repository is checked out
- **THEN** `tests/app/` SHALL exist and contain an `__init__.py`

#### Scenario: No stray test files at tests/ root
- **WHEN** the repository is checked out
- **THEN** no `test_*.py` files SHALL exist directly under `tests/` (only `__init__.py`)

### Requirement: Core unit tests live under tests/core/
Tests for pure-logic modules (`board`, `players`, `game_logic`, `auto_players`) SHALL reside in `tests/core/`.

#### Scenario: Board tests file exists
- **WHEN** the repository is checked out
- **THEN** `tests/core/test_board.py` SHALL exist

#### Scenario: Players tests file exists
- **WHEN** the repository is checked out
- **THEN** `tests/core/test_players.py` SHALL exist

#### Scenario: Game logic tests file exists
- **WHEN** the repository is checked out
- **THEN** `tests/core/test_game_logic.py` SHALL exist, containing tests for both `check_winner` and `is_draw`

#### Scenario: Auto-players tests file exists
- **WHEN** the repository is checked out
- **THEN** `tests/core/test_auto_players.py` SHALL exist

### Requirement: TUI shell tests live under tests/app/
Tests for the Textual TUI shell (widgets, game flow, win/draw TUI, auto-player TUI behaviour, snapshots) SHALL reside in `tests/app/`.

#### Scenario: Widgets file exists under app
- **WHEN** the repository is checked out
- **THEN** `tests/app/test_widgets.py` SHALL exist and contain tests for `BoardCell`, `ColumnLabels`, and CSS assertions

#### Scenario: Game flow file exists under app
- **WHEN** the repository is checked out
- **THEN** `tests/app/test_game_flow.py` SHALL exist and contain tests for name-entry, move handling, status-bar updates, and new-game resets

#### Scenario: Win and draw TUI file exists under app
- **WHEN** the repository is checked out
- **THEN** `tests/app/test_win_draw.py` SHALL exist and contain tests for win detection, draw detection, and post-game key blocking

#### Scenario: Auto-players TUI file exists under app
- **WHEN** the repository is checked out
- **THEN** `tests/app/test_tui_auto_players.py` SHALL exist and contain tests for auto-player triggering, timing, and computer-vs-computer

#### Scenario: Snapshots file exists under app
- **WHEN** the repository is checked out
- **THEN** `tests/app/test_snapshots.py` SHALL exist and contain all snapshot tests

#### Scenario: Snapshot files are co-located with test_snapshots.py
- **WHEN** the repository is checked out
- **THEN** snapshot SVG files SHALL reside under `tests/app/__snapshots__/`
