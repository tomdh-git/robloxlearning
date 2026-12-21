# Agent team for each build cycle

From the user, 2026-12-14 at 14:20. Progress then was about **20% of a real game**, and the last 80% is the hardest part. These roles are a way of thinking, not a rigid checklist: adapt them every cycle.

**Goal for the next iterations:** the game looks like a headliner, not something thrown together. Zero small artifacts reach the user: no sideways pointer arrows, no off-centre components, no wrong signs, no duplicated parts.

## Roles

### 1. Researcher (runs first, feeds everyone)
- **Reads our docs first:** `docs/trends/`, the craft notes, the cycle logs and the reviews.
- **Then studies close, adjacent games** by playing or watching them: effects, animations, gameplay, little details, UI. Sources: computer use in the Roblox app when the user is at the desk, the built-in browser, YouTube gameplay frames, store pages.
- **The main output is VISUAL guides,** not just text. Build a reference library at `games/<game>/media/refs/<topic>/` (models, animations as frame strips, UI screens, VFX frame strips, world shots), and add an `INDEX.md` per topic saying what each image shows and what to copy or beat.
- Writes new findings into the knowledge graph.
- The other agents get their references from here, never from memory.

### 2. Modeler
- Builds in the **live Blender MCP** (with `look`). `generate_3d` is allowed as a base. Use Sculta only for simple props. No headless scripts.
- **Token-efficient, but detailed where it matters.**
- **Looks at the Researcher's visual refs and tries to one-up them.**
- Every model gets an anatomy or part spec, a silhouette test and a part-count check, then the element audit.

### 3. Animator
- **Almost everything moves or has states:** critters (idle bob, look-around, hop, flinch, frozen), the Yeti (idle, stomp-in, roar, flinch, defeat), globes (wobble, sparkle), UI (pop-in, squash on press, idle breathing), props (sway, flicker), signs (swing).
- **Nothing is linear.** Use easing with overshoot and squash, varied timing, and random offsets, so it feels alive and bouncy, not robotic.
- Uses the Roblox animation tools (`generate_animation` and AnimationGraphs, checked via best practices) or tweened CFrame procedural motion where rigs don't exist.

### 4. UI agent
- Owns icons, visual clutter, on-screen ideas, fonts, sizes and **centring and alignment**.
- Watches for oversized text taking up too much screen. Checks every UI state at phone and desktop size against the Researcher's UI refs.

### 5. Gameplay agent
- Makes the loop **play like a headline game**: pacing, goals, rewards, events and social features, compared with the refs.
- Owns the economy simulation, onboarding, and the reasons to stay and come back.

### 6. Reviewer (does most of the work)
- Checks every element against **real front-page games** (the Researcher's refs, plus fresh captures if needed), not just the rubric. It then tells each sub-agent exactly **what differs**: element, reference image, the gap, and the fix. Builders work from that diff.
- Runs the **element audit** (`ELEMENT_AUDIT_SYSTEM.md`) on everything, plus the age-persona play review (13–17).
- **Compares against the Researcher's visual references side by side,** never from memory.
- Fails by default and scores absolutely.
- Sends FAILs back to the owning agent, re-audits the fixes, and **blocks anything with an open FAIL** from being shown to the user.
- Every defect the user finds that the reviewer missed becomes a new rubric line.

## Cycle flow
Updated by the user 2026-12-14 evening. The Animator runs AFTER the Modeler has finished ALL models.
1. **Researcher:** refreshes the refs for this cycle's focus.
2. **Modeler:** remodels EVERY element to front-page level: critters, heroes, the Yeti, AND props (rocks, lamp posts, signs, fences, trees, shelves, deck). Each non-static model is built **rigged for animation**: an armature with bones per leg, arm, tail, ear, head and jaw (or separate pivoting parts), skinned and exported in the GLB so Roblox imports it as a rigged MeshPart model with Bones. Static props get clean pivots so they can sway or idle.
   - UI and Gameplay run in parallel with the Modeler (separate files).
3. **Animator (after all models are done):** animates every individual part in every state:
   - critters: idle, look, hop, walk, flinch, frozen and caught;
   - the Yeti: stomp-in, idle, roar, hit, defeat;
   - even static props get idles: sway, flicker, glint.

   Per-limb motion uses the bones, with no whole-body-only bobbing.
3. **Reviewer:** runs the audit and the persona review, and produces the fix list.
4. **Builders:** fix what was flagged. The **Reviewer** then re-audits, looping until there are zero open FAILs.
5. **Log:** record the cycle in the cycle log (what, why, effect, why it was missed, rule), with the % estimate.

**Usage:** each agent uses about 1.5–3% of the 5-hour window per minute. Send research and docs work to the free OpenCode swarm where it doesn't need vision.


## Role shaping from the third user review (2026-12-14)
See `docs/learnings/2026-12-14_third-user-review_depth-intent-and-spam.md`. These rules apply to every game.

- **Researcher:**
  - **Live data only:** the current Roblox Charts and player counts, dated. No faded hits (e.g. Grow a Garden, Steal a Brainrot as of Dec 2026).
  - **Study the whole loop at 1, 10 and 60 minutes,** not just visuals and the first minute.
  - **Write player journeys** (grinder, rare-chaser, social, spammer).
  - **Derive the rules from evidence.** Never turn the user's examples straight into features.
- **Gameplay:**
  - Owns the **core verb's depth** (a skill or choice axis, so spamming isn't optimal) and **layered loops** (seconds, minutes, session, days).
  - Owns the **felt rarity ladder** and **ethical paid advantages** (speed, luck, auto) with a real free path.
  - Simulates the hour, not just the tier timings.
