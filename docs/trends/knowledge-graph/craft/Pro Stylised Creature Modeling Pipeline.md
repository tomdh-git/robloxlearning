---
type: craft
evergreen: true
tags: [craft, art, modeling, blender, pipeline, creatures, python, evergreen]
---
# Pro Stylised Creature Modeling Pipeline

> **In one line:** Pro stylised creatures are built in stages that each solve one problem (silhouette, form, topology, surface, colour). A Blender Python agent can automate most of that structure, but the "cute and readable" result comes from controlling silhouette, anatomical landmarks, and material response, not from running more modifiers.

Target reader: an AI agent authoring stylised game creatures in Blender through Python (`bpy`), aiming for Roblox/mobile-ready pets that read as the real animal.

## 1. The professional pipeline (what each stage adds)

| Stage | What you do | What it adds | What goes wrong if skipped |
|---|---|---|---|
| Reference board | Gather real animal photos, a few stylised exemplars, and a silhouette/pose sheet. Separate "anatomy truth" refs from "style" refs. | A target for proportions, landmarks, and mood before any mesh exists. | Generic "animal blob" that matches no species. |
| Blockout / primitives | Place simple forms (spheres, cylinders, boxes) for head, ribcage, pelvis, limbs, and the one hero feature. | Correct proportions, pose, and silhouette fast; cheap to revise. | You polish details on a broken base. |
| Sculpt (primary → secondary → tertiary) | Primary: big masses and gesture. Secondary: muscle/fat pads, eyelids, cheeks, paw pads, ear planes. Tertiary: pores/wrinkles/fur ticks (often baked, not modeled). Use dynamic topology for free exploration or multires for a controlled subdivision stack. | Volume, weight, and character. Secondary forms are what make it feel "designed" instead of lumpy. | A smooth primitive looks like a toy balloon; over-detailed early sculpts become un-retopologisable. |
| Retopology | Build a clean, lower-poly surface over the sculpt (manual poly-build, shrinkwrap-guided, or voxel/remesh then clean). | Animation-friendly flow, predictable deformation, controlled triangle budget, and crisp UV islands. | Bad deformation, shading pinches, wasted tris, ugly UVs. |
| UVs | Unwrap with seams placed in hidden areas; keep texel density even; scale important islands (eyes, face) up. | Space for paint/bakes; prevents blurry faces and stretched patterns. | Blurry eyes, seam splits on cheeks, wasted texture resolution. |
| Texture painting / baking | Bake maps from the high/source (normal, AO, curvature, position, thickness/ID as needed), then paint base colour/roughness/emission. Hand-paint gradients and landmarks; use bakes for depth cues. | Material readability: soft light, contact shadow, colour variation, species markings. | "Flat plastic" model; details vanish on mobile. |
| Rig / pose / export check | Simple rig or posed preview, LOD/triangle check, naming, origin, scale, normals, and in-engine test. | Confirms the model reads in motion and in the target engine. | Backwards faces, wrong origin, broken materials, pose that hides the silhouette. |

**Order rule:** silhouette and proportions first, surface detail last. A pro pipeline is iterative (blockout ↔ sculpt ↔ silhouette check), not a one-way conveyor.

## 2. What makes a cute stylised animal read as the real animal

### Proportion exaggeration rules (the "cute/stylised" layer)

- **Head dominates.** ~45–55% of height for small/cute pets; ~35–40% for heavy/boss creatures so mass reads as power. Lower the eyes and enlarge the cranium; shrink the muzzle.
- **Big eyes, low and wide.** Eyes sit at or slightly below the head equator. Make them large (roughly a quarter to a third of head width for cute styles) and slightly tall. Highlights go on the same side on both eyes.
- **Small body, short limbs, big feet/hands.** Limbs read as nubs or soft cones; joints are simplified. Oversized paws/feet stabilise the silhouette and add charm.
- **One hero feature, exaggerated.** Pick the species' most recognisable feature and scale it up; simplify everything else.
- **Round beats sharp.** Use bevels, fillets, and smooth transitions for flesh; reserve hard edges for horns, claws, crystals, beaks, and props.
- **Read at thumbnail size.** If the 128 px silhouette is ambiguous, no amount of texture will fix it.

### Anatomical landmarks per animal type

Use these as the "must keep" cues. Exaggerate the starred ones; keep the rest subordinate.

