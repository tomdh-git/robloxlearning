---
type: craft
evergreen: true
tags: [craft, art, modeling, blender, pets, evergreen]
---
# Character Modeling for Roblox Pets

> **In one line:** Front-page pets (Pet Simulator 99, Adopt Me, Grow a Garden, Steal a Brainrot) read as cute and premium because of a **huge head**, **big glossy eyes with catch-lights**, **blush**, **soft rounded shapes**, and **one saturated body colour plus one accent**. You can build all of that from ellipsoids in under 4,000 triangles with no textures.

Worked example: the 15 critters for Snowball For Yetis (`games/snowball-for-yetis/exports/critters/`, built by `exports/src/critters.py` + `critterkit.py`, contact sheet in `media/models/critters/critters_sheet.png`).

## What makes a pet read as cute
- **Head ≈ 45–50 % of total height.** The body is a small egg or pear under it. Feet are two flattened ellipsoids poking out at the front, and arms are short nubs angled outward. If the head is under ~40 %, the pet reads as an "animal". Over 40 %, it reads as a "plushie".
- **Eyes low and wide.** Put the eye centres slightly **below** the head's equator (pitch −4° to +8°), about 22–28° to each side of centre. Each eye is about 20–25 % of the head width and taller than it is wide (h ≈ 1.25 × w). If the eyes sit high on the head, the pet looks adult.
- **Eye construction (the single biggest quality lever):**
  1. A dark (not pure black) glossy ellipsoid, #1E1A2E with roughness 0.08. Flatten it along the surface normal (depth ≈ 0.5 × width) and sink it about 25 % into the head so it bulges a little.
  2. Two **emissive white** catch-lights on its surface: a big one (≈ 35 % of eye width) at the upper-left and a small one (≈ 15 %) at the lower-right. Put them **on the same side on both eyes**, so they agree with one light direction. Mirrored highlights make the pet look cross-eyed.
  3. Optional coloured ring behind the eye (the owl's gold ring) for species identity.
- **Blush:** flattened pink ellipsoids (#FF8FA8) at about ±46° yaw and −16° pitch, just outside and below the eyes. Blush is cheap, and it is the second most important "cute" cue after the eyes.
- **Tiny mouth.** Use a small smile arc or a cat "w" drawn as a thin tube on the surface. A big mouth only works as a deliberate gag, like the yeti's toothy grin, and then the teeth must be large enough to read at phone size.
- **One identity feature, exaggerated:** bunny ears, the reindeer's glowing nose and antlers, the narwhal's horn, the walrus's tusks, the mammoth's trunk and tusks. At phone size, the silhouette plus that one feature is all the player sees.
- **Shared accessory = set identity.** The same knitted scarf on all 15 (alternating red and green with cream stripes) makes them read as one collection. That's the trick PS99 uses with hats and themed variants.

## Colour rules
- **One body colour, one lighter belly or muzzle colour, one accent.** Saturated, medium-light values. Avoid pure white bodies: the polar bear and yeti still use warm cream or cool white (#FFF0D6, #ECF0FF), otherwise they vanish on snow. Cream-on-snow is still a risk in game, so give white critters a coloured scarf and a dark nose.
- Keep face details (eyes, nose, mouth) **dark** so they read against every body colour.
- **Glow** is for rarity: the upper zones (Golem, Spirit, Narwhal horn) get emissive materials. In Roblox, set those MeshParts to `Neon` or add a PointLight. Don't make common critters glow.
- Preview with the **Standard** view transform, not AgX or Filmic. AgX desaturates toward pastel, which is not what Roblox shows.

## Triangle and structure budget (mobile)
- **Under 4,000 tris per pet** is plenty. Spend triangles on the head and eyes. Use 18×12 segments for the head, 14×9 for the body, 12×8 for medium parts, 8×6 for anything smaller than 7 cm, and 18×12 for the eyes (they are the focal point). Set segment counts from part size. Fixed 16×10 on every sphere blew the budget to 6–7k.
- **Decimate only the biggest organic mesh** (usually `Fur`) and never the eyes or highlights. A uniform Decimate over everything chewed thin tubes (walrus tusks, scarf stripes) into jagged bands. A greedy loop ("collapse the largest mesh until total ≤ 3,900") kept the details clean.
- **One mesh per material** (`<Id>_<Material>`), parented under an empty named `<Id>`. Each mesh becomes one MeshPart with its colour, which is robust whatever the importer does with multi-material meshes.

## Export settings for Roblox GLB import
- glTF 2.0 **binary (.glb)**, `+Y up`, apply modifiers, materials exported, **no UVs or textures** (base colour factor only), no animation.
- Work in **metres** and model about 2 m tall. Roblox imports 1 stud = 0.28 m, so a 2 m critter arrives at ~7 studs. Rescale the Model in Studio rather than modelling in studs.
- **Origin at bottom centre** (lowest vertex at 0). Spawning code can then put the pivot on the ground with no offset. Floating critters (Spirit) still put the origin at their lowest point.
- **Material colours are linear in Blender.** Convert sRGB hex to linear before writing Base Color, or every colour comes out washed out.

## Orientation pitfalls
- Model facing **Blender −Y** (Blender's "Front" view). With +Y-up export, Blender (x, y, z) → glTF (x, z, −y), so the face ends up on **glTF +Z**. Verify it: read the GLB JSON and check that the eye mesh's POSITION min/max z is positive.
- Roblox's `CFrame.LookVector` is **−Z**. A model whose face is on +Z will look *backwards* relative to its LookVector unless the importer compensates. Test **one** model in Studio first. If it faces away, rotate the pivot 180° about Y once in the spawn code. Don't hand-fix 15 files.
- Mirrored parts made with a negative-scale matrix get inside-out normals after `transform_apply`. Recalculate normals (bmesh `recalc_face_normals`) on every part before joining.

## Blender techniques that worked
- **Ellipsoids for everything soft** (UV spheres scaled, smooth shaded). This gave the right plush look straight away. Overlapping a second ellipsoid that pokes slightly out of the first gives clean colour patches (bellies, muzzles, the penguin's face mask, the yeti's blue face) without textures or boolean cuts.
- **Placing features on an ellipsoid analytically:** for a direction d, t = 1/√Σ(dᵢ/rᵢ)² gives the surface point, and (x/a², y/b², z/c²) gives the normal. Orient features with `normal.to_track_quat('Z','Y')`. Eyes, blush, noses and spots then all sit perfectly flush, controlled by yaw and pitch in degrees.
- **Catmull-Rom swept tubes** (bmesh rings along a path with a radius profile) for ears, tails, horns, tusks, antlers, trunks, whiskers and scarf tails. One helper covers ~60 % of the non-sphere parts. A cosine radius modulation (`spiral_amp`) makes the narwhal's spiral horn, and a "flat" factor makes ear and scarf cross-sections.
- **Faceted 6-sided crystals with flat shading** for ice (golem shards, dragon wings, cheek ruffs, mammoth shag). They contrast nicely with the smooth bodies.
- **Bevelled cubes** (Bevel modifier, 2 segments, ~45 % width) for the golem: blocky, but still soft.
- **Feature on the wrong surface:** when a mask or face plate covers the head, put the eyes on the **mask** ellipsoid, not the head. The penguin and yeti eyes were buried until I moved them.
- **Preview renders:** Cycles CPU at 64 samples with denoise, a transparent film plus a shadow-catcher floor, composited onto a flat #DDEBFF. That's about 10 s per pet at 640². A key light from upper-left front, a cool fill from the right, and a strong rim from behind separate a white pet from a light background.

## What failed
- **Eevee in `--background`** with world strength 1 on a light world: everything blew out to white, and the visible floor horizon looked cheap. Cycles with a shadow catcher was simpler and prettier.
- Reading `matrix_world` right after setting loc/rot/scale (no depsgraph update yet) returns a stale matrix. The mirrored copies became 1 m unit spheres. Use `matrix_basis`.
- A face plate that only just protrudes from the head shows as a thin, ragged patch. Push it ~0.1 m forward and flatten it.
- Teeth placed *outside* an open-mouth ellipsoid were swallowed by its bulge. Sink the mouth nearly flush (sink 0.75) and put the teeth on its upper edge.

## Checklist before calling a pet done
1. At 128 px, can you name the species from silhouette and colour alone?
2. Is the head at least 45 % of the height, with the eyes at or below the equator?
3. Do both eyes have highlights on the same side? Is there blush?
4. Is it under 4,000 tris, with eyes untouched by decimation?
5. Is the origin at bottom centre, and does the face point at glTF +Z (or whatever your Studio test showed)?
6. Is the colour readable on snow (white critters need a dark nose and a coloured accessory)?

Related: [[Art Direction for Viral Roblox Sims]] · [[VFX Recipes]] · [[Craft Index]]

## Front-page pet construction rules (researched 2026-12-14)
Sources: image searches of Pet Simulator 99 Huge pets, Adopt Me (Frost Dragon, Arctic Reindeer, Snow Owl), Grow a Garden pets (Red Fox, Raccoon), plus the Snipe For Animals and Pet Sim captures in `games/snowball-for-yetis/media/research/`. This section **supersedes the "flat vertex colour, shared scarf" advice above**: the 2026-12-14 review flagged exactly those as AI tells.

**Two house styles on the front page.** PS99, Grow a Garden and Snipe For Animals use **blocky voxel pets** (cube head, painted pixel face, two-tone patches). Adopt Me uses **soft chibi with painted gradients**. Pick one per game and don't mix. Snowball For Yetis is soft chibi (Adopt Me lineage).

- **Silhouette first.** Every pet in a set has a different outline at 128 px: pose (sitting, prancing, crouched, banana-lying, flexing, floating), mass (egg, pear, block, tube) and one oversized species feature (floppy ear, antlers, tusks, spiral horn, wings, trunk, ear tufts). If two pets share a pose they need different masses.
- **Head-to-body ratio.** 45–55 % of height for small pets, about 35–40 % for big or heavy ones (Golem, Mammoth), so mass reads as power. Adopt Me heads blend into the body. There is no visible neck seam.
- **Eyes** (the biggest lever). 25–30 % of head width. They are a painted texture, not a black sphere. Use a dark outline ring, a **coloured iris gradient (dark top, bright bottom)**, a pupil, **2–3 white highlights** (big upper-left, small lower-right, tiny sparkle) on the same side for both eyes, and a separate glossy eye mesh. Iris colour varies by species. Expression comes from **lids painted over the eye** (sleepy flat lid, angry slanted lid, happy lower-lid curve, closed `^ ^` arcs, a wink) and from look direction. No two pets in a set share an expression.
- **Texture approach.** Use one 1024 atlas per pet with gradients baked in: darker top and back, lighter belly and muzzle, darker extremity tips (ear tips, socks, tail tip), baked AO in creases, painted blush, painted mouth, nose and brows, and species markings (spots, chevrons, cracks, fawn dots, stripes). Low-amplitude fur noise breaks up the plastic look. Adopt Me's own surfaces are almost flat, with painted gradients and markings, and use little specular.
- **Forms.** No visible primitive joins. Union the blobs and voxel-remesh them into one surface, then smooth, so limbs flow into the body. Hard parts (horns, tusks, antlers, hats, crystals) may stay separate. Crystals should be flat-shaded for contrast.
- **Poly density.** Roblox front-page pets are light (about 2–10k triangles). Spend triangles on the silhouette and eyes; the texture carries the detail.
- **Accessories by rarity, not as a set stamp.** Common pets are bare. Rare and higher pets get one accessory that fits their character (bell collar, beanie, ice crown). **Never** one shared accessory across the set.
- **Rarity variants are swaps of the same model:**
  - **Gold** (PS99, Steal a Brainrot): the whole body tinted metallic gold, with the face kept readable.
  - **Rainbow**: an animated hue-cycling gradient.
  - **Shiny**: a sparkle particle overlay.
  - **Adopt Me Neon**: specific parts (ears, paws, tips) glow in an accent colour.
  - **Mega Neon**: those glow parts cycle colours.

  Build the base texture so variants can be a tint or texture swap. Keep extremity regions distinct so a "neon parts" mask is easy.
- **Snow contrast.** Avoid pure-white bodies. Use fawn, grey-spotted or blue-shaded variants, and dark face details.

**Pipeline that produced the v2 set** (`games/snowball-for-yetis/exports/src/v2/kit2.py` + `critters2.py`, about 15 s per critter headless):
1. Build primitives (each keeps an analytic SDF).
2. Voxel-remesh the skin (0.011 m), smooth it, and decimate to ≤ 9.6k triangles in total.
3. Smart-UV the mesh, with eye islands scaled ×1.7.
4. Bake position, normal, part-id and AO maps in Cycles.
5. Paint the texture in numpy from those maps. Use 3D volume masks for patches and a yaw/pitch "face canvas" on the head ellipsoid for mouths, brows and blush. Part ids for remeshed skin come from the SDF argmin.
6. Export the GLB as `<Id>_Body` + `<Id>_Eyes` sharing one embedded PNG.

Roblox's Open Cloud Model import **kept the texture** (MeshPart.TextureID set on both parts), so SurfaceAppearance was not needed. Colours and emission are irrelevant once a texture is used.

**Known gaps** (for the next pass, with an independent reviewer):
- The Owl's eyes read small under the sleepy lids.
- The Mammoth's raised trunk is hidden by the head in 3/4 view.
- The Dragon's wing membranes read as blobs. They need scalloped fingers.
- Gold and Aurora finishes still recolour `Part.Color`, which a textured MeshPart ignores. They need a texture or tint swap.
