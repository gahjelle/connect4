## 1. Extend BoardState with last_move

- [x] 1.1 Write a failing test: `last_move` is `None` on a fresh `BoardState`
- [x] 1.2 Write a failing test: `last_move` equals the column after a successful `drop()`
- [x] 1.3 Write a failing test: `last_move` is unchanged after a rejected `drop()` on a full column
- [x] 1.4 Add `last_move: int | None = None` field to `BoardState` dataclass
- [x] 1.5 Update `BoardState.drop()` to set `self.last_move = column` on a successful drop
- [x] 1.6 Run tests — all board-state tests pass

## 2. Implement MirrorPlayer

- [x] 2.1 Write a failing test: mirrors opponent's last column when mirror column is valid
- [x] 2.2 Write a failing test: centre column (3) mirrors to itself
- [x] 2.3 Write a failing test: falls back to a valid column when mirror column is full
- [x] 2.4 Write a failing test: falls back to a valid column when `last_move` is `None`
- [x] 2.5 Write a failing test: `MirrorPlayer.default_name == "Computer (Mirror)"`
- [x] 2.6 Write a failing test: `isinstance(MirrorPlayer(), AutoPlayer)` is `True`
- [x] 2.7 Add `MirrorPlayer` class to `auto_players.py`
- [x] 2.8 Run tests — all MirrorPlayer tests pass

## 3. Register MirrorPlayer in PLAYER_TYPES

- [x] 3.1 Write a failing test: `PLAYER_TYPES` contains key `"Computer (Mirror)"`
- [x] 3.2 Write a failing test: `PLAYER_TYPES["Computer (Mirror)"]` is `MirrorPlayer`
- [x] 3.3 Add `MirrorPlayer.default_name: MirrorPlayer` entry to `PLAYER_TYPES` dict
- [x] 3.4 Run tests — registry tests pass

## 4. Update Snapshots

- [x] 4.1 Run `uv run pytest --snapshot-update` to regenerate TUI snapshots (player-select now shows Mirror option)
- [x] 4.2 Copy updated `.raw` files to `tests/__snapshots-preview__/` with `.svg` extension
- [x] 4.3 Run full test suite to confirm only expected snapshot tests changed

## 5. Code Quality

- [x] 5.1 Run `uv run ruff check --fix` and resolve any remaining issues
- [x] 5.2 Run `uv run ruff format`
- [x] 5.3 Run `uv run ty check` and fix all type errors
- [x] 5.4 Run `uv run pytest --cov` and confirm 100% coverage (add `# pragma: no cover` with justification for any intentional exclusions)
