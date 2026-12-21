---
type: craft
evergreen: true
tags: [craft, art, evergreen]
---
# Art Direction for Viral Roblox Sims

> **In one line:** Blocky, saturated, high-contrast worlds with long sightlines to the next goal. They are cheap to build, read at phone size, and look unmistakably "Roblox".

## Why voxel / blocky stud style
The trending short-session games (e.g. [[Snipe For Animals]], [[Throw an Egg Into Space]]) use blocky parts, stud or voxel textures and simple shapes. Reasons:
- **Cheap and fast.** Parts, simple meshes and a few textures. A new biome is a recolour plus props, which keeps up the [[Content Cadence]].
- **Consistent.** A small set of materials and shapes makes everything look like one world, even with free assets mixed in.
- **Readable at phone size.** Big flat shapes and strong colours survive a 6-inch screen; fine detail does not.
- **Nostalgic Roblox identity.** Studs and blocks signal "classic Roblox", which the core audience likes.
- **Light on devices.** Low part and texture counts run on low-end phones.

What to take from it: limit each biome to 3–5 materials, use one scale for all props, and let colour carry more than texture. (These games often build from Parts; our own final art comes from meshes, `docs/system/MODELING.md` "Tools". Whether a game looks blocky at all is a style decision.)

## Palette
- **Saturated, not realistic** in this genre (a style decision per game, not a rule).
- **One dominant hue per biome** (grass green, ice blue, desert orange, lava red) so zones are recognisable instantly, also in thumbnails.
- **Reward colours stay reserved:** gold, rainbow and neon are for money, rarity and goals, not scenery.

## Sightlines show progression
Make the next goal visible from where you stand.
- Snipe For Animals: a long straight lane through biomes receding to the horizon, with a floating **MAX RANGE** marker showing exactly how far you can reach. Progress is literally a distance you can see ([[Trained Reach Stat]], [[Area Gating]]).
- Keep a **landmark at the far end** (giant tree, portal, glowing tower). It is [[Future-Self Framing]] in level form.
- Reduce `Atmosphere.Density` / `Haze` so far goals stay visible. Fog that hides the goal hides the motivation.

## Contrast rules for a pale ground
A scene where ground and subjects are all pale reads as nothing: no depth, no focus, targets vanish. Fixes that worked:
- **Temperature contrast:** warm subjects (cream, wood, orange) against a cool, slightly blue ground (≈ 230, 240, 255); keep warm colours for things you interact with.
- **Dark frames around bright play spaces:** dark walls or trees along a bright path push the eye down it.
- **Glowing pillars (Neon parts + `PointLight`) mark zones** and zone borders.
- **Pale subjects vanish on a pale ground** → give them a dark or saturated accent and make far targets larger (about 1.8× was needed for far targets on a phone).
- Check the scene as a **greyscale screenshot**: if target and ground are the same grey, fix the values, not just the hues.

## Lighting quick settings
- `Lighting.Technology` Future or ShadowMap; bright `Ambient`/`OutdoorAmbient` so shadows are never black.
- A light `ColorCorrectionEffect` (Saturation +0.1–0.2, Contrast +0.05) for the "pop" look.
- `Bloom` low (Intensity ~0.5, Threshold ~0.9) so Neon reward objects glow without washing out the screen.

## Thumbnails and icons
Use the same language as the game, exaggerated: big numbers ("1,000m"), one hero object, a trail or arrow showing motion, saturated sky. See [[Thumbnail Patterns]].

## Pitfalls
- Realistic textures and muted palettes: they look "off-brand" and read poorly on phones.
- Mixing free models of different styles and scales.
- Copying another game's characters or art. Copy the **style principles**, never the assets ([[Ethics and Guardrails]]).

