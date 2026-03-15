## 1. Extend BoardState with last_move

- [ ] 1.1 Write a failing test: `last_move` is `None` on a fresh `BoardState`
- [ ] 1.2 Write a failing test: `last_move` equals the column after a successful `drop()`
- [ ] 1.3 Write a failing test: `last_move` is unchanged after a rejected `drop()` on a full column
- [ ] 1.4 Add `last_move: int | None = None` field to `BoardState` dataclass
- [ ] 1.5 Update `BoardState.drop()` to set `self.last_move = column` on a successful drop
- [ ] 1.6 Run tests — all board-state tests pass

## 2. Implement MirrorPlayer

- [ ] 2.1 Write a failing test: mirrors opponent's last column when mirror column is valid
- [ ] 2.2 Write a failing test: centre column (3) mirrors to itself
- [ ] 2.3 Write a failing test: falls back to a valid column when mirror column is full
- [ ] 2.4 Write a failing test: falls back to a valid column when `last_move` is `None`
- [ ] 2.5 Write a failing test: `MirrorPlayer.default_name == "Computer (Mirror)"`
- [ ] 2.6 Write a failing test: `isinstance(MirrorPlayer(), AutoPlayer)` is `True`
- [ ] 2.7 Add `MirrorPlayer` class to `auto_players.py`
- [ ] 2.8 Run tests — all MirrorPlayer tests pass

## 3. Register MirrorPlayer in PLAYER_TYPES

- [ ] 3.1 Write a failing test: `PLAYER_TYPES` contains key `"Computer (Mirror)"`
- [ ] 3.2 Write a failing test: `PLAYER_TYPES["Computer (Mirror)"]` is `MirrorPlayer`
- [ ] 3.3 Add `MirrorPlayer.default_name: MirrorPlayer` entry to `PLAYER_TYPES` dict
- [ ] 3.4 Run tests — registry tests pass

## 4. Update Snapshots

- [ ] 4.1 Run `uv run pytest --snapshot-update` to regenerate TUI snapshots (player-select now shows Mirror option)
- [ ] 4.2 Copy updated `.raw` files to `tests/__snapshots-preview__/` with `.svg` extension
- [ ] 4.3 Run full test suite to confirm only expected snapshot tests changed

## 5. Code Quality

- [ ] 5.1 Run `uv run ruff check --fix` and resolve any remaining issues
- [ ] 5.2 Run `uv run ruff format`
- [ ] 5.3 Run `uv run ty check` and fix all type errors
- [ ] 5.4 Run `uv run pytest --cov` and confirm 100% coverage (add `# pragma: no cover` with justification for any intentional exclusions)
