## 1. Add Failing Tests for Configurable Delay

- [x] 1.1 Write a test that asserts `ConnectFourApp.auto_move_delay` defaults to `0.5`
- [x] 1.2 Write a test that sets `app.auto_move_delay = 0.01` and verifies auto-player still fires correctly (i.e., token appears after a short pause)

## 2. Implement Configurable Delay

- [x] 2.1 Add `auto_move_delay: float = 0.5` as a class-level attribute on `ConnectFourApp` in `app.py`
- [x] 2.2 Replace the hard-coded `0.5` in the `set_timer` / `call_after` call that schedules auto-player moves with `self.auto_move_delay`

## 3. Update Existing Tests to Use Short Delay

- [x] 3.1 In each auto-player test that instantiates `Connect4App`, set `app.auto_move_delay = 0.01` immediately after construction
- [x] 3.2 Reduce `pilot.pause(1.0)` calls in auto-player tests to `pilot.pause(0.1)`
- [x] 3.3 Reduce `pilot.pause(2.0)` in `test_computer_vs_computer_places_multiple_tokens` to `pilot.pause(0.1)` (still enough for ≥3 moves at 0.01 s each)

## 4. Code Quality

- [x] 4.1 Run `uv run ruff check --fix` and `uv run ruff format` — resolve any issues
- [x] 4.2 Run `uv run ty check` — resolve any type errors
- [x] 4.3 Run `uv run pytest --cov` — confirm all tests pass and coverage remains at 100%
