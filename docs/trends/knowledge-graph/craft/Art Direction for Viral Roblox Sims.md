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

How to apply: build from Parts and simple MeshParts; limit each biome to 3–5 materials; use the same scale for all props; prefer `SmoothPlastic`/`Plastic` with colour over detailed textures.

## Palette
- **Saturated, not realistic.** Bright greens, blues, oranges, candy colours.
- **One dominant hue per biome** (grass green, snow blue, desert orange, lava red) so zones are recognisable instantly, also in thumbnails.
- **Reward colours stay reserved:** gold, rainbow and neon are for money, rarity and goals, not scenery.

## Sightlines show progression
Make the next goal visible from where you stand.
- Snipe For Animals: a long straight lane through biomes receding to the horizon, with a floating **MAX RANGE** marker showing exactly how far you can reach. Progress is literally a distance you can see ([[Trained Reach Stat]], [[Area Gating]]).
- Keep a **landmark at the far end** (giant tree, portal, glowing tower). It is [[Future-Self Framing]] in level form.
- Reduce `Atmosphere.Density` / `Haze` so far goals stay visible. Fog that hides the goal hides the motivation.

## Contrast rules (learned building a snow map, 2026-12-14)
An **all-white snow scene reads as nothing**: no depth, no focus, targets vanish. Fixes that worked:
- **Temperature contrast:** warm subjects (cream, wood, orange) against cool blue-white snow. Tint the snow slightly blue (≈ 230, 240, 255) and keep warm colours for things you interact with.
- **Dark frames around bright play spaces:** dark pine walls along a bright corridor push the eye down the lane.
- **Glowing pillars (Neon parts + `PointLight`) mark zones** and zone borders.
- **White critters vanish on snow** → give them a theme-appropriate colour pop (a red or green scarf) and **scale lane targets up about 1.8×**. Targets must be readable at the far end of the lane on a phone.
- Check your scene as a **greyscale screenshot**: if the target and the ground are the same grey, fix the values, not just the hues.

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
Learned making the Snowball For Yetis store art (`games/snowball-for-yetis/exports/src/store/`: `render_store.py` in headless Blender, then `composite_store.py` in PIL).
- **Render on a transparent film and paint the sky in 2D.** A vertical gradient (deep blue at the top to cyan at the horizon), soft aurora ribbons and a backlight bloom behind the hero give a sky you control fully. Blender's world colour is then only fill light.
- **Use the Standard view transform, not AgX, and keep lights low.** White fur and snow blow out first. Emission over about 0.5 on saturated colours clips to magenta or pink, so a "purple glow" has to come from a darker purple base, low emission and a 2D halo.
- **Add glows with alpha compositing, not additive blending, over white.** Additive glow vanishes on snow. A purple halo alpha-composited outside the glass and a purple inner edge make the snow globe read as glowing.
- **One story per frame:** hero (Yeti) on the right third, the prize (glowing globe) in the foreground left third, and the action (snowball) on a diagonal from the hero's hand to a cute victim in the empty middle. Fill the dead space with that victim, not with props.
- **Draw motion in 2D:** a tapered wedge (cyan outer, white core), two speed lines and a crisp ball with a dark outline. A 3D snowball against the snow is invisible.
- **Badge text:** a heavy font (Segoe UI Black), a horizontal aurora gradient with a top-half shine, a 10 px dark navy stroke, a drop shadow and a few degrees of tilt. Put it in the sky, away from faces. "NEW!" goes small in a corner. Do not repeat the title, because Roblox shows it under the tile.
- **Icon:** a face close-up and the prize only, on a radial background (cyan centre to deep blue) with faint rays. A dark silhouette outline separates the white fur from the background. Keep the prize away from the mouth, and use no text.
- **Check at phone size:** save a 384×216 downscale and make sure the face, the globe and the badge still read.

