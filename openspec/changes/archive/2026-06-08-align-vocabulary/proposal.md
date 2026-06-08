## Why

The word "Player" currently names three structurally different things in the code — the fixed A/B identity, the column-picking algorithms, and the configured participant. This three-way smear is the main barrier to navigating the core. `CONTEXT.md` already canonicalizes the distinct terms (Side, Strategy, Player); this change aligns the code to that glossary. No behavior changes.

## What Changes

- **`Player` dataclass → `Side` enum.** Replace the identity-by-`name`-string dataclass with a nameless `enum.Enum` (`Side.A`, `Side.B`). The core identity carries no display text. Module `core/players.py → core/side.py`.
- **`AutoPlayer` / `*Player` strategies → `Strategy` / `*Strategy`.** Rename the protocol and the four strategy classes (`Random`, `Blocker`, `Mirror`, `Minimax`); directory `core/auto_players/ → core/strategies/`. Remove the `default_name` label from core classes.
- **`PlayerInfo` → `Player`, moved into core.** The participant (name + optional Strategy) becomes a pure frozen dataclass `Player(name: str, strategy: Strategy | None)` in `core/player.py`. The `strategy` field holds a Strategy **instance** (was a class instantiated in `main.py`).
- **`BoardState.last_move → last_column`.** The field holds a Column index, not a move; rename the field, the `from_grid` argument, and all reads.
- **Side-language cascade.** Every Side-typed identifier moves to side vocabulary: `current_player→current_side`, `next_player→next_side`, `_player_name→_side_name`, `opponent(side)`, `would_win(…, side, …)`; `_winner` retyped `Side | None`.
- **Presentation relocates to the shell.** The default participant names (`"Player A"`/`"Player B"`) collapse into one `Side`-keyed `DEFAULT_NAMES` dict in the shell; the strategy dropdown labels (`"Computer (Random)"`) and the registry (`PLAYER_TYPES → STRATEGY_OPTIONS`) move next to `NameEntryScreen`.
- **New ADR 0002** records "the functional core carries no display text" to prevent re-coupling.

No **BREAKING** user-facing changes: rendered output, labels, and game behavior are unchanged (snapshot tests stay green).

## Capabilities

### New Capabilities
<!-- None. This change renames existing capabilities and code; it introduces no new behavior. -->

### Modified Capabilities
- `player-info`: renamed to `player` — the participant type moves to core as `Player(name, strategy-instance)`; requirement text updated to the new vocabulary.
- `auto-players`: renamed to `strategies` — protocol/class names become `Strategy`/`*Strategy`; the `default_name` label and registry move to the shell.
- `minimax-player`: renamed to `minimax-strategy` — class name and references updated.
- `board-state`: the turn-tracking field is renamed `last_move → last_column`; the identity it tracks is a `Side`.
- `last-column-highlight`: prose references to `last_move` / "Player" updated to `last_column` / `Side`.

## Impact

- **Core**: `core/players.py → core/side.py` (`Side` enum), new `core/player.py` (`Player` record), `core/auto_players/ → core/strategies/` (protocol + 4 classes, `default_name` removed), `core/board.py` (`current_side`, `last_column`), `core/game_logic.py` (side-typed params).
- **Shell**: `app/player_info.py` removed (Player now in core); `app/main.py` (`DEFAULT_NAMES`, `_side_name`, instance-valued strategy, `_winner: Side | None`); `app/screens.py` (`STRATEGY_OPTIONS` registry + labels); `app/widgets.py` (`Side` comparisons).
- **Specs**: 5 living specs updated; 3 capability directories renamed (`auto-players→strategies`, `minimax-player→minimax-strategy`, `player-info→player`).
- **Docs**: `CONTEXT.md` glossary (done), `docs/adr/0001` parenthetical (done), new `docs/adr/0002-core-carries-no-display-text.md` (done).
- **Tests**: rename-driven churn across unit tests; snapshot tests must stay green. New shell-side assertions for `DEFAULT_NAMES` / `STRATEGY_OPTIONS` where they replace `default_name`.
