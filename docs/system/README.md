# The game system: how we make any Roblox game

This page is the **one read order**. `CLAUDE.md` sends you here; the stage table below names the page to read at each stage. Nothing else is required reading.

Two kinds of content live in these docs:
- **Base (every game):** method, stages, gates, tests, review rules, measured engine and tool facts, pipelines. Stated without reference to any game.
- **Decisions (change per game):** loop, stakes, realism level, art style, palette, camera, money mix and so on. Listed with their options in [DECISIONS.md](DECISIONS.md) and recorded only in the game's own folder. No decision has a default.

Earlier games' folders and `docs/learnings/` are history, not instructions. A clean agent never needs them.

## Starting a new game
1. Pick a folder name, `games/<game>/` (lowercase, dashes). Create the layout in [templates/GAME_README.md](templates/GAME_README.md) and copy that file to `games/<game>/README.md`.
2. Pause any other game: note its last state in `docs/archive/<date>_HANDOFF_<game>-paused.md`, then rewrite `HANDOFF.md` for the new game. `HANDOFF.md` is the only top-level file that names a game.
3. The Roblox place and universe are created by the user. Add it to `MANUAL_TODO.md` (place, upload folder for `games/<game>/`, API access, any input settings). Before any edit, confirm the open place by name and id with `list_roblox_studios`. Never reuse or edit another game's place.
4. Begin stage 1. Do not open other games' folders, even for "how we did it": everything reusable is on the general pages.

## Stage table
Owner roles are defined in [docs/process/AGENT_TEAM.md](../process/AGENT_TEAM.md). Model: **Opus** designs and reviews, **Sonnet** builds from a step-by-step plan, **Haiku** does mechanical work. Set the model on every agent you start. **Don't start a stage before the last gate is passed, and never polish what might be thrown away.**

