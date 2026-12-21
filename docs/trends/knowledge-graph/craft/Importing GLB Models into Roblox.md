---
type: craft
tags: [craft, art, pipeline, import, glb]
updated: 2026-12-18
---
# Importing GLB Models into Roblox

How a GLB built in Blender or Sculta becomes a clean, game-ready Model in Studio. The importer **always** changes something on the way in, so treat every import as "upload → insert → repair → verify".

Related: [[Art Direction for Viral Roblox Sims]], [[Under the Hood of Short-Session Sims]]

## Pipeline
1. **Export** GLB (Y-up, metres, origin at the bottom centre, one mesh node per material, unique node names). Keep each mesh under the triangle limit.
2. **Upload** with the Studio MCP `open_cloud_invoke` `POST /assets/v1/assets` (`assetType: Model`, scopes `asset:read asset:write`, file in an approved folder). Then poll `GET /assets/v1/operations/<id>` until `done`, and check that `moderationState` is `Approved`.
   - Uploads are **permanent**. Never re-upload to work around a problem; reuse the asset ID.
3. **Insert** with `insert_asset` into a staging folder. It arrives as a **package**, so repairs only apply to that copy.
4. **Build a clean Model** from **clones** of the MeshParts (see the field notes), repair it, and store it in `ReplicatedStorage.Assets`. Then delete the staging copy.

## Import pipeline field notes (2026-12-14)
From importing five hero props and 15 characters.

