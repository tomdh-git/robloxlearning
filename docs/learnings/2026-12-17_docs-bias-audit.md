# Docs bias audit: making the system fit any game (2026-12-17)

**Front-page estimate:** not a game cycle; no score. **Driven by:** the user asking why agents lean toward game one ("roll a snowball downhill, grab animals, luck decides finishes, pens, Yeti") and wanting docs that fit any Roblox game, starting with a grow-and-evolve game.

## Why agents lean toward the last game
1. **One worked example.** Every example table came from game one. Agents copy examples more than rules.
2. **Rules without scope.** Reviews of a throw-and-catch game became universal: "decide, then luck decides", "choices inside the ride as visible risk", aim tests, prep then luck.
3. **Research corpus skew.** Both trend runs are short-session collectors and throw, shoot and catch games. Only one format note (Plus One Evolution) covers growth.
4. **Priming.** HANDOFF, memory and cycle logs are all about game one.
5. **Re-deriving costs effort.** Reusing a proven loop is the cheap path.
6. **Gates for one economy.** "First purchase under 60 s" assumes cash and a shop.

## Changes

#### New: `docs/system/BIAS_CHECK.md`
- **What:** a ten-minute check at stages 1 and 2: why agents copy, a table of known leanings with a question each, six questions, four rules (two-game examples, scoped rules, state what a rule protects, reasons for reuse).
- **Why:** nothing told an agent to notice it was copying.
- **Effect:** a new brief has to say what it kept from game one and why.
- **Why missed before:** with one game, every example looked general.
- **Rule for next time:** every example table shows at least two very different games (`docs/README.md`, "Keeping this usable").

#### New: `docs/system/IMAGINATION.md`
- **What:** start from the player fantasy and the format's core verb; three very different loops; borrow from outside the genre; the 10-year-old and 20-year-old tests; psychology notes as ingredients. Its example uses a fantasy unlike any game we are making, so it can't become the next anchor. A separate page: BIAS_CHECK stops and checks, the concept playbook (in `docs/trends/`) picks a format, this invents inside one.
- **Why:** the system said how to research and judge, not how to invent.
- **Effect:** stage 2 now produces three loops before one brief.
- **Why missed before:** game one's loop was found by trial (three prototypes in the fifth review), never written as a method.
- **Rule for next time:** three loops before choosing (`RULES.md`, Loop and fun).

#### Format-neutral gates (`docs/system/README.md`)
- **What:** read order adds BIAS_CHECK and IMAGINATION; stage 1 needs dissections in this game's format; stage 2 needs a fantasy and three loops; stage 4's "first purchase under 60 s" became "first visible progress within 60 s" (a purchase is one kind); LIFECYCLE "First win" now includes visible progress.
- **Why:** a gate built for a cash shop pushed every game toward one.
- **Effect:** a growth, tycoon or obby game can pass the gates on its own terms.
- **Why missed before:** gates were written after one game.
- **Rule for next time:** a gate names what it protects, then lists format examples.

#### Scoped rules (`RULES.md`, `AGENT_TEAM.md` design principles, `SEEING.md`)
- **What:** "decide, then luck decides" became "the player sees their choice cause the result", with the luck version scoped to luck-result games. "No swaying meter" keeps an exception where timing is the fun. "Choices as visible risk" scoped to run or ride games. Aim tests scoped to aimed or steered things; track rides to tracks. "Controls never grow" notes the move-mastery exception. AGENT_TEAM adds: a user review of one game carries its lesson only in its scope.
- **Why:** these came from reviews of a luck collector and read as laws.
- **Effect:** the lesson stays; other formats protect the same thing their own way.
- **Why missed before:** rules were promoted to `docs/system/` without asking which games they hold for.
- **Rule for next time:** scope in the first words, plus what it protects (`RULES.md` header, cycle log template).

#### Two-game examples (`STYLE.md`, `MONETIZATION.md`, `ANIMATION_AND_EFFECTS.md`)
- **What:** STYLE's decision table has game one plus an illustrative factory tycoon and night obby. MONETIZATION keeps every game-one row, labelled, adds illustrative grow, tycoon and obby rows, a "find this game's offers" step, and notes the prices come from throw and catch games. ANIMATION's state table uses generic rows with game-one and other-format examples; spectacle scales with rarity or step size.
- **Why:** single-game tables were the strongest anchor.
- **Effect:** no snow detail lost; each now sits beside another format.
- **Why missed before:** examples were written while building game one.
- **Rule for next time:** mark unbuilt examples as illustrative.

#### `ELEMENT_AUDIT_SYSTEM.md` merged into one rubric
- **What:** six stacked dated sections ("added after...", "these override any earlier scoring") merged into one pipeline, one rubric by element type, one new-player pass and one grading section. The dates moved to a "Where the lines came from" table. Game-one states are examples; the luck intent question is scoped.
- **Why:** it broke the docs' own "replace, don't stack" rule, and readers had to work out which section won.
- **Effect:** one place per check; nothing removed.
- **Why missed before:** each review appended instead of editing.
- **Rule for next time:** a new rubric line goes in its section plus one row in the history table.

#### Research coverage (`RESEARCH.md`, templates)
- **What:** check the corpus covers this format (three dissections) before borrowing answers. Brief template adds fantasy, bias check, three loops, the two tests, and "luck: or nothing". Dissection template adds format, fantasy and skill/luck/time.
- **Why:** agents designed from the only research there was.
- **Rule for next time:** research the new format before designing it.

## Not changed (owned by others)
`CLAUDE.md`, `HANDOFF.md`, memory, `docs/trends/`. Proposals went to the coordinator.

## For any game
Lessons above are already in `docs/system/`. Seeing: added the "Copying the last game" trap to `SEEING.md`.
