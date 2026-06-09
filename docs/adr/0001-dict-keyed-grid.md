# Board grid is a dict keyed by (row, col)

The Board's Cells are stored as `dict[CellPosition, Side | None]` keyed by `(row, col)` tuples, pre-populated with all 42 entries — not as nested lists (`list[list[...]]`) and not as a flat dict with `row * COLUMNS + col` integer keys.

**Why:** Tuple keys keep position semantics explicit and self-documenting at every call site via the `CellPosition` alias, whereas integer keys would force callers to encode/decode indices (a new error source) and nested lists require two-level index chaining. Pre-populating every Cell with `None` means any valid `(row, col)` access is `KeyError`-free and makes draw detection a flat `all(v is not None for v in grid.values())`. The 42-cell board makes the O(1)-with-higher-constant lookup cost immeasurable.

**Note:** This is surprising — nested lists are the obvious representation for a grid — and it touches every core module, so it is costly to reverse. Recorded to stop a future "simplification" back to nested lists. (`Side` is the glossary name for the two fixed identities, modelled as the `Side` enum; see CONTEXT.md and ADR 0002.)