| Animal | Must-keep landmarks | Exaggerate | Common drift |
|---|---|---|---|
| Fox | Pointed triangular ears, long narrow muzzle that still tapers, brush tail, slim chest + light legs. | *Tail volume/length*, ear size, cheek fluff. | Turns into a generic dog if muzzle is too short or tail is small. |
| Rabbit | Long ears (often longer than head), round rump, short muzzle, big hind feet, tiny tail puff. | *Ears*, hind feet, rump roundness. | Without long ears + big hind feet it reads as a cat/hamster. |
| Penguin | Upright torpedo body, flipper wings (no fingers), short neck, beak, belly panel, webbed feet far back. | *Belly/head ratio*, flipper size, waddle stance. | Adding elbows/fingers or a long neck breaks the species. |
| Owl | Big forward-facing eye discs, flat facial disc, hooked beak mostly hidden, ear tufts (optional by species), compact tail, talons. | *Eye discs*, head size, brow/tuft shapes for expression. | Looks like a generic bird if the facial disc/eye mask is weak. |
| Bear | Heavy rounded mass, small round ears, big paws, short tail, shoulder hump (subtle), broad muzzle. | *Paw size*, head roundness, shoulder mass. | Too slim/long-legged reads canine; missing paw mass loses weight. |
| Seal | Sausage/torpedo body, no visible neck, front flippers, rear flippers pointed back, whisker muzzle, big round eyes. | *Body volume*, flipper size, whisker/dot muzzle. | Adding legs or a distinct waist makes it a dog/otter. |
| Deer | Long legs, narrow snout, big ears, split hoof silhouette, slim neck, antlers (male/seasonal). | *Leg length (graceful) or head/eyes (cute)*, ears, antler silhouette. | Without hoof/leg read it becomes a horse; antlers need clear branch silhouette. |
| Cat | Triangular ears, short muzzle, whisker pads, slit/round pupils, long tail, supple spine, digitigrade paws. | *Head/eyes*, ear width, tail expressiveness. | Same as fox/rabbit risk: ear shape, muzzle length, and tail decide species. |
| Walrus | Massive blobby body, long tusks, thick whisker pad (mystacial pad), tiny eyes, flipper limbs, neck folds. | *Tusks*, whisker pad, body mass. | Without tusks + whisker pad it reads as a generic seal. |
| Narwhal | Whale body, small rounded head, no dorsal fin, flippers, tail flukes, single spiral tusk. | *Tusk*, forehead roundness, body smoothness. | A horn stuck on a fish reads wrong; keep the cetacean fluke/flipper layout. |
| Dragon | Reptile head/jaw, wings with fingered membrane, tail, horns/spines, scaled/armoured accents, clawed limbs. | *Head/jaw*, wing silhouette, tail length. | Wings that read as blobs or a body without a clear neck/tail reads as a lizard plush. |

**Landmark checklist:** silhouette, head shape, ear/eye placement, nose/mouth type, limb/foot type, tail, and one signature appendage (tusk/horn/antler/flipper/wing).

## 3. Common amateur and procedural artifacts (and pro fixes)

