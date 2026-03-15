## Why

Unit tests that cover auto-player behaviour are unnecessarily slow because they wait on the hard-coded 0.5 s delay the app uses between moves. Extracting that delay into a configurable parameter lets tests run at ~0.01 s and eliminates the bottleneck.

## What Changes

- Extract the hard-coded `0.5` second auto-player move delay in `app.py` into a named attribute on the `ConnectFourApp` class (e.g., `auto_move_delay`).
- Update test fixtures or test app instantiation to pass a much shorter delay (e.g., `0.01` s) so auto-player tests complete in milliseconds rather than seconds.
- Reduce the `pilot.pause()` durations in `tests/test_app.py` to match the new shorter delay.

## Capabilities

### New Capabilities

*(none — no new user-facing capabilities)*

### Modified Capabilities

- `tui-app`: The app's auto-player scheduling gains a configurable delay attribute. This is an implementation-level change with no visible behavioural difference for end users; the spec requirement wording does not need to change.

## Impact

- `src/connect4/app.py`: add `auto_move_delay` attribute, replace literal `0.5` with it.
- `tests/test_app.py`: instantiate app with short delay; lower `pilot.pause()` values.
- No changes to core logic, public APIs, or dependencies.
