## 1. Project Setup

- [x] 1.1 Create `feature/initial-app` branch from `main`
- [x] 1.2 Add `textual` and `rich` as runtime dependencies via `uv add`
- [x] 1.3 Add `pytest`, `pytest-cov`, and `textual[dev]` as dev dependencies via `uv add --dev`
- [x] 1.4 Create `src/connect4/__init__.py` and `src/connect4/core/__init__.py` to establish the package and core sub-package
- [x] 1.5 Configure `pyproject.toml` with a `connect4` console script entry point pointing to the app's `run` function

## 2. TDD — Write Tests First

- [x] 2.1 Create `tests/` directory and `tests/__init__.py`
- [x] 2.2 Write failing tests for `Player` (core): has `name` attribute, two players have names "Player A" and "Player B"
- [x] 2.3 Write failing tests for `BoardCell`: empty state renders the empty symbol
- [x] 2.4 Write failing tests for `Board`: contains exactly 42 cells (7×6)
- [x] 2.5 Write failing tests for `Connect4App`: initial status bar text is "Player A"
- [x] 2.6 Verify all tests fail (red) before writing any implementation

## 3. Core Implementation (Functional Core)

- [x] 3.1 Create `src/connect4/core/players.py` with a `Player` dataclass (pure, no Textual imports) holding `name: str`
- [x] 3.2 Define the two default players (`PLAYER_A`, `PLAYER_B`) as module-level constants

## 4. Shell Implementation (Imperative Shell)

- [x] 4.1 Create `src/connect4/app.py` with `BoardCell` widget (Unicode circle, empty state)
- [x] 4.2 Implement `Board` widget as a 7×6 CSS grid of `BoardCell` widgets
- [x] 4.3 Implement `Connect4App` Textual app with board and status bar; source the initial player name from the core `PLAYER_A` constant
- [x] 4.4 Add `q` key binding to quit the application
- [x] 4.5 Create `src/connect4/__main__.py` calling `app.run()` (marked `# pragma: no cover`)

## 5. Verify & Polish

- [x] 5.1 Run `pytest --cov` and confirm 100% coverage (excluding `# pragma: no cover` lines)
- [x] 5.2 Run `ruff check` and `ruff format` — fix any issues
- [x] 5.3 Run `ty check` — fix any type errors
- [x] 5.4 Commit all changes to the `feature/initial-app` branch