| Artifact | How it looks | Why it happens | Pro fix |
|---|---|---|---|
| Lumpy remesh | Wobbly, melted surface; lost planes; "potato" limbs. | Voxel/remesh over uneven booleans or intersecting spheres; no smoothing/secondary-form pass. | Remesh as an intermediate, then smooth and reshape; keep a clean control cage; do a secondary-form pass (cheeks, brow, pads). |
| Primitive joins / seams | Visible sphere intersections, "snowman" joins, clipping colour patches. | Parts just overlap; no union into one skin. | Union/voxel-remesh the skin, or boolean + cleanup, or model continuous forms. Keep hard accessories separate. |
| Blobby limbs | Arms/legs taper randomly, have no elbow/knee/wrist direction, or melt into body. | Uniform-radius tubes; no anatomical landmarks. | Use a curve with radius/tilt control; place joint landmarks; keep limb cross-sections intentional. |
| Dead eyes | Black dots, mirrored highlights, eyes floating above surface or buried. | Eye is a flat disc or a pure-black sphere; no cornea depth; no light logic. | Build eye as socket + sclera/iris + glossy cornea + 1 big + 1 small highlight on the same side. Paint/scale eye UVs up. |
| Flat texture | Even albedo, no value structure, plastic look. | Base colour only; no AO, no gradient, no hue-shifted shadow. | Bake AO/curvature/position; paint big gradients first (light top, darker bottom/back), then markings, then small detail. Darken with hue shifts, not black. |
| No secondary forms | Reads as a primitive at close range; no cheeks, brow, pads, fat folds. | Stopped at blockout. | Add 3–5 secondary forms per region (brow ridge, cheek puff, eyelid, muzzle plane, paw pad). Even stylised models need them. |
| Over-sculpted tertiary noise | Muddy surface, noisy normals, expensive mesh. | Detail added before primary/secondary read is solved. | Keep tertiary in texture/normal maps; only sculpt what changes silhouette or large light breakup. |
| Bad silhouette | Cute up close but unrecognisable at distance. | No thumbnail/silhouette test; features too small. | Test a 128 px render and a solid-black silhouette. Enlarge the hero feature. |
| Shading/normal errors | Black pinches, inverted patches, faceted weirdness. | Bad normals after mirror/boolean/remesh; non-manifold mesh. | Recalculate normals, shade smooth with autosmooth by angle, keep hard edges intentional, inspect with matcap. |
| Scale/origin/pivot bugs | Spawns sunk/floating, faces wrong way, giant/tiny in engine. | Export transforms not applied; origin arbitrary. | Apply transforms where appropriate, set origin to bottom centre/ground contact, verify forward axis in a target-engine test. |

## 4. Which parts of the pro workflow can be scripted in Blender Python (`bpy`)

The goal is not "procedural everything". Script the repeatable structure; use data/paint/curves to control the artistic decisions.

| Pro stage | Scriptable in `bpy`? | Practical technique | Notes |
|---|---|---|---|
| Reference setup | Partial | Load reference images as empties/image objects; set camera bookmarks; store target proportions as constants. | The *choice* of refs is human/curatorial; loading and framing is scriptable. |
| Blockout | Yes | Create primitives (`bpy.ops.mesh.primitive_*` or bmesh), place by named landmarks, mirror, parent to empties. | Drive proportions from a small config (head ratio, limb length, ear scale). |
| Curve-based modelling | Yes | Use `bpy.data.curves` (Bezier/NURBS) for spines/tails/horns/ears; set bevel depth/profile or `geometry_bevel`; sweep circles along sampled points with bmesh. | Excellent for tails, horns, trunks, whiskers, ear rims. Store radius/tilt per control point. |
| Skin modifier armature-to-mesh | Yes | Build a "skeleton" mesh of vertices/edges, add `Skin` modifier, set per-vertex radius (`skin_vertices[0].data[i].radius`), then add Subdivision/Corrective Smooth and convert to mesh. | Fast for blobby organic bases (limbs/torso) from a stick graph. Needs cleanup/remesh after. |
| Geometry Nodes | Yes | Create a node group, add nodes/links via API, expose inputs (seed, size, tuft count). Use for hair/tufts/spines/scales, instancing, procedural accessories. | Best for repeatable secondary elements, not the main character sculpt. Keep inputs artist-tweakable. |
| Multires with displacement from painted maps | Yes (with constraints) | Subdivide with Multires, bake or load a displacement/height image, displace via Displace modifier or shader/bake workflow; apply as shapekey or bake to normal. For true multires sculpt layers, Python can set levels and manage modifiers, but brush-stroke sculpting is less ergonomic to automate. | Good for "bake this painted bump map into forms" or normal-map capture. Use images as the control surface. |
| Shrinkwrap retopology | Yes | Create a low-poly cage (icosphere/subdivided plane/cylinder wrap), add `Shrinkwrap` modifier targeting the sculpt, project/snap, then refine with Smooth/CorrectiveSmooth. | Produces a clean game mesh quickly; still needs face/eye region care and manual pole placement for hero assets. |
| Remesh/decimate cleanup | Yes | `voxel_remesh` for unified skin; `Decimate` (collapse/planar) for budget; `Triangulate` for export. | Deterministic budgets. Never decimate eyes/important face islands blindly. |
| UVs | Yes | `bpy.ops.uv.smart_project` or seam marking + unwrap; scale selected UV islands (eyes) via bmesh/UV loops. | Scriptable and reliable for stylised assets; pack islands and give face/eyes more texel density. |
| Texture baking | Yes | Cycles bake (`bpy.ops.object.bake`) for AO/normal/position/emit/combined; set image nodes, samples, margins, cage/extrusion as needed. | Reproducible. Requires render engine setup (Cycles) and careful active/selected object handling. |
| Texture painting (procedural) | Yes | Paint by sampling baked position/normal/AO/ID maps in numpy and writing an image; or use vertex colours/material attributes. | Very strong for stylised assets: gradients, masks, spots, blush, belly patches are math-friendly. This is the proven path in the local critter pipeline. |
| Rigging / export | Yes | Armature + automatic weights or manual weights; set origins, apply transforms, export glTF/GLB with selected settings. | Script export checks (triangle count, material names, axis, scale) as a final gate. |

