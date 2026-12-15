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
