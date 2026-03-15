## Why

The current game offers no way to restart or abandon a match, and forces the generic names "Player A" and "Player B" on all players. Adding these conveniences makes the game feel complete and personalised, and removes friction when players want to play again.

## What Changes

- Players can enter custom names before the game starts (defaults remain "Player A" / "Player B").
- A key binding lets any player abandon the current game and start a new one at any time.
- When a game ends (win or draw), players are offered a "play again" prompt to start a fresh game without restarting the app.
- The board full condition with no winner is recognised and announced as a draw.

## Capabilities

### New Capabilities

- `draw-detection`: Pure function that detects whether the board is completely full with no winner (a drawn game).
- `player-names`: UI screen that collects player names before the first move, with defaults "Player A" and "Player B".

### Modified Capabilities

- `tui-app`: Adds abandon-game key binding, post-game restart prompt, and draw state messaging to the status bar.

## Impact

- `src/connect4/core/` — new `draw` module with a `is_draw` pure function.
- `src/connect4/app.py` and `connect4.tcss` — name-entry screen, abandon binding, post-game new-game prompt.
- `tests/` — new unit tests for draw detection; snapshot tests will need updating for new UI states.
