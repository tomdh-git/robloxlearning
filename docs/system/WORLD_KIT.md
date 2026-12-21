# World kit: environment pieces from Blender to a lit Studio scene

For any game's ground, walls, props, landmarks, buildings and backdrop. Method and measured facts, from three world kits of 22 to 33 pieces (about 100 uploads, all approved). Layout, palette and budgets are this game's decisions (`DECISIONS.md` "World"). Numbers marked "worked once" are starting values: measure the game's own.

Related: `STYLE.md` section 4 (what a place needs), `RULES.md` "Worlds" and "Light and colour", `MODELING.md` (characters), knowledge-graph craft note `Importing GLB Models into Roblox` (importer behaviour). Which tool may make what: `MODELING.md` "Tools". Either way, judge the final look in a Blender render and then in the game's own light.

## 1. Before modelling
1. **Block out from the real game cameras** with grey parts. Measure the player's path, the clear space around it (worked once: nothing within 24 studs of a lane's centre line, hanging pieces at least 16 studs over it) and where the camera really looks.
2. **Give each view a triangle budget** (measured: about 150K triangles in view ran well; over 250K was too slow on phones).
3. **Write the kit spec** (one table, below) before the first piece. A builder can then assemble it with no design choices.
4. **Draw the sky for the camera.** Work out which angles the game camera really sees (often only 0 to 15 degrees above the horizon) and put all the colour and detail there. `tools/images/make_skies.py` makes seamless gradient skyboxes from a table of (elevation, colour) stops and prints the seam difference.

