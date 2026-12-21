# Surpass the inspiration, and show information without text (2026-12-17)

**User direction (loose, not a spec):**
1. The inspiration (a live grow-and-evolve game) "looks really vibecoded, not like an actual studio". Our front-page game should surpass the game we base it on; put that in the general method and in our passes.
2. Find interesting, creative ways to relay information (for example a tech tree), make them look good, and generalise it.

**Why the user says it (my reading):** a hit can still be amateur. Copying a hit's format brings its amateur habits with it, and the user wants a game that looks made by people who knew what they were doing. Second, every earlier fix added text; the user wants information shown, not explained.

Game-specific results: `games/roly-poly/SURPASS.md` (17 flaws, 11 strengths, old-place flaws), pictures in `games/roly-poly/media/refs/ui_info/` with `INDEX.md`, clean copy in `media/refs_clean/ui_info/`.

## Changes to the general docs

### `docs/system/RESEARCH.md`: new section 4 "Find the inspiration's ceiling"; reference library asks for weak beside strong
- **What:** every reference gets a flaw hunt into `games/<game>/SURPASS.md` (flaw, evidence, what a studio does, our target, check) plus a list of its strengths. Sections renumbered 5 to 8.
- **Why:** user point 1.
- **Effect:** research ends with a table of things to beat, not only things to copy.
- **Why it was missed before:** research asked "what do winners do?" and treated winners as the bar. A winner's success was read as proof of its craft.
- **Rule for next time:** the inspiration is the floor; match every strength, beat every flaw, each with a check.

### `docs/system/templates/GAME_DISSECTION.md` and `GAME_BRIEF.md`
- **What:** dissection fields for how a game shows information, amateur tells, what a studio would do and how we beat it, and strengths to match. Brief line: "Where we surpass the inspiration (top 5, each with its check)".
- **Why:** a template field is the only way a habit survives a cold start.
- **Effect:** every dissection and brief now carries the flaw hunt.
- **Why it was missed before:** templates were written to capture what works.
- **Rule for next time:** when a habit matters at a stage, put a field for it in that stage's template.

### `docs/system/SEEING.md`: section 5 "Amateur tells"; Neighbour look includes the inspiration; self-review uses both
- **What:** one table of tells by area (whole, defaults, screens, world and models, motion and sound, outside the game, money), each with what a studio does. Links to the direction-shift learnings and the audit instead of repeating them.
- **Why:** user point 1, and the 2026-12-14 "AI-coded" verdict lived only in a dated learning and scattered rubric lines.
- **Effect:** one list used on our work and on every reference. Sums up as "would a 13 to 17 year old screenshot this to mock it?".
- **Why it was missed before:** AI tells were filed as one game's review findings, not as a reusable checklist; the seven looks catch defects, not missing ownership.
- **Rule for next time:** when a review names a kind of failure, turn it into a list in `SEEING.md`, not only rubric lines.

### `docs/process/ELEMENT_AUDIT_SYSTEM.md`
- **What:** the inspiration's version joins reference pairing; new lines: no engine defaults in view, amateur tells, one message and one layer, numbers mean something, labels match state, control states, progress shown; new section "Store art and outside the game"; a "Where the lines came from" row.
- **Why:** the user should never have to name these.
- **Effect:** the Checker fails a screen for clutter, stacked popups, stock materials, meaningless numbers and mismatched store art.
- **Why it was missed before:** the rubric judged each element alone and against front-page games, never against the game we started from, and never the store page.
- **Rule for next time:** every element is judged against the real world, the front page and the inspiration.

### `docs/system/README.md`
- **What:** stage 1 makes `SURPASS.md`; stage 2 brief includes where we surpass; stage 6 uses `SHOWING.md`; stage 10 adds a side-by-side against the inspiration that we must win row by row. "Four questions", the first being "Would a studio ship this?". `SHOWING.md` added to the read order.
- **Why:** gates decide what actually happens.
- **Effect:** a game can't pass Judge while it loses any row to its inspiration.
- **Why it was missed before:** Judge compared with live games in general, so matching the closest rival counted as passing.
- **Rule for next time:** the gate names the comparison.

### New `docs/system/SHOWING.md`; `docs/system/RULES.md` sections "Information" and "Beating the inspiration"
- **What:** a channel ladder (world, motion, shape, number, word), 12 patterns each naming what it protects, a recipe for a progression tree, Roblox build notes checked against the engine docs today, a checklist and anti-patterns. RULES got 7 information rules and 4 surpass rules.
- **Why:** user point 2.
- **Effect:** screens are designed from "which channel" instead of "which text".
- **Why it was missed before:** our UI notes covered layout, fonts and juice, but not how to choose the channel for a fact or how to draw a tree.
- **Rule for next time:** every fact on screen states its channel and why the step above couldn't carry it.

### Also: `docs/system/LIFECYCLE.md` (icon row, new "progress so far" row), `docs/process/AGENT_TEAM.md` (Researcher writes `SURPASS.md`; Checker compares with it), `docs/README.md` (two map rows), new craft note `docs/trends/knowledge-graph/craft/Progression Maps and Trees.md`.
- **Why:** the same thinking applies to the icon, store page, loading and the team's roles.
- **Rule for next time:** after adding a habit, ask which other moments and roles it applies to.

## Which look should have caught it
The Neighbour look, if it had included the inspiration. It now does.

## Not changed, proposed instead
`docs/process/REVIEWER_BRIEF.md` must stay word for word, and `CLAUDE.md` is the user's. Proposed edits are in the report to the coordinator.
