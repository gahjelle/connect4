# The functional core carries no display text

Core domain types hold no human-facing strings. `Side` is a nameless enum (`Side.A`, `Side.B`) — not a dataclass with a `name` field. `Strategy` classes expose only `choose_column`; they carry no `default_name` label. Every presentation string — the default Player names ("Player A"/"Player B") and the strategy dropdown labels ("Computer (Random)") — lives in the shell, keyed back to the core type it describes.

**Why:** Presentation defaults baked into core types conflate identity with display and force the same strings to be duplicated at every UI site (the old `Player.name` was copied nine times across `main.py` and `screens.py`). Keeping the core text-free gives each display string exactly one home in the shell and lets the core stay a pure, framework-agnostic kernel: a `Side` is an identity, a `Strategy` is an algorithm, and neither knows how it is rendered. This is what lets the core be unit-tested with no notion of a screen.

**Rejected alternative:** Carrying a `name` on `Side` and a `default_name` on each `Strategy` (the pre-issue-#2 design). It is convenient — defaults sit next to the thing they name — but it pulls presentation into the core and was the root of the three-way "Player" smear that issue #2 set out to remove.

**Note:** This is surprising — a future reader will see a `Side` with no name and `Strategy` classes with no label and may "helpfully" re-add a `default_name`. Recorded to stop that re-coupling. (`Side`, `Player`, and `Strategy` are the glossary names; see CONTEXT.md.)
