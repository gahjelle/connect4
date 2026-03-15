## Why

The openspec directory has accumulated housekeeping debt: a change that was already archived still exists as an active change, spec files have inconsistent naming conventions, logically related specs are split into separate files, and several specs contain inaccuracies or redundancies introduced as requirements evolved.

## What Changes

- Delete `openspec/changes/add-mirror-auto-player/` — this change was already archived as `2026-03-15-add-mirror-auto-player` and the active copy is an orphan
- Merge `openspec/specs/mirror-player/spec.md` into `openspec/specs/auto-players/spec.md` — MirrorPlayer is just another auto-player strategy, not a separate capability
- Delete the now-redundant `openspec/specs/mirror-player/` directory
- Remove the `Spec:` prefix from the title of `openspec/specs/test-organisation/spec.md`
- Merge `openspec/specs/win-detection/spec.md` and `openspec/specs/draw-detection/spec.md` into a new `openspec/specs/game-logic/spec.md`
- Delete `openspec/specs/win-detection/` and `openspec/specs/draw-detection/` directories
- Fix `openspec/specs/tui-app/spec.md` class name: auto-player requirements use `ConnectFourApp` but the actual class is `Connect4App`
- Remove the duplicate draw-announcement scenario from `tui-app/spec.md` (present in both "Status bar shows current player" and the standalone draw requirement)
- Remove redundant `last_move` scenarios from `openspec/specs/board-state/spec.md` that are already covered by the `drop()` requirement

## Capabilities

### New Capabilities

- `game-logic`: Combined spec covering win detection (`check_winner`) and draw detection (`is_draw`) — replaces the separate `win-detection` and `draw-detection` specs

### Modified Capabilities

- `auto-players`: Absorb the `MirrorPlayer` requirements from the `mirror-player` spec
- `test-organisation`: Strip the erroneous `Spec:` title prefix
- `tui-app`: Fix `ConnectFourApp` → `Connect4App` in auto-player requirements; remove duplicate draw-announcement scenario
- `board-state`: Remove redundant `last_move` scenarios already covered by the `drop()` requirement

## Impact

- Openspec spec files only — no source code or test changes
- `openspec/specs/mirror-player/` directory removed
- `openspec/specs/win-detection/` and `openspec/specs/draw-detection/` directories removed
- `openspec/changes/add-mirror-auto-player/` directory removed
