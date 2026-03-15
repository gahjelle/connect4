## 1. Remove Orphaned Change Directory

- [x] 1.1 Delete `openspec/changes/add-mirror-auto-player/` and all its contents

## 2. Consolidate Auto-Players Spec

- [x] 2.1 Append the MirrorPlayer requirements from `openspec/specs/mirror-player/spec.md` into `openspec/specs/auto-players/spec.md`
- [x] 2.2 Delete `openspec/specs/mirror-player/` directory and its `spec.md`

## 3. Merge Win and Draw Detection into Game Logic

- [x] 3.1 Create `openspec/specs/game-logic/spec.md` combining the full content of `win-detection/spec.md` and `draw-detection/spec.md`
- [x] 3.2 Delete `openspec/specs/win-detection/` directory and its `spec.md`
- [x] 3.3 Delete `openspec/specs/draw-detection/` directory and its `spec.md`

## 4. Fix Test Organisation Spec Title

- [x] 4.1 Change the H1 title in `openspec/specs/test-organisation/spec.md` from `# Spec: Test Organisation` to `# Test Organisation`

## 5. Fix TUI App Spec Inaccuracies

- [x] 5.1 Replace all occurrences of `ConnectFourApp` with `Connect4App` in `openspec/specs/tui-app/spec.md`
- [x] 5.2 Remove the duplicate draw-announcement scenario ("Status bar shows draw after the board fills") from the "Status bar shows current player" requirement in `openspec/specs/tui-app/spec.md`

## 6. Remove Redundant Board State Scenarios

- [x] 6.1 Remove the "last_move reflects the most recent column" and "last_move is updated after a successful drop" / "last_move is not changed after a rejected drop" scenarios from the "BoardState records the last successfully played column" requirement in `openspec/specs/board-state/spec.md`, retaining only the `None`-on-creation scenario

## 7. Code Quality

- [x] 7.1 Run `uv run ruff check` and fix any issues
- [x] 7.2 Run `uv run ty check` and fix any issues
