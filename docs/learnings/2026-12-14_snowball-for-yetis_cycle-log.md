# Snowball For Yetis: review cycle log (2026-12-14)

Format: [CYCLE_LOG_TEMPLATE.md](CYCLE_LOG_TEMPLATE.md). Overnight build loops 0–4 are in [2026-12-14_snowball-for-yetis_build-loops.md](2026-12-14_snowball-for-yetis_build-loops.md). This log starts at the first review against the front page.

---

## Cycle 1: AI-tells review and v2 rebuild (2026-12-14, 07:20–08:15 ET)
**Front-page estimate before:** about 10% (user), 3.5/10 (art-director reviewer agent). **After:** not yet re-reviewed. FX isn't wired in yet, and the critter, world and hero work is partial.
**Reviews that drove this cycle:**
- the user's direction ("still looks like an early AI-coded game");
- [REVIEW_AI_TELLS_2026-12-14.md](../../games/snowball-for-yetis/REVIEW_AI_TELLS_2026-12-14.md).

### Changes

#### Hand-made VFX module (`ReplicatedStorage.Shared.FX`)
- **What:**
  - 13 textures drawn with PIL (`media/vfx/make_vfx_textures.py`) and uploaded (ids in `FX.TEX`): a 4×4 snow-poof flipbook, chips, shards, a 4-point star, a twinkle, a frost ring, wind streaks, snowflakes, an aurora sheen, a trail, an edge-frost overlay, rays and a glow.
  - Module functions: `hit`, `hitStop`, `squash`, `shake`, `freeze`, `trail`, `rarityAura`, `reveal`, `blizzardStart/Stop`.
  - Captures in `media/vfx/fx_*.jpg`.
- **Why:** the reviewer scored the VFX 2/10. Every emitter used the stock `sparkles_main.dds` and `smoke_main.dds`, the rings and orbs were plain Parts, the blizzard was only haze, and there was no hit-stop or squash.
- **Effect:** each effect can be told apart and matches the game's style (navy outline, ice-blue palette). Rarity now builds visibly by tier. Not yet seen in play, because it isn't wired into GameClient.
- **Why I didn't see it before:** I treated "there is a ParticleEmitter" as "there is an effect". I never compared against reference effects frame by frame, and stock textures look fine to their own author.
- **Rule for next time:**
  - Never ship stock particle textures. Author a texture sheet first.
  - Rarity effects must escalate per tier.
  - Snow effects on white snow must use solid colour, not additive glow, or they vanish.
  - Effects attached to critters must size to the visible mesh, not the hitbox.
  - All of this is in `craft/VFX Recipes.md` → "How front-page VFX are authored".

