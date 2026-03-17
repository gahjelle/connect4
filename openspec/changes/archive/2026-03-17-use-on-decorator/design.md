## Context

Textual's `@on` decorator (available since Textual 0.23.0) routes events to handlers by CSS selector, eliminating manual `if/elif id ==` dispatch. The current `NameEntryScreen` uses the older single-handler pattern.

## Goals / Non-Goals

**Goals:**
- Replace `on_select_changed` (with two if/elif branches) with two `@on`-decorated handlers
- Replace `on_button_pressed` (with one if branch) with one `@on`-decorated handler
- No behaviour change — identical runtime semantics

**Non-Goals:**
- Refactoring `on_input_submitted` (no filtering needed — any input submission confirms)
- Changing any logic in `_apply_select_change` or `_confirm`
- Touching `main.py` (its `action_drop` is not event-handler dispatch)

## Decisions

**Use `@on` with CSS ID selectors, not class selectors.**
Both select widgets have stable IDs (`#select-a`, `#select-b`). ID selectors are unambiguous and match exactly the existing `if event.select.id ==` logic they replace.

**Keep private method names (`_select_a_changed`, etc.) — no public API surface.**
These handlers are implementation detail. No reason to make them public.

**Single `from textual import on` import addition.**
No new dependencies; `on` ships with Textual.

## Risks / Trade-offs

- **Virtually none.** This is a mechanical transformation. The `@on` decorator is stable, widely used, and well-documented. Snapshot tests will confirm no visual regression.