| # | Stage | Owner, model | Read | Inputs | Output (all in `games/<game>/`) | Gate | Verified how (headless) | Audits and reviews that apply | User stop? |
|---|---|---|---|---|---|---|---|---|---|
| 1a | **Market and format** | Researcher, Opus | `docs/trends/README.md` (newest report, snapshot), `docs/trends/concept-playbook.md` | Theme or user request; newest snapshot. Refresh it first (`docs/trends/_TEMPLATE.md`) if it is over 2 weeks old **or** doesn't cover the theme's likely formats | `research/OPTIONS.md`: several scored options, one picked, with reasons | One format picked with today's evidence of its trend stage | Coordinator reads the options and scores against the snapshot | None | No: coordinator writes pick and reasons into `HANDOFF.md` and continues (unless the user asked to approve) |
| 1b | **Inspiration and dissections** | Researcher, Opus | [RESEARCH.md](RESEARCH.md), [IMAGINATION.md](IMAGINATION.md) part A (bias check) | The picked format. The inspiration is the user's named game, or else the top live game of that format | `research/dissections/<game>.md` (at least 3 in this format, one that failed), `SURPASS.md` (flaw hunt, worst first, plus strengths), `media/refs/<topic>/` with `INDEX.md`, bias-check answers | Every finding ends in a decision line. `SURPASS.md` rows each have a target and a check | Coordinator opens 5 reference pictures and 3 `SURPASS.md` rows and checks each has evidence labels | None | No |
| 2 | **Brief** | Designer (Opus) | [IMAGINATION.md](IMAGINATION.md) part B, [DECISIONS.md](DECISIONS.md) (play rows), [LIFECYCLE.md](LIFECYCLE.md), template [GAME_BRIEF.md](templates/GAME_BRIEF.md) | Stage 1 outputs | `GAME_BRIEF.md`: the inspiration's proven base, three different twists on top, the chosen one, every play decision with its evidence, lifecycle table | A stranger can say the game back from one sentence. 10-year-old and 20-year-old tests pass. Every play decision has a reason | Fresh Opus agent reads only the one sentence and says the game back | None | No: pick and reasons into `HANDOFF.md` |
| 3 | **Grey loop** | Gameplay, Sonnet (plan by Opus) | [RULES.md](RULES.md) "Loop and fun", "Simplicity", "Input and bugs"; template [BUILD_PLAN.md](templates/BUILD_PLAN.md) | Brief | `plans/GREY_LOOP_PLAN.md`; two playable grey-block versions of the chosen twist in the place; `BUILD_LOG.md` | An isolated reviewer picks one and wants another go. First reward or visible progress by the second try | Reviewer plays through the Studio MCP (see "Playing headlessly"). Coordinator watches the clip test (`SEEING.md` section 1) | Loop review only (isolated reviewer on play, not looks) | No |
| 4 | **Numbers** | Gameplay, Opus designs, Sonnet builds | [RULES.md](RULES.md) "Numbers" | Chosen grey loop | `sims/` (simulator, weak, average, good and idle players), `sims/REPORT.md` | First visible progress and longest gap meet the brief's targets (starting values below) | Simulator output checked against one real logged session | None | No |
| 5 | **Style bible and hero** | Designer (Opus); Modeler (Opus) for the hero | [STYLE.md](STYLE.md), [DECISIONS.md](DECISIONS.md) (look rows), [MODELING.md](MODELING.md), [SEEING.md](SEEING.md), template [STYLE_BIBLE.md](templates/STYLE_BIBLE.md) | Brief, `media/refs/` | `STYLE_BIBLE.md` with every look decision and reason; one hero object in `art_src/` and `exports/`; one screen finished; `MODEL_LOG.md` | Isolated picture reviewer scores the hero 70 or more beside live games | **Coordinator opens the first render of every new model** and the re-imported GLB render | Element audit on the hero; isolated picture review | No |
| 6 | **World and screens** | Modeler (world kit), UI; Opus designs, Sonnet assembles | [WORLD_KIT.md](WORLD_KIT.md), [SHOWING.md](SHOWING.md), `docs/process/MONETIZATION.md` | Style bible, grey loop | Kit spec and `layout.json` in `plans/`; uploaded pieces; screens within word budgets with offers placed | Real captures in the game's own light beside live games | Captures through the Studio MCP; subject-to-camera ray and clearance scan (`WORLD_KIT.md` section 8) | Element audit; monetization check starts here (first UI pass) | No |
| 7 | **Cast** | Modeler, Opus for the first two, then Sonnet from the recipe | [MODELING.md](MODELING.md) | Hero recipe in `STYLE_BIBLE.md` | Other characters and rare versions in `exports/`; fitting tables | Each named from its black outline; family line-up passes | Coordinator opens the first render of each new model | Element audit per model | No |
| 8 | **Motion and effects** | Animator; Opus designs sheets, Sonnet builds | `docs/process/ANIMATION_AND_EFFECTS.md` | Rigged models, state lists from Gameplay | State table and timing sheets in `plans/`; motion system in the place | Mute test passes; no empty states | Frame strips captured through the Studio MCP, sound off | Element audit (motion section) | No |
| 9 | **Finish** | Gameplay, UI; Sonnet from Opus plans | [LIFECYCLE.md](LIFECYCLE.md), `docs/process/MONETIZATION.md`, [RULES.md](RULES.md) "Money" | Everything above | Saving, sound, working offers (test purchases only), phone performance; `BUILD_LOG.md` | Every paid item followed to the end; every failure path tried | Test grants and Studio test purchases; save tests against a mock store | Element audit; monetization check | Only for manual steps (creating products), listed in `MANUAL_TODO.md` |
| 10 | **Judge** | Checker (Opus), then Independent Reviewer (Opus, `Explore` type) | `docs/process/ELEMENT_AUDIT_SYSTEM.md`, `docs/process/REVIEWER_BRIEF.md` | The running game; `SURPASS.md`; unlabelled reference stills outside the workspace | `media/audit/<cycle>/AUDIT.md`, reviewer report saved unedited in `media/audit/<cycle>/REVIEW.md` | No FAILs open. Ours wins every `SURPASS.md` row side by side and matches every strength | Side-by-side captures; reviewer plays through the Studio MCP | Full element audit, new-player pass, isolated review | Yes, before publishing (the user approves publishing) |
| 11 | **Learn** | Coordinator (Opus) | [RULES.md](RULES.md) "Adding one" | Cycle log | `docs/learnings/<date>_<game>_cycle-log.md`; general lessons moved into `docs/system/` with no theme words | The general pages are better than before | A fresh agent re-reads the changed page cold | None | No |

**Stages 5 to 10 repeat as build cycles** (Researcher refreshes references → Opus plans → builders build → Checker audits → fix → Independent Reviewer → fix → log). Each cycle ends with the cycle log (`docs/learnings/CYCLE_LOG_TEMPLATE.md`) and an updated `HANDOFF.md`.

**What the coordinator must personally check before the next step, always:** the first render of any new model; the re-imported export; one capture of every changed screen against its approved picture (`RULES.md` "Reviewing"); a builder's small code fixes (`RULES.md` "Agents and tools"). A builder's "done" is not proof.

