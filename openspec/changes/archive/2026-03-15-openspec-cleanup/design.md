## Context

The openspec directory holds the living specification for the Connect 4 project. Over time, several issues have accumulated:

1. `openspec/changes/add-mirror-auto-player/` was developed and archived as `2026-03-15-add-mirror-auto-player`, but the original working directory was never deleted, creating a confusing orphan.
2. `openspec/specs/mirror-player/` was written as a standalone spec, but MirrorPlayer is just another strategy implementing the `AutoPlayer` protocol — there is no reason to separate it from `auto-players`.
3. `openspec/specs/test-organisation/spec.md` has a `Spec:` prefix in its H1 title, inconsistent with all other spec files.
4. `openspec/specs/win-detection/` and `openspec/specs/draw-detection/` cover two small, tightly related pure functions in the same module area. Merging them into a single `game-logic` spec reduces navigation overhead.
5. `openspec/specs/tui-app/spec.md` refers to the app class as `ConnectFourApp` in the auto-player requirements, but the real class in `app.py` is `Connect4App`. The same spec also contains a duplicate draw-announcement scenario: it appears verbatim in the "Status bar shows current player" requirement and again in the standalone "Status bar shows draw message" requirement.
6. `openspec/specs/board-state/spec.md` has a dedicated "BoardState records the last successfully played column" requirement whose scenarios largely repeat what the "Dropping a token applies gravity" requirement already specifies. Only the `None`-on-creation scenario is unique to it; the others are redundant.

## Goals / Non-Goals

**Goals:**
- Remove the orphaned active change directory
- Consolidate MirrorPlayer documentation into the auto-players spec
- Fix the title formatting in the test-organisation spec
- Merge win and draw detection into a single game-logic spec
- Correct the class name in tui-app auto-player requirements (`ConnectFourApp` → `Connect4App`)
- Remove the duplicate draw-announcement scenario from tui-app
- Remove redundant `last_move` scenarios from board-state that duplicate drop() requirement coverage
- Leave all source code and tests completely untouched

**Non-Goals:**
- Adding new requirements or changing existing ones beyond inaccuracy corrections
- Modifying source code or test files
- Renaming spec directories beyond what the proposal outlines

## Decisions

**Merge mirror-player into auto-players, not a new file**
The `auto-players` spec already references `MirrorPlayer` in the `PLAYER_TYPES` registry requirement. Keeping a separate file creates split documentation for the same conceptual unit. All MirrorPlayer requirements slot naturally into the auto-players spec as an additional strategy requirement block.

**New spec name: `game-logic` (not `win-draw-detection`)**
`game-logic` is broader and forward-compatible — future additions like move validation could live here too. The name is still descriptive for its current contents.

**Delete, don't archive, the orphaned change**
The change is already in `archive/`. The active copy is an exact duplicate with no additional information. Archiving it again would create a second archive entry with no value.

**Fix class name as a MODIFIED requirement, not a new one**
`ConnectFourApp` is simply wrong — the class has always been `Connect4App`. This is an inaccuracy correction, not a behavioral change. The affected requirements keep their names and content; only the class name string changes.

**Remove the duplicate draw scenario, keep the unique "keys ignored" scenario**
The standalone "Status bar shows draw message" requirement adds exactly one unique scenario ("Column keys are ignored after a draw") on top of the duplicate announcement scenario. The unique scenario stays; only the verbatim duplicate is removed.

**Collapse board-state last_move redundancy, preserve the None-on-creation scenario**
The `None` default on creation is genuinely unique to the dedicated `last_move` requirement. The other two scenarios (`last_move updated on success`, `last_move unchanged on rejection`) are already fully covered by the `drop()` requirement. Removing only the duplicates keeps the spec self-consistent.

## Risks / Trade-offs

- Any external references to `openspec/specs/mirror-player/`, `openspec/specs/win-detection/`, or `openspec/specs/draw-detection/` by path will break → Risk is minimal since these are internal docs only; the openspec tool resolves specs by directory name.
- Delta specs in archived changes reference old spec paths → Archived changes are historical records and are not updated; this is acceptable and expected.
