# Imagination: avoid copying the last game, then invent on top of a proven base

Part A is a stop-and-check, run at stage 1b and again before the brief is signed off. Part B is how to invent the game at stage 2. Write the answers of both into `GAME_BRIEF.md`.

The order is fixed: research → the playbook picks the format → the inspiration is the top live game of that format (or the one the user names) → flaw hunt (`SURPASS.md`) → brief. Invention happens **on top of** the inspiration's proven base, not instead of it.

## Part A: bias check

### Why agents lean toward the last game
1. **Few worked examples.** Agents copy examples more than they follow rules. That's why general pages carry no examples from our own games.
2. **Rules without their scope.** A user review of one game turns into a "law" for all games. Check the scope written on each rule.
3. **A skewed research corpus.** Agents design from what they have read. If the format is thin in `docs/trends/`, research it first.
4. **Priming.** The last thing read (handoff, logs, memory) shapes the next idea.
5. **Re-deriving costs effort.** Reusing a loop, palette or offer list is cheap; asking "what does *this* game need?" is not.
6. **Gates written for one economy.** "First purchase under 60 s" assumes a shop. A gate that doesn't fit the format pushes the format toward the last one. Gates in the stage table are starting values.

### Leanings to check
| Leaning | Sounds like | Ask |
|---|---|---|
| Luck decides the result | "A rarity roll on every reward" | Does this fantasy need luck at all? |
| Collector loop | "Grab things, store them, they earn" | Is collecting the player's fantasy, or a habit? |
| Run or ride | "One run down a course, then home" | Is the core verb a journey? |
| Hazard chasing you | "A big monster threatens the haul" | Does danger belong here, and what kind? |
| Hold to charge | "Hold, release to go" | What is this format's natural input? |
| Same look | Ground colour, light and face style carried over | Did the theme and references choose these, or memory? |
| Same offers | Same pass list as last time | Which limits does *this* loop really have? |
| Same screens | Same HUD rows | What does this player need to see? |

### Questions
1. What is the **player fantasy** in one line, before any mechanic?
2. What is the **format's core verb**, from its note in `docs/trends/knowledge-graph/formats/`?
3. List anything from an earlier game you're about to reuse. Would you pick it if that game never existed? If yes, write "kept because ..." in the brief.
4. Which rules in `RULES.md` are scoped to a format? Does this game match that format?
5. Does the research cover this format with at least three dissections? If not, do them first.
6. Is every row of `DECISIONS.md` answered from this game's evidence?

### Craft carries over; content doesn't
Keep the method: modeling recipe and toolkit, effect recipes, audits, sims, import pipelines. These all live on general pages and in `tools/`. Never copy an earlier game's loop, theme, characters, palette, offers, screens or decisions. Craft that still sits only in a game's folder must be moved to `docs/system/` or `tools/` (with no theme words) before telling agents to ignore that folder.

### Rules for writing general pages
- No examples from our own games. Use a short neutral illustration, labelled "illustration", or none.
- Every format-specific rule says its scope in its first words ("For luck-result games:", "For anything aimed:").
- State a rule by what it protects where possible, so other formats can protect the same thing their own way.

## Part B: inventing the game

### 1. Start from the fantasy
1. Write the **player fantasy** in under ten words: who I am and what I get to feel.
2. Find the **format's core verb** in its format note. If no note fits, research three games of the format and write the verb yourself.
3. Ask what the fantasy looks like at second 5, minute 10 and hour 1. Mechanics come last, chosen to serve it.

Start from "what would this player brag about?", never from "what did the last game have?".

### 2. The base, then three twists on top
1. **Copy the inspiration's proven base first:** its loop, stakes and progression (`RULES.md` "Simplicity"). Don't redesign the base to be "nicer" without evidence it's more fun.
2. **Write three very different twists** on top of that base: three one-paragraph ideas that each change the core twist (what's new, where the risk is, what luck does or doesn't, what grows, who else is involved). They differ in the core verb only when there is no inspiration or the user asks for a new format.
3. **Grey-box two versions** of the strongest twist, or the two strongest twists (stage 3). An isolated reviewer picks one.

Illustration (an invented theme, "be the richest on the server", base = a tycoon): twist 1, customers who argue and must be calmed (risk: losing them); twist 2, players trade buildings (other players are the content); twist 3, a nightly heist on everyone's vault (risk: being robbed).

### 3. Borrow from outside the genre
For each twist, name one thing taken from somewhere else: another Roblox format, a board game, a toy, a sport, a nature film, a playground game. Write what it teaches, not what it looks like. Copy formats and mechanics, never names, characters or art.

### 4. Two tests for every idea
- **The 10-year-old test:** what would a 10-year-old tell a friend, in one sentence? "You press a button and numbers go up" fails.
- **The 20-year-old test:** what would a 20-year-old find clever? A twist, a system that combines, a joke, a choice with weight. If nothing, it's a reskin (`Clones Lose Twists Win`).

### 5. Psychology notes are ingredients
`docs/trends/knowledge-graph/Psychology Index.md` lists why games pull people in.
1. Pick the **two or three** effects the fantasy naturally gives (growth gives Competence and Mastery, Future-Self Framing; a hunt gives Curiosity Gap; a base gives Sunk Cost and Endowment).
2. For each, write the moment in the loop where the player feels it. No moment, no ingredient.
3. Add one the format usually lacks, as the twist.
4. Check every ingredient against `Ethics and Guardrails`. Players are mostly minors.

### 6. Keep what is proven, change what is habit
Base rules in `RULES.md` hold for any game. Rules scoped to a format are optional until this game's evidence asks for them. When in doubt, ask what the rule protects and protect that.
