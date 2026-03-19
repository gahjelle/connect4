## Why

When replaying games with the same players, Player A always starts, giving them a structural first-mover advantage. Alternating the start player between games is standard Connect 4 practice and makes rematches fairer.

## What Changes

- When a new game begins with the same players (i.e. `n` is pressed), the player who did **not** start the previous game starts the new one.
- The first game of a session is unaffected — Player A starts as before.
- The status bar reflects the correct starting player after each reset.
- Auto-player first-move scheduling after a new game uses the new start player, not always Player A.

## Capabilities

### New Capabilities

- `start-player-alternation`: Tracks which player started the current game and derives the correct start player for the next game.

### Modified Capabilities

- `tui-app`: The "new game" requirement currently states the board resets and "the status bar SHALL show the first player's name". This must change: after the first game, the start player alternates, so the status bar must show the new start player's name and auto-player scheduling must use the new start player.

## Impact

- `src/connect4/app/` — `Connect4App` needs to track start-player state and apply alternation on new-game.
- No changes to `src/connect4/core/` — this is purely a shell-level concern.
- Snapshot tests will need updating because the initial status bar text after a new game may change.
