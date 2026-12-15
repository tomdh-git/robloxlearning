# Element audit system

**Purpose:** find every visual defect ourselves, element by element, before the user sees the build. The user is not the checklist.

**Why it exists:** on 2026-12-14 the user spotted defects that two reviewer passes missed:
- the right-hand "SHELVES" sign was mirrored;
- the direction arrows pointed sideways instead of forwards;
- the models looked "super sloppy, not like their real-world counterparts".

The reviewers missed them because they:
- judged **whole screenshots** at small size, where per-element defects are invisible;
- scored **relative to the last version** ("up from 10%"), which rewards progress instead of judging quality;
- had **no checks for orientation, readability or intent** (does the arrow point at its target? does the text read correctly from where the player stands?);
- had **no real-world reference** for each model, so "a fox-ish shape" passed as a fox;
- were briefed to be harsh, but not given a rubric that **forces a verdict per element**.

---

## Pipeline (run every cycle, before any summary to the user)

### 1. Inventory
A Luau script (`tools/audit/inventory.lua`, run in the Edit datamodel) lists every visible element:
- every Model or MeshPart in workspace and ReplicatedStorage.Assets, with its asset id, size and position;
- every SurfaceGui and BillboardGui text, with its face and orientation;
- every ScreenGui element (name, bounds, z-order);
- every ParticleEmitter, Beam and Trail;
- every Decal or texture.

Output: `media/audit/<cycle>/inventory.json`. Group repeated instances: one entry per unique asset, plus a list of its placements.

### 2. Capture: each element alone and in context
For each unique element, a script places the camera and takes `screen_capture`s:
- **Isolated turntable:** front, ¾ left, ¾ right, back, top, plus a close-up of the face or detail area, on a neutral grey backdrop with even light.
- **In context:** from the real player camera at spawn and from the nearest normal play position.
- **Phone size:** the in-context shot downscaled to about 380 px wide.
- **For signs and text:** a capture taken square-on from the side the player approaches.
- **For effects:** a frame strip at 0, 50, 100, 200 and 400 ms.
- **For UI:** every screen state (spawn, throw, reveal by rarity, shop, raid, blizzard) at phone and desktop size.

Output: `media/audit/<cycle>/<element>/*.jpg`.

### 3. Reference pairing
Every element gets two kinds of reference in `media/audit/refs/<element>/`:
- **a real-world reference:** photos of the actual animal or object;
- **a front-page game reference:** the closest equivalent in a current top game.

No element is judged without both.

### 4. Strict per-element judging
A reviewer agent that **did not build the element** judges it from the captures only, using the rubric below.

Rules for the reviewer:
- **Fail by default.** An element passes only if every rubric line passes.
- **Absolute scoring** against the references. Never "better than last time".
- **For each element, list at least three concrete defects, or explicitly state why each rubric line passes.** Vague praise isn't allowed.
- **Defects must be located:** which capture, and where in the frame.

### 5. Gate and log
- Any element with a FAIL goes on the fix list. A cycle can't call an element "done" while it has an open FAIL.
- Results go in `media/audit/<cycle>/AUDIT.md`: a table of element | type | verdict | defects | fix.
- The cycle log records what the audit caught that earlier reviews missed. That record is how the system improves itself.
- Every defect the **user** finds that the audit missed becomes a **new rubric line** here, with the date. The rubric grows; the user never has to repeat a point.

---

## Rubric

### All elements
- [ ] Correct way round: no mirrored or upside-down text, nothing facing away from the player.
- [ ] Does what it's for: an arrow points at its target, a sign faces the approach path, a label sits on the thing it names.
- [ ] Not cropped by the camera or the screen edge in the normal play view.
- [ ] Doesn't intersect, float above or sink into other geometry. No z-fighting, no hovering above the ground.
- [ ] Reads at phone size (about 380 px screen width).
- [ ] Matches the art style of the rest of the scene.

