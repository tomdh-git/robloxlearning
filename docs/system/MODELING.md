# Modeling: characters that look made by a studio

For any creature, pet, hero or mascot in any game. Method and measured facts only; what the characters look like is this game's decision (`DECISIONS.md` "Look", recorded in `STYLE_BIBLE.md`).

Toolkit: `tools/blender/creature_kit/` (see its README). Background: knowledge-graph craft notes `Pro Stylised Creature Modeling Pipeline`, `Character Modeling for Roblox Pets`, `Importing GLB Models into Roblox`.

## Tools: which may make what (the one place this is stated)
| Tool | Allowed for | Never for |
|---|---|---|
| Live Blender through the Blender MCP (`execute_blender_code` + `look`) | Every detailed and final model: characters, organic shapes, world pieces | Accepting a model a script made in one go without looking |
| Helper code (`tools/blender/`, own scripts) | Drafts, repeated steps, bakes, export checks | A finished model with no eye on it |
| Sculta MCP | Simple hard-surface props (lathe, boolean, box shapes: signs, furniture, buildings) | Characters and organic shapes |
| Grey Parts in Studio | Grey boxes and prototypes (stage 3, collision proxies) | Final art |
| AI 3D generators, asset libraries (Poly Haven, Sketchfab and similar) | Nothing that ships; reference at most | Final art |
| Headless Blender scripts | Batch renders and checks | Building final models |

## How to work in Blender
- Work **in the live Blender through the MCP**: many small `execute_blender_code` calls, each followed by `look`. Change one thing, look, decide.
- Reusable helper code is fine (the kit is exactly that), **but a model is never generated in one go from a script and accepted.** A script makes a draft; the eye makes the model. If you haven't looked at it from six angles and at 60 px after a change, it isn't done.
- Never build from geometry rules first and appeal second. If a mechanic (a curl, a fold, a transform) needs a shape, make the appealing shape first, then solve the mechanic around it.

## First: the realism level (decided per game, never inherited)
Pick it in the style bible **before** any model, from evidence, and write the reason. Illustrations in the table are invented:
| Look at | Leans realistic when | Leans cartoon when |
|---|---|---|
| The inspiration and the top 5 games of this format (screenshots) | They show real animals, real bodies, real materials | They show mascots, faces with expressions |
| The fantasy | Becoming the real thing, nature, size, danger ("I am a beetle in a giant forest", illustration) | Collecting cute friends, owning, dressing up |
| The theme's own pull | Real-world creature or place players know from life | Invented creatures, toys, food, magic |
| Audience | Mixed children and young adults wanting something "cool" | Young children, pet games |
The levels: **realistic** (real anatomy and colour, simplified surface), **stylised-real** (real anatomy, pushed proportions and colour), **cartoon** (mascot face and expression). No level is the default, and an earlier game's level says nothing about the next. Mixed levels inside one game look like two art teams (a common amateur tell).