## Store art (thumbnail and icon) lessons
Measured while making store art in headless Blender plus a PIL composite:
- **Render on a transparent film and paint the sky in 2D.** A vertical gradient and a backlight bloom behind the hero give a sky you control fully. Blender's world colour is then only fill light.
- **Use the Standard view transform, not AgX, and keep lights low.** White and pale surfaces blow out first. Emission over about 0.5 on saturated colours clips to magenta or pink, so a coloured glow has to come from a darker base, low emission and a 2D halo.
- **Add glows with alpha compositing, not additive blending, over pale areas.** Additive glow vanishes on white.
- **One story per frame:** hero on one third, the prize in the foreground of the other third, and the action on a diagonal between them, ending on something in the empty middle. Fill dead space with story, not props.
- **Draw motion in 2D:** a tapered wedge, two speed lines and a crisp object with a dark outline. A pale 3D object against a pale background is invisible.
- **Badge text:** a heavy font, a gradient with a top-half shine, a thick dark stroke, a drop shadow and a few degrees of tilt, away from faces. Don't repeat the title, because Roblox shows it under the tile.
- **Icon:** a face close-up and the prize only, on a radial background, no text. A dark silhouette outline separates pale subjects from the background.
- **Check at phone size:** save a 384×216 downscale and make sure the face, the prize and the badge still read.

