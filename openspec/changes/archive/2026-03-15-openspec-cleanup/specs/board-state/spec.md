## MODIFIED Requirements

### Requirement: BoardState records the last successfully played column
`BoardState` SHALL expose a `last_move: int | None` field. It SHALL default to `None` on creation and be updated to the column index on every successful `drop()` call.

#### Scenario: last_move is None on fresh board
- **WHEN** a `BoardState` is created
- **THEN** `state.last_move` is `None`
