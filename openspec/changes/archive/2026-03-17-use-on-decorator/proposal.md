## Why

The TUI event handlers in `screens.py` and `main.py` use manual `if/elif` ID-based dispatch inside single handler methods. Textual's `@on` decorator was designed to eliminate this pattern by routing events to dedicated handlers via CSS selectors, making intent explicit and each handler independently readable.

## What Changes

- Replace `on_select_changed` in `NameEntryScreen` with two focused `@on(Select.Changed, ...)` handlers, one per select widget
- Replace `on_button_pressed` in `NameEntryScreen` with an `@on(Button.Pressed, "#confirm-btn")` handler
- Add `from textual import on` import where needed

## Capabilities

### New Capabilities
<!-- None — this is a structural refactor with no new user-facing behaviour -->

### Modified Capabilities
- `tui-app`: Implementation detail change only — no requirement changes

## Impact

- `src/connect4/app/screens.py`: handler methods replaced
- No behaviour changes; no new dependencies; snapshot tests unaffected
