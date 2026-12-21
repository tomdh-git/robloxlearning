# Element audit system

**Purpose:** find every visual and gameplay defect ourselves, element by element, before the user sees the build. The user is not the checklist.

**Why it exists:** whole-screenshot reviews at small size miss per-element defects (a mirrored sign, an arrow pointing sideways, a model that doesn't look like its real counterpart). Reviews fail when they score against the last version instead of against references, have no checks for orientation, readability or intent, have no reference per model, or are told to be harsh without a rubric that forces a verdict per element.

This file is for the **in-house Checker**, who knows our docs. The independent reviewer never reads it (`REVIEWER_BRIEF.md`). Use this game's own states and objects.

---

## Pipeline (run every cycle, before any summary to the user)

### 1. Inventory, in Edit and at runtime
- **Edit mode:** `tools/audit/inventory.lua` lists every visible element: every Model or MeshPart in workspace and ReplicatedStorage.Assets (asset id, size, position); every SurfaceGui and BillboardGui text (face, orientation); every ScreenGui element (name, bounds, z-order); every ParticleEmitter, Beam and Trail; every Decal or texture. Output: `media/audit/<cycle>/inventory.json`, one entry per unique asset plus a list of its placements.
- **Runtime:** many elements only exist in play (an onboarding beam made by a client script never shows in the Edit inventory). During a scripted playthrough of the game's main path (illustration: spawn → first reward → first upgrade → first new area → first event), a capture client script connects `workspace.DescendantAdded` and `PlayerGui.DescendantAdded` and logs every Beam, Trail, ParticleEmitter, BillboardGui, SurfaceGui, Decal or Texture, Highlight, ScreenGui element and MeshPart that becomes visible, with the moment it appeared.

### 2. Capture: each element alone and in context
- **Isolated turntable:** front, ¾ left, ¾ right, back, top, plus a close-up of the face or detail area, on a neutral grey backdrop with even light.
- **In context:** from the real player camera at spawn and from the nearest normal play position.
- **Runtime close-up:** project each runtime element's bounds to the screen (`Camera:WorldToViewportPoint`) and save a crop at full resolution, padded and upscaled at least 2×, plus one shot from a second camera angle. Judges look at crops, never only the full screen.
- **Phone size:** the in-context shot downscaled to about 380 px wide.
- **Signs and text:** square-on from the side the player approaches.
- **Effects:** a frame strip at 0, 50, 100, 200 and 400 ms.
- **UI:** every screen state in the game's lifecycle and state table, at phone and desktop size.
- **Transient states:** hover, pressed, disabled, first-time-only, event-only and error states.

Output: `media/audit/<cycle>/<element>/*.jpg`.

### 3. Reference pairing
Every element gets, in `media/audit/refs/<element>/`, **a real-world reference** for anything that exists in real life (photos of the actual creature or object; for invented things, the closest front-page equivalent instead), **a front-page game reference** (the closest equivalent in a current top game) and, where it has one, **the inspiration's version** from `games/<game>/SURPASS.md`. No element is judged without the first two. Ours must beat the inspiration's version, not match it.

### 4. Strict per-element judging
A Checker that **did not build the element** judges it from the captures only, using the rubric below.
- **Fail by default.** An element passes only if every rubric line passes.
- **Absolute scoring** against the references. Never "better than last time".
- **At least three concrete defects per element,** or an explicit reason each rubric line passes. No vague praise.
- **Defects are located:** which capture, and where in the frame.

### 5. Gate and log
- Any element with a FAIL goes on the fix list. Nothing is "done" while it has an open FAIL.
- Results go in `media/audit/<cycle>/AUDIT.md`: element | type | verdict | defects | fix.
- The cycle log records what the audit caught that earlier reviews missed.
- Every defect the **user** finds that the audit missed becomes a rubric line below, in the right section, and a row in "Where the lines came from". The user never has to repeat a point.

---

## Rubric

### All elements
- [ ] Correct way round: no mirrored or upside-down text, nothing facing away from the player.
- [ ] Does what it's for: an arrow points at its target, a sign faces the approach path, a label sits on the thing it names.
- [ ] Not cropped by the camera or the screen edge in the normal play view.
- [ ] Doesn't intersect, float above or sink into other geometry. No z-fighting, no hovering.
- [ ] Reads at phone size (about 380 px wide).
- [ ] Matches the art style of the rest of the scene.
- [ ] Nothing that ships with the engine unchanged: no default material, texture, particle, font or UI frame in view, unless the style bible names it.
- [ ] Passes the amateur tells in `docs/system/SEEING.md` section 5. Would a player in the target age range screenshot it to mock it? Then FAIL.

### 3D models
- [ ] **Silhouette:** flat black renders from front, side, top and ¾. Identifiable from shape alone, no blobs or ambiguous masses.
- [ ] **Part check:** counts match a spec written before modelling (e.g. 1 tail, 2 ears, 2 eyes, 4 legs, 1 nose). No extra, missing, duplicated or fused parts.
- [ ] **Made with an allowed tool** (`docs/system/MODELING.md` "Tools"), with `look` during construction.
- [ ] **Fidelity:** proportions and anatomy match the real counterpart at the style bible's realism level (stylised, not wrong), or for invented things, match the front-page reference's level of finish. Check key proportions against the spec in a side render.
- [ ] **Construction:** no visible primitive joins, voxel-remesh lumps, blobby merges, pinched areas or holes.
- [ ] **Surface:** no stretched or swimming texture, seams, smeared paint, or blurry texture at close-up distance. Evenly spaced repeated ridges (fur, scales) are an automatic FAIL.
- [ ] **Detail density** matches front-page equivalents: eyes finished as the style bible's face style says; extremities defined (paws, claws, beak, hooves); secondary forms present (fur clumps, feather groups, cloth folds).
- [ ] **Shading:** no flat or plastic look, no black or olive shadows, no blown-out highlights.
- [ ] **Pose and expression** suit the character and differ from its siblings.
- [ ] **Exported file:** the exported GLB re-imported into a clean scene and rendered with its embedded texture. FAIL if only Blender renders were checked (a model can look right in every render while its exported texture is scrambled).

### Signs, text, arrows and fonts
- [ ] Text reads left to right from the player's side, on both faces.
- [ ] **Arrow test:** every arrow, chevron, pointer or ▼ marker, in screen or world space, is tagged `PointsAt` = its target. The audit script compares its on-screen direction with the screen vector to the target: more than 20° off is a FAIL. For Beams, the texture tiles along U (Attachment0 → Attachment1), so a chevron must point right (+U) in the file and Attachment0 sits at the source end.
- [ ] Font, outline and contrast match the HUD style. A custom display font that matches the live references; one of the most-used default fonts is a FAIL unless the style bible names it with a reason.

### UI
- [ ] No overlap or clipping; consistent spacing.
- [ ] Every icon is rendered art, never emoji or glyphs.
- [ ] The main action is the most prominent element, with 7 or fewer elements in normal play.
- [ ] No text overflowing its box; consistent casing.
- [ ] **Information channel:** big centre-screen text for routine information is a FAIL. Each piece of information has a justified channel (in-world, edge chip, icon, sound, colour).
- [ ] **Too much at once:** no control or timer is on screen before the player needs it in the first minute.
- [ ] **One at a time:** never two transient messages in the centre, never a popup over a popup; the layer below dims and its title hides.
- [ ] **Numbers mean something:** a stranger can name every number on screen from the picture; bars never pass full; zero values are hidden; badges mark one real thing to claim.
- [ ] **Labels match state:** nothing says "claim", "new" or "ready" when it isn't.
- [ ] **Every control has its states:** normal, hover, pressed, disabled, and a motion between them.
- [ ] **Progress is shown, not told:** growth, unlocks and the next goal are seen in the world, a shape or a motion before a number or word (`docs/system/SHOWING.md`). The next reward looks clearly different from the current one.

### Effects and light
- [ ] Authored textures, never stock ones.
- [ ] They read against this game's ground colour, don't linger, and escalate by rarity or step size.
- [ ] No pop-in or pop-out between frames.
- [ ] No blanket bloom or glow on things that don't emit light. Each effect has a real-world reason.
- [ ] A launch or impact effect covers at most 15% of the screen and is gone within about 0.35 s; it never hides the subject.
- [ ] Debris never fades in mid-air; continuous sprays are soft, never lines of hard lumps.

### World composition
- [ ] No symmetry or even spacing. Repeated elements vary in spacing, scale and rotation.
- [ ] The first screen has a full foreground and a clear focal point.
- [ ] Contact at every base: no ground detail floating as a separate disc, no sky showing under a backdrop, no join gaps between tiles.
- [ ] No corridor: walls and scenery are not even rows on both sides of the path.
- [ ] Saturated colour is reserved for what the player wants or must avoid; a hazard never shares a colour with a reward.
- [ ] The prize outshines its frame: a gate, stand or pedestal is never larger or brighter than what it presents.
- [ ] Ray from the subject to the camera along the whole path: nothing blocks it (`docs/system/WORLD_KIT.md` section 8).
- [ ] **The ordinary frame** (a random second of normal play, not a peak) is judged beside live games, not only the best moments.

### Loop and first minute
- [ ] **Cold start:** a reviewer told nothing can say from the frames what to do, why, and what is next at 5, 30 and 60 s, on keyboard, touch and gamepad.
- [ ] **Cause:** the player makes a choice whose effect they can see (cause test, `docs/system/RULES.md`), inside the action, not in a menu before it.
- [ ] **Silent failure:** after a bad result, the player can see what caused it.
- [ ] **Depth:** the 10- and 60-minute journeys are not "the same action, bigger numbers". A core verb with no skill or choice axis is a FAIL.
- [ ] **Spam test:** holding or mashing the main input for 2 minutes skips no top-tier moment, and common moments never block play.
- [ ] **Flat hype:** with the sound off, neighbouring reward tiers or progress steps look clearly different in size.
- [ ] **False odds:** any displayed chance equals what the server rolls.
- [ ] **Zero, one and maximum:** every result tested empty, with one item and full (empty reward, one item, full row, no money, full storage). FAIL on an empty celebration, a "+0", a camera with nothing to look at, or a view of another part of the place.

### Store art and outside the game
- [ ] Icon, thumbnails, loading screen and in-game captures, lined up, read as one game in one art direction, made from our own models.
- [ ] Icon tested at 150 px and 60 px: one subject, readable.
- [ ] Store text is in our own voice; no sentence shared with a rival's page.

### Lifecycle
- [ ] Every row of `docs/system/LIFECYCLE.md` is filled and works. FAIL on a hard cut or black frame, and on any loading screen that isn't the game's own.

### Animation and effects
Use `ANIMATION_AND_EFFECTS.md`. FAIL on: a state or interaction with no animation; a pop between states; clipping visible at play distance; an event a first-time viewer can't identify with the sound off; neighbouring tiers that don't look clearly different in size; a big moment that hides its subject.

### Monetization
Check every screen against `MONETIZATION.md`. FAIL if no paid option is present, offers break the word budget, an item gives no real gain, odds are hidden, or a rule is broken. Every limit and dead end needs a clear message, a free way forward, and an offer if one fits.

---

## Play it as a new player
A separate in-house pass, done before any test shortcuts. Start as someone who has just joined: fresh profile, spawn, the same screens in the same order, real key, mouse or touch input. No test attributes, teleports or scripts until this pass is written down. Hide the test-only "Couldn't load your save" toast. Later stages reached with test data are a separate pass, labelled so.

**Playstyles, at least 3 minutes each:** careful player, masher, explorer who ignores the prompts, idler, and someone who does the opposite of what they're told.

**Hunt gameplay bugs, not just looks.** For each action write what I tried, what I expected, what happened. Any mismatch is a FAIL, even if it looks fine. Always try:
- whatever the player aims, steers or places: at the goal, between two goals, at nothing, at buttons, out of range, at screen edges;
- aiming at one thing and letting go over another; things crossing the aim;
- quick taps, long holds, cancelled holds;
- pressing things in the wrong order, twice, or while something else plays;
- walking away mid-action; resizing the window; keyboard, then touch.

**Write it like this.** Stage 1 notes come from play only, before reading any design doc, log or code. Use a table of *tried / expected / happened*. FAILs are ranked, each with steps, expected, result, fix and owner. Paid items get their own table (item, promise, what happened, odds shown first), using test grants, never real purchases. End with "Good, must stay" and "Not tested". Correct the notes afterwards if the code shows a misread cause, and say so.

**Agent limits to state in the report:** our tools add 2 to 4 s before any reaction, so lost timing or steering runs are not evidence the game is too hard; check where clicks land before reporting a dead button (clicks have landed 58 px off); screenshots stall the game, so never time a sequence while capturing. For a repeat run, fix the course with the game's test seed and plan the inputs in advance, but label it "not a new-player run". A grader that has read the specs is no longer clean: use a fresh one next time.

**Intent questions, FAIL on any "no":**
- Did exactly what was highlighted happen?
- Can I name a choice I made, and see what it changed?
- Did I decide when to act, rather than wait for something swaying by itself (unless timing is the format's fun)?
- For luck-result games: is the result mostly luck, while the prep still felt like mine?

---

## Grading
The independent reviewer's score is set by `REVIEWER_BRIEF.md`. These rules are how the coordinator uses it.
- Overall = the **lowest** of Loop and Models, never an average.
- The reviewer gets **no** anchor, earlier score or document, this one included; only the brief, word for word. It starts at 0 and raises only for evidence.
- Rank our frames blind among live games' frames before scoring.
- One spot and one button, or nothing to do with effects off: cap 30.
- Calibrate against the user's own past scores when available, and log the reviewer's score beside the user's after each review. A grader has scored a build far above the user before. More than 5 points high means recalibrate before the next score counts. Calibration is per game.

---

## Where the lines came from
History only; the stories are in `docs/learnings/`.

| Date | Missed by us, found by | Line it became |
|---|---|---|
| 2026-12-14 | Mirrored sign (user) | Text reads correctly from the player's side, both faces |
| 2026-12-14 | Arrows pointing sideways (user) | Does what it's for; arrow test |
| 2026-12-14 | Models "super sloppy" (user) | Real-world fidelity, construction, detail density; real-world reference required |
| 2026-12-14 | Duplicated parts, e.g. two tails | Silhouette and part check against a written spec |
| 2026-12-14 | Onboarding chevron Beam rendered sideways; created at runtime, a few pixels in full screenshots | Runtime inventory, close-up crops, arrow test for world-space Beams |
| 2026-12-14 | Creature model review | Proportion check in side render; evenly spaced ridges FAIL |
| 2026-12-14 | Third user review | Font, information channel, bloom, spam test, depth |
| 2026-12-15 | Exported texture scrambled | Exported file check |
| 2026-12-15 | Fourth user review | Cold start, too much at once, flat hype, false odds, cause, silent failure |
| 2026-12-15 | Fifth user review | Grading rules |
| 2026-12-15 | Aiming bug the user hit quickly | Play it as a new player |
| 2026-12-16 | User asked about loading screens | Lifecycle; zero, one and maximum |
| 2026-12-16 | Animation standard | Animation and effects section |
| 2026-12-17 | Docs audit: rubric written for one game | Game-specific examples removed; intent question on luck scoped to luck-result games |
| 2026-12-17 | User: the inspiration "looks really vibecoded"; ours must surpass it | Inspiration in reference pairing; no engine defaults; amateur tells; one at a time; numbers mean something; labels match state; control states; progress shown; store art section |
| 2026-12-18 | Carry-over audit of earlier reviews | Effect size and debris lines; contact, corridor, colour reserve, prize-vs-frame, subject ray, ordinary frame; new-player report format and agent limits |
