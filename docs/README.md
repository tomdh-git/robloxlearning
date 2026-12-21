# Docs map

**To make a game, don't start here:** follow the stage table in `system/README.md`. It is the one read order and names the page for each stage. This page is a lookup for when you need one topic.

| I need to... | Read |
|---|---|
| Know what to do next, any game | `system/README.md` (stage table) |
| Know which choices change per game, and where they're recorded | `system/DECISIONS.md` |
| Avoid copying the last game; invent a twist | `system/IMAGINATION.md` |
| Choose a format | `trends/README.md`, then `trends/concept-playbook.md` |
| Study live games, beat the inspiration | `system/RESEARCH.md` |
| Invent and keep a look | `system/STYLE.md` |
| Show progress, choices or goals without text | `system/SHOWING.md` |
| Make a character or creature; which tool may make what | `system/MODELING.md`, toolkit `tools/blender/creature_kit/` |
| Build a world, props, ground and light | `system/WORLD_KIT.md`; image tools `tools/images/` |
| Fill in every moment from loading to coming back | `system/LIFECYCLE.md` |
| Rules for a craft job | `system/RULES.md` |
| Check our own work | `system/SEEING.md`, `process/ELEMENT_AUDIT_SYSTEM.md` |
| Run the independent review | `process/REVIEWER_BRIEF.md` |
| Roles and models | `process/AGENT_TEAM.md` |
| Animate or add effects | `process/ANIMATION_AND_EFFECTS.md` |
| Add paid items | `process/MONETIZATION.md` |
| Judge an outside tool | `process/TOOL_SCOUTING_QUEUE.md` |
| Know why a rule exists (history, not instructions) | `learnings/README.md` |
| Work on one game | `games/<game>/README.md` (not in git) |

Things only the user can do: `MANUAL_TODO.md` (repo root). `archive/` is history. Don't follow it.

## Keeping this usable
- **Base and decisions apart.** General pages hold method, gates, tests and measured facts. Per-game choices are listed in `system/DECISIONS.md` and recorded only in the game's folder.
- **No content from our own games on general pages.** No names, species, palettes, layouts or stories. A measured engine or tool fact stays, without the game. Illustrations are invented and labelled "illustration". Real external games may be named in `trends/` research notes, not as the basis of a rule.
- **One place per fact.** Link instead of repeating.
- **Replace, don't stack.** When a rule changes, edit the rule. No "update:" paragraphs.
- **Rules keep their trigger, not their story.** "Applies when ..." stays; the story goes in `learnings/`.
- When a plan is finished or replaced, move it to the game's `archive/` the same day.
- Ids, versions and "now" belong only in `HANDOFF.md`.
- Dated files (`YYYY-MM-DD_...`) record what was true that day.
- After a big cleanup, run a cold-start test: an agent with no context plans pass one of an invented game from the docs alone and lists gaps and contradictions.
- Evidence labels in trends: `PLAYED`, `INSPECTED`, `CHART-ONLY`. In dissections: SEEN, TOLD, GUESS.
