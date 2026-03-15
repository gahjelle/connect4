## Context

The auto-players module (`connect4.core.auto_players`) currently defines two strategies — `RandomPlayer` and `BlockerPlayer` — via the `AutoPlayer` protocol. Both strategies use only the current `BoardState` (grid + current player). A `MirrorPlayer` must know which column the opponent just played, which is not stored anywhere in the current state.

`BoardState` is a plain `dataclass`; adding a field is non-breaking as long as the default is `None`.

## Goals / Non-Goals

**Goals:**
- Add `last_move: int | None` to `BoardState`, updated by every successful `drop()` call.
- Implement `MirrorPlayer` that reflects the opponent's last column across the board's centre.
- Register `MirrorPlayer` in `PLAYER_TYPES` for TUI availability.
- Maintain 100% test coverage with TDD.

**Non-Goals:**
- Changing the `AutoPlayer` protocol signature.
- Making `MirrorPlayer` aware of its own previous moves (only opponent's last move is mirrored).
- Altering any existing player strategy behaviour.

## Decisions

### Add `last_move` to `BoardState` rather than threading it through a new parameter

**Decision**: Extend `BoardState.drop()` to record `last_move: int | None` on the state itself.

**Alternatives considered**:
- Add an optional `last_move` parameter to `AutoPlayer.choose_column` — would require touching the protocol and every existing implementation even though they don't use the value.
- Keep a separate move-history list — overkill; MirrorPlayer needs only the immediately preceding move.

**Rationale**: `BoardState` is already the single source of truth for game state. Adding `last_move` is minimal, non-breaking, and keeps the `AutoPlayer` protocol stable.

---

### Mirror formula: `COLUMNS - 1 - col`

**Decision**: Mirror column `c` → column `COLUMNS - 1 - c` (0-based).

On a 7-column board this maps: 0↔6, 1↔5, 2↔4, 3↔3 (centre maps to itself).

In 1-based user terms: col 3 → col 5, col 4 → col 4, matching the stated spec.

---

### Fallback to random when mirror column is unavailable

**Decision**: If `last_move` is `None` (first move of the game) or the mirror column is full, `MirrorPlayer` falls back to `RandomPlayer` behaviour.

**Rationale**: Keeps the player always playable; avoids crashing on the first move or a full mirror column.

## Risks / Trade-offs

- [Risk] Adding a field to `BoardState` may break any code that constructs `BoardState` with positional arguments → Mitigation: the new field has a default value (`None`) so existing `BoardState()` call sites are unaffected; only `drop()` writes it.
- [Risk] Snapshot tests could drift if the TUI renders a new player-selection option → Mitigation: MirrorPlayer appears in the PLAYER_TYPES registry, so the select dropdown gains an entry; snapshot tests must be regenerated after this change.
