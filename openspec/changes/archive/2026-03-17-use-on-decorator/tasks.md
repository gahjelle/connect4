## 1. Refactor NameEntryScreen event handlers

- [x] 1.1 Add `from textual import on` import to `screens.py`
- [x] 1.2 Replace `on_select_changed` with two `@on(Select.Changed, ...)` handlers — one for `#select-a`, one for `#select-b`
- [x] 1.3 Replace `on_button_pressed` with an `@on(Button.Pressed, "#confirm-btn")` handler

## 2. Verification

- [x] 2.1 Run snapshot tests to confirm no visual regression (`uv run pytest tests/ -k snapshot`)
- [x] 2.2 Run full test suite (`uv run pytest --cov`)

## 3. Code Quality

- [x] 3.1 Run `uv run ruff check src/ tests/` and fix any issues
- [x] 3.2 Run `uv run ty check src/` and fix any type errors
