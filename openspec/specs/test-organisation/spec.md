# Spec: Test Organisation

## Purpose

Define how the TUI shell test suite is structured across multiple focused modules, each covering a single concern.

## Requirements

### Requirement: Test suite is split into focused modules
The test suite for the TUI shell SHALL be organised into multiple files, each covering a single concern, rather than a single monolithic file.

#### Scenario: Widgets file exists
- **WHEN** the repository is checked out
- **THEN** `tests/test_widgets.py` SHALL exist and contain tests for `BoardCell`, `ColumnLabels`, and CSS assertions

#### Scenario: Game flow file exists
- **WHEN** the repository is checked out
- **THEN** `tests/test_game_flow.py` SHALL exist and contain tests for name-entry, move handling, status-bar updates, and new-game resets

#### Scenario: Win and draw file exists
- **WHEN** the repository is checked out
- **THEN** `tests/test_win_draw.py` SHALL exist and contain tests for win detection, draw detection, and post-game key blocking

#### Scenario: Auto-players file exists
- **WHEN** the repository is checked out
- **THEN** `tests/test_auto_players.py` SHALL exist and contain tests for auto-player triggering, timing, and computer-vs-computer

#### Scenario: Snapshots file exists
- **WHEN** the repository is checked out
- **THEN** `tests/test_snapshots.py` SHALL exist and contain all snapshot tests

#### Scenario: Original monolith is removed
- **WHEN** the repository is checked out
- **THEN** `tests/test_app.py` SHALL NOT exist
