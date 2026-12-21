---
type: craft
evergreen: true
tags: [craft, art, modeling, blender, pets, evergreen]
---
# Character Modeling for Roblox Pets

> **In one line:** Front-page pets (Pet Simulator 99, Adopt Me, Grow a Garden, Steal a Brainrot) read as cute and premium because of a **huge head**, **big glossy eyes with catch-lights**, **soft rounded shapes**, a **painted texture** and **one saturated body colour plus one accent**. This note is market research plus measured construction facts for the **cartoon** realism level. Whether a game uses that level at all is its own decision (`docs/system/DECISIONS.md`); the general method is `docs/system/MODELING.md`.

## What front-page pets do (researched 2026-12-14)
Sources: image searches of Pet Simulator 99 Huge pets, Adopt Me pets, Grow a Garden pets, Snipe For Animals and Pet Simulator captures.

**Two house styles.** PS99, Grow a Garden and Snipe For Animals use **blocky voxel pets** (cube head, painted pixel face, two-tone patches). Adopt Me uses **soft chibi with painted gradients**. A game picks one and doesn't mix.

- **Silhouette first.** Every pet in a set has a different outline at 128 px: pose (sitting, prancing, crouched, lying, flexing, floating), mass (egg, pear, block, tube) and one oversized feature. If two pets share a pose they need different masses.
- **Head-to-body ratio.** 45–55 % of height for small pets, about 35–40 % for big or heavy ones, so mass reads as power. Adopt Me heads blend into the body with no visible neck seam. Under ~40 % reads as an "animal", over it as a "plushie".
- **Eyes** (the biggest lever). 25–30 % of head width, at or slightly below the head's equator. A painted texture, not a black sphere: dark outline ring, coloured iris gradient (dark top, bright bottom), pupil, **2–3 white highlights** (big upper-left, small lower-right, tiny sparkle) on the **same side on both eyes** (mirrored highlights look cross-eyed), and a separate glossy eye mesh. Expression comes from **lids painted over the eye** and from look direction. No two pets in a set share an expression or an eye shape.
- **Texture.** One 1024 atlas per pet with gradients baked in: darker top and back, lighter belly and muzzle, darker extremity tips, baked AO in creases, painted mouth, nose and markings. Low-amplitude noise breaks up the plastic look. Adopt Me's surfaces are almost flat, with little specular.
- **Forms.** No visible primitive joins: limbs flow into the body. Hard parts (horns, tusks, antlers, hats, crystals) may stay separate.
- **Poly density.** About 2–10k triangles. Spend them on the silhouette and eyes; the texture carries the detail.
- **Accessories by rarity, not as a set stamp.** Commons are bare. Rarer pets get one accessory that fits their character. One shared accessory on every pet reads as an AI tell.
- **Rarity variants are swaps of the same model:** Gold (metallic tint, face kept readable), Rainbow (animated hue cycle), Shiny (sparkle overlay), Adopt Me Neon (extremities glow), Mega Neon (those cycle colours). Build the base texture so a variant is a tint or texture swap; keep extremity regions distinct so a "glow parts" mask is easy.

## Cartoon face construction (measured)
- Eyes: dark (not pure black) glossy ellipsoid, roughness about 0.08, flattened along the surface normal (depth ≈ 0.5 × width), sunk about 25 % into the head so it bulges a little. Taller than wide (h ≈ 1.25 × w), about 22–28° to each side of centre.
- Catch-lights: a big one (≈ 35 % of eye width) upper-left and a small one (≈ 15 %) lower-right, emissive white, same side on both eyes.
- Blush (if the style uses it): flattened ellipsoids just outside and below the eyes.
- Mouth: small, or a deliberate gag; teeth must be large enough to read at phone size.
- Keep face details dark so they read against every body colour.

## Colour
- One body colour, one lighter belly or muzzle colour, one accent; saturated, medium-light values.
- Avoid pure white bodies: a pale body vanishes on a pale ground. Use a value gradient and dark face details.
- Glow is for rarity only. In Roblox, a textured MeshPart ignores `Color`, so rarity tints need a texture swap.
- Preview with the **Standard** view transform, not AgX or Filmic: AgX desaturates toward pastel, which is not what Roblox shows.

