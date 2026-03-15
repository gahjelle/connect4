## Context

The codebase has board dimension constants (`ROWS`, `COLUMNS`) defined in `connect4.core.board`, but the app layer redefines them in `connect4.app.widgets.Board` as class attributes and uses bare magic numbers in `connect4.app.main`. The `connect4.core.game_logic._run_of_four` function unnecessarily accepts `rows`/`cols` as parameters even though they can be imported. Several other patterns add unnecessary ceremony: a `default_factory` lambda for an immutable default, redundant type annotations, a deeply nested `action_drop`, duplicated player-select logic, and an opaque tuple passed between screens.

## Goals / Non-Goals

**Goals:**
- Single source of truth for `ROWS`, `COLUMNS`, and the new `Grid` type alias — in `connect4.core.board`
- `_run_of_four` reads dimensions from `board` constants rather than accepting them as parameters
- `PlayerInfo` dataclass provides self-documenting screen-to-app handoff
- All duplicated patterns (player-name lookup, select-changed logic) extracted to helpers
- `action_drop` uses an early return instead of a deeply nested success block
- No observable behaviour changes; all existing tests continue to pass

**Non-Goals:**
- Making board dimensions configurable at runtime
- Changing game rules or AI strategies
- Altering the visual design

## Decisions

### D1: `ROWS`, `COLUMNS`, and `Grid` live in `connect4.core.board`

The core module is the natural owner of data-model constants. The app widgets import from there rather than defining their own copies. This preserves the Functional Core / Imperative Shell separation — the shell never redefines what the core already knows.

**Alternative considered**: putting constants in a dedicated `connect4.core.constants` module. Rejected — unnecessary indirection; `board.py` is where these values are used first.

### D2: `Grid` is a module-level type alias in `board.py`

Using Python 3.12+ `type Grid = list[list[Player | None]]` syntax, defined alongside `BoardState`. Every module that annotates a grid imports this alias. This is purely a readability aid — no runtime behaviour changes.

### D3: `PlayerInfo` lives in `connect4.app.player_info`

The dataclass is shared between `screens.py` (produces it) and `main.py` (consumes it). Placing it in a dedicated thin module avoids a circular import and makes the dependency direction explicit.

**Alternative considered**: inline in `screens.py`. Rejected — `main.py` would then import from `screens`, which is a wrong-direction dependency (app shell importing from a screen).

### D4: `_run_of_four` drops `rows`/`cols` parameters

The function is private (`_` prefix) and only called from within `game_logic.py`. Importing directly from `board` eliminates the parameter passing without any API impact.

### D5: Player-name lookup extracted to `Connect4App._player_name(player)`

The conditional `_player_a_name if player == PLAYER_A else _player_b_name` appears in multiple places in `main.py`. A one-liner helper removes the duplication without adding complexity.

### D6: `BoardState.current_player` uses `field(default=PLAYER_A)`

`PLAYER_A` is an immutable `Player` dataclass instance. Using `default=` instead of `default_factory=lambda: PLAYER_A` is both simpler and semantically correct — `default_factory` is reserved for mutable objects.

## Risks / Trade-offs

- **Import circularity** → Mitigated by D3: `player_info.py` imports nothing from `app`, so there is no cycle.
- **Snapshot tests** → No visual changes are expected; snapshot tests should pass without regeneration. If a refactor accidentally changes widget output, the snapshot test will catch it.
- **`_run_of_four` signature change** → The function is private and has no callers outside `game_logic.py`, so there is no downstream breakage risk.
