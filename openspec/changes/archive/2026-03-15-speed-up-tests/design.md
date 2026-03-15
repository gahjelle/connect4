## Context

The app schedules auto-player moves with a hard-coded `0.5` second delay (see `app.py` line 191). Tests that exercise auto-player behaviour use `pilot.pause(1.0)` or `pilot.pause(2.0)` to wait long enough for those moves to fire. This makes the test suite noticeably slow — each pause blocks for wall-clock time.

The delay is a UX concern, not a correctness concern. Tests should be able to choose a much shorter delay without affecting production behaviour.

## Goals / Non-Goals

**Goals:**
- Make the auto-player delay configurable per `ConnectFourApp` instance.
- Default to `0.5` s so production behaviour is unchanged.
- Allow tests to pass a short delay (e.g., `0.01` s) so `pilot.pause()` calls can be proportionally reduced.

**Non-Goals:**
- Exposing the delay as a user-visible setting or CLI argument.
- Changing any game logic in the functional core.
- Reducing `pilot.pause()` calls to zero — some pauses are still needed for Textual's event loop to process messages.

## Decisions

### D1: Instance attribute, not a constructor argument

**Decision**: Add `auto_move_delay: float = 0.5` as a class-level attribute on `ConnectFourApp` rather than a constructor parameter.

**Rationale**: Textual apps typically aren't constructed by callers with keyword arguments; the standard pattern is `App.run()`. An instance attribute can be overridden on a subclass or directly on an instance before `run()` is called, and it avoids any friction with Textual's `__init__` signature.

**Alternative considered**: Pass `delay` to `__init__`. Rejected because it requires `super().__init__()` plumbing and changes the public API in a way that's harder to document and test.

### D2: Tests override via subclass or direct attribute mutation

**Decision**: Tests create a subclass or set the attribute directly on the app object before passing it to Textual's test pilot.

**Rationale**: This is the idiomatic Textual testing pattern and keeps test helpers simple. No fixture infrastructure is needed.

## Risks / Trade-offs

- [Risk] Tests set too short a delay and become flaky on slow CI machines → Mitigation: `0.01` s is still an order of magnitude longer than a single Textual event-loop tick; this is the same strategy used by other Textual-based projects and is well above the threshold for reliability.
- [Risk] Forgetting to update `pilot.pause()` values in tests → Mitigation: tracked explicitly in `tasks.md`.
