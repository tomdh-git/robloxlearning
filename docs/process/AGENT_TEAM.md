# Agent team

Who does what. **Which role works at which stage, on which model, with which inputs, outputs, gate and coordinator check: the stage table in `docs/system/README.md`.** This page defines the roles and the working rules; it doesn't repeat the table. Design rules live in `docs/system/RULES.md`.

## What outranks what
1. Safety, ethics and the user's latest words
2. **Simplicity** (word and idea budgets, cause test)
3. The loop is fun in grey blocks
4. Everything else: looks, effects, offers, extra depth

A user review of one game is about that game: carry its lesson to other games only in the scope it was given, and only through a general page.

## Models
| Model | Work |
|---|---|
| **Opus** | Anything needing taste or judgement: game, loop, style, new art, animation and effect design, economy, layouts, unclear bugs, every review |
| **Sonnet** | Building what Opus has laid out step by step |
| **Haiku** | Mechanical work: uploads, renaming, id tables, resizing, fixed checklists |

**Set the model on every agent you start** (`model`: `opus`, `sonnet` or `haiku`). Left empty, it inherits the coordinator's model, so build work quietly runs on the most expensive one.

Hand work down only when the plan gives exact files, names and values, pass or fail checks, and what to do when something doesn't fit (`docs/system/templates/BUILD_PLAN.md`). **At most three steps per run.** If a cheaper model fails a step twice, move it up.

## Roles
**Coordinator** (Opus, the main session)
- Runs the stage table, starts each agent with its inputs, and personally checks what the table's "coordinator" line lists before the next step: the first render of any new model, re-imported exports, changed screens, small code fixes.
- Writes picks and reasons into `HANDOFF.md` and keeps going; stops only where the stage table says.

**Researcher** (Opus)
- Studies live games **in this game's format**: charts and player counts of the day, the whole loop at 1, 10 and 60 minutes, and players' journeys (grinder, rare-chaser, social, spammer, builder, explorer; those the format has). Method: `docs/system/RESEARCH.md`. Flags anything about to be reused from an earlier game.
- Main output is **pictures with a lesson each**, in `games/<game>/media/refs/<topic>/` with an `INDEX.md`. Other roles work from these, never from memory. Also puts unlabelled stills for the independent reviewer at `%USERPROFILE%\reviewer_refs\<game>\<cycle>\`.
- Writes `games/<game>/SURPASS.md` (`RESEARCH.md` section 4).

**Designer** (Opus; often the coordinator)
- Writes the brief, the style bible and every build plan. Records every per-game decision with its evidence (`docs/system/DECISIONS.md`).

**Modeler**
- Tools: `docs/system/MODELING.md` "Tools". Method: `MODELING.md` (characters), `WORLD_KIT.md` (environment).
- Every model: part spec, black-outline test, part count, exported file re-imported and looked at. Anything that moves gets bones per limb, tail, ears and head.

**Animator** (after the models it needs)
- Follows `ANIMATION_AND_EFFECTS.md`: every object and state, no clipping, mute test, spectacle that scales with rarity or step size.
- Designs for the spammer too: common results are instant, rare moments and big milestones can't be skipped by accident.

**UI**
- One thing to press. Picture before word (`docs/system/SHOWING.md`). A custom display font that fits the references; avoid the most-used default fonts. Checks centring, upright phone, sideways phone and desktop.
- Owns screen changes and the lifecycle: loading, first frame, transitions, panels, coming back (`docs/system/LIFECYCLE.md`). Places the offers (`MONETIZATION.md`).

**Gameplay**
- Owns the loop, the numbers (simulator: weak, average, good, idle), first minute, saving, offers that really work, and the reasons to come back.

**Checker** (in-house, Opus, knows our docs)
- Runs `ELEMENT_AUDIT_SYSTEM.md` side by side with front-page games and the inspiration (every `SURPASS.md` row), plays as a new player, and sends each fault to its owner with the gap and the fix. Open FAILs never reach the user.

**Independent Reviewer** (Opus, knows nothing)
- Sees only the running game and unlabelled pictures of other live games. Starts negative, role-plays the game's target age range. `REVIEWER_BRIEF.md` word for word.

## Always
- One writer per file set and one agent per live app (Studio, Blender). Models before their animations.
- Save and log after every step. Fixed facts go in files, not messages.
- **Silence:** never play audio aloud. Mute and pause every video when a page loads, and close it after.
- **No desktop control** (computer-use, bringing windows to the front). Playing through the Studio MCP is allowed and expected: `docs/system/README.md` "Playing headlessly".
- No purchases, chat, sign-ins or exploit tools. No public publishing.
- **Builder run size** (observed 2026-12-17; recheck): builders tended to stop after about 200 tool calls and call it "out of budget". Give one animation step or two to three small fixes per run, say the budget is plentiful, and ask for the proof inside the same run.