- **Animator:** design for the spammer.
  - Common results resolve instantly and can't block play.
  - High tiers can't be skipped, and inputs during them are buffered or ignored.
  - Presentation escalates with the rarity tier.
  - Test with a held E.
- **UI:**
  - **Information design.** Give every piece of information a channel: in-world, edge chip or icon, sound or colour; centre text only for rare top moments.
  - **Typography.** Choose a custom font that matches the references, never Fredoka One (an AI default). Write short, game-voice wording.
  - **Coverage.** Check several viewpoints of every common map spot.
  - **Shop.** Design the shop and purchase UI with the Gameplay agent.
- **Lighting and VFX** (Animator and Modeler, or a dedicated pass):
  - Model the real environment: a low sun, blue shadows, breath, snow sparkle and wind-blown powder.
  - Use bloom only on things that really emit light. Effects should be intentional, not a default glow.
- **Reviewer:**
  - **Spam playtest:** hold E for 2 minutes. Did the player see the moments that matter?
  - **Hour journey:** play or simulate 10 and 60 minutes as each persona.
  - **AI-tell list** includes the default fonts (Fredoka One, Gotham everywhere, Luckiest Guy used blindly), blanket bloom and centre-screen text spam.
  - Compares against **live** front-page games, not memory.
- **Every-second pull (all roles):**
  - Besides the 1–2 real tasks, design layered signals that say *stay*, *do this next* and *opportunity if you stay*, so the screen always gives a reason not to leave.
  - The Researcher catalogues them in live games, with the psychological mechanism and how strongly each works for ages 13–17.
  - UI, Gameplay and Animator implement the ones the evidence supports.
  - The Reviewer counts the active reasons to stay on screen at any second, and fails fake ones.
- **The user's ideas are directional:** research adds to and deletes from them, and records which and why.
- **Silent research (all agents):** never play audio out loud on the user's computer. Mute and pause every video as soon as a page loads, and again after each navigation; grab frames while paused, and close video tabs when done. (2026-12-15: the Researcher's YouTube tabs played sound at night.)

## Loop gate (fifth user review, 2026-12-15)
No final art, reveals or polish until a greybox of the loop passes the criteria in `docs/learnings/2026-12-15_fifth-user-review_broken-loop-and-grader.md` **and an independent reviewer has played it and picked it**. Don't wait for the user: run all passes locally and publish once, privately, at the end (user, 2026-12-15). The reviewer must say what it could not judge.

## Core design concepts (user direction, 2026-12-15): every role follows these
1. **The player controls the prep; luck decides the result.** Prep choices really change the odds, and the odds shown are the odds rolled.
2. **Intentional, never swaying.** No meter that moves by itself for the player to catch.
3. **What is highlighted is what gets thrown at.**
4. **Something to choose every cycle:** target, ball, what goes in it, risk more or bank.
5. **Monetization is part of the design from the first UI pass:** `docs/process/MONETIZATION.md`. UI adds it, Gameplay makes it real.
6. **The Reviewer starts as a brand-new player** and hunts gameplay bugs as hard as visual ones: last sections of `ELEMENT_AUDIT_SYSTEM.md`.

Why and evidence: `docs/learnings/2026-12-15_sixth-user-review_aim-and-prep.md`.

## Animation and effects (user direction, 2026-12-16)
Every role follows `docs/process/ANIMATION_AND_EFFECTS.md`: an animation for every state and interaction, no clipping, the mute test, and spectacle that scales with rarity. Researcher studies effects in live games first. Animator starts from a filled-in state table.

## Reviewer isolation (user direction, 2026-12-15): overrides anything above
The independent Reviewer sees only the running game and pictures of other live games. None of our documentation, earlier scores, known bugs or intentions, and it starts negative. Follow `docs/process/REVIEWER_BRIEF.md`. Audits against our own rubric are a separate in-house check.

## Which model does what (user direction, 2026-12-15)
**Opus designs, cheaper models build.** This saves usage without lowering quality.

| Model | Work |
|---|---|
| **Opus** | Anything that needs taste or judgement: game and loop design, look and style, modelling new art, animation and effect design, economy, UI layout, unclear bugs, every independent review |
| **Sonnet** | Building something Opus has already laid out step by step: placing a kit, coding a specified system, keyframing from a timing sheet, wiring UI from a layout |
| **Haiku** | Mechanical work with no choices: uploads, renaming, filling in id tables, resizing, log tidying, running a fixed checklist |

**Only hand work down when the design is finished.** The plan must give:
- steps in order, with exact files, names, values, sizes, colours and timings;
- what done looks like, as checks that pass or fail;
- what to do when something doesn't fit: stop and report, never invent.

If the builder would have to make a design choice, the plan isn't ready. Opus looks at the result before it counts as done. If a cheaper model fails the same step twice, move it up a model.

## Simplicity gate (user direction, 2026-12-16): comes before every other design rule
Follow the standard in `docs/learnings/2026-12-16_seventh-user-review_keep-it-simple.md`. Before adding anything, ask what it replaces. Count the words on every screen each cycle; over budget is a FAIL. Earlier rules about odds, choices and paid offers still hold, but must fit inside the budget.
