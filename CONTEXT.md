# Connect 4

A terminal Connect 4 game playable against another person or the computer. This glossary fixes the language used across code, specs, issues, and tests.

## Language

**Side**:
One of the two fixed identities in a game — `Side.A` or `Side.B`. A Side owns cells, takes turns, and can win. There are always exactly two, and they never change within or between games. (Code today: the `Player` dataclass with a `name` string; target: a `Side` enum carrying no display text — see issue #2.)
_Avoid_: Color, token color, team, `PLAYER_A`/`PLAYER_B` (the old dataclass-era spelling).

**Player**:
The participant occupying a Side for a session — either Human or Computer. A Player has a display name and, when a Computer, a Strategy. Players are configured once before the first game and persist across games in the session. (Code today: the `PlayerInfo` dataclass in the shell; target: a `Player` dataclass in `core/player.py` holding a `name` and an optional `Strategy` instance — see issue #2.)
_Avoid_: Participant, user, opponent (when you mean the configured occupant), `PlayerInfo`.

**Human** / **Computer**:
The two kinds of Player. A Human chooses columns through the UI; a Computer chooses them via a Strategy. "Human" is also the registry label for a Player with no Strategy.

**Strategy**:
The algorithm a Computer Player uses to choose a column — Random, Blocker, Mirror, or Minimax. Interchangeable; a Player has at most one. Strategies carry no display label — the human-facing dropdown labels (e.g. "Computer (Random)") live in the shell. (Code today: the `AutoPlayer` protocol and the `*Player` classes in `core/auto_players/`; target: a `Strategy` protocol and `*Strategy` classes in `core/strategies/` — see issue #2.)
_Avoid_: AutoPlayer, bot, AI, difficulty.

### Board

**Board**:
The 7-column × 6-row playing field of Cells. The immutable snapshot of the Board mid-game (cell ownership, whose turn, last column) is the `BoardState` in code.
_Avoid_: Grid (when you mean the field a person sees), field.

**Cell**:
A single position on the Board. Empty, or owned by one Side.
_Avoid_: Slot, square, space.

**Token**:
A Side's occupancy of a Cell — the piece a Player drops. A Token belongs to exactly one Side.
_Avoid_: Piece, disc, chip, checker, counter.

**Drop**:
The act of placing the current Side's Token into a Column. Gravity settles it into the lowest empty Cell. A full Column rejects the Drop.
_Avoid_: Play (as a verb), place, insert, move (as a verb).

**Gravity**:
The rule that a dropped Token falls to the lowest empty Cell in its Column.

**Turn**:
One Side dropping one Token. Turns alternate between the two Sides until a win or Draw. The Column of the most recent Turn drives the last-played highlight. (In code this Column is the `BoardState.last_move` field; target: `last_column`, since it holds a Column index, not a move — see issue #2.)
_Avoid_: Move, ply, go.

**Cursor**:
The keyboard-selected Column, shown as `< N >` in the column labels. Moved with ←/→, dropped into with Enter.
_Avoid_: Selection, pointer.

### Outcomes

**Winning line**:
The four connected Cells (horizontal, vertical, or diagonal) of one Side that end a Game in a win.
_Avoid_: Four-in-a-row (as a noun for the cells), streak, run.

**Draw**:
A Game that ends with every Cell filled and no Winning line.
_Avoid_: Tie, stalemate.

**Start player**:
The Side that takes the first Drop of a Game. It alternates each Game within a Session.
_Avoid_: First player, opener.

### Session

**Game**:
One play from an empty Board to a win or Draw.
_Avoid_: Round, match.

**Session**:
A single run of the app. The two Players (names and Strategies) are configured once and persist for every Game in the Session.
_Avoid_: Match, series.