### `bpy` building blocks worth knowing

```python
# Primitives / transforms
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0,0,1))
obj = bpy.context.active_object
obj.scale = (0.8, 1.0, 0.9)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

# Skin modifier (armature-to-mesh)
skin = obj.modifiers.new("Skin", 'SKIN')
for v in obj.data.skin_vertices[0].data:
    v.radius = (0.15, 0.15)
bpy.ops.object.skin_armature_create(modifier="Skin")  # optional armature

# Shrinkwrap retopo cage
sw = cage.modifiers.new("Shrinkwrap", 'SHRINKWRAP')
sw.target = sculpt_obj
sw.wrap_method = 'PROJECT'
sw.use_negative_direction = True

# Geometry Nodes (attach an existing node group)
gn = obj.modifiers.new("FurTufts", 'NODES')
gn.node_group = bpy.data.node_groups["TuftGN"]
gn["Input_2"] = 0.03  # exposed input

# Baking (Cycles)
bpy.context.scene.render.engine = 'CYCLES'
bpy.ops.object.bake(type='AO', margin=8)

# Texture image via numpy (fast procedural paint)
import numpy as np
img = bpy.data.images.new("Base", 1024, 1024, alpha=True)
px = np.zeros((1024, 1024, 4), dtype=np.float32)
# ... paint px[..., :3] from position/normal/AO maps ...
img.pixels.foreach_set(px.ravel())
```

## 5. A concrete recommended scripted workflow for higher-fidelity stylised animals

This workflow is designed for a Blender Python agent. It keeps the pro stage order but replaces hand-sculpting with controllable, inspectable operations. It builds on the proven local pattern (primitives → remesh skin → bake maps → numpy paint → GLB export) and adds the missing pro stages.

### Inputs (a small per-animal spec)

```text
species, style (cute/chibi/heavy), height_m,
body_plan: {head, torso, pelvis, limbs, tail, hero_feature},
proportions: {head_ratio, eye_size, limb_length, foot_size},
landmarks: named positions/radii/axes,
palette: {base, belly, accent, dark_detail, blush},
pose: idle or action,
budget_tris, texture_size
```

### Pipeline

1. **Reference & proportion sheet (scripted).**
   - Load refs (or a text landmark brief). Declare proportions and the 3–5 silhouette landmarks for the species.
   - Output: a spec dict + a blockout camera framing the 3/4 silhouette.

2. **Curve/armature blockout.**
   - Build a stick skeleton (vertices/edges) for torso + limbs + tail + ears; assign Skin modifier radii per joint. Add primitive ellipsoids for head/paws/muzzle where they are easier to control than Skin.
   - Place the hero feature as a separate curve-driven part (horn/tusk/trunk/antlers/wing fingers).
   - Output: a rough but proportion-correct base with the right silhouette.

3. **Primary form unify.**
   - Convert Skin/curves to mesh. Voxel-remesh the *skin* parts into one continuous body (voxel size ~0.5–1% of height). Smooth 2–4 passes.
   - Keep hard parts separate (eyes, claws, horns, teeth, crystals, accessories). Recalculate normals.
   - Output: one clean skin mesh + hard-part meshes.

4. **Secondary-form pass (the quality jump).**
   - Add controlled secondary lumps: brow ridge, cheek puff, eyelid rim, muzzle plane, belly, paw pads, shoulder/hip mass. Implement as small additive meshes unioned before a final remesh, or as displacement from a generated height map (position/normal-space masks).
   - For fur/feather/scale breakup, use Geometry Nodes on the unified skin with painted/vertex-weight density masks.
   - Output: silhouette unchanged, surface reads as "designed".