### 3D models (critters, heroes, props)
- [ ] **Silhouette test:** flat black renders from front, side, top and three-quarter views. The species or object must be identifiable from the shape alone, with no blobs or ambiguous masses.
- [ ] **Part check:** counts match the anatomy or part spec (e.g. fox: 1 tail, 2 ears, 2 eyes, 4 legs, 1 nose). No extra, missing, duplicated or fused parts. Write the spec down before modelling.
- [ ] **Built in the live Blender MCP** with `look` during construction (or generate_3d as a base, then reworked). Never a headless script-only model.
- [ ] **Real-world fidelity:** proportions and anatomy match the real counterpart (stylised, not wrong). The species must be identifiable from silhouette alone.
- [ ] **Construction:** no visible primitive joins, lumps from voxel remeshing, blobby merges, pinched areas or holes.
- [ ] **Surface:** no stretched or swimming texture, no seams, no smeared paint, no blurry low-resolution texture at the close-up distance.
- [ ] **Detail density** matches front-page equivalents: eyes have iris, pupil and highlights; extremities are defined (paws, claws, beak, hooves); secondary forms (fur clumps, feather groups, cloth folds) are present.
- [ ] **Shading:** no flat or plastic look, no black or olive shadows, no blown-out highlights.
- [ ] **Pose and expression** suit the character and differ from its siblings.

### Signs, text and arrows
- [ ] Text reads left to right from the player's side, both front and back faces.
- [ ] The arrow points along the path to its target, from where the player stands.
- [ ] The font, outline and contrast match the HUD style.

### UI
- [ ] No overlap or clipping, and spacing is consistent.
- [ ] Every icon is rendered art, never emoji or glyphs.
- [ ] Hierarchy: the main action is the most prominent element, with 7 or fewer elements in normal play.
- [ ] No text overflowing its box. Casing is consistent.

### Effects
- [ ] They use authored textures, never stock ones.
- [ ] They read against snow, they don't linger, and they escalate by rarity.
- [ ] No pop-in or pop-out between frames.

### World composition
- [ ] No symmetry or even spacing. Every repeated element varies in spacing, scale and rotation.
- [ ] The first screen has a full foreground and a clear focal point.

---


## Runtime element capture (added 2026-12-14 after the sideways chevron beam)

**Why the sideways beam slipped through:**
- `inventory.lua` lists what exists in Edit mode. The guide beam is created at runtime by GameClient and is only enabled during onboarding, so it was never inventoried.
- The reviewers judged whole screenshots, where a semi-transparent beam is a few pixels of yellow.
- The arrow rule had only been applied to ScreenGui arrows and the sign arrows, not to world-space Beams and textures.

**The rule now:**
1. **Hook every element created at runtime.** During a scripted playthrough (spawn → first catch → reveal → upgrade → blizzard → Yeti), a capture client script connects `workspace.DescendantAdded` and `PlayerGui.DescendantAdded`. It logs every Beam, Trail, ParticleEmitter, BillboardGui, SurfaceGui, Decal/Texture, Highlight, ScreenGui element and MeshPart that becomes visible, along with the moment it appeared. That log is the runtime inventory.
2. **Close-up crop for every runtime element.** Project its bounds to the screen (`Camera:WorldToViewportPoint`) and save a crop at full resolution, padded and upscaled at least 2×, plus one shot from a second camera angle. Judges look at the crops, never just the full screen.
3. **Arrow test for everything directional.** Tag every arrow, chevron, pointer or ▼ marker with `PointsAt` = its target. The audit script compares the arrow's on-screen direction with the screen vector to the target and FAILs anything more than 20° off.
   - **Beams:** the texture tiles along U (Attachment0 → Attachment1), so a chevron image must point right (+U) in the file, and Attachment0 must be at the source end.
4. **Every transient state gets captured.** Hover, pressed, disabled, first-time-only, event-only and error states all count.

## Rubric additions from user-found misses
- 2026-12-14: the gold onboarding chevron Beam rendered sideways (a zigzag), not pointing at the target. → Runtime element capture plus the automated arrow test (above).
- 2026-12-14 (fox review): check snout length against the spec in a side render. Evenly spaced repeated ridges on fur are an automatic FAIL.
- 2026-12-14: animals sometimes have two tails or other duplicated parts. → The silhouette test and the part check against a written anatomy spec.
- 2026-12-14: mirrored "SHELVES" sign. → "Text reads correctly from the player's side, both faces."
- 2026-12-14: arrows pointing sideways. → "The arrow points along the path to its target."
- 2026-12-14: models "super sloppy, not like real-world counterparts". → The real-world fidelity, construction and detail-density lines, and a mandatory real-world reference.