## Hub composition and lighting (researched 2026-12-14)
Sources: image searches of the current Christmas updates (Grow a Garden "Christmas Harvest", Steal a Brainrot "Christmas Update", Pet Simulator 99 "Christmas World 2025"), the workspace capture of Snipe For Animals (`games/snowball-for-yetis/media/research/`), and guide pages ([rblxguide GaG Christmas 2026](https://rblxguide.com/games/grow-a-garden/updates/grow-a-garden-christmas-event-2026-guide), [GaG wiki Christmas Harvest](https://growagarden.fandom.com/wiki/Christmas_Harvest_Event), [Sportskeeda SAB map guide](https://www.sportskeeda.com/roblox-news/steal-brainrot-map-guide), [PS99 wiki Christmas 2025](https://allthings.how/pet-simulator-99-elf-on-a-shelf-event-2025-and-every-known-location-so-far/), [allthings.how Snipe For Animals starter](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/)).

**Clustering, not scatter.**
- PS99's Christmas World puts pines in tight groups of 3–7 on raised snow terraces and cliff tops, with big negative space (open snow) between groups. Nothing stands at even spacing.
- Snipe For Animals frames its lane with tall walls or cliffs. Trees sit *on top of* the walls in clumps, and tunnel arches are cut into the walls as biome markers. The lane floor itself stays clear.
- Rule of thumb: groups of 3–5 at mixed scales (1 big, 2 medium, 1–2 small) with a rock or drift at the base. Groups should overlap in silhouette, and the gap between groups should be wider than the groups themselves.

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
- Takeaway for a snow map: use **golden hour, not night** (ClockTime about 16.6–17). The sun should be low and warm, behind or beside the lane end. Keep ambient bright and cool so shadows are blue, not black. Warm PointLights belong on lanterns and string lights only. Keep critters lit by the bright ambient, never in silhouette.

**Payoff in view.**
- SAB: your base is beside the conveyor, so you see income and the belt in one frame.
- GaG: your plot *is* the play space.
- PS99: pets follow you everywhere, and the earned stuff is always on screen.
- Snipe For Animals: your plot of shot animals sits right at the shooting table.
- Rule: the collection display (plot, shelf, base) must be **within about 30 studs of, and in the same camera frame as**, the action spot.

**Applied to Snowball For Yetis (world v2).**
- Pines and rocks are regrouped into framing clusters along the lane edges, with clear sightlines.
- Each zone gate gets a landmark beacon (a lit stone cairn with a zone-coloured flame).
- A log-cabin shop and a cozy deck have garland and outline string lights.
- Lighting is golden hour (ClockTime about 16.8), with warm sun, cool ambient, Atmosphere tuned so the far goal stays visible, and a solid Yeti with a blob shadow.

## Related
[[Craft Index]] · [[VFX Recipes]] · [[Thumbnail Patterns]] · [[Future-Self Framing]] · [[Area Gating]] · [[Shoot or Throw Collector]]

## Hero and boss model rules (researched 2026-12-14)
From rebuilding the Snowball For Yetis YetiHero, GlobeBase and Present after a review called them "early AI-coded" (primitive assembly, flat colours, washed-out shading). Sources: Roblox SurfaceAppearance docs, Roblox artist onboarding, devforum hand-painted and baking threads, stylized-yeti and snow-globe listings on CGTrader/Fab/RenderHub (style study only, nothing copied). Pipeline: `games/snowball-for-yetis/exports/src/heroes_v2/` (`hkit.py`, `heroes.py`, `sheet.py`); renders in `media/models/heroes_v2_sheet.png`.

**Silhouette and proportion**
- A boss is a **wedge**: huge chest and shoulders, short planted legs, long arms with oversized hands. One asymmetric gesture (a raised waving arm) makes the silhouette read as a character, not a statue.
- **The face is the target.** Make the head about 1/5 of the height, sunk forward between the shoulders, and give it a contrasting mask (ice-blue skin on white fur). Big eyes (painted iris gradient + 2–3 highlights), a wide dark grin, and separate bright fangs. Check it at 360 px wide: if you can't read the expression, scale the head, eyes and mouth, not the detail.
- **Fur is sculpted into the body, not stuck on.** Model tufts as tapered tubes, then voxel-remesh them with the body into one surface (Blender Remesh, voxel ≈ 0.6% of height, 3 smooth passes, decimate to budget). This removes the "faceted shards on smooth spheres" clash. Vary tuft lengths with a hash; a row of equal spikes reads as a sawtooth skirt.
- Only crisp things stay separate meshes: horns, teeth, claws and eyes. They keep sharp edges, and the eyes get their own UV scale for a crisp iris.

**Painted texture recipe (no Substance needed)**
- One atlas per model (Yeti 2048, props 1024), smart-UV unwrapped. Bake position, normal, part-id and AO with Cycles, then paint in numpy: gradients by height or region, pattern masks, face strokes on a head "canvas" (yaw/pitch).
- **Bake AO and a soft top-light into the base colour.** Roblox's Realistic lighting does not do contact AO at this scale, so a flat-coloured mesh looks like plastic.
- **Hue-shift the shadows; never darken with black.** Gold shadows go orange-brown (darkened yellow turns olive), white fur shadows go blue-lavender, red lacquer shadows go crimson-purple. It is one line in the bake: `col *= 1 - ao_amount * (1 - tint)`.
- White subjects need a **value gradient**: bright white top to lavender-blue lower body. That keeps them readable against snow without outlines.

**Premium materials, painted**
- **Gold with real bevels:** torus and lathe rings with ≥7 profile segments, then a painted ramp by normal Z (deep orange-brown below, saturated #F5A20F side, pale #FFD95A top), a painted key-light specular band and brighter bevel edges. Cream-white gold reads as plastic; keep it saturated.
- **Collectible pedestal:** lathe profile (plinth → cove → fluted waist → flared collar → chamfered top). Use real geometry flutes (radius modulation), and paint the grooves darker and the ridges lighter. Add a front medallion that stands proud of the surface (gold rim + glossy enamel + cut star) so it reads at shelf distance. Dark lacquered wood + red enamel band + gold trim is a premium Christmas palette that contrasts with blue snow.
- **Glass globe:** keep it a separate, near-clear sphere with a bright fresnel-like rim and one hard highlight. In Roblox use `Material.Glass` with Transparency 0.5–0.65 (or a textured sphere whose alpha is high at the rim and low in the centre). Never tint the glass strongly; the critter inside is the subject.
- **Presents:** print the pattern in the texture (dots + small stars), not as geometry. Put a catch-light on the box bevels, and use a satin gold ribbon with warm shadows. Puffy bow loops are flattened tubes on curved paths.

**Budgets that held**
- Yeti 17.4k triangles (skin 16.4k + eyes 1k), Globe base 8.1k, Present 3.5k, each with one texture.
- Roblox colour/emission caveats still apply: see [[Importing GLB Models into Roblox]].

**Process**
- Iterate by **render → look at full size → look at a 360 px downscale**. Three passes per model fixed: a face too small, olive gold, a sunken medallion, hidden flutes, and identical tufts.