5. **Retopology + budget.**
   - If the voxel skin is dense, shrinkwrap a cleaner cage or decimate with limits (preserve face/eye boundary verts; decimate body hardest). Triangulate.
   - Hard parts keep their own low-poly meshes. Target budget (e.g. 4k–15k tris total depending on role).
   - Output: game-ready mesh with predictable face counts.

6. **UVs and bake maps.**
   - Smart UV unwrap; scale eye/face islands up (e.g. ×1.5–2). Pack with margin.
   - Bake in Cycles: AO, normal (object/world), position, part/ID mask, and a soft top-light or curvature if useful. Use 1024–2048 px.
   - Output: map set for deterministic painting.

7. **Procedural paint (numpy).**
   - Base gradient by height/normal (lighter top/front, darker bottom/back). Hue-shift shadows.
   - Mask belly/muzzle/ear-inner/paw pads by position + normal direction.
   - Paint species markings (spots, stripes, mask) from 3D masks or UV-space patterns.
   - Paint face on a head-space canvas (yaw/pitch): eyes, lids, brows, blush, mouth, nose. Give eyes dark outline, iris gradient, pupil, 2–3 highlights.
   - Add low-amplitude noise for fur/skin breakup; keep values readable.
   - Output: one atlas texture per character (plus optional emissive/mask).

8. **Material/export assembly.**
   - Assign one material per texture/role (`Body`, `Eyes`, hard accessories). Set base colour texture; keep roughness/metallic simple.
   - Name parts `<Id>_Body`, `<Id>_Eyes`, etc. Origin at bottom centre (ground contact). Apply scale/rotation; confirm forward axis.
   - Export glTF 2.0 `.glb` (embedded textures, +Y up, apply modifiers). Record triangle count and texture size.

9. **Automated QA renders (the gate).**
   - Render 3/4, front, side, and a 128 px thumbnail on a neutral or game-like background.
   - Checks: silhouette reads, face reads at 128 px, eyes/highlights same-side, origin correct, forward axis correct, budget met, no inverted normals, no pure-white-on-white values.
   - Output: a contact sheet and a pass/fail report.

### What to automate first (highest value)

1. Spec-driven blockout + Skin/curve limb generation (gets proportions right).
2. Voxel-remesh + decimate budget pass (gets clean, cheap skin).
3. Bake + numpy paint (gets readable colour/material).
4. QA renders + metric checks (catches the common failures early).

Hand-author or manually tune only the hero feature silhouette and the face canvas when the species needs it; those two carry most of the perceived quality.

## Related

[[Character Modeling for Roblox Pets]] · [[Art Direction for Viral Roblox Sims]] · [[Importing GLB Models into Roblox]] · [[Craft Index]]

## Sources

- Blender Manual: Skin Modifier. https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/skin.html
- Blender Manual: Geometry Nodes. https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/index.html
- Blender Manual: Multiresolution Modifier. https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/multiresolution.html
- Blender Manual: Shrinkwrap Modifier. https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/shrinkwrap.html
- Blender Manual: Render Baking (Cycles). https://docs.blender.org/manual/en/latest/render/cycles/baking.html
- Blender Manual: Dynamic Topology Sculpting. https://docs.blender.org/manual/en/latest/sculpt_paint/sculpting/tool_settings/dyntopo.html
- Polycount Wiki: Topology. http://wiki.polycount.com/wiki/Topology
- Polycount Wiki: FaceTopology. http://wiki.polycount.com/wiki/FaceTopology
- Roblox Creator Docs: Modeling Requirements. https://create.roblox.com/docs/art/modeling/project-requirements
- Roblox Creator Docs: Creating Avatar Items / Characters. https://create.roblox.com/docs/art/characters/creating
- 80 Level: stylized character and creature art breakdowns (search: "stylized creature workflow"). https://80.lv/
- ArtStation: stylised creature breakdowns (search: "stylized creature breakdown"). https://www.artstation.com/
- Local practice evidence: `games/snowball-for-yetis/exports/src/critters.py`, `games/snowball-for-yetis/exports/src/v2/critters2.py`, and `games/snowball-for-yetis/exports/src/heroes_v2/heroes.py` (headless Blender Python pipelines used in this workspace).
