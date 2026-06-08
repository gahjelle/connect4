## 1. Side enum (core/side.py)

- [ ] 1.1 Write failing tests: `Side` is an `enum.Enum` with members `Side.A`/`Side.B`, carries no `name`/display field, and the two members are distinct and identity-comparable.
- [ ] 1.2 Replace the `Player` dataclass with the `Side` enum and rename the module `core/players.py → core/side.py`. Remove the `"Player A"`/`"Player B"` default strings from core.
- [ ] 1.3 Update all core imports of `PLAYER_A`/`PLAYER_B`/`Player` to `Side.A`/`Side.B`/`Side`. Run `uv run pytest` and `uv run ty` until green.

## 2. Strategies (core/strategies/)

- [ ] 2.1 Write/adjust failing tests for the renamed protocol `Strategy` and classes `RandomStrategy`/`BlockerStrategy`/`MirrorStrategy`/`MinimaxStrategy`, importable from `connect4.core.strategies`, with `isinstance(instance, Strategy)` true and no `default_name` attribute.
- [ ] 2.2 `git mv core/auto_players core/strategies`; rename `protocol.AutoPlayer → Strategy`, drop the `default_name` protocol attribute, and rename the four `*Player` classes to `*Strategy`. Update `__init__.py` exports.
- [ ] 2.3 Remove `default_name` from each strategy class and delete the in-core `PLAYER_TYPES` registry (it moves to the shell in §5).
- [ ] 2.4 Update `opponent`/`would_win` helper signatures to side vocabulary (`side: Side`) and `valid_columns` import paths. Run `uv run pytest` and `uv run ty` until green.

## 3. Player record (core/player.py)

- [ ] 3.1 Write failing tests: frozen `Player(name: str, strategy: Strategy | None)` in `connect4.core.player`; `strategy` is `None` for Human and a `Strategy` instance otherwise; no display defaults on the class.
- [ ] 3.2 Create `core/player.py` with the `Player` dataclass; delete `app/player_info.py`.

## 4. BoardState: last_column + side-language cascade

- [ ] 4.1 Write failing tests for `BoardState.last_column` (field, `None` default, set on drop), `from_grid(grid, current_side, last_column)`, and `current_side` switching after a drop.
- [ ] 4.2 Rename `last_move → last_column` and `current_player → current_side` in `core/board.py` (field, `from_grid` arg, `drop`, local `next_player → next_side`). Update `core/game_logic.py` side-typed params.
- [ ] 4.3 Update `MirrorStrategy` to read `state.last_column`. Run `uv run pytest` and `uv run ty` until green.

## 5. Shell: presentation relocation

- [ ] 5.1 Write failing tests for a `Side`-keyed `DEFAULT_NAMES = {Side.A: "Player A", Side.B: "Player B"}` in the shell and for `STRATEGY_OPTIONS` (5 entries, exact labels, `"Human" → None`, each label → the right `*Strategy` class) in `connect4.app`.
- [ ] 5.2 Add `DEFAULT_NAMES` and `STRATEGY_OPTIONS` to the shell; rewrite `screens.py` to source labels/defaults from them (replacing the 9 hardcoded literals and the removed `default_name`).
- [ ] 5.3 In `main.py`: build `Player` instances (instantiate the Strategy where the Player is built, not lazily), rename `_player_name → _side_name`, retype `_winner: Side | None`, and use `DEFAULT_NAMES` for fallback names.
- [ ] 5.4 Update `app/widgets.py` Side comparisons (`owner == Side.A`/`Side.B`). Run `uv run pytest` and `uv run ty` until green.

## 6. Snapshot & coverage verification

- [ ] 6.1 Run the full suite `uv run pytest --cov`; confirm 100% coverage and that **no snapshot test changed** (rendered output and labels are identical). Do not run `--snapshot-update`.
- [ ] 6.2 Run `uv run ruff format` and `uv run ruff check` (all rules) and resolve findings.

## 7. Spec & doc reconciliation (at archive)

- [ ] 7.1 Confirm `CONTEXT.md` (Side/Player/Strategy/Turn entries), `docs/adr/0001` parenthetical, and new `docs/adr/0002-core-carries-no-display-text.md` are committed.
- [ ] 7.2 After `/opsx-archive` syncs the deltas into `openspec/specs/`, `git mv` the renamed capability folders: `player-info → player`, `auto-players → strategies`, `minimax-player → minimax-strategy`, and update each spec's title heading to match.
- [ ] 7.3 Re-run `openspec validate` and `uv run pytest` to confirm specs and code agree.