## Playing headlessly
The Studio MCP's `start_stop_play`, `user_keyboard_input`, `user_mouse_input`, `character_navigation`, `execute_luau` and `screen_capture` **are** playing with real input. They are not desktop control, and reviewers use them. Desktop control (computer-use, bringing windows to the front) is never used. If `screen_capture` fails because Studio isn't in front, verify by measurement (rays, bounds, counts, logged numbers) and list the missing captures in `HANDOFF.md` for a session with the user present.

## User stops
Runs are autonomous. At the options stage and after the brief, the coordinator writes the pick and its reasons into `HANDOFF.md` and goes on. It stops only if the user asked to approve something, or for publishing, purchases, or steps only the user can do (`MANUAL_TODO.md`).

## Numbers in these docs
Each number is either **universal** (holds for any game, reason given) or a **starting value** (re-derive per game from its research and simulation, and write the game's value in its brief or style bible).
| Number | Kind | Why |
|---|---|---|
| At most 5 new ideas in the first minute | Universal | Short-term memory limit |
| Human reaction 0.2 to 0.3 s; warnings visible at least 0.6 s | Universal | Human reaction time |
| Phone check at about 380 px wide | Universal | Smallest common upright phone |
| HUD 5 to 7 items in normal play | Universal | Amateur-tell threshold seen across front-page games |
| Word budgets (home 12, action 5, reward 6, instruction 3) | Starting value | Count the words on the inspiration's screens; set the game's own |
| First visible progress under 60 s; longest gap under 4 min in the first 30 min | Starting value | Re-derive from the format's live games and the sim |
| Isolated hero score 70 or more | Starting value | Calibrate against the user's own scores when available |
| Upgrade steps at least 25% more | Starting value | Re-derive in the sim |
| Robux prices | Starting value | Re-derive from the format's live games |
| Engine limits (Beam draw distance, Highlight count, text size cap) | Universal, dated | Measured; recheck with `get_best_practices` when a build depends on one |

## Two kinds of work
- **Design (Opus):** decides what it looks like, how it plays and why. Ends in a plan with exact values and pass or fail checks.
- **Build (Sonnet or Haiku):** follows that plan. Where it would have to choose, it stops and asks.
- A design is ready to hand over when two different builders would make the same thing from it.

## Four questions at every step
1. **Would a studio ship this?** Look for the amateur tells (`SEEING.md` section 5) first.
2. **What can go?** Every review adds. Someone has to take away.
3. **Have I seen it running?** Not the code, not the Blender render, not the test result: the game, from the player's camera.
4. **What would someone who owes us nothing say?** If unsure, ask an isolated reviewer.

## Pages
[DECISIONS.md](DECISIONS.md) · [IMAGINATION.md](IMAGINATION.md) (bias check and new ideas) · [RESEARCH.md](RESEARCH.md) · [STYLE.md](STYLE.md) · [SEEING.md](SEEING.md) · [SHOWING.md](SHOWING.md) · [MODELING.md](MODELING.md) · [WORLD_KIT.md](WORLD_KIT.md) · [LIFECYCLE.md](LIFECYCLE.md) · [RULES.md](RULES.md) · templates: [game folder](templates/GAME_README.md), [brief](templates/GAME_BRIEF.md), [dissection](templates/GAME_DISSECTION.md), [style bible](templates/STYLE_BIBLE.md), [build plan](templates/BUILD_PLAN.md). Process: `docs/process/` (team, animation, money, audit, reviewer brief).

## What agent runs cost (measured, for planning)
| Job | Model | Minutes | Tokens |
|---|---|---|---|
| Effects research from stills | Opus | 8 | 196K |
| World kit, 22 pieces | Opus | 24 | 245K |
| World kit fix round, 33 pieces | Opus | 44 | 114K |
| First two characters in a new style | Opus | 22 | 261K |
| Fixing three characters and inventing rare versions | Opus | 21 | 136K |
| Next two characters from the recipe, with rare versions | Opus | 37 | 259K |
| Motion and effects sheets | Opus | 19 | 336K |
| Cutting a game down to simple | Sonnet | 40 | 167K |
| Importing five characters, checking eight screens | Sonnet | 34 | 339K |
| Isolated picture review | Opus | under 1 | 65K |
| Isolated play review | Opus | 11 | 225K |

Picture reviews are by far the cheapest way to find big problems. Use them early and often.
