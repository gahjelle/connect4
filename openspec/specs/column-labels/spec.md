# Column Labels

## Purpose

Renders a row of column numbers (1–7) directly above the board so players can identify which key to press for each column.

## Requirements

### Requirement: Column labels display numbers 1–7 above the board
The app SHALL render a row of seven labels numbered 1 through 7 directly above the board, one label per column, each horizontally aligned with its corresponding column. The `ColumnLabels` widget SHALL derive the label range from `COLUMNS` imported from `connect4.core.board` rather than using a hardcoded literal.

#### Scenario: Labels are visible on launch
- **WHEN** the app is running
- **THEN** the labels "1", "2", "3", "4", "5", "6", and "7" are each visible above their respective column

#### Scenario: Label width matches column width
- **WHEN** the board is displayed
- **THEN** each column label has the same horizontal width as a board cell, so labels align with columns