**Colours are dropped.**
- Every MeshPart arrived default grey (#A3A2A5), even though the GLBs had plain `baseColorFactor` materials and no textures.
- Fix it with a small Python script that parses the GLB's JSON chunk and maps each node to its material, converting linear `baseColorFactor` to sRGB. Then set `MeshPart.Color` by part name. The MeshPart names equal the glTF node names.
- Emission is also dropped. Set parts whose material has a non-zero `emissiveFactor` (bulbs, star, lights, eye highlights) to `Material.Neon`.

**Scale is 1 m = 1 stud,** about 3.57× too small.
- Measure the world-space extents of the parts, then call `ScaleTo(target / measured)`.
- Gotcha: `Model:ScaleTo(k)` sets an **absolute** scale. On a clone of an already-scaled asset, use `ScaleTo(model:GetScale() * k)`. Passing a bare 0.8–1.3 factor shrank small props to 1/4 size.

**Yaw is arbitrary, but it is shared.**
- All parts came in with the same rotation (yaw ≈ −135° here).
- The source's front (glTF +Z) ended up along each **part's LookVector**.
- To fix it, rotate every part about the model centre by the inverse of that shared rotation. After that, the front faces world −Z (Roblox's LookVector), with no mirroring.
- Verify with two asymmetric features. In our case: a character's raised arm appeared on the same screen side as in Blender's front view, and a sign's modelled text read correctly.

**Packages are fragile to edit.**
- Moving MeshParts *out of* the inserted package left the new models empty a little later, and the parts were gone.
- **Clone** the parts into a fresh Model instead of re-parenting them. Then delete the package copy.

**Use the Root pattern.**
- Add an invisible, non-colliding 1×1×1 `Root` Part at the bottom centre, and make it the `PrimaryPart`, with `WorldPivot` = Root.
- Scripts can then `PivotTo(CFrame.new(groundPoint))` with no offset maths.
- Lights and BillboardGuis can hang off Attachments on Root. This avoids extra Parts.

**Terrain ground is not Y=0.**
- The terrain surface was at Y≈2, so props placed at the placeholders' Y=0 were buried.
- Always raycast against `workspace.Terrain` for each placed prop.

**Orient characters by a feature, not by assumption.**
- After resetting the shared importer rotation, check where the `*_Eye` parts sit relative to the centre, and snap the yaw to 90°.
- For all 15 characters the eyes already landed on −Z, so no extra 180° turn was needed. The exporter's note ("glTF +Z front, rotate 180°") described the raw GLB, but the importer's yaw handling had already absorbed it.
- Always verify with a lineup `screen_capture` taken from the −Z side.

**Batch it.**
- Do the upload and polling in parallel calls: 15 uploads were approved in under a minute.
- Do the colours with a generated Lua table built from the GLB JSON (`node → {hex, emissive}`).
- Build every model in one `execute_luau` call.
- Insert with `insert_asset` one call per asset. Calls can be parallel.

**Collision.**
- Hero deco: CanCollide is false everywhere except the walkable or blocking pieces (the stall floor, walls and counter, and the tree trunk and planter).
- Characters: unanchored and welded to Root, Massless, CanCollide and CanTouch false, plus an invisible `HitBox` for raycasts.

## Painted-texture GLBs (2026-12-14 to 16)
From painted rebuilds of props, characters and world kits (about 150 uploads, all approved).
- **The importer keeps the embedded texture as `MeshPart.TextureID`** (no `SurfaceAppearance`). Part `Color` is then ignored wherever the texture is opaque, so any script that tints by `part.Color` stops showing (hit flashes, finish trims). Use a `Highlight` flash, or swap `TextureID` or `Material`.
- **Axes:** world kits imported with every GLB turned 180 degrees about Y (GLB +X/-Z became Roblox -X/+Z). Check once with one asymmetric piece and write the result in the kit spec.
- The importer gives each MeshPart its own copy of the albedo. Upload the atlas once as an **Image** and set that id on every piece that shares it.
- **Extra textures go up as Image assets** (`assetType: Image`): finish albedos, metalness and roughness maps, effect pictures, skies, icons. Add-on GLBs lost their albedo on import; set the uploaded Image id as `TextureID` by hand.
- **PBR maps through `SurfaceAppearance`** (colour, metalness, roughness) drew in Studio, but Studio logged many `Failed to upload TexturePack ... Referenced Asset ... NOT found` lines and "PBR textures may not be visible in game". Treat PBR finishes as unproven until seen in a published server, and keep a colour-only fallback that still reads.
- **Textures arrive 5 to 10 s after a fresh build in Edit** (white until then, only the first time). Wait before capturing.
- Keep the old model in a backup folder until the new one is seen working, and **make the backup in its own call and check it** before the next call: a rerun half-finished script once destroyed a model before its backup existed.
- Scale a replacement to match the old one's **visible** size or a shared reference (one model was scaled so its back height, measured with rays, matched the main character's), never its extents: invisible hit boxes are included in extents (one layout used extents and ran 2.5x too wide).
- After renaming anything a player can see, search case-insensitively across all scripts, GUI text, attributes and `StringValue`s. Keep ids and save keys unchanged.

## Environment kit field notes (2026-12-14)
From a first environment kit (eight pieces: a shelf, trees, rocks, a crystal and a gate), built with the creature kit's helpers. All 8 uploads were approved in under a minute. The full environment method is now `docs/system/WORLD_KIT.md`.

**The importer behaved the same as for the props.**
- Colours were grey again, and yaw was −135° on every part. The un-rotate fix put the front on −Z again: the shelf's emblem part landed at −Z.
- Colours come from the build script's own material table (`env_stats.json`), mapped by node-name suffix (`<Model>_<Material>`). There is no need to parse the GLB when you wrote the exporter.

**Origin is not the bounding-box centre.**
- A front overhang (string lights, a crest) moves the bbox centre forward of the GLB origin.
- Record `(front_y + back_y)/2` at export time and offset the Root by it, so a shelf's board centre lands exactly on the slot line.

**Fit functional geometry by least squares, not by width.**
- The shelf had to put three board tops on fixed slot heights.
- Solving `bottom + k·h_i = slotY_i − 1.85` for the scale `k` and the bottom Y gave zero error. The width came out at 34.88 studs instead of 35.
- Design the GLB's board spacing to match the game's row spacing in metres (here 1.18 m ≈ 4.2 studs), and the fit is exact.

**Neon washes out light colours.**
- `#8CD2FF` on Neon rendered almost white. A deeper `#3FA8F2` reads as glowing cyan.
- For Neon parts, pick a colour one or two steps more saturated and darker than the GLB colour.

**BillboardGuis on signs get clipped.**
- The BillboardGui is depth-tested, so a 60-stud label on a 16-stud board was cut by the board and the pillars.
- Size it to the board, and push its Attachment about 4 studs in front of the sign face. Don't use AlwaysOnTop, because it shows through mountains.

**Scatter hygiene.**
- Trees kept their old positions, but any tree inside a new structure's footprint was removed (11 of 193).
- Rocks and crystals use a placed-list distance check against trees and plots, and are raycast onto `workspace.Terrain`.
- Tree trunks are CanCollide. Canopies, crystals and deco trim are not.

**Instanced deco budget.**
- Trees are about 0.75–1.2k triangles each, flat shaded, with one MeshPart per material (5). 182 trees come to roughly 180k triangles.
- Faceted rocks made from an icosphere at subdivision 1 (84–140 triangles) read chunkier than subdivision 2, which looked blobby.
