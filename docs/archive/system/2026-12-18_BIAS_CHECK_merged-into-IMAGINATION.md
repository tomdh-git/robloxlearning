# Bias check: am I copying the last game?

Run this at stage 1 (before research) and again at stage 2 (before the brief is signed off). Write the answers into the brief. It takes ten minutes and saves a game.

## Why agents lean toward the last game
1. **Only one worked example.** Every example, table and picture in these docs came from game one (roll a snowball downhill, grab animals, luck decides finishes, pens, a Yeti hazard). Agents copy examples more than they follow rules.
2. **Rules without their scope.** User reviews of a throw-and-catch game became laws: "the player decides, then luck decides", "choices inside the ride as visible risk", aim tests, prep then luck. They are right for luck-result collectors and wrong or empty for many other formats.
3. **A skewed research corpus.** Our trend reports cover short-session collectors and throw, shoot and catch games. Growth, tycoon, obby, survival, horror and social games are thin. Agents design from what they have read.
4. **Priming.** HANDOFF, memory and the cycle logs talk about one game. The last thing read shapes the next idea.
5. **Re-deriving costs effort.** Reusing a proven loop, palette or offer list is cheap; asking "what does *this* game need?" is not. Under time pressure, agents take the cheap path.
6. **Gates written for one economy.** "First purchase under 60 s" assumes cash and a shop. A gate that doesn't fit the format quietly pushes the format toward the last one.

## Known leanings (check each)
| Leaning | Sounds like | Ask |
|---|---|---|
| Luck decides the result | "Rarity roll on every reward" | Does this game's fantasy need luck at all? Growth, skill and building games may not |
| Collector loop | "Grab things, pen them, they earn" | Is collecting the player's fantasy, or a habit from last time? |
| Run or ride | "One run down a course, then home" | Is the core verb a journey? If not, what is it? |
| Hazard chasing you | "A big monster threatens the haul" | Does danger belong here, and what kind (time, rival, environment, none)? |
| Hold to charge | "Hold to pack, release to go" | What is this format's natural input? |
| Snowy, blue-white, cosy | Ground colour and light copied | Did the theme choose these, or did memory? |
| Same offers | "x2 Cash, Auto Collect, server event" | Which limits does *this* loop really have? Price those |
| Same screens | Haul row, pens, upgrade button | What does this player need to see? |

## Questions before the brief
1. What is the **player fantasy** in one line, before any mechanic? ("I grow from tiny to huge", "I build an empire", "I escape", "I'm the scary one".)
2. What is the **format's core verb**, from its format note, not from our last game?
3. List three things from game one I'm about to reuse. For each: would I pick it if game one never existed?
4. Which rules in `RULES.md` are marked for a format? Does mine match that format?
5. Does the research corpus cover my format with at least three dissections? If not, research it first (`RESEARCH.md`).
6. Have I produced three very different loops (`IMAGINATION.md`) before choosing?

## Craft carries over; content doesn't
Don't throw away how we learned to make things good while avoiding what we made. **Keep:** modeling recipes and toolkits (`MODELING.md`, `tools/blender/creature_kit/`), effect recipes, audit and review methods, sim methods, import pipelines. **Don't copy:** the last game's loop, theme, characters, palette, offers or screens. Telling agents to ignore a past game's folder also hides its craft: move craft into `docs/system/` or `tools/` first, then say "ignore its content". (2026-12-18: the first roly poly bug looked worse than game one's animals because the modeling recipe sat in game one's folder and the modeler was told to ignore it.)

## Rules
- **Every example table shows at least two very different games.** If only one game is available, add a clearly marked illustrative example from another format, never a lone copy of the last game.
- **Every format-specific rule says its scope** in its first words ("For luck-result games:", "For anything aimed:").
- **State a rule by what it protects** where possible. "The player sees their choice cause the result" holds everywhere; "luck decides after prep" is one way to do it.
- **A reused element needs a reason in the brief,** written as "kept from game one because ...".
