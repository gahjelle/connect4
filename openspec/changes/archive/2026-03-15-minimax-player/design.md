## Context

The existing auto-players are all O(1) per move: Random picks uniformly, Blocker scans one ply, Mirror reflects. None searches more than one move deep. Adding a minimax player rounds out the difficulty curve and gives users a genuinely competitive opponent without requiring any trained model or external library.

The Functional Core places all game logic in `connect4.core`, so the new player must live there. Helper utilities (`valid_columns`, `would_win`, `opponent`) are already available in `protocol.py`.

## Goals / Non-Goals

**Goals:**
- Implement depth-limited minimax with alpha-beta pruning entirely inside the functional core.
- Provide a heuristic evaluation function for non-terminal leaf nodes so the player plays sensibly at the search depth limit.
- Register the player in `PLAYER_TYPES` with display name `"Computer (Minimax)"`.
- Stay within the existing test infrastructure (pytest, 100% coverage).

**Non-Goals:**
- Iterative deepening or time-bounded search — a fixed depth keeps behaviour deterministic and tests predictable.
- Transposition tables or other advanced pruning — out of scope for this change.
- Adjustable difficulty — the depth constant is internal; no UI exposure needed.

## Decisions

### Search depth: 5

**Decision**: Use a fixed search depth of `_DEPTH = 5`.

**Rationale**: At depth 5 the player sees five half-moves ahead. On a 7-column board this is manageable (worst-case 7^5 = 16 807 nodes before pruning, far fewer in practice with alpha-beta). Depth 5 detects most tactical threats while finishing well under 100 ms on typical hardware.

**Alternatives considered**:
- Depth 4 — fast but can miss two-move setups.
- Depth 7 — occasionally perceptible lag; complicates tests that rely on quick execution.

### Move ordering: centre-first

**Decision**: Search columns in the order `[3, 2, 4, 1, 5, 0, 6]` (centre outward).

**Rationale**: Centre columns are statistically stronger positions in Connect 4. Trying them first means alpha-beta encounters good moves early and prunes more aggressively, reducing the effective branching factor.

**Alternatives considered**:
- Left-to-right — simpler but wastes pruning opportunities.
- Scored ordering at each node — effective but adds complexity and is unnecessary at depth 5.

### Heuristic: window scoring

**Decision**: Evaluate non-terminal states by scanning every contiguous window of 4 cells (horizontal, vertical, diagonal) and assigning scores based on piece counts within that window:

| Own | Opp | Empty | Score  |
|-----|-----|-------|--------|
| 4   | 0   | 0     | +10 000 |
| 3   | 0   | 1     | +50    |
| 2   | 0   | 2     | +10    |
| 0   | 3   | 1     | −80    |
| 0   | 4   | 0     | −10 000 |

Add a centre-column bonus: +3 for each own piece in column 3.

Scores are always from the perspective of the player who called `choose_column` (the maximising player). The opponent's windows are scored with negated signs.

**Rationale**: Window scoring is a standard, well-understood heuristic for Connect 4. It is efficient (O(rows × cols) per evaluation), requires no ML, and produces plausible positional play.

**Alternatives considered**:
- Threat counting only — misses positional subtleties like centre control.
- Piece-square tables — harder to tune and less interpretable.

### Terminal detection inside minimax

**Decision**: Reuse `check_winner` from `connect4.core.game_logic` and `is_draw` from the same module. After each simulated drop, check for a terminal state before recursing.

**Rationale**: Avoids duplicating win-detection logic. These functions are already pure and accept a raw `Grid`, so they fit naturally into the minimax loop.

### No mutation of `BoardState`

**Decision**: The minimax function operates on a plain `Grid` (deep-copied at the top level), never on `BoardState`. It simulates drops with a local helper that modifies the copy.

**Rationale**: Consistent with the existing `would_win` helper pattern. `BoardState.drop` mutates in place and tracks `current_player` / `last_move`, which are not needed inside the search tree. Working with a raw grid is simpler and faster.

## Risks / Trade-offs

- [Latency on slow hardware] At depth 5 the worst case without pruning is ~16 k nodes. With alpha-beta the typical path is ~√(7^5) ≈ 130 nodes. Even on slow machines this should be imperceptible. → Acceptable; depth can be lowered if needed.
- [Determinism] The player is fully deterministic given a board state — it always picks the first column (in centre-out order) that achieves the maximum score. This is a feature for testability but means it has exploitable patterns. → Acceptable for a game-difficulty tier.
- [No opening book] The minimax player will play suboptimally on the very first moves (depth-5 heuristic may not favour the standard opening of column 3). → Partially mitigated by centre-first move ordering.

## Migration Plan

No migration needed. The new player is an additive change; existing players and tests are untouched. Registering in `PLAYER_TYPES` makes it immediately available in the TUI.
