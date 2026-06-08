## Context

`CONTEXT.md` canonicalizes three terms the code smears under "Player": **Side** (the fixed A/B identity), **Strategy** (the column-picking algorithm), and **Player** (the configured participant). This change is a behavior-preserving rename that aligns code, specs, and tests to that glossary. It is cross-cutting (touches every core module and the shell) and establishes an architectural rule (no display text in core), so it warrants a design doc.

Constraints: strict TDD, 100% coverage, `ty` clean, snapshot tests must stay green (rendered output and labels are unchanged).

## Goals / Non-Goals

**Goals:**
- One word per concept: `Side`, `Strategy`, `Player`, with no identifier holding a Side still named "player".
- Remove all human-facing display text from the functional core.
- Keep behavior, rendered output, and labels byte-for-byte identical.

**Non-Goals:**
- No new game behavior, no new strategies, no UI changes.
- No new core orchestration (core does not gain a Side→Player session map in this change).
- No change to the dict-keyed grid (ADR 0001 stands).

## Decisions

- **`Side` is a nameless `enum.Enum` with members `Side.A` / `Side.B`** (was a `@dataclass(frozen=True)` with a `name` field). *Why over keeping the dataclass:* the `name` field doubled as a default display string, conflating identity with presentation; an enum forces that text out. *Why `Side.A`/`Side.B` over `Side.PLAYER_A`:* once `Player` is a distinct type, a `PLAYER_` member re-injects the smear. This overrides the old glossary spelling — `CONTEXT.md` updated accordingly. Module `core/players.py → core/side.py`.

- **`Player` is a pure frozen dataclass in `core/player.py`** with `name: str` and `strategy: Strategy | None` (was `PlayerInfo` in the shell). *Why in core:* a name string is pure data, not I/O, so it does not violate Functional Core; colocating the three glossary nouns aids navigability — the issue's goal. *Why an instance, not a class:* strategies are stateless, the glossary says "a Player has a Strategy" (singular instance), and it removes the `auto_type()` instantiation from `main.py` to where the Player is built.

- **The functional core carries no display text** (recorded as ADR 0002). Default participant names (`"Player A"`/`"Player B"`) become a `Side`-keyed `DEFAULT_NAMES` dict in the shell; strategy dropdown labels (`"Computer (Random)"`) and the registry (`PLAYER_TYPES → STRATEGY_OPTIONS`) move next to `NameEntryScreen`. `default_name` is removed from core `Strategy` classes. *Alternative rejected:* keeping `default_name`/labels on core classes — convenient but couples presentation into core and was the root of the smear.

- **`AutoPlayer` → `Strategy`; `*Player` → `*Strategy`; `core/auto_players/ → core/strategies/`.** Protocol keeps `choose_column(state) -> int`; loses `default_name`.

- **`BoardState.last_move → last_column`** (field, `from_grid` arg, all reads). Side-language cascade: `current_player→current_side`, `next_player→next_side`, `_player_name→_side_name`, `opponent(side)`, `would_win(…, side, …)`, `_winner: Side | None`.

- **Capability folder renames are a manual `git mv` at archive/sync time.** OpenSpec deltas operate at the requirement level, not the capability-folder level. The delta specs in this change live under the *existing* folder names (`player-info`, `auto-players`, `minimax-player`) with `MODIFIED`/`RENAMED` requirements; the folder renames to `player`, `strategies`, `minimax-strategy` are performed explicitly in tasks during archive.

## Risks / Trade-offs

- [Snapshot drift from an accidental label change] → Relocating labels to the shell must preserve the exact strings; run `uv run pytest` after and confirm no snapshot test changes.
- [Coverage regression on the new shell registry] → Add direct unit tests for `DEFAULT_NAMES` and `STRATEGY_OPTIONS` to replace the `default_name` scenarios they absorb.
- [Capability-rename confusion at archive] → The folder `git mv`s are listed explicitly as tasks so the spec source of truth ends up under the new names.
- [Large mechanical diff] → Land the renames module-by-module with the suite green at each step; the type checker (`ty`) catches missed references.

## Migration Plan

Behavior-preserving, no data/runtime migration. Implementation order: (1) `Side` enum + `core/side.py`; (2) `core/strategies/` rename + drop `default_name`; (3) `core/player.py` `Player`; (4) `last_column` + side-language cascade in `board.py`/`game_logic.py`; (5) shell: `DEFAULT_NAMES`, `STRATEGY_OPTIONS`, instance-valued strategy, `_winner` retype; (6) spec prose + capability folder renames. Suite green after each step. Rollback is a branch discard — nothing is deployed.

## Open Questions

None — all design decisions were resolved in the grilling session.
