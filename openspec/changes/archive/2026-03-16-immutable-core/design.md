## Context

`BoardState` is a mutable dataclass. Its `drop()` method mutates the board in-place and returns a `bool`. Because auto-player strategies need to simulate hypothetical moves without side effects, two separate copy-based helpers exist: `_drop_copy()` in `minimax_player.py` and `would_win()` in `protocol.py` both manually copy the underlying `Grid` dict before simulating a move. This duplication is a maintenance burden and is unnecessary once `drop()` itself is non-destructive.

## Goals / Non-Goals

**Goals:**
- `BoardState` becomes a frozen dataclass — any attempt to set an attribute after construction raises `FrozenInstanceError`
- `drop(column)` returns a new `BoardState` representing the board after the move, or `None` if the column is full
- A `from_grid()` classmethod handles the construction of updated states internally
- `_drop_copy()` in `minimax_player.py` is deleted
- `would_win()` in `protocol.py` is simplified to use `BoardState.drop()` instead of a manual grid copy
- All callers (app shell + tests) updated to the new API

**Non-Goals:**
- Changing `Grid` from a plain `dict` to a hashable structure (e.g., `frozenset`) — not needed since `BoardState` fields only need to be immutable references, not hashable values
- Making `BoardState` hashable — `frozen=True` on a dataclass with a `dict` field will raise `TypeError` on hashing, which is acceptable since we never hash board states
- Changing game-logic functions (`check_winner`, `is_draw`) — they already operate on `Grid` directly and are unaffected

## Decisions

### 1. `frozen=True` on `BoardState` dataclass

**Decision:** Use `@dataclass(frozen=True)`.

**Rationale:** Idiomatic Python for value objects. No hand-rolled `__setattr__`. Type checkers and linters understand frozen dataclasses natively.

**Alternative considered:** Manually override `__setattr__` to raise. Rejected — more code, non-standard, confuses `ty` and IDEs.

**Caveat:** `frozen=True` requires all fields to be hashable for `__hash__` to work, but Python only generates `__hash__` when `eq=True` and `frozen=True`. Since `Grid` is a `dict` (unhashable), Python will raise `TypeError` if a `BoardState` is ever used as a dict key or set member. This is a deliberate non-goal: we never hash board states.

### 2. `drop()` returns `BoardState | None`

**Decision:** Return a new `BoardState` on success, `None` on a full column.

**Rationale:** Matches the functional style — callers use `if (new_state := state.drop(col))` or `new_state = state.drop(col); if new_state is None: ...`. No need for a separate `can_drop()` predicate.

**Alternative considered:** Raise `ValueError` on a full column. Rejected — exceptions for control flow are less ergonomic in hot search loops (minimax) and test code.

**Alternative considered:** Return `BoardState` and raise on failure. Same objection.

### 3. `from_grid()` classmethod factory

**Decision:** Add `BoardState.from_grid(grid, current_player, last_move)` as a classmethod.

**Rationale:** `frozen=True` prevents field assignment, so the only way to construct a new state with modified fields is via `__init__` or a factory. A named classmethod makes the intent clear and avoids callers needing to know all field names.

**Alternative considered:** Use `dataclasses.replace()`. Valid, but `from_grid()` is more explicit about its purpose (constructing a post-move state) and lets us keep `dataclasses.replace` as an internal tool if ever needed.

### 4. `would_win()` simplified via `drop()`

**Decision:** Rewrite `would_win(grid, player, column)` to construct a temporary `BoardState` and call `.drop()`.

**Rationale:** Eliminates the manual `grid.copy()`. The function signature and semantics are unchanged from callers' perspective.

## Risks / Trade-offs

**Object allocation in minimax** → Each `drop()` call allocates a new dict and `BoardState`. Previously `_drop_copy()` already allocated a new dict, so the net change is one extra (small) object per node. At depth 5 this is ~thousands of allocations — acceptable in Python.

**`frozen=True` with unhashable field** → `BoardState` cannot be used as a dict key or set member. Any attempt raises `TypeError`. If future work needs to memoize or deduplicate states, a `__hash__` override or a hashable grid representation would be required. Acceptable non-goal for now.

**Callers must handle `None`** → Every site that calls `drop()` changes from `if state.drop(col):` to `if (new_state := state.drop(col)) is not None:`. This is a mechanical change but touches many test files.

## Migration Plan

1. Update `board.py`: freeze `BoardState`, rewrite `drop()`, add `from_grid()`
2. Update `protocol.py`: rewrite `would_win()` to use `BoardState.drop()`
3. Update `minimax_player.py`: delete `_drop_copy()`, update `_minimax()` and `choose_column()` to use `BoardState.drop()`
4. Update `app.py` (shell): update `drop()` call-sites
5. Update all tests

No database migrations or external API changes — pure internal refactor.