## Hub composition and lighting (researched 2026-12-14)
Sources: image searches of the current Christmas updates (Grow a Garden "Christmas Harvest", Steal a Brainrot "Christmas Update", Pet Simulator 99 "Christmas World 2025"), captures of Snipe For Animals, and guide pages ([rblxguide GaG Christmas 2026](https://rblxguide.com/games/grow-a-garden/updates/grow-a-garden-christmas-event-2026-guide), [GaG wiki Christmas Harvest](https://growagarden.fandom.com/wiki/Christmas_Harvest_Event), [Sportskeeda SAB map guide](https://www.sportskeeda.com/roblox-news/steal-brainrot-map-guide), [PS99 wiki Christmas 2025](https://allthings.how/pet-simulator-99-elf-on-a-shelf-event-2025-and-every-known-location-so-far/), [allthings.how Snipe For Animals starter](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/)).

**Clustering, not scatter.**
- PS99's Christmas World puts pines in tight groups of 3–7 on raised terraces and cliff tops, with big negative space between groups. Nothing stands at even spacing.
- Snipe For Animals frames its lane with tall walls or cliffs. Trees sit *on top of* the walls in clumps, and tunnel arches are cut into the walls as biome markers. The lane floor itself stays clear.
- Rule of thumb: groups of 3–5 at mixed scales (1 big, 2 medium, 1–2 small) with a rock or ground skirt at the base. Groups should overlap in silhouette, and the gap between groups should be wider than the groups themselves.

**Landmarks.**
- Every front-page Christmas hub has one oversized hero landmark at the hub centre: GaG's giant tree on a round stage, PS99's giant candy canes, and SAB's tree beside the bases.
- Each zone border also gets its own silhouette. PS99 uses portals and arches, and Snipe uses tunnel mouths and a floating MAX RANGE marker.
- Landmarks sit **beside** the play line, not on it, so they never block the target view.

**Path framing.**
- SAB uses a red-carpet centre path, with the bases lined up on both sides of the conveyor, and the lights trace each base's roof outline.
- GaG uses a circular brick or wood stage, a low wooden fence ring and lit stall signs (SEEDS / GARDEN / SELL) along one arc.
- Fences, rails and light strings lead the eye down the lane and outline the silhouettes. String lights are used as **outlines** (eaves, rails, roof ridges), not as scatter.

**Lighting and time of day.**
- Most front-page sims stay in **bright day** (GaG, PS99 and SAB are all high-key) so that pets and plants stay readable. The "Christmas" feel comes from saturated red and green props and outline lights, not from a dark scene.
- Snipe For Animals backlights its lane: a low, warm, hazy sun sits at the lane's vanishing point and blooms around the far biomes.
- Takeaway for a festive or pale scene: **golden hour, not night**, reads well (ClockTime about 16.6–17): low warm sun behind or beside the path's end, bright cool ambient so shadows are blue, not black, warm PointLights on lamps and string lights only, characters lit by the ambient, never in silhouette.

**Payoff in view.**
- SAB: your base is beside the conveyor, so you see income and the belt in one frame.
- GaG: your plot *is* the play space.
- PS99: pets follow you everywhere, and the earned stuff is always on screen.
- Snipe For Animals: your plot of shot animals sits right at the shooting table.
- Rule: the collection display (plot, shelf, base) must be **within about 30 studs of, and in the same camera frame as**, the action spot.

## Related
[[Craft Index]] · [[VFX Recipes]] · [[Thumbnail Patterns]] · [[Future-Self Framing]] · [[Area Gating]] · [[Shoot or Throw Collector]]

## Hero and boss model rules (researched 2026-12-14)
From rebuilding hero props and a boss character after a review called them "early AI-coded" (primitive assembly, flat colours, washed-out shading). Sources: Roblox SurfaceAppearance docs, Roblox artist onboarding, devforum hand-painted and baking threads, stylised character listings on CGTrader/Fab/RenderHub (style study only, nothing copied). Current method: `docs/system/MODELING.md`.

**Silhouette and proportion**
- A menacing boss is often a **wedge**: huge chest and shoulders, short planted legs, long arms with oversized hands. One asymmetric gesture makes the silhouette read as a character, not a statue.
- **The face is the target.** Check it at 360 px wide: if you can't read the expression, scale the head, eyes and mouth, not the detail.
- **Fur or surface tufts are part of the body, not stuck on.** Model tufts as tapered tubes, then voxel-remesh them with the body into one surface (voxel ≈ 0.6% of height, 3 smooth passes, decimate to budget). Vary tuft lengths; a row of equal spikes reads as a sawtooth skirt.
- Only crisp things stay separate meshes: horns, teeth, claws and eyes.

**Painted texture recipe (no Substance needed)**
- One atlas per model (2048 for a hero, 1024 for props), smart-UV unwrapped. Bake position, normal, part-id and AO with Cycles, then paint in numpy: gradients by height or region, pattern masks, face strokes on a head "canvas" (yaw/pitch).
- **Bake AO and a soft top-light into the base colour.** Roblox's lighting does not do contact AO at this scale, so a flat-coloured mesh looks like plastic.
- **Hue-shift the shadows; never darken with black.** Gold shadows go orange-brown (darkened yellow turns olive), white shadows go blue-lavender, red shadows go crimson-purple: `col *= 1 - ao_amount * (1 - tint)`.
- Pale subjects need a **value gradient** (bright top to a darker cool lower body) to read against pale grounds without outlines.

**Premium materials, painted**
- **Gold with real bevels:** rings with ≥7 profile segments, a painted ramp by normal Z (deep orange-brown below, saturated side, pale top), a painted specular band and brighter bevel edges. Cream-white gold reads as plastic.
- **Pedestal:** lathe profile (plinth → cove → fluted waist → flared collar → chamfered top), real geometry flutes, grooves painted darker and ridges lighter, a front medallion that stands proud of the surface.
- **Glass:** a separate, near-clear sphere with a bright rim and one hard highlight; in Roblox `Material.Glass` at Transparency 0.5–0.65. Never tint the glass strongly; what's inside is the subject.
- **Wrapped boxes:** print the pattern in the texture, catch-lights on the bevels, satin ribbon with warm shadows.

**Budgets that held**
- Hero character about 17k triangles (16k skin + 1k eyes); pedestal 8k; small prop 3.5k; one texture each.
- Roblox colour and emission caveats: [[Importing GLB Models into Roblox]].

**Process**
- Iterate by **render → look at full size → look at a 360 px downscale**. Three passes per model typically fix a face too small, olive gold, a sunken medallion, hidden flutes and identical tufts.
