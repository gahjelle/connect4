# Connect 4 — Possible New Features

| ID  | Short Name               | Category   | Description                                                                                                                                               | Done |
| --- | ------------------------ | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ---- |
| F02 | draw-detection           | Core       | Detect and announce a draw when the board is full with no winner; currently the game may not handle this case explicitly.                                 | [ ]  |
| F03 | new-game-shortcut        | UX         | Add a keyboard shortcut (e.g. `r`) to restart the game without going back through the name-entry screen, reusing the current player settings.            | [ ]  |
| F25 | first-player-choice      | UX         | On the name-entry screen, let players choose who moves first or select random; currently the first-named player always goes first.                        | [ ]  |
| F08 | keyboard-column-nav      | UX         | Let players navigate columns with `←`/`→` arrow keys and confirm with `Enter`, in addition to the existing 1–7 number shortcuts.                        | [ ]  |
| F14 | help-screen              | UX         | Add an in-game help overlay (toggled with `?`) that lists all keyboard shortcuts and a brief explanation of the rules.                                    | [ ]  |
| F13 | auto-player-delay-config | UX         | Let users configure the auto-player move delay (currently hardcoded at 0.5 s) via a setting on the name-entry screen.                                    | [ ]  |
| F06 | auto-player-depth        | Core / UX  | Expose the minimax search depth as a configurable option on the name-entry screen so users can choose difficulty (e.g. Easy / Medium / Hard).             | [ ]  |
| F12 | move-history-display     | UI         | Show a compact move history (list of column numbers played) in a sidebar so players can review the game progression.                                      | [ ]  |
| F07 | column-preview           | UI         | Show a preview token at the top of the hovered/selected column as the player navigates with arrow keys, making the intended drop visually clear.          | [ ]  |
| F27 | opening-hint             | UI         | During the first few moves, show a subtle indicator on strategically strong columns (e.g. centre) to help beginners understand Connect 4 principles.     | [ ]  |
| F01 | win-highlight            | UI         | Highlight the four winning tokens visually (e.g. distinct color or border) when the game ends, so the winning line is immediately obvious.                | [ ]  |
| F17 | color-theme              | UI         | Let each player pick a token color from a palette on the name-entry screen instead of the fixed red/yellow defaults.                                     | [ ]  |
| F18 | move-timer               | UX         | Display per-move elapsed time and total game time on the status bar; optionally enforce a configurable per-move time limit.                               | [ ]  |
| F04 | score-tracker            | UX         | Track and display win/loss/draw counts across multiple rounds in a session; reset when players change.                                                    | [ ]  |
| F09 | game-over-screen         | UI         | Show a dedicated end-of-game overlay/screen announcing the winner (or draw) with options to play again or quit, replacing the current status-bar message. | [ ]  |
| F05 | undo-move                | UX         | Allow the current human player to undo their last move (one level of undo) by pressing `u`; disabled when it is the computer's turn.                     | [ ]  |
| F24 | export-game              | UX         | Export the completed game as a column-number sequence (e.g. `4 4 3 5 …`) to the clipboard or a file for sharing or later analysis.                       | [ ]  |
| F19 | hint-request             | Core / UX  | Allow a human player to press `h` to request a hint; highlight the column the minimax engine would choose without committing to the move.                | [ ]  |
| F23 | eval-display             | Core / UI  | Show the minimax evaluation score or a visual evaluation bar alongside the board so players can see how the engine assesses the current position.         | [ ]  |
| F10 | two-auto-players         | Core / UX  | Allow both players to be auto-players so you can watch computer vs computer; add a speed control or step-by-step mode for observation.                    | [ ]  |
| F16 | animated-drop            | UI         | Animate the token visually falling down the column cell by cell when dropped, giving satisfying feedback before the board updates.                        | [ ]  |
| F11 | board-size-config        | Core / UX  | Make the board dimensions configurable (e.g. 6×7 standard, 7×8, 5×6) via a setting on the name-entry screen; core already uses a dict-based grid.       | [ ]  |
| F15 | accessibility-labels     | UI         | Announce moves and game events to screen readers via Textual's accessibility hooks; add ARIA-style labels to board cells.                                 | [ ]  |
| F20 | game-replay              | UX         | After a game ends, let players step through every move with `←`/`→` arrow keys to review how the game unfolded.                                         | [ ]  |
| F21 | persistent-stats         | Core / UX  | Save win/loss/draw statistics to a local file so records survive across sessions; display lifetime totals alongside session counts.                       | [ ]  |
| F22 | tournament-mode          | UX         | Add a best-of-N series mode: track the series score, swap who goes first each round, and declare a series winner when one player reaches ⌈N/2⌉ wins.     | [ ]  |
| F26 | pause-save               | UX         | Pause mid-game with `p` and save the full board state to disk; resume the saved game from the start screen so progress is never lost.                    | [ ]  |