## 2. The kit spec
| Section | What it holds |
|---|---|
| Pieces | GLB name, triangles (and the glow mesh's), size X x Y x Z in studs, texture atlas |
| Axes | Units, up, forward, pivot. A setup that worked: 1 GLB unit = 1 stud, +Y up, front faces +Z, pivot = file origin (bottom centre), uploads import at scale 1.0 |
| Attach points | X, Y, Z from each piece's origin: sign faces (with width, height and tilt), where a character stands, cable or rope points, light positions, where a moving part's pivot is |
| States | What changes in play (on/off glow, chosen/not, cloth colour, stretch length) and the exact colour and material for each |
| Layout file | `layout.json`: every placement as piece, scale, 12 CFrame numbers, state. Positions come from the file; builders never invent one |
| Light table | Starting values for `Lighting`, `Atmosphere`, `ColorCorrection`, bloom and every lamp (see section 5) |
| Budget and drop order | Whole-scene triangles and what to remove first on phones |
| Known flaws | What the maker already saw and didn't fix |
| Rebuild | Which scripts to run, in which order, and the re-import check |

**Modelling rules that held:**
- **Anything that changes colour in play is its own untextured mesh** named `*_Glow`: set `Color` and `Material` in Roblox. Everything else uses its painted atlas and ignores `Color`.
- **One atlas per family** (for example ground pieces, wall pieces, a building family), 1024 px, uploaded once and shared by `TextureID`.
- **Tiling pieces share one end profile,** so any variant joins any other in any order. Make at least two variants that look clearly different (two near-identical tiles read as one tile twice), plus a **join tile** whose entry edge carries the previous place's ground. Render A beside B, first beside last.
- **Contact is modelled:** a ground skirt, shadow, scuff at every base. Keep **collision to the object itself,** not its skirt.
- **Vary outlines in rows of copies:** toppers, roofs at different heights (for example 1.0, 1.25, 1.1, 0.9), turned a few degrees, staggered. Never a mirrored pair.
- **A backdrop piece needs mass below its base line** (70 studs was needed once), or the sky shows under it and the world seems to end.
- A moving thing needs its support: a cabin with no cable reads as a crane.

## 3. Upload and store
1. **Look for earlier work first:** read the progress file and search the place for imported pieces. Reuse any valid upload; uploads are permanent.
2. **Upload one piece and check it** (size within 1 to 2% of the spec, texture present, +Y up, scale factor written down). Then upload the rest in parallel. Log every operation id **before** polling, and every asset id after.
3. Store finished templates in one folder (for example `ServerStorage.<Kit>`), each anchored with `CanCollide`, `CanTouch` and `CanQuery` off and an `AssetId` attribute. **If the world is built on the client,** the client can't read `ServerStorage`: keep a client copy in `ReplicatedStorage`.
4. Check every template's box against the spec table (expect within 1%; log any exception).

What the importer did (more in the craft note): it turned every GLB 180 degrees about Y (GLB +X/-Z became Roblox -X/+Z); it set `MeshPart.TextureID` to its own copy of the albedo (overwrite it with the shared uploaded id); glow meshes arrived plain. A texture can report `No asset content representation found` the first time it is used while it is still processing; it drew a moment later. Check again at the final run before acting on it.

## 4. Assemble in Studio
- **The grey box keeps doing collision and gameplay.** Scale the art to the grey box's sizes, never the reverse. Once a replacement is in and checked, set the grey part to `Transparency 1`, `CastShadow false`. Don't delete it.
- **All placement in one art module,** called inside `pcall`, updated each frame inside `pcall`. If it errors, the art switches off and the grey box still plays.
- **Scale hazards and walls by their hit size,** not their footprint (the skirt around a base can be about 10% per side). Raycast the ground height at the lane edge: a wall whose foot reaches into the lane gets moved out.
- Place props by raycasting the terrain or ground, never at a fixed Y. Keep a placed-list distance check so scatter never lands in a footprint or on the path.
- Characters standing in the world usually need to be larger than in a showcase (1.4 to 1.6 x worked once) and never behind the starting object, a rock or a post.
- **Signs:** text as a `SurfaceGui` on the modelled sign face, `LightInfluence 0`. The face must be the front surface: a sign plate sitting 1.1 studs behind the board face, inside the body, drew nothing. `TextScaled` stops at 100 px a letter, so set `PixelsPerStud` from the board size (20 suited a 23.6 x 6.6 stud board; 60 made the word tiny). One word once: a repeated word read as "WORD WORD" from afar. Remove a floating label only after the sign reads from the spawn camera.
- A `SurfaceGui` on an invisible part didn't draw where a `Decal` did. For a flat ground mark, use a `Decal` on a thin invisible part.
- **Hiding a piece can show empty sky.** Hiding a ground slab during play exposed the sky colour as a grey block; tint it instead, or hide it only when nothing is behind it.
- Write down, for the Animator, the path of every light, sign, glow mesh, moving part and state piece (for example `Art.<Piece>.<Piece>_Glow`). Write it from a running game.

## 5. Light per place
- Light is set in the game, not in Blender. Expect to redo it: Blender-matched starting values were always too bright (brightness came down 0.2 to 0.3 and ambient darker on every place).
- When the player reaches a new place, **fade** `Lighting`, `Atmosphere` and `ColorCorrection` to that place's values over about 0.8 s on the client, and back to home values on return, in one frame if the camera cuts. **Keep `ClockTime` the same everywhere** so shadows don't swing.
- Keep the light values in one config table per place: Brightness, Ambient, OutdoorAmbient, ColorShift_Top, Atmosphere Color, Decay, Density, Haze, ColorCorrection tint. A colour looks wrong? Change the light, not the texture.
- Two surfaces that should match look different: compare which way they face and list every light that reaches them. A warm `ColorShift_Top` lit a flat ground piece more than the 12-degree slope beside it and drew a hard line at the join. Turn a lamp off when its object is hidden.
- **Measured engine limits:** a `Beam` further than about 600 studs from the camera is not drawn at all (tested with solid beams at 300, 500 and 800); a sky effect planned at 800 to 1,000 studs had to move to 440 to 520 at half the size. Roblox limits how many `Highlight`s show at once: keep them for the main object and the nearest few characters (8 worked).
- Point lights from props: shadows off, switched on only within about 200 studs. Only landmarks cast shadows. The landmark's light is the brightest on screen; dim lesser lamps.
- Bloom stays low (around intensity 0.2); heavy bloom reads as amateur. The exact level is in the style bible.

## 6. Streaming and budget
- Show path art from a set distance behind the camera to a set distance ahead (worked once: 80 behind, 420 ahead), recycled as the player moves. **Landmarks are always present.** When a round can end before the next place, show the next place's landmark, its first two ground tiles and first two walls.
- `CastShadow` off on far trees, toppers, small goods and lamps.
- **Measure, don't guess:** `SceneAnalysisService` (see the `rbx-scene-analysis` skill) in the real camera, held at the same spot with a fixed seed, before and after. Log triangles and draw calls. Measured once: 260K to 340K triangles and 55 to 72 draw calls per place; far copies of characters saved about 183K triangles and 35 draw calls (`MODELING.md`). Most of the cost was characters and hazards near the camera, not scenery.
- Phones struggle: drop in a written order (for example point lights, back row of scenery, minor props, far small buildings).

## 7. If something doesn't fit (fallbacks to write into the plan)
| Problem | Do this |
|---|---|
| A piece floats or sinks | Change its height in 0.5-stud steps. Never move it sideways |
| A piece reaches into the lane | Move it outward until clear |
| A piece overlaps a hazard, character or key structure | Remove the scenery piece |
| A landmark and a key structure overlap | Keep the structure; move the landmark along the path 10 studs at a time |
| The landmark can't be seen from the place before | Lower `Atmosphere.Density` by 0.03 at a time |
| The player's object is hard to see | Keep its outline `Highlight`, then raise brightness 0.2 |
| Something covers the camera or the subject | Find what is really drawn (ray from subject to camera, list hits); don't hide pieces until the cause is known. The culprit is often a backdrop piece whose bounding box stands over the path |

## 8. Checks before calling it done
- Play to the far end at the left edge, the middle and the right edge. Capture each place's start and the place before.
- **Ray from the subject to the camera** at regular steps along the whole path (about 40 samples): 0 hits.
- **Clearance scan:** a box over the lane (width, height above ground, full length) against the art folder; anything inside is a fault. A rotated mesh's bounding box can touch the box while the mesh itself doesn't: check the lowest point.
- No gap at any join; each place recognisable at 400 px wide; nothing floating, sunken, overlapping or hidden (list each one).
- Judge the place through the game: camera, sky, effects and first-screen objects together, in the game's light, beside live games (`SEEING.md`). A model sheet proves only the models.
- Write what wasn't seen (touch, other screen sizes, other seeds, a real second player) in the progress file.