#### UI v2: rendered icons, textured panels, 7-element HUD
- **What:**
  - 16 Blender-rendered icons (6 distinct snowball tiers, coin, gift, book, shop, lock, expand, rebirth, snowflake, arrow, yeti) and 15 PIL panel and button textures, all uploaded (ids in GameClient's `IMG` table).
  - One display font in ALL CAPS, and a navy, ice-blue and gold palette.
  - HUD cut to 7 elements: cash pill bottom-left with the coin, a goal chip, THROW, upgrade, a left rail, a blizzard chip, and a gold guide chevron.
  - The raid shows a single boss bar. The reveal has no black bars and goes full-screen for rare catches.
  - The left rail moved down so Roblox's chat no longer eats the shop clicks.
  - Captures: `media/ui/v2_hud.jpg`, `v2_shop.jpg`.
- **Why:** the reviewer found:
  - emoji used as icons (❄️ 🎁 📖 🔒);
  - plain circles standing in for snowballs;
  - code-built rounded boxes with outlines;
  - 12–14 elements on screen;
  - mixed-case text ("NeXT BLIZZARD In");
  - a duplicate "THE YETI" banner.
- **Effect:** the HUD reads as authored art with clear hierarchy. The teen review still found problems: the icon covers the U in UPGRADE, the E hint sits on the seam, and the HUD alone doesn't fix an empty first screen.
- **Why I didn't see it before:**
  - Emoji and glyphs render well in Studio, so to the author they look like icons.
  - I added juice (lips, shadows, coins) on top of template boxes, which polished the wrong layer.
  - The mixed-case bug came from the font's small caps. I never looked at captures at phone size.
- **Rule for next time:**
  - Icons are always rendered art, never glyphs or emoji.
  - Count the HUD elements against references (front page uses 5–7).
  - Use ALL CAPS with one display font.
  - Check every capture at about 380 px wide.
  - Roblox's top-left chat area steals input.
  - All of this is in `craft/HUD and Font Conventions.md` → "Front-page HUD teardown".

#### Critters v2 (partial: 13 of 15)
- **What:** each critter was rebuilt in Blender with its own silhouette, pose and species feature, bigger glossy eyes, and painted baked textures with no shared scarf. 13 of them are replaced in `Assets.Critters`; Reindeer and Bear are still pending. The Part fallback in `CritterModels` is scheduled for removal.
- **Why:** the reviewer found one template recoloured 15 times (same eyes, blush, scarf and pose), flat colour, and critters about 25 px tall in play.
- **Effect:** pending re-review. The teen review (taken before these landed in view) still reported "bunnies tiny and all the same". Size and distance remain a separate problem (see Cycle 2).
- **Why I didn't see it before:**
  - I built a reusable "critterkit" for speed. Shared parts made every species the same character.
  - I reviewed renders at full size next to each other, where differences in colour looked like variety. Never at play distance.
- **Rule for next time:** design per species first (silhouette sheet), then share only the rig. Judge at play distance and at 150 px. Rules in `craft/Character Modeling for Roblox Pets.md` → "Front-page pet construction rules".

#### World pass (partial)
- **What:**
  - A Blender wooden deck with railings, garland and string lights.
  - A log-cabin shop.
  - Golden-hour lighting (ClockTime about 16.8), Atmosphere, a solid Yeti with a blob shadow.
  - Captures and clustering still to do.
- **Why:** the reviewer scored the world 3/10. Part-built props were still visible (541 Parts), placement was procedural scatter, and the midday light was flat.
- **Effect:** the deck now reads as a crafted place. The teen review found the new dressing **too even**: lights evenly spaced in a repeating rainbow, identical garland lines, mirrored gates. It also found the lighting still flat and the sky a plain gradient.
- **Why I didn't see it before:** procedural placement with regular spacing is the natural output of code. To the author it reads as "tidy". To a player it reads as fake.
- **Rule for next time:** dress sets by hand in irregular clusters. Vary spacing, colours and models. Never mirror the layout, and never repeat a sign name.

### What didn't work / was reverted
- **Upload approval:** the agents' first Open Cloud uploads were refused because the folder wasn't approved. I approved the parent game folder in Studio → Assistant Settings → MCP Permissions → Open Cloud upload directories, with the user's permission. **Approve the whole game folder before starting art agents.**
- **Seven parallel agents:** they took the 5-hour window from 4% to 61% in about 10 minutes, so six had to be paused mid-task.

### Process lessons
- **Self-grading is blind.** A separate reviewer found what I had passed. The user's teen review then found what the art-director reviewer missed: first-screen emptiness, symmetry, social proof. Run **both** passes, and make the second one role-play the target age.
- **Usage rates:** one full 5-hour window ≈ 15% weekly. One Opus agent ≈ 1–1.5% of the 5-hour window per minute, and seven agents ≈ 6% per minute. Plan agent-minutes per window, don't count agents.
- **Offload non-design work** (research, docs housekeeping, draft code) to the local OpenCode swarm on Zen free models. It costs no Claude usage. Check its output: one research run "completed" without writing its file.

### Carried to next cycle
See [REVIEW_TEEN_PLAYER_2026-12-14.md](../../games/snowball-for-yetis/REVIEW_TEEN_PLAYER_2026-12-14.md). The first screen is the priority:
1. Spawn on the deck with a big rare critter close by, the shelf in view and a live catch feed.
2. Break the symmetry.
3. Evening lighting with shadows, and frame the player properly.
4. A guaranteed catch within 5 s, and explain or hide the timers.
5. Wire in FX.
6. Finish critters, world, heroes and store art.

Then run both reviews again.

---

## Cycle 2

### Changes (code side)
Scripts touched: `GameServer`, `GameClient`, `Shared.CritterModels`; new `ServerScriptService.CatchFeed` and `Remotes.Feed`. Playtested in Studio with no script errors (the only console noise is DataStore "Studio access not allowed" and "asset content representation is being generated" for fresh uploads). Captures are in `games/snowball-for-yetis/media/cycle2/`. Not saved or published.

#### Spawn on the deck, facing up the lane
- **What:** `onChar` now places the HumanoidRootPart at (x −5..5, y 4, z 13), on the planks (y 0.8) and facing +Z. Before, it spawned at z −8, behind the deck.
- **Why:** the teen review: "I spawn as a brown potato, half my screen is empty snow", and "Walk to the throw deck" while standing next to it.
- **Effect:** the first frame is already the lane camera. No walking is needed before the first throw.
- **Why it was missed before:** the spawn point was chosen when the deck was a flat Part. The Blender deck moved forward, nobody re-checked the spawn against it, and every review looked at Studio views, not the first frame of play.
- **Rule for next time:** after any world change, capture the first frame of a fresh playtest and check where the player is standing. Spawn the player where the first action happens.

#### Lane camera: right shoulder, low angle, instant cut
- **What:** `laneGoal()` puts the camera 5.5 studs to the player's right, 4.2 up and 17 back, looking at z 70. The old camera sat 20 up and straight behind. FOV is now 56 (was 52). On the first deck frame after a spawn the camera cuts straight to the shot (`snapCam`) instead of swinging in.
- **Why:** seen from top-back the player read as a "brown blob", and the bottom 40% of the screen was empty snow.
- **Effect:** the full body stands in the left third in a three-quarter back view, with the lane and the hero critter filling the rest (`first_screen.jpg`). The first try put the camera on the wrong side and cut the player off: facing +Z, screen-right is −X.
- **Why it was missed before:** the camera was tuned to show the most lane (the goal), not the player. The character's look was judged in the avatar viewer, not through the game camera.
- **Rule for next time:** frame the hero shot like a third-person game: shoulder offset, eye-ish height, player in a third of the screen. Check it in a capture, and remember that facing +Z, +X is screen-left.

#### Guaranteed first catch (FirstCatch, integrated into GameServer)
- **What:** a player who loads with Catches == 0 gets one Rare critter (Arctic Fox), ×1.6 the lane size, at z 50 (20 studs past the throw line). It is stationary, faces the player, and carries `FX.rarityAura` plus a "ARCTIC FOX RARE" tag. THROW and E auto-target it, the gold chevron beam points at it, and the goal chip says "HIT THE BIG ARCTIC FOX!". The server always accepts the owner's throw at it, skipping the range and deck checks. The reveal is full-screen and reads "YOUR FIRST CATCH!" instead of odds. Fixes to the draft:
  - It built a blue Part cube; it now uses the real mesh through `CritterModels.build`.
  - It spawned in `workspace.HeroCritters`, which targeting never scans; it now joins `workspace.Critters` and the server `Critters` table, so the normal throw, reveal and feed pipeline runs.
  - It used a fixed Y; the critter now sits on the terrain.
  - It leaked the model when the player left; it is now destroyed on leave, and also if the player catches something else first.
  - Other players' clients hide it (`HeroFor` attribute + `LocalTransparencyModifier`), and the server rejects their throws at it.
- **Why:** the teen review's top fix: a guaranteed catch within 5 seconds, a big rare critter close by with an aura.
- **Effect:** in the playtest, one E press about 1 s after load gave hit-stop, freeze, coins, the feed line, and a full-screen Rare reveal (`first_catch_hit.jpg`, `first_catch_reveal.jpg`). Load time decides how soon it can happen: about 3 s in Studio because of DataStore retries, normally under 1 s.
- **Why it was missed before:** the economy sim tested pacing over minutes, never the first 5 seconds. "Guaranteed BIG first catch" existed on the server, but the player still had to find and reach a critter.
- **Rule for next time:** script the first 5 seconds like a level: a target already in view, one obvious input, and a payoff. Measure the time to first catch in a fresh playtest.
- **Review the cheaper model's drafts:** check where objects live (which folder the existing systems actually scan), check cleanup, and check for Part-built placeholders.

#### Live catch feed (CatchFeed module + client UI)
- **What:**
  - Server `CatchFeed.announce` runs after every catch.
  - Epic+ catches, or odds of 1 in 500 or rarer, go to everyone, rate-limited to one every 2 s with a capped queue.
  - The player's own notable catches go to them alone: Rare+, 1 in 40 or rarer, Huge or Colossal, Golden or Aurora, and the starter catch.
  - The client shows at most 3 lines, top right, in ALL CAPS on navy chips. The rarity word is in its rarity colour and the newest line is on top. Lines fade after 8 s.
  - Your own lines say "YOU".
  - The starter line says "FIRST CATCH!" and shows no odds.
- **Why:** no social proof (no other players, no feed, no leaderboard).
- **Effect:** a quiet server still shows a live, true feed of your own luck (`catch_feed.jpg`). That capture drove the real `CatchFeed.announce` path from the Studio command bar with the test player's catches, because rare catches can't be forced in 2 minutes; no fake catches ship.
- **Fixes to the draft:**
  - The GothamBlack font replaced with the game's display face.
  - Rich-text tags are kept out of `forceCaps`.
  - Player names are escaped.
  - The unbounded queue is now capped.
  - The starter catch is not broadcast.
- **Why it was missed before:** the game was designed as single-player and tested solo, so social proof never appeared on the checklist.
- **Rule for next time:**
  - Every simulator needs visible proof that people are winning.
  - When the server is empty, use the player's own true events. Never invent players (Ethics and Guardrails).
- **Top-catches board:** `CatchFeed.mountBoard(part)` is built and verified (it renders on the `panel` art). It mounts only on a part named `TopCatchesSign` placed by the world pass. A free-floating board was rejected: floating world UI is the same tell as the "THE YETI" tag. **Open:** the world agent needs to add a Blender sign with a `TopCatchesSign` face near the deck.

#### FX wired into GameClient
- **What:**
  - **Hit:** `FX.hitStop(0.06)`, `FX.hit(pos, rarityColour)`, `FX.shake`, and on a server-confirmed hit, `FX.squash` + `FX.freeze`.
  - **Trail:** `FX.trail` on every snowball.
  - **Reveal:** `FX.reveal(rarity)` behind the card, fired on the name stamp.
  - **Blizzard:** `FX.blizzardStart/Stop`.
  - **Rarity auras:** `FX.rarityAura` on Epic+ lane critters and on the hero, welded to the root.
  - **Other uses:** yeti hits, out-of-range shots, the globe-fly landing and other players' throws also use `FX.hit`.
  - **Ambient snowfall:** now uses `FX.TEX.flakes`.
  - **Deleted:** the stock smoke/sparkle `puff`, the Neon shockwave Part, the recolour + Glass `IceShell` freeze, the stock sparkle on critters, the rays image, the Highlight hit-flash, and the random-angle camera shake. All shakes now go through `FX.shake`.
- **Why:** VFX scored 2/10. The FX module was done but never wired in.
- **Effect:** hits now read as a contact beat followed by the result. Frozen critters get a frost crust and shards, and the blizzard has frost edges, wind and a colour grade (`blizzard_fx.jpg`).
- **Gotcha found:** `FX.rarityAura` builds an anchored anchor whenever the critter root is anchored, and ours are, because the client moves them by CFrame. The aura would have stayed at the spawn point, so `weldToRoot()` unanchors it and welds it to the root. All 10 auras were verified to keep a constant offset.
- **Why it was missed before:** the FX were built and judged in an isolated test scene, where models stood still.
- **Rule for next time:**
  - A VFX module isn't done until it's called from gameplay and seen in a playtest.
  - Test followers on moving, anchored-root models.

#### Finishes that show on textured critters (coordinator request)
- **What:** `CritterModels.applyFinish` used to recolour `Part.Color`, which does nothing under a MeshPart `TextureID`. Now each visible body mesh, except the eyes, gets an untextured clone, 3% larger and welded on, with a tint:
  - Frosted: ice blue, Ice material, transparency 0.45.
  - Golden: gold, Foil material, transparency 0.18, reflectance 0.25.
  - Aurora: violet, Glass material, transparency 0.35.
  
  Golden also gets `FX.rarityAura("Legendary")` and Aurora gets `"Mythic"`. The reveal's ViewportFrame passes `withAura = false`.
- **Why:** all 15 critters are now textured v2 meshes, so the Golden, Frosted and Aurora finishes had become invisible. That hides the 5× to 25× rolls.
- **Effect:** the three finishes read clearly at play distance, with sparkles on Golden and Aurora (`finishes_golden_aurora_frosted.jpg`). The shell works on shelves and inside ViewportFrames. A Highlight would have hit the 31-per-client cap and doesn't render in a ViewportFrame.
- **Why it was missed before:** the finish code was written for the Part critters, and nobody re-tested it when the art changed.
- **Rule for next time:** when an asset pipeline changes (Parts to textured meshes), grep every function that writes Color or Material on those models and re-test each one.

#### Timers explained or hidden; "THE YETI" tag
- **What:**
  - **Blizzard chip:** hidden until the next blizzard is 30 s or less away. It then reads "BLIZZARD: 3X LUCK IN 0:14", and during the event "BLIZZARD! 3X LUCK 0:34".
  - **Gift tile:** reads "GIFT" until claimable, then "FREE!" with a badge. Tapping it early says "FREE CASH GIFT IN 1:24. COME BACK THEN!".
  - **Yeti tag:** "THE YETI" shows only when the yeti is within 320 studs of the camera, and never during a raid.
  - **Narrow screens:** the blizzard chip and the feed stack under the goal chip.
- **Why:** the teen review flagged timers nobody explained, and a floating tag with no yeti under it. The sleeping yeti is about 900 studs away, lost in fog.
- **Effect:** the first screen has no countdowns that mean nothing.
- **Why it was missed before:** each timer made sense to its author, and the yeti tag was checked in a Studio view near the yeti.
- **Rule for next time:**
  - A number on screen needs a noun ("BLIZZARD", "GIFT") or it doesn't ship.
  - Show a timer only when it is close enough to act on.
  - A world label must stay attached to something the player can see.

#### HUD details (UPGRADE icon, E hint, pointer offset)
- **What:**
  - **UPGRADE:** the ball icon is now 60 px at the button's top-left corner, and the text starts at x 40.
  - **THROW:** moved 15 px left, leaving a 30 px gap to UPGRADE. The E hint is centred on THROW's own top-right corner.
  - **Pointer offset:** the gold pointer arrow and the coin-fly target now add `GuiService:GetGuiInset()`. AbsolutePosition is measured below the top bar, but the ScreenGui ignores the inset, so the arrow had floated 58 px above its button.
  - **Reveal:** "tap to skip" moved to the bottom-right corner, because it overlapped "YOUR FIRST CATCH!".
- **Why:** the teen review's UI notes, plus bugs found while playtesting.
- **Effect:** clean labels, and the pointer sits on UPGRADE (`hud.jpg`).
- **Why it was missed before:** the HUD captures were checked at a glance, never zoomed to the button seams. The inset bug was blamed on the arrow art.
- **Rule for next time:**
  - Zoom every HUD capture to its overlaps.
  - With `IgnoreGuiInset = true`, always add the inset when converting AbsolutePosition into Position.

### Changes (world side)
Workspace and Lighting only; no scripts touched (the cycle-1 `YetiShadowFollow` LocalScript was moved to `ServerStorage.WorldBackup_v1`, and its logic was handed to the code agent as `exports/src/world/handoff/yeti_shadow_follow.lua`). Every new model was built in Blender headless (`exports/src/world/build_world2.py`), uploaded with Open Cloud (all approved) and inserted. Everything replaced is in `ServerStorage.WorldBackup_v1`. Not saved or published. Captures are in `games/snowball-for-yetis/media/cycle2/world_*.jpg`. **Visible non-mesh Parts in the workspace: 0** (server-toggled slot markers excluded).

#### Symmetry broken: deck, lights, garland
- **What:**
  - `ThrowDeckV3` replaces the cycle-1 deck mesh:
    - Post spacing is irregular, and the wind-blown snow varies along the rail.
    - Bows sit on some posts only, and the garland covers only some side spans, each run with its own radius, sag and twist.
    - Icicles are uneven.
    - There are only two back-corner light poles, and they are different heights.
  - **String lights** (`string_var`):
    - About 75% warm white and the rest amber, with a coloured bulb about 1 time in 6.
    - Spacing, bulb size and sag are jittered, and the sag sits off-centre.
  - **Hub lanterns:** 8 posts, not 10 mirrored pairs. Each has its own lean, light range and brightness.
  - **Strings between posts:** three, using two different Blender spans (`StringSpanB`/`C`, different sag and bulb count). Each is scaled to its gap, so no two are the same length or height.
  - **Deck PointLights:** warm, at irregular x and with different ranges.
- **Why:** the teen review: "lights evenly spaced in a repeating rainbow, identical garland lines". Even spacing reads as code, not craft.
- **Effect:** the deck rail reads as hand-dressed. The lights are mostly a warm glow with occasional colour, so they read as lights rather than a pattern (`world_spawn_view.jpg`).
- **Why it was missed before:** cycle 1 built lights with `for i in range(n)` at an even step, and both sides were made with the same call. To the author that looked tidy.
- **Rule for next time:** every repeated decoration takes a seeded random step, sag and colour. Never mirror a side. Use at least two model variants for anything that appears more than twice.

#### Unique zone gates: one landmark and one name each
- **What:** the mirrored `ZoneGateL/R` pairs (each with a BillboardGui, so every name showed twice) and the 4 identical cycle-1 beacons moved to backup. Each gate now has one Blender landmark, placed on alternating sides at different scales and turned toward the deck:
  - **Pine Forest:** ranger watchtower at x −84.
  - **Frozen Lake:** red and white lighthouse with a lit lamp room and a frozen boat, at x +90.
  - **Blue Glacier:** mammoth-tusk arch with glass ice shards, at x +80.
  - **Yeti Summit:** horned skull rock with pink glowing eyes and torches, at x −88.
  
  Each name is a single SurfaceGui on the landmark's own wooden sign, so it appears once, in world, with no floating label.
- **Why:** the teen review: "mirrored gates, same name twice". Zone gates are the progress beats, and identical posts give nothing to aim for.
- **Effect:** from the deck the lighthouse and the skull read as goals up the lane (`world_gates.jpg`, `world_overview.jpg`).
- **Why it was missed before:** gates were made as data (a zone list into one gate builder), so they all came out the same. The review checklist had no item like "can you name each zone from a screenshot?".
- **Rule for next time:** each zone gets its own silhouette landmark, readable from the spawn. A name label appears once, on a physical sign.

#### Irregular vegetation clusters
- **What:**
  - All 182 pines get a small per-tree hue and value shift and a lean of up to about 2.5°.
  - 32 Blender spruces (narrow and drooping, a different silhouette) are tucked into the 28 largest clusters at random angles and distances.
  - 24 snowy berry bushes sit at the lane side of the clusters.
  - 13 bare trees sit in the gaps, placed unevenly, not mirrored.
  - Drifts and bushes fill the empty lane edges at z 60–120.
- **Why:** "same pine copied everywhere"; procedural scatter reads as fake.
- **Effect:** the tree lines now have varied heights, colours and shapes (`world_overview.jpg`).
- **Why it was missed before:** one good pine model looked fine on its own, and the eye only tires of it in a wide shot, which the cycle-1 checks never took.
- **Rule for next time:** at least three vegetation silhouettes per biome. Vary tint, scale and lean per instance, and judge it in a wide shot.

#### Evening lighting and a painted sunset sky
- **What:**
  - **Sky:** a custom 6-face sunset skybox (numpy-painted in `exports/src/world/make_sky.py`, uploaded as Images). It has a navy zenith with stars, a pink horizon facing away from the sun, an orange glow on the sun side and streak clouds.
  - **Sky settings:** StarCount 3000, SunAngularSize 14.
  - **Sun and grade:** the low warm sun was kept (ClockTime 15.8, latitude −35, so long shadows fall across the lane), along with the cool Ambient and OutdoorAmbient and the warm/cool ColorShift.
  - **Point lights:** warm PointLights on the deck, lanterns, signs and landmarks.
- **Why:** "lighting still flat, sky a plain gradient".
- **Effect:** the first screen has a purple-to-pink sky, long blue shadows and warm pools of light on the deck. Critters stay readable because ambient is high and the sun is low but not dark (`world_sunset_sky.jpg`).
- **Gotchas:**
  - **Face mapping:** with my faces, Roblox `SkyboxLf` takes the **+X** image and `SkyboxRt` the **−X** image. The first guess showed a hard seam beside the sun; swapping Lf and Rt fixed it, verified by a capture toward the sun.
  - **Technology:** `Lighting.Technology` can't be set from a script (capability error). **The user must set Technology = Future in Properties** if it isn't already.
- **Why it was missed before:** cycle 1 tuned light values but kept the stock sky, and checked only from looking toward +Z.
- **Rule for next time:** after any sky change, capture toward the sun and directly away from it to catch seams. Set Technology by hand on new places.

#### First-screen foreground from the spawn view
- **What:** I dressed the deck front and the area just beyond it:
  - A waving Blender snowman with a striped scarf and top hat (x −16).
  - A pile of snowball crates and a sack (x +16), with a smaller pile at the back corner.
  - A sled with presents, three snow drifts and bushes beyond the rail.
  - Distance posts every so often (25m, 50m and so on, alternating sides unevenly).
  
  The centre x ±10 stays clear for throws. I removed the front light poles, and then a string across the deck's back, because they cut the frame.
- **Why:** "half my screen is empty snow", and things were cropped at the screen edge.
- **Effect:** from the over-shoulder camera the bottom third is warm wood, garland and props framing the lane. Nothing important is cut by the frame (`world_spawn_view.jpg`).
- **Why it was missed before:** captures were taken from a high Studio overview, not from the game camera. A string across the deck's back looked good from above but cut the lane at horizon height from the real camera, which sits behind the deck.
- **Rule for next time:** compose the hub from the exact game camera position and FOV, which the code agent now publishes in this log. Anything between the camera and the player must stay out of the eye-line band.

#### Shelf in view: arrow signs
- **What:** two Blender arrow signposts on the deck front, at x ±12, each topped with a glass snow globe and a lantern. They read "SHELVES" and point outward to the plot rows on each side (plots are at x ±82, behind the deck). The left sign is turned around, so its text is carried on an invisible face over the arrow's back.
- **Why:** "my shelf is nowhere; no idea where my stuff goes".
- **Effect:** both directions to the shelves are visible in the first frame.
- **Code-side option:** the code agent could set the near-side sign to "YOUR SHELF" for each player's plot side.
- **Why it was missed before:** the plot and shelf area was designed as its own space and never linked from the lane view.
- **Rule for next time:** every core loop location needs a visible pointer from the spawn view.

#### Top-catches board for `CatchFeed.mountBoard`
- **What:**
  - **The board:** a Blender notice board in `Map.Deco.Foreground.TopCatchesBoard` at (−30, 41), just past the deck's left front corner, turned toward the deck. It has log posts, plank backing, a dark-blue face, a snowy gable roof, a garland, a gold-star header and a lantern.
  - **The face part:** an invisible `TopCatchesSign` Part (10×6×0.1) sits on the face. Its Front face points at the deck, with LookVector (0.67, 0, −0.74).
  - **Colliders:** invisible colliders on the posts.
- **Why:** the code agent's board mounts only on a part named `TopCatchesSign`. Social proof needs a physical place, not a floating panel.
- **Effect:** the board is in the first frame at the screen's right edge from the lane camera (16:9 shows it fully). It sits outside the throw centre and next to the deck, so it doesn't block the lane.
- **Why it was missed before:** the board was planned as UI. Nobody owned the world anchor until the code agent asked.
- **Rule for next time:** any in-world UI gets a world-side ticket for its physical carrier, made in Blender, at the same time.

#### Yeti: tag and shadow
- **What:**
  - The GiantYeti BillboardGui's MaxDistance is now 420. The code agent separately limits it to 320 and hides it during raids.
  - The YetiShadow blob stays at the yeti's home. The follow script moved to the code agent (see the handoff file above).
- **Why:** the scope rule is now "workspace only", and the tag floated over a speck about 900 studs away.
- **Rule for next time:** world agents ship models and data; movement logic goes to the code agent as a snippet.

Asset IDs (cycle 2, all Approved):
- **Deck:** ThrowDeck 91585313239684 (final; earlier 120470574988297 and 71412708752752 are superseded).
- **Light strings:** StringSpanB 72710017372579, StringSpanC 132420412289569.
- **Props:** Snowman 80212860078131, CratePile 130476977580527, Sled 124488365369813.
- **Signs and boards:** ShelfSign 86140080138783, TopCatchesBoard 124436723022298, DistancePost 123969672299362.
- **Gate landmarks:** ForestTower 137505612548131, LakeLighthouse 90349290390665, GlacierTusks 71807649858717, SummitSkull 111673874774591.
- **Vegetation and ground:** Spruce 140691257358960, BareTree 79141940699529, SnowBush 105812667520253, SnowDrift 112983067164464.
- **Sky images:** posZ 97712846795520, negZ 82423303025204, posX 128904346624413, negX 116514240317299, up 120594720677250, down 135908316501895.

### Review results
An independent playtest review is in `games/snowball-for-yetis/REVIEW_CYCLE2_2026-12-14.md`, with captures `media/cycle2/review_*.jpg`.
- **Overall:** about 10% → **about 25%** of front-page quality.
- **Scores (cycle 1 → cycle 2):**
  - Models 4 → 6.5
  - UI 3 → 5
  - Clutter 4 → 6
  - VFX 2 → 4.5
  - Icon 4 → 4 (untouched)
  - Clarity 4 → 6.5
  - World 3 → 5
- **Improved:**
  - Spawn on the deck with the shoulder camera.
  - A catch in one press, followed by a full-screen reveal.
  - The v2 critter roster.
  - Unique gate landmarks and jittered lights.
  - A coin pill and a snow-capped shop.
  - A working catch feed.
  - A solid Yeti model.
- **Still reads as AI-made:**
  - The Yeti is a static statue: no idle, flinch, damage numbers or shadow, and hits only take 70 → 68 HP.
  - The raid intro camera tilts to empty sky.
  - The lane is a striped procedural ramp with mirrored canyon walls.
  - The crowd is mostly small brown bunnies.
  - The chevron beam is a flat zig-zag.
  - The same blue god-ray burst plays for every rarity.
  - The deck has a flat plank texture.
  - The shop jumps $75 → $15K.
  - The red save-error text sits over the hero shot (Studio only).
  - The first-catch reveal says Rare, but the feed says "Golden 1 in 1.1K". Verify this.
- **Cycle 3 top 3:**
  - An animated Yeti raid with proper camera framing.
  - Owned critters (a follower and a visible shelf) near the player.
  - A better lane species mix and critter scale, plus in-between shop tiers.

### Changes (hero models)
YetiHero, GlobeBase and Present were rebuilt in Blender with painted atlases. The full four-part entries are in `exports/MODELS.md` (heroes_v2 section) and in the hero-model report. The key rules:
- **Hero assets ship with a baked, painted atlas.** *Missed because* flat per-part colours looked fine at full-size renders.
- **Tint shadows per material, never darken toward black.** Gold darkened toward black goes olive.
- **Organic characters are one merged surface;** only hard details stay separate. The old Yeti was primitives glued together.
- **Check a 360 px downscale and scale the face first.**
- **Keep gold saturated with a dark-to-light ramp.** Cream gold reads as plastic.
- **Patterns go in the texture,** not geometry.

**Knock-on effect:** an opaque TextureID hides `part.Color`, so colour-based hit flashes and finish tints stop working on textured meshes. Use a Highlight or overlay instead. This was the same root cause as the critter finishes bug.


## Cycle 3 (quick fixes)

Playtest: no script errors (only Studio DataStore-access and "asset content being generated" warnings). Captures: `games/snowball-for-yetis/media/cycle2/c3_first_screen.jpg`, `c3_shop.jpg`. Not saved or published.

**1. Lane crowd (GameServer).**
- What: `spawnCritter` re-rolls (up to 12x) when a species already holds `ceil(zoneCount * 0.35)` of its zone. `LANE_SCALE` 3.6 -> 5 (~1.4x). `HERO_SCALE` 1.6 -> 1.15, so the hero fox keeps its old absolute size.
- Why: about 80% of the lane was small brown bunnies, so it read as one repeated asset and the critters were too small at distance.
- Effect: measured mix in play: Meadow Penguin 4 / Bunny 4 / Fox 2 (cap = 4 of 10). Zones with only 2 species (Glacier, Summit) are 50/50 because the cap can't go lower there.
- Why it was missed: the spawn weights were tuned per species for *odds*, and nobody counted what the lane *looks like* once all the instances are on it.
- Rule: weights set odds, but caps set the look. Count the live mix per zone in a playtest. Every zone needs 3+ species for any cap to matter.

**2. Shop prices (Config).**
- What: costs re-spaced to {0, 75, 1200, 25000, 600000, 20e6} over the same 6 tiers. No new icons are needed. `REBIRTH_TIER` is still 6.
- Why: 75 -> 15K was a 200x cliff right after the first upgrade.
- Effect: each step is now about 16-33x. The endgame (Avalanche / rebirth) is reached about 40x sooner than before (20M vs 800M), so watch session length.
- Why it was missed: the costs were written as round numbers for each tier, and nobody looked at the step ratios.
- Rule: write the ladder as ratios, then check that every step is within about 2x of its neighbours.

**3. Error toast (GameClient).**
- What: new `errorToast()` adds a small (300 px, 16 pt) dark-red card in the top-left under the top bar. It stacks up to 3 and disappears after 6 s. `Notify "error"` now calls it in place of the centred `toast()`.
- Why: the "couldn't load your save" message covered the play area.
- Effect: errors stay readable but never block the screen centre.
- Why it was missed: every notification used one shared centred toast. Errors were never given their own channel.
- Rule: the screen centre is only for rewards and goals. System or error messages go in a corner channel.

**4. First-catch pointer (GameClient).**
- What: the guide Beam is now 3.2 wide (was 1.5), tinted gold, with LightInfluence 0, transparency 0.45 fading to 1 at both ends, and TextureSpeed 0.5 (was 1.5) with TextureLength 4.
- Why: the thin, opaque, fast chevron beam read as a debug marker.
- Effect: a soft gold flowing path to the fox (see c3_first_screen.jpg).
- Why it was missed: the beam was judged as "it works", not "does it look shipped".
- Rule: a world guide must be soft, wide, partly transparent and slow. Fade its ends.

**5. First-catch roll (GameServer).**
- What: the hero catch is now fixed at Normal size + Plain finish with `odds = 1`, and `starter = true` goes to both the reveal and CatchFeed. Removed the old `d.catches == 0` code that forced BIG with a made-up probability (`pSize = 0.22`), which also applied to non-hero first catches.
- Why: the reveal said "RARE, YOUR FIRST CATCH" but the feed said "BIG GOLDEN ARCTIC FOX 1 IN 1.1K". Size and finish were forced or rolled separately from the "starter" flag, and the odds came from a fake p.
- Effect: the reveal, feed and shelf now show the same plain Arctic Fox with no odds. A non-hero first catch is a real roll with real odds.
- Why it was missed: there were two separate "first catch" flags (`d.catches == 0` vs `hero`) that drifted apart. The reveal and the feed were checked in separate playtests.
- Rule: one flag per scripted event, and it drives every consumer. Check a scripted moment end-to-end on a single capture (reveal and feed together).

Side note: `formatNumber(25000)` renders "$25.0K" (trailing .0). Cosmetic, left for next cycle.

### Carried to Cycle 4 (from REVIEW_CYCLE2 + quick-fix notes)
1. **Animate the Yeti raid:** idle, stomp-in, a flinch on each hit, damage numbers, a defeat loot fountain. Keep the camera on the player and the Yeti. Replace the Yeti's colour-based hit flash with a Highlight, because textures hide `part.Color`.
2. **Something the player owns, visible from the deck:** a follow pet, and the "SHELVES" signs pointing to *your* shelf.
3. **Reveals differ by rarity.** Fix the fox's ears being cropped. Recolour the "Arctic Fox" white, or rename it.
4. **Lane terrain:** drifts, ponds, rocks and broken fences at uneven spacing.
5. **Re-texture the deck planks.** Fix the sign cropped to "HELVES".
6. **ETHICS:** displayed odds must account for the 35% species cap. Compute odds from the effective spawn distribution. Fix the "$25.0K" formatting.
7. **Store icon and thumbnail v2** (the store-art agent is paused).
8. **The user must set Lighting.Technology = Future** (it can't be set from a script). Paste `exports/src/world/handoff/yeti_shadow_follow.lua` into GameClient.
9. Run both reviews again (art director plus a 13–17 player).

### Process lessons (Cycle 2)
- **Budget per agent:** about 1.5–3% of the 5-hour window per minute. One Cycle 2 at this size cost about 70% of a window: 2 build agents plus heroes plus a review plus quick fixes.
- **Combine the two review passes into one agent.** It cost about 7% and found more than either pass alone.
- **Computer-use approval expires after a period with no computer use,** and it can't be re-approved remotely. Publish (Alt+P) while the user is at the computer, or keep the approval fresh.
- **Swarm (Zen free models):** the scribe agent can write files and the researcher agent can't. Brief writing tasks to the scribe.

**Saved as version 35, not yet published** (it needs the computer-use approval on the desktop).

### Sign and arrow fix

- **What:** The two "SHELVES" signposts at the deck front (`Map.Deco.Foreground.ShelfSignRight` at x +12 and `ShelfSignLeft` at x −12) were each rotated about their post so the baked-in arrow points down the path to its plot row (toward x ±82, z −36). The text face now looks back at the deck (normal ≈ (∓0.68, 0, −0.74)). The left sign uses the same mesh as the right, so its arrow board (`ShelfSign_WoodDark` + `ShelfSign_Sign`) was rolled 180° about the board's facing axis and mirrored across the post. Because the board is symmetric top to bottom, this works like a mirrored mesh. The text was not mirrored: the SurfaceGui was copied from the right sign and given `TextLabel.Rotation = 180` to cancel the roll. The stopgap `SignFace` Part (a Back-face SurfaceGui behind the post) was removed. It has been unparented in Edit and is not saved.
- **Why:** The x −12 sign had been turned about 180° to flip its arrow. That pointed the light-colored text face away from the deck, so players saw the dark back of the board. A separate Part with a Back-face SurfaceGui sat behind the post, so the post cut through the text and from many angles it read mirrored or broken. Both arrows were aimed along ±x (sideways) instead of toward the plots, which are behind the deck and off to the sides.
- **Effect:** From the spawn camera and from the deck, both signs show a light board with readable "SHELVES" text and arrows pointing outward toward their side's plot row. Captures: `games/snowball-for-yetis/media/cycle2/signfix_{before,after}_*.jpg`. Note: from the deck, a flat board facing the player can only show its arrow as left or right on screen; the "back" part of the direction comes from the board's yaw. If a clearer "behind you" cue is wanted, that needs a Blender re-export: an arrow bent or angled down the path, or a second plank.
- **Other signs checked:** Gate signs (PINE FOREST, FROZEN LAKE, BLUE GLACIER, YETI SUMMIT), the 7 distance posts and SNOWBALL SHOP all use Front-face SurfaceGuis whose normals face −z or face the lane, the side players walk up from. None are mirrored and none were changed. The distance posts lean slightly outward but are still read from the front. TopCatchesBoard has no SurfaceGui in Edit (it's filled at runtime), so it was not checked here.
- **Why it was missed:** The sign was checked by its name ("Left"/"Right" are world-x labels, which are swapped on screen from the spawn camera, which looks +z) and in one far spawn shot where the text is a few pixels tall. No close-up was taken from the player's position. The arrow direction was set to "outward" without checking where the plots actually are.
- **Rule:** For every directional or text sign, take a close-up Edit capture from where the player stands and confirm three things: (1) the text face normal points at the viewer (dot > 0.5), (2) the text is not on a Back-face or behind-geometry workaround, and (3) the arrow tip points at the real destination's coordinates. For a pair of mirrored signs, roll a symmetric board or export a mirrored mesh. Never rotate the sign 180° and patch the text onto its back.

### Pilot: live-Blender Arctic Fox

**Status: BLOCKED before modelling. No model, renders or GLB were produced.**

- **What:** The Modeler connected to the live Blender (5.3.1, addon protocol 19, up to date). `get_addon_status` shows all four generate_3d providers **off** (tripo, hunyuan3d, hyper3d, meshy), no Premium generators, and all asset libraries off (polyhaven, sketchfab, polypizza). Calling `generate_3d` returned "No 3D generator is enabled". The scene still contains only the stopped metaball attempt `FoxSkinMB`, which was left untouched.
- **Why:** The pilot brief makes generate_3d the required base, and metaball or primitive assembly is banned as the main body. With no generator and no library, there is no allowed base, so the Modeler stopped instead of drifting back into primitive assembly.
- **Effect:** Checks not run: silhouette (n/a), part check (n/a), 3D rubric (n/a). The question "how good is generate_3d as a base?" is still open. Cost so far is very low, about 5 tool calls.
- **Why it was missed:** The pilot was planned around a tool whose availability nobody checked. `get_addon_status` was not part of the pre-flight before a build agent was briefed.
- **Rule:** Before briefing any Modeler, the orchestrator runs `get_addon_status` and confirms at least one `generators` entry is "on" (or Premium). If none is, ask the user to enable one (Blender sidebar → MCP for Blender → Tripo, Hunyuan3D, Hyper3D or Meshy with their own API key, or Premium). Agents never enter API keys. Do not start the build until a generator is on.
- **Fallback options for the user (pick one):** (a) enable a generator, then re-run this pilot unchanged; (b) enable Sketchfab or Poly Pizza, import a CC-licensed stylised fox as the base and rework it; (c) approve a no-generator route: a Skin-modifier stick graph → voxel remesh → sculpt-style secondary forms → shrinkwrap retopo, in the live Blender. This is the pipeline doc's §4 route, but it is close to the primitive-assembly line, so it needs explicit approval.

#### Pilot update: option C (no generator) built in the live Blender. Modeler self-check: PASS, pending the independent Reviewer.

The coordinator, relaying the user ("anything to get a good product", "model directly in Blender through the MCP"), approved option C. The metaball `FoxSkinMB` was deleted first. About 55 MCP calls in one session, roughly 45 to 60 minutes. Three improvement rounds, each with `look`.

**Pipeline used (all in the live Blender; the code lives in the .blend text blocks `foxlib`, `foxbake` and `foxpaint`):**
1. Skin-modifier stick graph of 31 joint nodes (spine, 3-node head, muzzle, cheek nodes, bib, rump, 4 legs × 3 nodes) with per-joint radii from the spec, then Subsurf, apply and voxel remesh at 5 mm to get ONE continuous body skin.
2. Sculpt-style shaping in numpy on the live mesh, each step followed by a remesh and Taubin smoothing:
   - an inflate-along-normal head brush toward a target ellipsoid;
   - a **radial head sculpt** (r(direction) = ellipsoid + an anisotropic muzzle lobe + face-plane flattening);
   - SDF-inflate fills for the throat, chest bib and muzzle base, and a deflate brush for the lip;
   - cheek-ruff tufts: normal displacement with ridges radiating from the face centre;
   - chest locks, a paw "boot" flare, and pulling the muzzle forward 2 cm for the side read.
3. Separate islands:
   - tail: its own S-curve skin chain, remeshed, with spiral lock displacement;
   - ears: a skin cone, flattened and cupped, then lengthened and pointed in round 2;
   - eyes and nose: ellipsoids placed by ray-cast on the face normal, with back halves deleted and a single planar UV island each.
4. Kept a 44k-vert high copy, decimated the low mesh to 9,228 tris, smart-UV'd it, scaled the eye UVs ×4 and nose ×2.5 in texel density, then packed.
5. Painted via bake: baked object-space position, normal, part ID and AO (selected-to-active from the high mesh) to 1024 maps. A numpy paint pass applies the spec palette:
   - cream and warm belly, lavender top/back shading, grey-blue socks and toe lines, grey-blue ear tips, pink inner ear, blush;
   - an upper-lid liner with a wing, and a "w" mouth;
   - an amber iris gradient, plum pupil and rim, and 2 white highlights;
   - a plum nose with a highlight;
   - soft fur strokes, and AO hue-shifted to violet rather than grey.

**Checks**

| Check | Result |
|---|---|
| Part check by mesh islands | **PASS.** 7 islands = 1 body + 1 tail + 2 ears + 2 eyes + 1 nose (spec: 7). |
| Leg slice (bisect at 28, 40 and 60 mm, below the 81 mm belly) | **PASS.** Exactly 4 loops at every height. |
| Silhouette (flat black: front, side, top, ¾) | **PASS.** The side view shows a muzzle wedge, a triangular ear, legs and a plume tail. The front view shows the ears, the tufted cheek ruff and 4 legs. |
| Budget | **PASS.** 9,228 tris (≤10k), 1 material, one 1024 atlas. |
| Scale and facing | **PASS.** 0.56 m = 2.0 studs, origin at bottom centre; GLB bounds y 0..0.56, muzzle at glTF +Z. |
| Real-world fidelity (spec cues) | **PASS.** Cream-white with lavender shading (not pure white), short rounded-triangle ears, short tapering muzzle, round face disc with flared cheek ruff, compact body, short booted legs, huge plume tail with a lavender tip, amber eyes, black-plum nose. |
| vs. v2 fox (`critters_v2_sheet.png`) | **Better on species**: v2 is an orange red fox, the wrong animal. **On a par on finish**: v2 is more saturated, because an all-white species has less colour contrast by nature. |
| Minor WARNs left for the Reviewer | (1) A slight crease where the tail root meets the rump in the side view. (2) Tail locks read as faint diagonal stripes up close. (3) The mouth is tiny and only visible up close. |
| Independent Reviewer (13–17 role-play) plus the AI-tell hunter | **NOT RUN.** That is the next role on the team. The Modeler does not sign off its own visuals. |

**Outputs**
- `exports/critters_v3/`: `ArcticFox.glb` (1.1 MB), `ArcticFox.blend` (a copy with the bake maps packed), `ArcticFox_albedo.png`.
- `media/models/critters_v3/`:
  - `ArcticFox_{front,side,top,threequarter}.png`, `ArcticFox_renders_sheet.png`;
  - `ArcticFox_sil_*.png`, `ArcticFox_silhouettes_sheet.png`;
  - `ArcticFox_thumb150.png`.
- Not uploaded.

**Lessons (What / Why / Effect / Why it was missed / Rule)**
- **Projecting verts straight onto a target shape folds the mesh.**
  - What: the first head ellipsoid projection and the cheek lobes in the radial sculpt produced inside-out sheets and "cloth" wrinkles.
  - Why: verts below the head, in the neck, were dragged onto the target surface.
  - Effect: two rebuilds.
  - Why it was missed: there was no mask by direction.
  - Rule: shape with iterative inflate-along-normal (it only adds volume), mask by direction from the head centre (skip straight down), then remesh plus Taubin smoothing. Never project onto a target in one jump.
- **Additive lumps read as tumours.**
  - What: separate ellipsoid fills for the muzzle and cheeks made balls.
  - Rule: build face forms as ONE smooth function of direction (a radial sculpt with lobes). Use SDF fills only for the throat and bib, where a lump is anatomically right.
- **Hidden ≠ not rendered.**
  - What: the hidden high-res bake source (`hide_set`) still rendered in Cycles and z-fought the low mesh. That made the texture look "cracked", and 4 calls went to debugging the UVs.
  - Rule: when you hide a bake source, always set `hide_render=True` too. If a Cycles render disagrees with Material Preview, check for duplicate geometry first.
- **Smart-project splits small spheres.**
  - What: eye islands fragmented and showed seams.
  - Rule: delete the hidden back halves of eyes and nose, give each a planar UV in its own frame, and boost their texel density ×3–4 before packing.
- **High-frequency procedural "fur" reads as knitted fabric** (an AI tell).
  - Rule: fur strokes must be low-frequency and irregular at ≤3 % amplitude, with the depth coming from the baked AO.
- **Side profile decides the species.**
  - What: the spec's "short muzzle" taken literally made the side view read as a ball head.
  - Rule: even a short-muzzle species needs the muzzle to protrude ≥4 % of body height beyond the cheeks in the side silhouette.

**Should this workflow be used for all 15 critters?** Yes, as the no-generator fallback. Copy the `foxlib`/`foxbake`/`foxpaint` scripts and swap in the per-species skeleton, radial head lobes and palette. Expect about 30–40 calls per critter after the first. It handles soft mammals and birds well. Hard-surface or crystalline critters (narwhal tusk, robot yeti) still need curve and bevel work. If the user enables a generator later, it is still worth one A/B pilot: generate_3d base plus this bake/paint pass.

## Cycle 4 — UI

Owner: UI agent. Script: `StarterPlayerScripts.GameClient`. Captures: `games/snowball-for-yetis/media/cycle4/ui_*.jpg`. Saved as place v39, not published. Tested at 574×663 (Studio pane), 373×789 (phone portrait, custom 375×812 device) and 1920×1080. No script errors; the only console errors are the Studio DataStore errors. `Shared.Anim` does not exist yet, so a TODO sits above `pop()`.

### Onboarding guide chevrons (urgent, user-found)
- **What:** The camera-facing `Beam` is no longer used (`beam.Enabled` stays false). In its place are 8 flat gold chevron Decals lying on the ground along the player→target vector. Each one is yawed so the tip points at the target, they scroll toward it, and they fade in and out at the ends with no pop. Each is placed with a ground raycast, so they follow the deck and then the snow.
- **Why:** The chevron PNG itself points right (+U), so the texture wasn't the problem. The Beam is seen almost end-on from behind the player (it runs into the screen), so the FaceCamera chevrons squashed into a sideways zigzag, the "lightning bolt".
- **Effect:** From the spawn camera, the deck shows a row of "^" arrows marching toward the fox. From a top-down angle, every tip points from the turtle to the fox. Crops: `ui_guide_arrow_before_beam_zigzag.jpg`, then `ui_guide_arrow_before_wrongway_*.jpg` (the first yaw of +90° pointed them at the PLAYER), then `ui_guide_arrow_after_spawn.jpg` and `ui_guide_arrow_after_top.jpg` with yaw −90°.
- **Why it was missed:** The beam was only judged in a far spawn shot. Nobody cropped it, and nobody checked it from a second angle against the target vector. "Rotate the texture" was also assumed to be the fix without opening the PNG.
- **Rule:** Never use a FaceCamera Beam for a direction cue that runs into the screen. Use ground-flat decals, yawed per item. Verify every directional cue with a close crop from the spawn camera plus a top-down crop, and write the yaw constant's verified result in a code comment.
- **Open:** A bobbing ▼ marker over the target was built but never showed in captures (tried both a PlayerGui and a workspace parent), so it is turned off with a TODO.

### Directional elements audit
| Element | Target | Result |
|---|---|---|
| Ground chevrons (onboarding) | hero fox | PASS (top-down crop) |
| Gold pointer over THROW | THROW button | PASS (centred, tip down onto the button) |
| Gold pointer over UPGRADE | UPGRADE button | PASS |
| Gold pointer over SHOP (rebirth) | Shop tile | PASS by construction (same code path), not captured |
| Over-target ▼ marker | fox | DISABLED (did not render) |
| World SHELVES signs | plots | Not UI. Fixed in cycle 3 sign fix. |

### Error toast overlapped the goal chip
- **What:** `layoutStack()` puts the error toast in the top-left corner only when there are at least 220 px beside the goal chip. Otherwise it goes on the left half of the row 8 px under the chip. The feed and the centre toasts move down below it.
- **Why:** At 574 px wide, the 300 px toast at (12, 70) covered the "HIT THE BIG ARCTIC FOX" chip.
- **Effect:** `ui_before_hud_narrow.jpg` vs `ui_after_hud_narrow.jpg` and `ui_after_desktop_errortoast.jpg`: no overlap at any of the 3 sizes.
- **Why it was missed:** It was checked only at 1080p, where there is room beside the chip.
- **Rule:** Every top-edge element is placed by one layout function that knows the chip's width. Test at narrow sizes too (≤ 600 px).

### Right-edge event timer chip
- **What:** The blizzard chip is now `EventTimer`, always shown outside raids: "BLIZZARD 0:42" (gold, tinted chip while a blizzard is on) or the soonest of "BLIZZARD m:ss" / "YETI m:ss" (from `NextYeti`). The icon swaps flake/yeti and breaks the chip's left edge. The text is centred in the space beside the icon. Size 216×52.
- **Why:** Ref `eggspace_hud_toss_button_hd.png` ("BLIZZARD 16:19"). The old chip was 300 px of "BLIZZARD: 3X LUCK IN 0:24" and only showed in the last 30 s.
- **Effect:** One short, always-readable clock on the right edge. On narrow screens it sits 8 px under the goal chip (it was 4 px).
- **Why it was missed:** Cycle 2 reacted to "unexplained countdown" by hiding it, instead of copying the ref's format.
- **Rule:** Timed events = icon + one word + clock, at a fixed right-edge slot, always visible.

### Reveal: headline size, odds, framing
- **What:** On the full-screen reveal the name is 7 % of screen height (cap 72 px; it was 10 % / 84 px). Odds read "1 IN 2,500" with commas, never "2.5K", and count up from 1 over 0.5 s (ease-out). The feed uses the same comma format. "TAP TO SKIP" moved to the top-left under the top bar. Income and odds move up when there's no size/finish line. The critter camera pulled back (r × 1.75 → 2.1).
- **Why:** The owner said the "ARCTIC FOX" text was too big. "TAP TO SKIP" shared the bottom row with the odds and nearly touched it (46 px gap at 574 px wide). The fox's ear tips were clipped by the screen top. A blank band sat under the RARE ribbon.
- **Effect:** `ui_mid_reveal_first_catch.jpg` / `ui_mid_desktop_reveal.jpg`: headline ~5.5 % of height, ears inside the frame. The 1-in-408 Aurora catch shows "1 IN 408" in the feed (`ui_after_desktop_feed_eventchip.jpg`).
- **Odds note for Gameplay:** The client shows the server's `r.odds` = 1/(pSpecies·pSize·pFinish), from the raw species weight. The species cap (35 % per zone) re-rolls only common species, so rare-species odds shown are slightly *conservative* (true odds a bit better). If exact effective odds are wanted, the server must compute them; the client can't see zone counts.
- **Why it was missed:** Text size was capped by MaxTextSize only, never checked as a % of screen height. The skip hint's spot was chosen without the odds line there.
- **Rule:** Headline ≤ 8 % of screen height (check by measuring the capture). Odds are never abbreviated.

### Phone: cash pill collided with the THROW row
- **What:** When the action row would reach the cash pill (`(vpX − 500s)/2 < 22 + 270s + 8`), the cash stack moves to the left, 8 px above the action row.
- **Why:** At 375 wide the cash pill (22–170 px) and the actions (50–325 px) overlapped. At 574 wide they had a 2 px gap.
- **Effect:** At 373×789 the cash is at y 587–640, the actions start at 645 and the rail ends at 506. No overlaps (measured from AbsolutePosition).
- **Why it was missed:** Phones were never simulated. All earlier captures were desktop.
- **Rule:** Every UI cycle runs the custom 375×812 device and checks AbsolutePosition rectangles for overlap.

### Small artifacts
- The E keycap touched UPGRADE's ball icon. THROW moved −55 → −75 px (gap now ~15 px).
- UPGRADE's "!" badge sat on the final E of "UPGRADE". It now sits off the corner (1, 2, 0, −4).
- Shop card names changed size per card (SNOWBALL was about 2× PACKED SNOWBALL). Now one cap of 18 px.
- The toast holder is 50 % wide on desktop (it was 60 %, wide enough to run into the feed).

### Not done / carried
- Raid banner, blizzard-on state, the index panel and compact-card odds were not captured this cycle (playtests were kept short to free Studio for Gameplay). The over-target ▼ marker is disabled. The Ice Ball shop icon reads dark on its dark slot (icon art).

## Cycle 4 — Animator

New files: `ReplicatedStorage.Shared.Anim` (ModuleScript) and `StarterPlayerScripts.AliveClient` (LocalScript). GameClient got 4 one-line hooks, each tagged `-- [Animator c4]`: the require, `Anim.critters(Critters, frozenLocal)` at the end of the critter loop, `Anim.impact(to)` in `throwVisual`, and `Anim.yetiHit(yetiModel, p)`, which replaces the `part.Color` flash loop. Saved as version 41, not published. Captures are in `games/snowball-for-yetis/media/cycle4/anim_*` (before, the bug frame, after critters, after the yeti fight, and a roughly 20 s video).

**1. Critters: procedural motion on the visual MeshParts (no rigs).**
- What: each critter gets its own spring state with a random phase. Idle: squash/stretch bob (±5%, asymmetric) and look-arounds every 1.4–4.2 s. A hop-and-turn every 3.5–9 s has three beats: a 0.12 s crouch, a stretched leap, then a squash landing. While moving along its path: stretched in the air, squashed on each landing. Flinch: within 16 studs of a landing snowball, the critter crouches, leans away and glances at it. Frozen: FX.freeze's opaque white blob is restaged as frost spreading in. The rim appears in 0.12 s and the fill eases in over 0.4 s (Sine). Then a strong shiver that decays, followed by small shudders now and then. Visual parts are posed against the Root, which we never write, through one `BulkMoveTo` per frame. Squash and lean pivot at the feet. Beyond 120 studs a critter only follows its Root.
- Why: the owner's direction is that everything feels alive and bouncy, never robotic. Before this, critters slid along with a sine hop and stood still when idle.
- Effect: the lane reads as alive, and no two critters move in sync. Idle glances favour the camera, so you see faces instead of backs (anim_after_critters.jpg).
- Why it was missed before: there was no animator role. Motion was one GameClient loop written for gameplay correctness.
- Rule: every on-screen creature needs at least idle, attention, reaction and hit states, each with a random phase. Motion is springs or Back/Elastic eases, never linear lerps.

**2. BUG caught in playtest 1: critters grew about 10x and turned their backs** (anim_bug_critters_growing_backs.jpg).
- What: the rig cache was a weak-keyed table keyed by Instance. Luau collects the proxy userdata while the Instance lives on, so the rig was rebuilt from the already-squashed live sizes, and the error compounded until a Fox_Body was 26 studs tall. Fix: a strong table, cleared on ChildRemoved, and the rest pose stamped on each part once (`AnimOff0` / `AnimSize0` attributes). Hop-turns also added yaw without limit, which turned critters away from the player. They now aim at the camera ±0.5–1.3 rad and take the shortest turn.
- Why it was missed: a weak-keyed Instance table is a pattern already in GameClient, so it looked safe. It only breaks when the cached data is derived from state you also mutate.
- Rule: never key a cache of rest poses on `__mode="k"` Instance tables. Store the rest pose on the Instance itself (attributes). Any per-frame Size writer must compute from stored originals, never from current values. Check sizes in the client after 60 s of play.

**3. Yeti raid (AliveClient).**
- What:
  - Stomp-in: footfalls are detected at the bottom of each server bob of the Root. Each one gives a camera shake scaled by distance, an FX.hit snow puff at the foot, a low SnowHitPunch and a waddle roll.
  - Idle: breathing (quick inhale, slow exhale) plus a slow weight sway.
  - Roar: on "fight", then every 9–13 s, and on "escaped". A 0.5 s anticipation (lean back, inhale), then a scale pulse spring with breath fog, flakes and a shock ring, a camera shake and a pitched-down Sting.
  - Hit: an `AnimHitFlash` Highlight (white 0.25 fading to 1 over 0.18 s) plus a recoil spring.
  - Defeat: a 0.55 s stagger, then a topple about 75° backwards on an underdamped spring (a bounce-thud with shake, puff and ring), and it gets up on "return".
- Why: the old flash recoloured `part.Color`, which textured meshes hide (carried from Cycle 2, item 1), and the Yeti was a static statue.
- Effect: verified in play: the walk-in and the hit flash and recoil during the fight (anim_after_yeti_fight.jpg). **Not yet seen in a capture:** the roar timing and the defeat topple. The Reviewer should trigger a defeat (set the server's YetiHP to 0) and check that the back doesn't sink into the snow.
- Why it was missed: hit feedback was checked against "something happens", not "is it visible on a textured mesh".
- Rule: hit flashes on MeshParts with textures use a Highlight, never Color.

**4. Globes.**
- What: on each cash payout tick, one owned globe (round-robin by slot, within 120 studs) does a 0.7 s decaying wobble with a hop, emits 6 glass sparkles, and pops a coin plus "+$income" billboard. The pop scales in with a Back ease, arcs sideways with a Back overshoot, then drops and fades.
- Effect: the shelf ripples with income. Not captured: the test player had no globe inside 120 studs of the camera. The Reviewer should check this on a shelf.
- Rule: passive income must be visible where it's earned, not only on the HUD.

**5. Props.**
- What: pines (Trees, Spruce, BareTree) sway with noise gusts. Lantern glows swing as a pendulum. ShelfSign boards and distance-post signs creak about 1°. Every Deco PointLight or SpotLight flickers (noise plus rare dips). Everything is culled to 120 studs (lights to 180), the cull is refreshed every 0.5 s, it updates at 30 Hz, and it makes one `BulkMoveTo` call.
- Rule: ambient motion is cheap by construction: one loop, distance culling, half rate, no tweens per prop.

**6. UI micro-motion API (for the UI agent; nothing in UI was changed):** `Anim.pop(gui, from?)`, `Anim.bump(gui, amount?)`, `Anim.press(button)`, `Anim.breathe(gui, amp?, period?)`, `Anim.stopBreathe(gui)` and `Anim.wiggle(gui)`. They use Back/Elastic eases and tween around GameClient's `FitScale` "Rest" value, so they never fight the fit scaling.

**Process notes:**
- Studio was in another agent's Play mode for most of the slot. Big `multi_edit` payloads failed when Play started while the payload was still being generated. Sending about 3 KB chunks that replace a `--@@CONT` marker worked during a short Edit window.
- The Assistant has no HTTP permission, so a localhost source server is not an option.
- My two playtests were about 2 minutes each, and both were stopped. Edit mode is free.
- No script errors in either run. The only console noise was DataStore (expected in Studio) and FX textures still generating.

## Cycle 4 — Gameplay

Playtest (Studio, solo): no script errors (only the known "Studio access to APIs" DataStore warnings). Measured flow: first catch (starter Fox) 0.3 s after the throw → shelf quest → Packed bought at ~20 s → Uncommon caught on the first throw → daily claimed ($360, second claim refused) → forced Yeti raid won solo in 19 s (35 hits, 70 HP) → AUTO THROW unlocked at 25 catches. Captures: `games/snowball-for-yetis/media/cycle4/gp_hud_formatting_quest_mismatch.jpg`, `gp_rarest_board_page.jpg`. Saved (v42), not published.

**1. Odds were false (ethics).**
- What: removed the cycle-3 35% species cap and re-roll. Each spawn is now one independent roll. Weights were flattened for variety (Meadow/Forest 50/35/15, Lake 52/36/12, Glacier 55/35/10, Summit 58/35/7). Added `Config.speciesChance`, `Config.layerChances(list, luck)`, `Config.oddsTable(luck)` (each group sums to 1, blizzard luck included) and `Config.formatPct`.
- Why: a simulation of the cap showed the "8%" Rare Fox actually spawned about 23% of the time (Lynx 26%, Yeti 11% vs 6%). When players always hit the best critter, Commons dropped to 0.1% and Uncommons rose to 80%. Real odds depended on player behaviour, so no shown number could be true.
- Effect: the shown "1 in N" (species × size × finish) is now exactly the rolled probability. The live mix is still varied (playtest Meadow: 5 Penguin, 5 Bunny, 1 Fox).
- Why it was missed: the cap was added for the *look* of the lane (cycle 3), and nobody re-derived the odds afterwards.
- Rule: any spawn rule that is not a plain weighted roll (cap, re-roll, pity, dedupe) must be simulated before shipping, and the displayed odds must come from the same function the server rolls with. Prefer changing weights over adding caps.

**2. Economy ended in about 3 minutes.**
- What: sim (`games/snowball-for-yetis/sims/econ_sim.py`, run `COSTS=150,15000,2500000,300000000,20000000000 SB=200 SG=5 python econ_sim.py new`: 1.2 s/throw, best target in range, gifts and Yeti included). The old ladder reached Avalanche (rebirth) in a median of **3.0 min**. New costs: 150 / 15K / 2.5M / 300M / 20B. Shelf cost is now `200·5^((s-6)/2)`.
- Why: zone income rises about 10× per zone, and the luck multipliers (up to ×500) compound, so a ~20× cost step was far too small.
- Effect (sim medians): Packed 0.1 min, Ice Ball 1.5, Cannon 7.5, Blizzard 30, Avalanche ~105 (slow thrower at 2.5 s/throw: 0.1 / 1.8 / 10 / 42 / ~220). 24 shelf slots at ~17 min.
- Why it was missed: cycle 3 looked at the cost *ratios* but never ran time-to-tier against income.
- Rule: every price change ships with a time-to-tier sim table in the log. The first rebirth target is 60–120 min of active play.

**3. "$25.0K" formatting.** `Config.formatNumber` now drops a trailing ".0" ("25K", "25.3K", "1.5K"). Rule: test the formatter on round numbers, not only on random ones.

**4. Goal-chip chain (server quests, Snipe ref).**
- What: `Config.Quests` (10 steps): catch first → visit shelf → buy bigger snowball → catch an Uncommon → expand shelf → catch a Forest critter → catch 25 (unlocks AUTO) → help beat the Yeti → buy Ice Ball → 3 Lake critters. Each step pays a small cash reward. State steps chain-complete. Player attributes: `QuestStep/QuestId/QuestText/QuestProgress/QuestGoal/QuestReward`. On completion the server sends `Notify("quest", reward, {done, id, nextText, unlock})`. Saved in `d.q`. Old saves with catches > 0 skip step 1.
- Why: the refs (Snipe) chain 2–4-word goals that change the moment each one is done. Our goals were client guesses with no reward and no server truth.
- Effect: a new player has a reward every 10–60 s for the first ~5 min (measured: 4 steps done in under 1 min).
- Why it was missed: onboarding lived in GameClient as UI logic, so nobody owned it as gameplay.
- Rule: onboarding steps are server data (attributes). The UI only renders them.

**5. Events.**
- Timers were already attributes (`NextYeti`, `YetiEnd`, `YetiState`, `NextBlizzard`, `BlizzardEnd`). Added `YetiResult` ("won"/"escaped"), `YetiMVP`, and `Config.YETI_EVERY/FIRST/FIGHT`.
- Yeti HP is now `20 + 25·tier` per player, so it needs about 25 hits each at any tier. The old 30+40n fell to a Tier-6 player in 12 hits.
- Win reward: `max(250·tier, income·(90 + 150·share))`. MVP gets +50% when 2+ players helped. Every winner gets a **free globe** rolled at blizzard luck from their furthest reachable zone (the win moment). Payload: `Notify("yeti", reward, hits, {mvp, share, totalHits, helpers, globe})`. Players who lose but helped get a small consolation reward (`yetiEscaped`).
- Rule: boss HP and rewards scale with the player's power, never only with the head count.

**6. Retention hooks.**
- AUTO THROW: a free unlock at 25 catches (no gamepass). Attributes `AutoThrow`, `AutoOn`, `AutoNeed`. The client sends `Action("setAuto", bool)`, and every auto throw is validated like a manual one. `Config.AUTO_THROW_INTERVAL = 1.0`.
- Rarest catch ever: per-player `d.rarest`, plus an OrderedDataStore `RarestCatch_v1` (key `User_<id>`, UpdateAsync with max). The in-world board flips every 8 s between "TOP CATCHES THIS SERVER" and "RAREST CATCH EVER". Real players only, merged with the players in the current server. Also published as `workspace.RarestBoard` (JSON).
- Daily gift: once per UTC day, free for everyone. Missing a day does **not** reset the streak (no loss pressure). It pays a 7-step ladder of income-seconds (45 → 180), and day 7 adds a free Golden globe. Attributes `DailyReady/DailyDay/DailyNextAt/DailyGolden`, action `claimDaily`, `Notify("daily", amount, {day, streak, globe})`.
- Rule: every retention hook has a real free path, its streak is soft, and its leaderboard has real rows only.

**7. Tidy.** `scanBoard` was nested inside `scanStall`, so it only ran as a side effect of the stall scan. It is un-nested now.

**UI requests (for the UI agent; GameClient not touched):**
1. The goal chip should render `QuestText` (with `QuestProgress/QuestGoal` as the bar) while it is non-empty, and fall back to the current client chain only when it is "". Today the chip says "CHECK YOUR SHELF!" while the server quest is "Catch a Pine Forest critter!" (see `gp_hud_formatting_quest_mismatch.jpg`).
2. Handle `Notify` kinds `quest` (toast "+$reward" plus an unlock banner for AUTO THROW), `daily`, `yetiEscaped`, and the 4th `yeti` arg (MVP badge + free-globe reveal).
3. An AUTO toggle button: visible with a lock and "N more catches" (`AutoNeed`) until `AutoThrow`. When `AutoOn`, call the existing auto-target throw every `Config.AUTO_THROW_INTERVAL` while on the deck.
4. Daily gift calendar (7 tiles, day 7 golden, "next in hh:mm" from `DailyNextAt`), claim via `Action("claimDaily")`.
5. Odds panel (shop/index): list `Config.oddsTable(luck)` with `Config.formatPct`, and show blizzard-luck odds while `BlizzardEnd` is in the future.
6. The Yeti chip "YETI 1:30" from `NextYeti`, and a win banner from `YetiResult`/`YetiMVP`.

#### Pilot round 4: fixes for the independent review FAIL (5/10, "lumpy plaster vs smooth vinyl-toy refs")

Fixed in the live Blender against `media/audit/cycle4/ArcticFox_REVIEW.md`. Every part was rebuilt by the new `.blend` text blocks `foxv4` (body, head, post, tail, parts) and `foxpaint4`, not patched. That took about 35 MCP calls.

| # | Defect | What changed | Status (Modeler self-check) |
|---|---|---|---|
| 1 | Needle muzzle | Muzzle skin node shortened and the forward pull removed. A wide-based radial muzzle lobe now protrudes about 4 cm from the face in the side view, with length ≈ base width. | Fixed |
| 2 | Pinecone tail and seam | Even spiral ridges replaced by **7 irregular clumps** (sizes 22–40 mm, uneven spacing and angles, elongated along the spine). Plume 30 % wider side to side. Root sunk inside the haunch. Cream on both sides of the join, lavender only as a gradient toward the tip. | Fixed (WARN: the root still reads as a tube in the pure side view) |
| 3 | Streaks and noise | All procedural fur noise removed. AO blurred twice (5 px) and its strength cut (0.6 + 0.4·AO). Whole-body Taubin smoothing after every remesh. The result is a clean vinyl finish. | Fixed |
| 4 | Jowl slabs | Ruff lobes limited to the front half of the head and pointed sideways (−22° below horizontal). The head is now one wide oval (x 0.168). 5 asymmetric soft tufts sit at the outer cheeks, and the bib is one rounded fluff. | Improved (WARN: the front outline is wide-topped rather than a full disc) |
| 5 | Decal, wall-eyed eyes | Eye normals turned about 10° forward. Eyes sit in a soft 4 mm socket dent and bulge about 13 mm proud. Dark rim cut to about half width (r 0.86–0.92), with a thin upper-lid line only. | Fixed |
| 6 | No mouth | Painted a smiling "ω" mouth (#6A4A5A) with a philtrum and a pink tongue dot. | Fixed |
| 7 | Tube legs | Paw nodes in the skeleton plus a 22 % mitten flare, front paws pushed forward. Grey-blue socks, 2 toe-split lines per paw. | Fixed (ankle tufts skipped) |
| 8 | Card ears | Ear thickness ×1.5 (0.62 depth ratio), base radius 62 mm, rounded 13 mm tip, set wider and sunk 28 mm into the head. | Fixed |
| 9 | Blue saddle | Lavender only along the spine strip and the crown at 45 % opacity. Socks and ear tips kept at full strength. | Fixed |
| 10 | Low contrast at 150 px | Stronger AO tint, deeper lavender gradient on the tail tip, full-strength socks. Thumb also rendered on white snow (`ArcticFox_thumb150_on_snow.png`). | Improved (WARN: on pure white the crown and tail top still fade; use an in-game Highlight/outline or a deeper tail band if the Reviewer fails it) |

**Re-run checks:**

| Check | Result |
|---|---|
| Part check | **PASS.** 7 islands (1 body, 1 tail, 2 ears, 2 eyes, 1 nose). |
| Leg slices (11, 19, 28 mm, below a 38 mm belly) | **PASS.** 4 loops at each height. |
| Silhouette | **PASS.** Side: short snout, ear, mitten legs and plume. Top: snout point, 2 ear nubs, wide cheeks, broad tail, so it reads as a fox and no longer as a rocket. Front: ears and wide face. ¾: fox. |
| Budget | 9,288 tris, 1 material, one 1024 atlas. |
| Scale and facing | 0.56 m = 2.0 studs, origin at bottom centre, +Z forward. |
| Outputs | GLB (769 KB), the .blend and the albedo were overwritten in `exports/critters_v3/`. Renders, silhouettes, sheets and the thumbs (transparent and on snow) were overwritten in `media/models/critters_v3/`. Not uploaded. |
| Next | Independent Reviewer re-review. |

**Lessons (What / Why / Effect / Why it was missed / Rule)**
- **The Skin modifier leaves open rings at multi-branch junctions** (32–52 non-manifold edges at the neck).
  - What: the first v4 voxel remesh shattered the body into fragments.
  - Why: v3 survived the same holes by luck.
  - Rule: after applying the Skin modifier, check `is_manifold` and the remesh island count (must be 1). Keep a bib or chest node so the chest is not a 4-way branch, and never trust a remesh you haven't counted.
- **Heavy Laplacian smoothing erases sculpted lobes** (the muzzle vanished).
  - Rule: use Taubin (λ/μ), which preserves volume, for global smoothing. Use Laplacian only on masked crease bands. Apply radial sculpts twice so they converge.
- **A narrow ruff lobe on a narrow crown makes a "mushroom brim".**
  - Rule: make the head itself the wide oval and keep the lobes small (≤ 25 mm) and limited to the front half. Fill the lower face and nape with SDF inflates.
- **Fixed-height paint masks break when the geometry moves** (the socks vanished when the paws rose 55 mm).
  - Rule: paint masks are relative to measured mesh landmarks. Never take a minimum over baked position maps, because seam texels hold zeros.
- **Hidden source objects render.** This recurred: `hide_set` ≠ `hide_render`.
  - Rule: any helper or source mesh gets `hide_render=True` in the same call that hides it.
- **An "ω" curve sign error makes a frown.**
  - Rule: check every painted facial feature in a close-up camera render before the full renders.
- **Review rubric lines to add** (from the Reviewer):
  - snout length vs base width in the side render;
  - evenly spaced ridges on fur masses = automatic FAIL;
  - **new:** the 150 px thumb must also be checked on a white snow background.