## Export for Roblox GLB import
- glTF 2.0 **binary (.glb)**, `+Y up`, apply modifiers.
- Roblox imports 1 stud = 0.28 m: a 2 m model arrives at about 7 studs. Rescale the Model in Studio rather than modelling in studs.
- **Origin at bottom centre** (lowest vertex at 0), so spawning code puts the pivot on the ground with no offset; floating characters too.
- **Material colours are linear in Blender.** Convert sRGB hex to linear before writing Base Color, or colours come out washed out.
- Roblox's Open Cloud model import **keeps an embedded texture** (MeshPart.TextureID is set), so SurfaceAppearance is not needed for a painted albedo.
- Untextured option: one mesh per material (`<Id>_<Material>`) under an empty named `<Id>`; each becomes one MeshPart with its colour.

## Orientation pitfalls
- Model facing **Blender −Y** (the "Front" view). With +Y-up export, Blender (x, y, z) → glTF (x, z, −y), so the face ends up on **glTF +Z**. Verify by reading the GLB JSON: the eye mesh's POSITION z should be positive.
- Roblox's `CFrame.LookVector` is **−Z**. Test **one** model in Studio first; if it faces away, rotate the pivot 180° about Y once in the spawn code. Don't hand-fix every file.
- Mirrored parts made with a negative-scale matrix get inside-out normals after `transform_apply`. Recalculate normals before joining.

## Blender techniques that worked
- **Placing features on an ellipsoid analytically:** for a direction d, t = 1/√Σ(dᵢ/rᵢ)² gives the surface point, and (x/a², y/b², z/c²) the normal. Orient with `normal.to_track_quat('Z','Y')`. Eyes, noses and spots sit flush, controlled by yaw and pitch.
- **Catmull-Rom swept tubes** (rings along a path with a radius profile) cover most non-sphere parts: ears, tails, horns, trunks, whiskers. A cosine radius modulation makes a spiral horn; a "flat" factor makes ear cross-sections.
- **Faceted 6-sided crystals with flat shading** contrast well with smooth bodies.
- **Segment counts from part size,** not fixed: 18×12 for head and eyes, 14×9 body, 12×8 medium, 8×6 for parts under 7 cm. A fixed 16×10 everywhere doubled the budget.
- **Decimate only the biggest organic mesh,** never the eyes or highlights. Uniform decimation chews thin tubes into jagged bands.
- **Feature on the wrong surface:** when a mask or face plate covers the head, put the eyes on the mask, not the head, or they get buried.
- **Preview renders:** Cycles CPU at 64 samples with denoise, transparent film plus a shadow-catcher floor, composited onto a flat background; about 10 s at 640². Key from upper-left front, cool fill from the right, strong rim from behind to separate a pale subject from a light background.
- **A painted-texture pipeline** (about 15 s per character headless): primitives with analytic SDFs → voxel-remesh the skin (about 0.011 m), smooth, decimate to budget → smart-UV with eye islands scaled ×1.7 → bake position, normal, part-id and AO in Cycles → paint in numpy from those maps (3D masks for patches, a yaw/pitch "face canvas" for mouths and brows; part ids for remeshed skin from the SDF argmin) → export body and eyes sharing one embedded PNG. Current method: `docs/system/MODELING.md` and `tools/blender/creature_kit/`.

## What failed
- **Eevee in `--background`** with a bright world blew everything out to white. Cycles with a shadow catcher was simpler and better.
- Reading `matrix_world` right after setting loc/rot/scale returns a stale matrix (no depsgraph update yet). Use `matrix_basis`.
- A face plate that only just protrudes from the head shows as a thin, ragged patch. Push it forward and flatten it.
- Teeth placed outside an open-mouth ellipsoid were swallowed by its bulge. Sink the mouth nearly flush and put the teeth on its upper edge.
- Flat vertex colour and one shared accessory on every pet were flagged by a review as AI tells.

## Checklist (cartoon level)
1. At 128 px, can you name the character from silhouette and colour alone?
2. Head share and eye height as the style bible says?
3. Both eyes' highlights on the same side; each character its own eye shape?
4. Within the triangle budget, eyes untouched by decimation?
5. Origin at bottom centre; face direction checked in Studio?
6. Readable on the game's own ground colour?

Related: [[Art Direction for Viral Roblox Sims]] · [[Pro Stylised Creature Modeling Pipeline]] · [[Importing GLB Models into Roblox]] · [[Craft Index]]
