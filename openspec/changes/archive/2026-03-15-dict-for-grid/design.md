## Context

The Connect 4 board is currently stored as a `list[list[Player | None]]` — a list of 6 rows, each a list of 7 cells. Every module that reads or writes the board uses two-level index chaining (`grid[row][col]`). The change replaces this with a flat `dict[CellPosition, Player | None]` keyed by `(row, col)` tuples, touching every module that accesses cell data.

## Goals / Non-Goals

**Goals:**
- Replace the `Grid` type alias and all uses with the dict-based representation.
- Keep the public API of `BoardState` (fields, `drop` method signature) identical.
- Keep `ROWS`, `COLUMNS`, `CellPosition`, and `Grid` importable from `connect4.core.board`.

**Non-Goals:**
- Changing the logical rules of the game (win detection, draw detection, turn order).
- Introducing any performance optimisations beyond what the dict representation naturally provides.
- Changing the TUI widgets or layout in any way.

## Decisions

### Dict keyed by `(row, col)` tuples rather than a flat `row * COLUMNS + col` integer

Tuple keys keep the position semantics explicit and self-documenting. Integer keys would require callers to encode/decode the index, creating a new source of error. The `CellPosition` alias makes the intent clear at every call site.

### All 42 cells pre-populated in the initial dict (value `None`)

Pre-populating avoids `KeyError` on any valid `(row, col)` access and makes `is_draw` a simple `all(v is not None for v in grid.values())` check — identical in spirit to the current list comprehension.

### `_drop_copy` in `minimax_player` uses `dict.copy()` then mutates

`dict.copy()` is a shallow copy, which is sufficient because dict values are immutable (`Player` strings or `None`). This mirrors the current `[row[:] for row in grid]` pattern and avoids introducing a dependency on `copy.deepcopy`.

### `would_win` in `protocol.py` adopts `Grid` type alias

`would_win` currently annotates its `grid` parameter as `list[list[Player | None]]` rather than importing `Grid`. After the change it will import and use `Grid`, making it consistent with every other function in the module.

## Risks / Trade-offs

- [Risk] Tests that construct grids as nested lists will break → All such tests must be updated to construct dicts; the compiler (ty) and test failures will surface every callsite.
- [Risk] The dict representation is slightly more verbose to construct than a list comprehension → Mitigated by a one-line dict comprehension: `{(r, c): None for r in range(ROWS) for c in range(COLUMNS)}`.
- [Trade-off] Dict lookup is O(1) with slightly higher constant than list indexing, but for a 42-cell board this is immeasurable.

## Migration Plan

1. Update type aliases in `board.py` (`CellPosition`, `Grid`).
2. Update `BoardState.grid` field default and `drop()` implementation.
3. Update `game_logic.py` (`check_winner`, `_run_of_four`, `is_draw`).
4. Update `minimax_player.py` (`_drop_copy`, `_evaluate`, `_minimax`).
5. Update `protocol.py` (`valid_columns`, `would_win`).
6. Update `app/main.py` grid cell access.
7. Update all tests that construct or inspect grids directly.
8. Run `uv run ruff check` and `uv run ty check` to confirm no residual type errors.
9. Run `uv run pytest --cov` to confirm 100% coverage and all tests pass.

No runtime migration needed — this is a pure internal refactor with no persistence layer.

## Open Questions

None — the shape of the dict, the key type, and all affected call sites are fully identified.