## Rules for every level
1. **Shape first, judged as a flat black silhouette.** Three variants, pick one, name it from the silhouette alone. Paint never rescues a bad shape.
2. **One skin, no primitive joins.** Build limbs and body as swept tubes (not Blender's Skin modifier, which collapses; see the mistakes table), join, voxel-remesh into one continuous skin, then smooth and fillet concave joins. Visible sphere-on-sphere joins and tubes poking out of a ball read as amateur. Keep only truly rigid parts (shell plates, horns, armour) separate.
3. **Secondary forms make it designed:** the forms the real or invented anatomy has (brows, cheeks, pads, segment edges, a shaped back). A smooth primitive looks like a balloon.
4. **Painted, not default-shaded:** a baked albedo (about 1024 px) with deliberate colour edges; one coat, one deep, one small accent, plus crease and AO tints. Glossy default CG material reads as a "3D test render". Engine light decides gloss later.
5. **The rear and the underside need something to look at.** No flat walls, no sawtooth seams.
6. **Not someone else's character:** name the nearest famous lookalike and remove its marks before painting.
7. **References side by side:** at least six pictures of the real thing (realistic, stylised-real) or of front-page characters (cartoon) next to every render you judge.

## Cartoon level only (if the style bible chose cartoon)
- Head (or face area) 45 to 60% of the height; no visible neck; stubby limbs.
- Lens eyes in a socket with a soft lip; dark eye with one large and one small highlight. **Each character gets its own eye shape, tilt and spacing** (one stamped eye on every character is a clear AI tell).
- Hard colour edges about one texel wide, no airbrushed gradients; markings few and big.
- One oversized feature visible from front, side and rear; one personality word shown in pose and expression.

## Realistic and stylised-real levels
- Real proportions from photos: count segments, legs, joints, eyes; measure ratios on the reference, not from memory.
- The face is anatomy, not expression: real eye size and placement, no brows, blush or smiles. Character comes from pose, motion and colour.
- Real colour and pattern (mottling, speckle rows, growth lines) simplified to read at 60 px; real colour variants (morphs, breeds) give the progression ladder for free.
- Surface: matte to satin; wet or waxy sheen only where the real thing has it.
- Stylised-real may push one thing (size, colour saturation, chunkiness), never the anatomy count.

## Tests, in this order
| Test | Pass |
|---|---|
| Three flat silhouettes | The pick is named correctly from black |
| Line-up with the rest of the cast at equal height | Each named without colour; same family |
| Play size (110 and 48 px) on the game's own ground colours; front, three-quarter, side, rear | Nothing floats or vanishes; mood and feature readable |
| Beside live front-page characters at 50 px | Face still reads, doesn't look cheaper |
| Extreme poses (head up, every joint at its limit, the special move) | No gap, pinch, clipping or merged parts |
| Mesh | Part count matches the anatomy spec; 0 non-manifold edges; UV overlap 0; triangle budget |
| Export | Re-imported GLB matches: skin, joints, weights, texture inside equals the painted PNG |
| Isolated reviewer | 70 or more on the first character **before** the rest are made |

## Common mistakes (symptom → cause → fix)
| Symptom | Cause | Fix |
|---|---|---|
| Looks like a CG test render | Glossy principled material, studio light, no painted texture | Painted albedo with hard edges; judge in the game's light |
| Parts look stuck together | Separate primitives overlapping | Union into one skin; fillet joins |
| Face looks dead | Eyes are flat discs or too small; no eyelid shape | Lens eye in a socket, highlights, a lid; bigger eyes |
| Legs or limbs like pegs | Evenly spaced identical tubes | Vary length and angle; group them; tuck under the body |
| Head is a plain ball | No secondary forms | Brow, cheeks, a shaped jaw or snout plane |
| Monochrome mush | Coat, deep and accent too close in value | Push value contrast between roles; the accent is saturated |
| Skin collapses into a flat area | Blender's Skin modifier when a radius exceeds its segment | Swept tubes instead |
| Wrong-colour shards in the paint | UV islands overlap | Re-unwrap until overlap is 0 |
| Speckled texture, blotchy AO | Copies from a failed run overlap the model | Clear leftovers before each run |
| Shadow left on the head when an ear moves | One AO bake for all parts | Bake AO separately for each moving part |
| Dark pinched hole between limb and body | Two chains meet around an empty pocket | Add a filler chain there and smooth locally |
| Paint from one region on another (tail colour on the head) | Paint mask not limited by region | Limit each mask by region as well as by distance |
| Hard colour dots on fur tips | Masks switched by nearest chain | One height or distance gradient over the whole part |
| A ball on a thin tip | Round cap on a narrow tube | Smooth the tip; keep its radius near the next node's |
| A bump reads as a knob | A chain ends outside the mass it belongs to | Keep its last node mostly inside |
| Tuft looks like a small cat's head from behind | Two upright points on a round puff | One point, off-centre |
| Ears touch at the crown | One vector used for both position and tilt | Separate "where" and "which way" |
| Exported texture scrambled while every render looked right | Stored texture differs from the painted one | Re-import the GLB and compare its texture with the painted PNG (difference 0.0) |

## Working in the live Blender (gotchas)
- **Open a `.blend` in its own call.** Opening a file clears Python's memory; load the helper files again afterwards. Never save over a file that belongs to someone else.
- Keep shape numbers in one unit system the whole way through (the kit uses raw units and converts to final metres at the end).
- `bpy.ops.object.join()` keeps the first object's transform: apply transforms after a join, or the export floats and changes size (only the re-import check catches it).
- Small details: UV spheres of 5 x 3 to 8 x 6 segments. Smooth-shaded low cones pinch; soft blob clumps read as popcorn and cost more than flat drooping 6-sided ones.
- Blender's `pose()` helper in the kit takes world axes; Roblox animation uses bone-local axes.

## Rig and weights
- Legs and feet are children of `Root`, not of the spine, so tilting or bobbing the spine leaves the feet planted. Keep spine tilts under about 12 degrees on four-legged characters.
- Weights: each vertex takes its nearest construction chain, then that chain's nearest bone; blend over the surface about 12 times. A chain uses only its own bones, so a chest tuft can't follow a leg. Fade limb weight to zero near pinned fur and above the shoulder. Eyes, ears and other rigid parts are rigid. At most 4 influences per vertex.
- **Measure, then write down for the Animator:** each joint's clean limits (found with the extreme-pose sheet), how much the feet lift or sink at those limits, and the root lift that keeps toes out of the ground (one model needed 0.044 m at a 32-degree leg swing, another 0.06 to 0.08 m at 28 to 34 degrees, at 0.56 m tall). Rest poses differ between characters: clips with absolute rotations need checking per character.
- **Blink without blend shapes:** put closed-eye geometry inside the head on its own bone, and slide the open eye back and the closed eye forward by the distance between their bone heads (measured per file, 0.038 to 0.047 m at 0.56 m tall; never use bone length), in one frame. One side only gives a wink.
- **Squash** by lowering spine and head bones (about 0.03 to 0.05 m at 0.56 m tall); never scale bones.

## Rare versions: texture + add-ons + surface
An isolated reviewer said paint alone doesn't feel rare ("a blue version", "a plain recolour"). Every finish is three things, so the whole cast gets it without new sculpting:
1. **Texture:** paint by role (`LIGHT`, `COAT`, `MID`, `DEEP`, `ACCENT`, `INK`), so each finish is the same paint run with a new palette on the same UVs. A finish's colour must differ from the normal coat by more than hue: two close blues read as one at small size.
2. **A shared add-on set** (separate GLBs) fitted to bones from one **fitting table**: character x slot (head, chin, neck, back, tail) with bone, start point, ray direction, sink, rotation, scale. A ray from the start point finds the skin; `sink` pushes the piece in. A cheaper model can then fit the rest. Under 900 triangles per finish.
3. **A surface:** metalness and roughness maps for metal, roughness for wet or glassy, a glow mask for light. Metal needs something to reflect: on a flat sky it looks like brown paint. Glow on a pale ground: strength about 0.55 with saturated colour (at 1.6 it turned white and vanished).
- Each finish passes the black-silhouette test against the plain character.
- **Placement lessons:** never cover the eyes; nothing hanging from the chin or mouth (it reads as drool); a piece between two tall features disappears, so hang it on one tip; pieces directly behind the body or flat on top of the back are invisible from the play camera; a character with its own version of a piece (its own horns) doesn't get the shared one.
- In Roblox, each add-on sits on an `Attachment` on its bone and is moved every frame; small add-ons (under 0.3 studs) hide beyond about 120 studs.

## Far copies (level of detail)
- For anything shown in numbers, make a light copy: under about 1,200 triangles, no bones, the same origin, height, facing and texture atlas, so every finish texture still works on it. `tools/blender/creature_kit/farlib.py` thins each part separately (eyes and horns keep a fair share) and re-picks atlas positions by colour match; plain decimation smears colours across hundreds of UV islands. Check with its line-up of full, far and both in black.
- Swap with a gap so it doesn't flicker (a 15-stud gap worked: far copy beyond 90 studs from the camera, full model again under 75; set the game's own distances). A far copy is in bind pose, so the pose can jump once at the swap; never start an act on one. Measured saving with a dozen characters on screen: about 183K triangles and 35 draw calls.

## Order of a character job
Spec (part counts, personality, one feature, colours) → three silhouettes → body → face → secondary forms → isolated look → paint → rig → extreme poses → export and re-import → one character to 70+ by an isolated reviewer → the rest from the recipe.
