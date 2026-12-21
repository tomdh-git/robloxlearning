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

## Cycle 5 (night of 2026-12-15): lighting with intent

- **What:** switched `Lighting.LightingStyle` from Soft to Realistic (with `PrioritizeLightingQuality` on). Cut bloom (Intensity 0.7 → 0.18, Threshold 1.15 → 2.2, Size 24 → 14) and Atmosphere glare (0.45 → 0.05). Shrank the sun (`Sky.SunAngularSize` = 9), added blue ambient shade, and lowered the specular scale.
- **Why:** the user said Claude-made Roblox games lean on bloom and have few intentional effects. A real low winter sun gives long shadows, blue shade on snow, and glow only on things that emit light.
- **Effect:** before/after in `media/cycle5/light_before.jpg` and `light_after.jpg`. The sun is no longer a blown-out disc, trees and posts cast real shadows, and lanterns light the snow locally. Judged only by me in Edit-mode captures; still needs the Reviewer and a phone performance check, since Realistic costs more.
- **Why it was missed before:** bloom was added as "polish" and never tested by turning it off. We also kept chasing `Lighting.Technology = Future` and even asked the user to set it, when that property is deprecated and replaced by the two scriptable ones above. Nobody read the current docs page.
- **Rule for next time:** start with LightingStyle and bloom off, then add each effect only with a real-world reason. When a property can't be found or set, read its current docs page before asking the user to do it by hand.
- **Still visible:** the throw deck is made of Studio Parts and looks like glossy plastic; lantern panes and the tree star are flat yellow. Both go to the Modeler's props pass.

#### Pilot round 5: Arctic Fox rebuilt and rigged (2026-12-15)

Modeler pass against the 7 defects left in `ArcticFox_REVIEW.md` round 4. Rebuilt in the live Blender, not patched. Not uploaded. Awaiting the independent Reviewer.

| # | Round 4 defect | What changed | Modeler self-check |
|---|---|---|---|
| 1 | Muzzle stub | Tapered wedge, length 0.59–0.66 × base width, measured at three depths on the mesh (target 0.6) | Reads as a fox from the front, side and three-quarter |
| 2 | Sausage tail | Plume plus 4 locks of different length, width and height; tip tapered; height gradient instead of a disc | Fixed |
| 3 | Third lump, horn ears | Tail top 0.437 m, head top 0.507 m. Ears wider, cupped, turned outward | Lump gone. WARN: ears are still taller than wide in the side view |
| 4 | Crumpled ruff | 2 clean tufts per side, left and right slightly different | Fixed |
| 5 | Flat eyes in profile | Domes raised from flattened sockets | Improved. WARN: still a shallow dome |
| 6 | Hidden legs | Belly at 0.114 m, 20 % of the height; gap visible from the side and front | Fixed |
| 7 | Grey coat | Base #FBEBD0, warm AO tint, neutral render light | Fixed |

**Rig:** 16 bones. All were rotated ±25° on each axis and measured for stretch; the main ones were also viewed in `ArcticFox_pose_sheet.png`. The right front and left back lower legs were measured only. No tearing seen. The neck stretches most (worst edge 3.8× at a 35° head turn). The pose is back at rest.
**Checks:** 9,160 tris, 0.56 m, 0 non-manifold edges, 4 leg loops at 4 heights, 6 islands (the tail is now part of the body). The GLB was parsed: 1 skin, 16 joints, `JOINTS_0` and `WEIGHTS_0`, 1 material.

**Lessons (What / Why / Effect / Why it was missed / Rule)**
- **Limbs are swept tubes, not Skin-modifier branches.**
  - Why: the modifier collapsed the head and lost the muzzle where a radius was longer than its segment.
  - Effect: one clean skin, and a full rebuild takes about 20 s, so shape changes are cheap.
  - Why it was missed: earlier rounds patched the open rings instead of replacing the method.
  - Rule: build each limb as its own closed tube, then remesh them into one skin.
- **Fur clumps are tapered locks that follow the flow.**
  - Why: bumps on a surface get smoothed away (round 4) or turn into ridges (round 3). Short locks sticking straight out looked like thorns.
  - Effect: the tail and cheeks now have a readable outline.
  - Why it was missed: clumps were treated as surface detail, not as silhouette.
  - Rule: a fur clump must change the silhouette; vary its length, width and height.
- **The coat looked grey partly because of the render.**
  - Why: the world light was blue, and `Ground` was a shadow catcher, so the "snow" thumb showed grey whatever colour was set.
  - Effect: the thumb now shows the fox on near-white snow.
  - Why it was missed: nobody checked that the background matched the colour asked for.
  - Rule: use neutral light for colour checks and confirm the background colour in the image.
- **Failed runs leave overlapping copies.**
  - Why: a script error stopped the build half-way and the copies stayed in the scene.
  - Effect: speckled texture and blotchy AO that looked like a paint bug.
  - Why it was missed: the scene was not listed after the error.
  - Rule: each run clears the scene first (`critter_run.py` does this).

Reusable recipe: `games/snowball-for-yetis/exports/critters_v3/PIPELINE.md`.

### Gameplay

Spec items 1, 3, 4 and 5 of `2026-12-15_live-loop-research.md`. Captures: `media/cycle5/gp_first_charge.jpg`, `gp_visitor_charge_goal.jpg`, `gp_toasts_over_reveal.jpg`. No script errors in the six playtests. Saved, not published.

**1. Hold-to-charge throw with target choice**
- **What:** hold E, R2, THROW or the mouse; the ring fills in 0.8 s and empties in 0.8 s. WEAK = 60% range, GOOD = full range, PERFECT = x2 luck and a pip. After 5 pips the next Perfect has x4. Total luck is capped at x6. With no choice made, a throw takes the nearest critter. Client code is in the new module `ThrowInput`; E, R2 and the button use one `InputAction`. The server times press to release itself. AUTO now runs on the server: one GOOD throw per 4 s without a manual throw.
- **Why:** the old throw picked the best critter, could not miss and fired every 0.45 s, so mashing E was the best way to play.
- **Effect:** one 60 s run each from a new profile, sent straight to the server with scripted timing:

| | Catches | Income at the end | Snowball | Rarest (luck x1 odds) |
|---|---|---|---|---|
| Tap every 0.9 s | 61 | $135/s | Packed | 1 in 571 |
| Perfect every 1.26 s | 47 | $568/s (4.2x) | Ice Ball | 1 in 292 |

  The tapper's rarer catch was luck in a single run. By calculation, a Meadow catch of 1 in 100 or rarer has a 6.3% chance at x1, 12.3% at x2 and 21.6% at x4. A client claiming a Perfect after an instant release was scored WEAK.
- **Why it was missed:** earlier cycles tuned prices around the throw and never asked what the best strategy was.
- **Rule:** for every core action, script the laziest strategy and the skilled one and compare income before shipping.

**2. Odds and reveal tier**
- **What:** `odds` is the chance actually rolled, with luck. `baseOdds` is the same catch at luck x1 and only picks the tier. Luck is fixed at the moment of the throw.
- **Why:** luck makes the same catch more likely, so one number could not be both honest and a stable rarity.
- **Effect:** three catches checked by hand, at luck x1, x2 and x4, match the formula. Visitors show no odds.
- **Why it was missed:** blizzard luck was read when the ball landed, so it could differ from what the player saw.
- **Rule:** one function (`Config.throwLuck`) gives the luck for both the roll and the display.

**3. Economy**
- **What:** costs 150 / 10K / 1.5M / 150M / 8B. Shelf growth per step 5 -> 7.
- **Why:** throws are slower, and Blizzard to Avalanche was one long wait.
- **Effect** (`sims/econ_sim.py`, 25 runs, median minutes; results in `sims/econ_sim_cycle5_results.txt`):

| Player | Ice | Cannon | Blizzard | Avalanche | Longest gap |
|---|---|---|---|---|---|
| Half Perfect, 3.5 s | 1.2 | 5.7 | 20.8 | 57.5 | 25.4 |
| Good only, 3.5 s | 1.4 | 7.2 | 22.8 | 66.6 | 27.5 |
| Tap spam, 0.9 s | 1.1 | 17.5 | over 240 | over 240 | 62.4 |
| AUTO only | 2.1 | 28.3 | over 240 | over 240 | 86.8 |

  First rebirth is inside the 50-75 minute target. The longest gap misses the 25-minute limit by 0.4 minutes.
- **Why it was missed:** the cycle 4 sim only modelled a player who always hits the best target.
- **Rule:** the sim must include the lazy and AUTO players, not only the good one.

**4. Golden Visitor**
- **What:** first at 60 s, then every 120 s, for 35 s, moved past a Yeti raid if they would overlap. Each player can catch it once.
- **Why:** nothing in the lane was worth waiting for.
- **Effect:** in a playtest a WEAK throw was refused, a Perfect caught it, a second try was refused, and it left 0.14 s after its timer. Not tested with two clients.
- **Why it was missed:** our events were all about the server, none about a target you can see.
- **Rule:** a timer on screen must be the same number the server acts on.

**5. Goals and index**
- **What:** 60 entries (species x finish), +2% income per finished row. After quest 10 the server picks the closest of next snowball, next zone or one missing entry. The goal chip now shows only the server's `QuestText`.
- **Why:** goals stopped at quest 10, and the chip showed a different goal from the one being rewarded.
- **Effect:** from a test profile past quest 10, two goals completed and the next one showed at once. One bug found this way: it first asked for a Snowy Owl when only the edge of the Forest was in reach, so entries now need 40 studs of reach into the zone.
- **Why it was missed:** the client had its own goal chain from before the server quests existed.
- **Rule:** test endless goals from a seeded late profile, not only from a new one.

**Test profiles:** Studio can now read real saves. The first playtest loaded the owner's save and added up to two catches and one pip. Later tests used a new switch: set the ServerStorage attribute `FreshProfile` to true (and optionally `TestData` to JSON) to play in Studio without touching saves. Both are cleared now. **Rule:** set `FreshProfile` before every playtest.

**Not done:** touch was not tested. The finished-zone shelf trim has data (`TrimZones`) but no look. The index panel still shows 15 cells. RARE tags overlap when rare critters crowd together. Toasts cover the reveal.

#### Critters round 6: Arctic Fox fixed, Bunny and Penguin built (2026-12-15)
Modeler self-check only; the independent review is still to come. Not uploaded.
- **What:** Fixed the fox's chest, ear shadows and "tiny arms", and added a nape ruff. Built a snowshoe hare and an emperor penguin with the same pipeline, each with its own body plan, palette and rig.
- **Why:** The round 5 review failed the fox on deformation, and said most causes would repeat on every critter. These three are the first critters a player sees.
- **Effect:** The chest stays whole with the front legs swung 38 degrees either way. Ears and flippers leave no baked shadow when they move. Feet stay planted when the body tilts. All three are 8,800-9,100 triangles with 1 skin in the GLB, and read in silhouette from the front, side and rear.
- **Why missed:** The old render set had no joint close-ups and only one rear view. The new close-ups found three further faults on the bunny: a pinched hole behind the thigh, a tail that looked like a cat's head from behind, and wrong-coloured shards on the belly. The shards came from overlapping UVs, which no check measured.
- **Rule:** Render every joint at its extreme, close up, plus the back and rear three-quarter, before calling a model done. Require zero UV overlap. Bake each moving part's shadow alone.

### UI

Spec items 2, 5 (index) and 6. Captures: `media/cycle5/ui_*.jpg`. New modules in `ReplicatedStorage.Shared`: `UIStyle`, `RevealView`, `InfoLayer`, `IndexPanel`. Saved as place version 51, not published.

**1. Five-tier reveal that survives spam**
- **What:** T0 is a name and income pop, T1 a 1.5 s card in the lane; neither blocks throwing. T2 is 3 s and a new press skips it once "Tap to continue" shows, at 1 s. T3 is 5 s and T4 is 8 s, both locked. Each tier adds steps, size, edge colour, letterbox and a spelled-out name. Reveals wait for a Yeti raid to end. Full-screen colours only fade, and Roblox's Reduced Motion setting removes the burst, shake and spin.
- **Why:** any key skipped any reveal, so spamming hid the best moments.
- **Effect:** with fake server results and E pressed repeatedly, T3 lasted 5.02 s and T4 8.02 s, with 4 presses ignored in each. A T2 ended early on a new press. One real 1 in 182 catch played correctly.
- **Why it was missed:** the throw key and the skip key were the same input, and no test mashed it during a reveal.
- **Rule:** test every blocking moment with the main input mashed, and measure how long it stayed up.

**2. Information in the cheapest channel**
- **What:** range is a blue line on the snow that turns red when a throw falls short. Sales and gifts float beside the cash. Other messages are one small line above THROW that waits for reveals. A "Next: Pine Forest 84/130m" bar shows for 3 s when range grows. At most four rarity words show, never overlapping.
- **Why:** routine messages were the biggest text on the screen.
- **Effect:** no routine centre text in the captures, except "Perfect / Good / Weak" for 0.6 s under the charge ring.
- **Why it was missed:** the old range line was up to 2 studs under the snow. Only its floating label was visible, so nobody noticed the line was gone.
- **Rule:** put ground markers on the raycast surface, not on a height formula, and look at them from the play camera.

**3. Type**
- **What:** Montserrat Heavy for verbs, tier words and big numbers; Builder Sans Bold for reading text. Names are in sentence case. World signs changed too.
- **Why:** one font in all caps for everything read as AI-made.
- **Effect:** no script mentions Fredoka One. Portrait phone HUD scale went from 0.55 to 0.69.
- **Why it was missed:** the forced all-caps rule was written for an older font and never revisited.
- **Rule:** when the font changes, re-check every rule that was written for the old one.

**4. Ring, AUTO, visitor, index**
- **What:** the ring has a gold Perfect band; five pips on THROW count Perfects; AUTO uses the button art; the visitor is a chip with its real timer. The index shows 60 entries with silhouettes and `Config.entryChance` odds at luck x1, and builds portraits only as rows scroll into view.
- **Why:** these were plain placeholders, and the index showed 15 cells.
- **Effect:** seen on phone portrait, phone landscape and 1280x720.
- **Why it was missed:** touch layouts had never been opened. Roblox's jump button covered UPGRADE, so the HUD now draws above the touch controls.
- **Rule:** open every layout with touch controls on before calling it done.

**Not done:** "#N this server" in the server line (needs a server count); finished-zone shelf trim; 1.5x and 2x globes on the shelf. **Coded but not seen:** spacing between two cash pops, the UPGRADE breathing, the final position of the range tag, the sky tint on a second player's screen, Reduced Motion. **Not tested:** real touch input, catching a visitor with the new reveal, a reveal queued behind a raid.


### Animator

#### Rigged Fox, Bunny and Penguin with bone-driven motion (`Shared.CritterRig`)
- **What:** the three v3 models replaced the old ones (old ones in `ServerStorage.CrittersV2Backup`). `CritterRig` writes `Bone.Transform` on the client: planted feet with 2-bone IK, spring head/ears/tail/flippers, random phase per critter. `Anim.critters` uses it for models with the `Rigged` attribute; the other 12 keep the bob. Feet stand on raycast terrain heights (cached grid). Finish shells carry their own bones. `CritterDisplay` idles globe critters; the reveal portrait leaps when its colour arrives. Heights: Fox 2.0, Bunny 1.85, Penguin 1.95 studs before lane scale.
- **Why:** whole-body bobbing read as fake. Foot planting depends on live path speed and snow height, which fixed clips cannot know.
- **Effect:** seen in play: trot, tail swish, head turns, hops, waddle, flippers out, reveal (Fox, Bunny), shelf globe (Fox), all three finishes. 0 script errors. Planted feet moved about 0.05-0.08 studs/s on average. Fox and Penguin paw height is within about 0.01 m (model scale) of rest on average.
- **Why it was missed before:** `Config.groundY` was assumed to be the snow surface; the real terrain differs by up to about 2 studs, so paws were buried.
- **Rule:** measure foot contact against the real terrain, not the formula. Never resize a skinned mesh for squash (`FX.squash` skips rigged models).

**Remains:** near Bunny front paws measured 0.067 m against about 0.03 m at rest (up to 0.16 m), so they may float; the sample may include airborne frames. Golden tint covers the eyes and makes the face murky. Critters still overlap each other in the lane (old path code). **Not checked:** index cells, frozen hold and shiver close up, flinch, thump, stumble, flap, Penguin in a globe or reveal, the real Golden Visitor, frame cost.
**Media:** `media/cycle5/anim_*_strip.jpg`, `anim_lane.mp4` (both recorded before the terrain-height and ear fixes), `anim_finishes.jpg`, `anim_catch_reveal.jpg`.

### Modeler: Yeti boss and throw deck (logged late, in cycle 6)

- **What:** built the first rigged Yeti (14,666 triangles, 18 joints) with the critter pipeline, and started a modular wooden deck.
- **Why:** the old boss looked like a plush toy, and the deck was made of Studio Parts that looked like glossy plastic.
- **Effect:** strong front silhouette and a good roar, but the independent review failed it (7/10): sleepy idle face, smooth chest, shoulder pit, tiny claws. The deck stopped half-finished: flat snow chips, blotchy frost, 5,056 triangles against a limit of 4,000.
- **Why it was missed:** the Modeler checked the roar, not the idle pose that players see most. The log entry was skipped because the session paused first.
- **Rule:** judge a boss in its idle pose first. Write the log entry before starting the next model.

## Cycle 6

### Modeler

Self-checked only; an independent reviewer decides. Nothing here has been uploaded or seen in Roblox.

#### Headwear set: scarf, earmuffs, ice crown
- **What:** three static props (1,436 / 1,464 / 628 triangles) and `fit.json` for Fox, Bunny and Penguin. Files: `exports/headwear_v1/`, renders: `media/models/headwear_v1/`.
- **Why:** rarity needs a layer that shows in the silhouette, not only in the colour.
- **Effect:** all nine pairings checked at rest and in four extreme head or ear poses each. The crown reads at 150 px on snow. Rebuilding placements from the JSON and the GLBs matches Blender to under 0.001 mm.
- **Why it was missed:** the first earmuffs were balls with spikes and read as sea urchins; the first crown was pale and small on snow. Both looked fine alone and failed on the critter.
- **Rule:** judge a worn prop on the model at 150 px before polishing it. Fluff is overlapping locks lying along the surface, not spikes pointing out. Give fit data for the MeshPart's bounding-box centre, because that is its pivot in Roblox.

#### Throw deck finished
- **What:** two 8 x 8 modules (2,986 and 2,902 triangles) and an edge (1,410). Drift rims are painted as the boards below; frost gathers round drifts.
- **Why:** snow looked like flat chips, frost was spread evenly, and the pattern repeated.
- **Effect:** no visible snow rim in the close-up. Laid like a chessboard, the same module is never next to itself, but the repeat can still be found from straight above.
- **Why it was missed:** snow was treated as a separate white object, so it always had a cut edge.
- **Rule:** anything soft that lies on a surface needs one coverage mask shared by both. A tile with a landmark on it needs a second variant.

#### Yeti V2 (review fixes)
- **What:** jaw open and angry brow at rest, 6 teeth, larger chest and flank clumps, clavicle bones under a fur mantle, long dark claws on spread fingers, snapped horn, flatter scarf with a two-bone tail, darker belly and cuffs, head forward, 5 ice shards. 14,918 triangles, 22 joints.
- **Why:** the ranked list in `media/audit/cycle6/Yeti_REVIEW.md`.
- **Effect:** the idle pose now shows teeth and claws in the 150 px image. Worst edge stretch in the roar is 3.9x. The old roar was not measured again, so there is no exact before figure.
- **Why it was missed:** flank fur added in the first try touched the arms, fused with them in the remesh and made a web when the arms rose. Only the raised-arm pose showed it.
- **Rule:** after adding fur near a joint, test the widest pose before painting. Anything closer than one clump width at rest will fuse.
- **Still visible:** see the Modeler's report: side view is still a column, belly clumps are soft, small pinch on top of the shoulder in the roar, ragged pupil edge close up.

### Gameplay

Fixes the gameplay rows of `media/audit/cycle6/REVIEW.md` and the cold-start reviewer's notes. Captures: `media/cycle6/gp_*.jpg`. New client modules: `Guide` (first minute, which HUD pieces show) and `RaidView` (Yeti attack and win). Saved as version 65, not published. All play was on one simulated desktop client.

**1. A better ball changes the catch**
- **What:** an unaimed throw takes the nearest critter in the farthest zone in reach (`Config.unaimedScore`, also used by AUTO). It ignores species and value. Holding on a target past 120 m flies the camera out to it and stays until the ball lands.
- **Why:** the default was the nearest critter, so the top ball caught first-zone animals 12 times out of 12.
- **Effect:** with the top ball, 5 of 5 logged unaimed catches were Yeti Summit animals, at 644-758 m.
- **Why it was missed:** "never the best by default" was written as "nearest", and nobody tested the default with a late-game ball.
- **Rule:** test every default at the first and the last upgrade. If the catch is the same, the upgrade is not real.

**2. First minute as server steps**
- **What:** aim, release, payoff, upgrade, why, done (`Config.Tutorial`). The first critter ambles close by, the ring fills at half speed, and a weak throw misses with "Too early" or "Too late". After 3 misses any throw lands. Shop, Index, Gift, Auto, pips and timers each appear when they matter; pips, Auto, the first blizzard and the Yeti get one line of explanation.
- **Why:** the cold-start reviewer knew to hold THROW but not why, and later saw three instructions at once.
- **Effect:** played through with real key presses, including the 3-miss path. One instruction shows at a time, with its reason.
- **Why it was missed:** testers already knew the game.
- **Rule:** each step needs a timeout or a free pass on the server, and its text must say what the player gets.

**3. Goals never block**
- **What:** goal progress is read from the save, so a goal already met pays at once. The shelf goal is a 3 s camera glance (12 s limit). The Yeti goal shows only from 40 s before a raid until the fight ends. The "Expand your shelf" goal waits until the shelf is full and is bought by tapping the goal chip. Only the sign on the player's side stays, ground arrows are off on the deck, and empty plots have no label.
- **Why:** goals counted only while on screen, so earlier Uncommon catches were ignored.
- **Effect:** the starter fox (Rare) now completes "Catch an Uncommon!" immediately. Tapping the chip to buy shelf space was not tested.
- **Why it was missed:** quests were tested in order, by someone doing exactly what they asked.
- **Rule:** a goal is a question about the save, not a counter that starts when the text appears.

**4. Luckiest catches board**
- **What:** renamed from "Top catches"; each row leads with the real odds. The starter fox fills a free row as "First catch", with no number.
- **Why:** it already sorted by rolled odds and left out the gifted fox, which looked like a bug.
- **Effect:** the fox row was read from the live board. Not looked at in a capture.
- **Why it was missed:** the rule was right, so nobody read the board as a player.
- **Rule:** show the number a list is sorted by first.

**5. Raid**
- **What:** every 6.5 s the Yeti winds up for 2.6 s. A Good or Perfect hit staggers it for double damage; otherwise players who did not hit cannot throw for 1.5 s. A win gets 6 s of screen with the cash and the free globe, and reveals wait until it ends. One hit is enough to share a win.
- **Why:** there was no threat, and a queued reveal covered the defeat.
- **Effect:** one full win with the Avalanche Orb took about 35 s with some pauses in input. The queued reveal started 6.4 s after the defeat. The last check found that winners with under 3 hits got nothing; fixed and seen.
- **Why it was missed:** raids were checked for damage and reward, not for what is on screen at the end.
- **Rule:** test a win with one hit, and with a reveal queued.

**6. Ring and reason at the target**
- **What:** the ring is drawn on the critter, or beside the Yeti. "Too early", "Too late" and "Too far" appear at the target.
- **Why:** the ring sat mid-screen and covered THROW on phones.
- **Effect:** seen on a near target, a far target and in a raid. "Too far", phone sizes, touch and gamepad were not checked.
- **Why it was missed:** the ring was placed once, for one window size.
- **Rule:** feedback about a target belongs on the target.

**7. Balance**
- **What:** weak throws reach 85% of range (was 60%). Avalanche costs 5B (was 8B). Yeti damage for a Perfect is 3 (was 4), and its HP is 40 per ball tier.
- **Why:** at 60% a tapper never reached the newest zone, and each zone pays about 10 times the last.
- **Effect:** live runs, one each, same bot:

| Run | Spam $/s at the end | Perfect $/s | Ratio | Ratio of total earned |
|---|---|---|---|---|
| 60 s | 108 | 776 (with a 1 in 3,030 catch) | 7.2x | 2.6x |
| 120 s | 3,208 | 5,768 | 1.8x | 4.9x |

  Sim medians (`sims/econ_sim_cycle6_results.txt`, 15 runs): total earned 2.9x, 2.3x and 2.5x at 1, 2 and 10 minutes. Longest purchase gap for the half-Perfect player: 25.4 -> 17.5 minutes. **The 2.5-3.5x target is not confirmed live.** In the sim, fast tapping also out-earns a relaxed player who throws every 3.5 s, so calm play needs a reason of its own.
- **Why it was missed:** the old sim let unaimed throws reach 6 m further than the game does. A live run exposed it.
- **Rule:** compare the sim's catches per zone with a live run before using its ratios. One 60 s run mostly measures when a zone was crossed.

**8. Script error in shelf globes (review row 20)**
- **What:** `CritterDisplay` retries until the bones have arrived.
- **Why:** the globe's tag can reach the client before its bones.
- **Effect:** about 20 errors across the two 60 s runs before, none in the two 120 s runs after.
- **Why it was missed:** it needs many globe rebuilds in a short time.
- **Rule:** read the console after a spam run, not only after a careful one.

**Not done:** critter spacing (row 12), blank painted plot signs (row 18), faster T2 reveals for spam (row 14).

### Animator

Evidence: `games/snowball-for-yetis/media/cycle6/an_*.jpg`. Tested in Studio on a fresh profile. An independent reviewer has not judged it yet.

**1. The new Yeti in the raid (review rows 2, 3, 10, 17)**
- **What:** YetiV2 (22 joints) replaces the old boss. `Shared.YetiRig` drives every joint with springs: idle, roar, wind-up with the snowball growing in its palm, strike, stagger, and a belly-flop toward the win camera. Recoil scales with Weak, Good and Perfect. The old model is `ServerStorage.GiantYeti_v1_backup`.
- **Why:** the old boss was a stiff mesh that slid and tilted, so the raid had no readable attack.
- **Effect:** every pose was seen in play and the console stayed empty. Stagger and defeat were forced through workspace attributes. One real Perfect hit was seen; a raid won by real hits was not.
- **Why it was missed:** the old boss had no joints, so it was only ever judged standing still.
- **Rule:** preview each pose from the camera the player will have. The first topple fell backward and hid the face from every angle.

**2. Five reveal events instead of one template (rows 4, 5, 19)**
- **What:** T2 is a gold medal over the bright lane (1.7 s, 2.4 s for a first-of-its-kind catch; a new press skips after 0.7 s). T3 is a dark stage where the critter drops into a spotlight (5 s, locked). T4 is lights out, a climbing number, then a giant landing in the lane under an aurora (8 s, locked). Other players see the giant and the aurora. Backgrounds use `ScreenInsets.None`; text stays in the safe area.
- **Why:** T2 to T4 were one card in new colours, and T2 was the loudest.
- **Effect:** all five seen in play with test results sent from the server, T3 and T4 also on a simulated iPhone 17 Pro. A real roll also gave a T3 ("COLOSSAL FROSTED SNOW BUNNY", 1 in 1,429). The other player's view was tested with a fake feed message, not a second client. The T2 share of a 2 minute run was not measured again.
- **Why it was missed:** each tier was checked alone, never side by side.
- **Rule:** judge tiers as a strip with the sound off. Each one should differ in what happens, not in its colour.

**3. Size and finish (row 7)**
- **What:** 45 baked textures (15 critters x Golden, Frosted, Aurora; `art_src/finish_textures.py`) replace the tinted shells. Headlines carry size and finish. The critter grows to its real size in the lane, and from Huge up a Normal one stands beside it. Globes are 0.98 scale (was 1.25) with clearer glass, and size shows inside the dome.
- **Why:** the shell painted over the eyes and turned gold into beige.
- **Effect:** faces stay readable in all three finishes, and globes fit under the planks. The 45 textures (512 px) add to the download; phone memory was not measured.
- **Why it was missed:** finishes were approved on the shell's colour value, not on a face.
- **Rule:** recolour with a brightness ramp, not an overlay. Shading and eyes survive because dark stays dark and light stays light.

**4. Weak, Good, Perfect (row 10)**
- **What:** new `ThrowPose`: the arm cocks back and the ball in the hand grows with the charge, gold at Perfect. The ball size, trail, burst, hit-stop (0 / 0.05 / 0.11 s) and shake differ by quality, in the lane and on the Yeti.
- **Why:** all three landed with the same puff, and the body never moved.
- **Effect:** all three seen in play, with the ring slowed to 4-5 s so the test could hit each window. Perfect is clearly bigger. Weak and Good contacts are still close, because the coin burst covers both.
- **Why it was missed:** the landing code was never told the release quality.
- **Rule:** pass the quality all the way to the contact frame.

**Open:** "+$" covers the Yeti's chin on the win shot; on narrow windows the cash chip hides the thrower's wind-up; the Aurora finish is multicoloured but does not shift over time; pop-up words ("KAPOW!") do not appear in Studio captures although the labels exist, so check them on a device; Reduced Motion was coded but not tested.

## Cycle 7

### Modeler: animals that read on snow (critters_v4)

Self-checked only; an independent reviewer decides. Nothing here has been uploaded or seen in Roblox.

#### Play-distance test comes first
- **What:** `exports/critters_v4/readtest.py` renders each animal on snow, at dusk and in overbright light, from four sides, at 110 px (aimed) and 48 px (in a row). It measures the colour difference between coat and snow, how much of the side view is lost into the snow, and the visible eye area.
- **Why:** the comparison grade said our animals were white lumps with no face.
- **Effect:** it reproduced the complaint: in bright light the old fox had a colour difference of 0 and 88% of its side view was lost. Sheets: `media/models/critters_v4/readtest_before_sheet.png` and `readtest_after_sheet.png`.
- **Why it was missed:** models were approved at 512 px on a blue-grey floor. The snow thumbnail was 150 px in soft light and was never measured.
- **Rule:** run `readtest` before the first paint review and after every change. The bright row decides.

#### Arctic Fox recoloured; Bunny and Penguin adjusted
- **What:** the fox has a frost-blue coat, indigo points, a cream mask and larger eyes turned outward. Bunny has a deeper coat and Penguin a warmer, outlined belly; both have eyes turned further outward. Bone names and rest poses are identical to v3.
- **Why:** pale fur on pale ground, and eyes that faced forward only, so the side view had no face.
- **Effect:** side view lost in bright light: fox 88% to 12%, bunny 30% to 18%, penguin 14% to 12%. Visible eye area from the side: fox 107 to 167 px, bunny 107 to 134, penguin 82 to 109.
- **Why it was missed:** "arctic fox" was taken to mean white.
- **Rule:** no pale colour on the outline of a snow animal. Pale areas sit inside a darker border, including the bridge of the muzzle.

#### Owl, Seal, Reindeer and Lynx rebuilt with the rigged recipe
- **What:** furious short Owl (0.50 m), laughing low Seal (0.43 m), shy tall Reindeer (0.86 m), smug Lynx in a play-bow (0.56 m). 8,720 to 9,500 triangles and 7 to 16 bones.
- **Why:** the first three shared one height and one expression.
- **Effect:** four new heights, poses and moods. Painted eyelids (`lid` in `paint_eyes`) carry most of the mood.
- **Why it was missed:** the recipe had one eye painting for every species.
- **Rule:** choose height, pose, mood and one want-feature before modelling, and compare them with the animals already made.

#### Found only by the play-size sheet
- **What:** the seal's raised tail looked like ears from the front, the lynx's tail like a third ear, and pale muzzles vanished so the nose floated. All three were changed.
- **Why:** the game camera looks down slightly, so anything high at the back shows above the head.
- **Effect:** tails now sit below or behind the head, and muzzles have a coat-coloured bridge.
- **Why it was missed:** close-up front renders use a lower camera.
- **Rule:** check the front view from the game's camera height before painting.

#### Process
- **What:** one delivery round had to be repeated. Blender will not save over a file it has appended from, and new textures had landed on older meshes.
- **Why:** the test appends from the `.blend` files, and textures were stored outside them.
- **Effect:** textures are now packed into each `.blend`.
- **Why it was missed:** the test was first used only on v3 files.
- **Rule:** open `stage.blend` before building, and reopen it after `readtest`. Build at most two animals per call: three passed the 180 s limit, although Blender did finish.

**Open:** real game light is untested; headwear was not refitted to v4; Penguin's lit belly edge still clips to white in bright light; small neck creases show at extreme head turns.

### Modeler: one fox to set the style (critters_v5)
Score pending: an independent reviewer grades it. Sheets: `media/models/critters_v5/`. Rules: `exports/critters_v5/STYLE.md`.

#### Shape chosen before paint
- **What:** three untextured variants (plume tail, giant ears, snowball) compared as silhouettes. The plume tail won. The head is now 58% of the height to the crown, with no neck and stub legs.
- **Why:** the v4 review found small, realistic bodies where live pets are one bold shape.
- **Effect:** the tail, the fox's best feature, now shows from front, side and rear.
- **Why it was missed before:** v3 and v4 refined one body plan and never compared alternatives.
- **Rule:** compare three flat shapes first. Reject any that read as another animal.

#### Simple face, flat colours
- **What:** plain ink eyes with two highlights, a lopsided grin with one fang, and white, blue and pink with hard edges. Rings, irises, brows, blush and gradients are gone.
- **Why:** the shared painted eye and airbrushed edges were the clearest AI tells.
- **Effect:** in our own side-by-side the face still reads at 50 px. Eyes and mouth were enlarged after the first comparison.
- **Why it was missed before:** detail was judged in close-up, where more looked better.
- **Rule:** judge the face at 50 px beside live pets before adding anything.

#### White animal on white snow
- **What:** the blue hood now runs down behind the cheeks, and the coat is slightly icier.
- **Why:** in the first paint the cheeks and body vanished in bright light.
- **Effect:** side-view area close to the snow colour fell from 45% to 25% in normal light and from 58% to 48% in bright light. The face outline now holds; the body and lower tail still wash out in bright light.
- **Why it was missed before:** v3 was all pale and v4 solved it by dropping white. Neither tried a dark rim around a white face.
- **Rule:** give pale animals a dark rim behind the face, and dark feet.

#### Head and tail as separate shells
- **What:** head and tail are closed shells set into the body.
- **Why:** v3 and v4 creased at the neck.
- **Effect:** 45-degree head turns show no stretching.
- **Why it was missed before:** one continuous skin was treated as a quality goal.
- **Rule:** separate the parts that turn a lot; blend only legs into the body.

**Open:** not tested in Roblox light; v3 tail animations need re-authoring for the new rest pose; headwear not refitted.

### Modeler: fox v5b after the 64/100 review
v5 failed (pass is 70). v5b awaits re-review. Sheet: `media/models/critters_v5/05_v5_vs_v5b_bright_snow.png`.

#### Connected on bright snow
- **What:** blue now runs unbroken from crown to back to the tail's outer edge. Body, tail stem, chin and muzzle top are mid ice blue; white stays on the face and chest.
- **Why:** on bright snow the tail tip floated and the muzzle vanished.
- **Effect:** side-view area close to the snow colour fell from 48% to 25% in bright light and from 25% to 9% in normal light.
- **Why it was missed before:** v5's bright row showed it. I logged it as a worst case instead of a fail.
- **Rule:** a part that floats in any test row is a fail.

#### Fox, not husky
- **What:** wedge face, slimmer and longer muzzle, curved hairline, one thick tuft per cheek, white-blue nape points.
- **Why:** the cap, forehead point and blunt muzzle were husky markings.
- **Effect:** the side silhouette now has a clear fox snout.
- **Why it was missed before:** I checked "does it look good", not "which other animal has these marks".
- **Rule:** name the nearest wrong animal and remove its marks.

#### Chest tuft, joined tail, curls
- **What:** a three-point chest tuft, a tail fused into the rump and three tail curls.
- **Why:** the body was a bare tube, the tail root pinched and head-up opened a gap.
- **Effect:** the gap is covered at 22 degrees up and the root pinch is gone.
- **Why it was missed before:** head-up was not in the pose list. It is now.
- **Rule:** test each joint in both directions.

#### Scrambled texture in the delivered v5 GLB
- **What:** v5's `ArcticFox.glb` and `.blend` hold an old texture on newer geometry. A repaired copy is `ArcticFox_v5_texture_fixed.glb`.
- **Why:** a packed image keeps its old pixels after a rebuild, and the exporter used those.
- **Effect:** export now stops if the GLB's texture differs from the PNG. v5b matches exactly.
- **Why it was missed before:** renders used the live image, and the GLB check read only counts and names.
- **Rule:** check the exported file itself, including its texture.

#### Style guide split
- **What:** STYLE.md now has short shared rules plus a brief for each animal.
- **Why:** the first version described the fox as if it were the rules, and would have made one animal in costumes.
- **Effect:** each brief has its own body, palette, markings, expression and feature. None of the six is tested yet.
- **Why it was missed before:** it was written from a single example.
- **Rule:** a shared rule must make sense for a penguin as well as a fox.

**Open:** not tested in Roblox light; the white face still blends into bright snow between eye and cheek in side view; legs still bunch in very wide steps; tail animations and headwear need refitting.

## Cycle 8: gameplay, "Ride the throw"

#### Gate choice
- **What:** three gates with the prize critter, lift side and rock count. Click, tap, D-pad or walk in front to choose. Hitboxes are thin and fit the gate.
- **Why:** the first throw had no choice, and a click in the sky could change it.
- **Effect:** 12 of 12 mouse throws and 11 of 11 touch throws used the gold gate. Choosing by walking was changed twice and is NOT confirmed by a live test.
- **Why it was missed before:** only clicks on the gate itself were tested.
- **Rule:** test input on the target, beside it, behind it, and let go over something else.

#### Pack, buddy and real odds
- **What:** Light, Normal and Heavy steps that never swing back, three buddies from the first throw, and luck fixed when packing starts.
- **Why:** the player must control the prep and luck the result.
- **Effect:** 10,000 rolls at each of 8 luck levels were within 0.91 points of the displayed table.
- **Why it was missed before:** the greybox never compared the display with the server roll.
- **Rule:** the display and the roll call the same function, and a test rolls it.

#### Finish for every critter, best last
- **What:** every critter in the haul rolls a finish. Cash is credited after the last one opens.
- **Why:** luck touched one critter per run.
- **Effect:** no total leaks early. Finishes still explain only about 0.6-0.8 as much of the pay spread as haul size, so that target FAILS.
- **Why it was missed before:** nobody had measured skill against luck.
- **Rule:** split pay variance into skill and luck in the simulator before tuning.

#### Pens, buddy, sell and upgrades
- **What:** the best catch goes to a chosen pen, becomes a buddy or is sold. Upgrades change the next run.
- **Why:** cash had nothing to buy.
- **Effect:** first buy at 26-48 s in simulation. The longest wait between buys was over 4 minutes in 3 of 8 sessions, so that target is a partial FAIL. Progress is not saved.
- **Why it was missed before:** no economy simulation existed for Ride.
- **Rule:** simulate 25 minutes before calling an economy even.

#### Boost lost with the ball
- **What:** the next-throw luck boost comes back if the ball is lost.
- **Why:** it was used up without any roll.
- **Effect:** the server test confirms it returns after a loss and is used on a bank.
- **Why it was missed before:** boosts were only checked on runs that banked.
- **Rule:** test every paid effect on the failure path too.

#### Classic leaking into Ride
- **What:** Classic's blizzard, raid and screens stay hidden, and clicks no longer start Classic throws.
- **Why:** Classic listens to the raw mouse and turns its own screens back on.
- **Effect:** with a forced blizzard, no Classic screen showed and the one click tested sent 0 Classic throws. Ride, Classic, Roll and back worked once each.
- **Why it was missed before:** screens were hidden once and not watched.
- **Rule:** when hiding a system, stop its input as well as its display.

#### A black view that was not a bug
- **What:** late captures had no 3D world and key input failed.
- **Why:** the owner had minimised Studio and it ran at about 1 frame per second.
- **Effect:** server checks moved to a harness that runs the real server module with stand-in players (34 checks passed). Window checks stayed not run.
- **Why it was missed before:** I looked for a game fault before checking the window.
- **Rule:** check that Studio is visible before trusting a capture or a failed input.

## Cycle 8: Ride UI and paid items

Not playtested and not seen on screen: the owner's Roblox player was open and Studio was minimised the whole time. "Checked" below means the real RideServer, RideClient and shop code ran together in Edit mode with a stand-in player, stand-in remotes and a stand-in Marketplace, on a virtual clock.

#### Prep screen
- **What:** one title and one reason line, buddy or pack cards with the selected one lit, an odds strip that shows "20% > 27%" when a choice changes it, and THROW as the largest button. Yard labels stay off in the first lesson.
- **Why:** the choices were small text boxes among about 15 equal labels.
- **Effect:** checked at 1280x662, 844x332, 390x745 and 360x580 usable pixels: no overlaps left. Looks are unseen.
- **Why it was missed before:** the greybox put every fact on screen at once.
- **Rule:** per screen, name the one thing to press and measure that it is the largest.

#### Ride and payoff
- **What:** haul, multiplier and lift bar at the top. BANK and STAY OUT stand on the side you steer to, and the one your line leads to is lit. In the payoff, one row of five, prices in the snow at their feet, and the finish with its real chance at the top.
- **Why:** the choice was a two-line sentence, and prices covered the faces of the row behind.
- **Effect:** rides reached the choice, bank, loss and keep screens at three sizes without overlaps. Whether labels in the 3D world cover anything is unseen.
- **Why it was missed before:** only the HUD was checked, not labels against the models behind them.
- **Rule:** a label belongs under its subject when another subject can stand behind it.

#### Paid items and receipts
- **What:** RideShopConfig (all items, ids 0), RideShop (server), RideShopUI (rail, one offer, one panel with full odds). Receipt order: deliver, record, confirm. Unused paid boosts are saved, and an unfinished ride gives them back on leaving. Passes are re-applied from ownership.
- **Why:** there were no paid items, and Ride progress is not saved.
- **Effect:** checked: repeated receipt not doubled, store failure not confirmed, second luck and raid receipts wait, boosts return after leaving, restricted players get no luck items, id 0 sells nothing live. No real or Studio purchase prompt was tested.
- **Why it was missed before:** grants were tested alone, not with failures around them.
- **Rule:** test every receipt twice, with the store down, and with the player leaving mid-ride.

#### A throw nobody asked for
- **What:** holding a gate now packs only if that gate was already chosen, after 0.4 s instead of 0.25 s. Losing window focus cancels it, and throwing unlocks 0.6 s after a ride.
- **Why:** a click that only picked a gate threw a Light ball if it lasted over 0.25 s. At the 1 frame per second of a minimised Studio, any click could.
- **Effect:** a long press that only picks a gate no longer throws (checked). This is the likely cause of the logged throw, not a proven one.
- **Why it was missed before:** click tests were short and ran at full frame rate.
- **Rule:** one press does one thing. Picking and starting need separate presses.

### Coordinator: fresh new-player review (Cycle 8, v99)
- **What:** a reviewer with no project knowledge played first and read the rubric later. Overall 36 (Loop 40, Models 36, World 8 as placeholder, UI 44, Feel 32).
- **Why:** the user asked for a reviewer who plays as someone who just started and catches gameplay bugs.
- **Effect:** it reproduced the unasked throw two ways, found that steering is never taught, that the first four rides paid $0, and that a 129 Robux item didn't let the player keep the critter.
- **Why missed before:** the builders tested with scripts and already knew the controls. The server tests passed 34 of 34 while a first-time player earned nothing.
- **Rule:** a feature isn't done when its tests pass. Have someone new play it, and check the first reward arrives on the first or second try. For every paid item, follow it to the end: does the player still have what they paid for?

## Cycle 9

### Environment Modeler: ride kit v1

Seen only in Blender, not yet in Roblox or on a phone. Files: `exports/ride_kit_v1/` (start with `KIT_SPEC.md`), renders in `media/models/ride_kit_v1/`.

#### A kit to replace the flat blocks
- **What:** 22 pieces: gate, pen, upgrade stand, lift and landing pad, three rocks, log, three trees, lamp, hut, ridge, snow track, banks and yard floor. Painted textures are shared between related pieces.
- **Why:** the new-player review scored the world 8 out of 100 and said it did not read as snow.
- **Effect:** the four game-camera renders show a village yard, a snow canyon and a green lift visible from the yard. No reviewer has judged it yet.
- **Why missed before:** the loop was deliberately proven with placeholder blocks first.
- **Rule:** block out the scene from the real game cameras before modelling any piece.

#### Scene renders found what single-piece renders hid
- **What:** fixed holes in the yard floor, open bank ends, a lamp in front of a gate, rocks that seemed to hover, and sled lines that jumped where two track variants met.
- **Why:** each piece looked fine alone.
- **Effect:** none of these show in the final renders. Two pieces were added for it: the bank end and the yard floor.
- **Why missed before:** the piece list came from the brief, and nobody had checked how pieces meet.
- **Rule:** for every tiling piece, render A next to B, the first one and the last one.

#### State shown by a separate plain mesh
- **What:** gate lights, stand button and stand cloth are separate untextured white meshes.
- **Why:** Roblox ignores part colour on our textured meshes, so a painted gate could not light up.
- **Effect:** one colour change should switch a gate between chosen and not chosen. Shown in Blender, untested in Roblox.
- **Why missed before:** it was recorded in MODELS.md for the Yeti but never turned into a modelling rule.
- **Rule:** anything that changes colour in play gets its own untextured mesh.

#### Export check by picture
- **What:** every GLB was re-imported and rendered from the same camera as its source.
- **Why:** an earlier export was scrambled while its renders looked fine.
- **Effect:** all 22 match in size and triangles, with no visible pixel difference.
- **Why missed before:** earlier checks counted triangles and did not look at the texture.
- **Rule:** compare the re-imported file with the source as images before handing it over.

### Environment Modeler: ride kit v2 (after the independent review)

Blender only, not yet in Roblox. Files: `exports/ride_kit_v2/` (start with `KIT_SPEC.md`). Comparison: `media/models/ride_kit_v2/v1_v2_side_by_side.png`. v2 has not been reviewed yet.

#### The slope was a straight, even corridor
- **What:** an ice cave with glowing eyes on the left, a crashed gift sled on the right, four bank variants instead of two lookalikes, a cable with gondolas overhead, and trees in clumps.
- **Why:** the review scored the slope start 56, the lowest view, for even banks and tree rows.
- **Effect:** each of the four views now has a different landmark. Everything beside the slope measures at least 24 studs from the centre line.
- **Why missed before:** I checked that the lane read clearly, not whether there was anything to look at.
- **Rule:** every stretch of a ride needs one thing that appears nowhere else.

#### Copies that looked like copies
- **What:** three gate toppers on one frame, angled gates, and goods on each stand that show the upgrade it sells. Signs moved above the awnings.
- **Why:** three identical gates and four identical stands read as AI-made, and awnings shaded the signs.
- **Effect:** a stand can be told apart without reading its sign.
- **Why missed before:** I changed only the cloth colour and counted that as variety.
- **Rule:** vary the silhouette, not just the colour. Judge it in a row of copies.

#### Snow contact
- **What:** one unbroken drift follows the foot of each changed rock and the log, replacing loose mounds.
- **Why:** mounds placed beside a rock read as separate discs.
- **Effect:** no detached clumps on RockA, RockB or the log in close-ups.
- **Why missed before:** earlier checks viewed rocks on flat ground, not on the slope.
- **Rule:** build contact snow from the object's own outline, and check it on the real slope.

#### The snowball surface took three tries
- **What:** bold stripes looked like a marble and broken patches looked like a cow. The kept version is a soft cream and grey-blue swirl.
- **Why:** a plain white ball vanished into the slope.
- **Effect:** it stands off the snow in all three ride views. Whether the spin reads needs motion.
- **Why missed before:** v1 treated the ball as a stand-in, though it fills the middle of the screen all ride.
- **Rule:** the largest object on screen is never a placeholder.

#### Measuring the lane
- **What:** measured every side object against the lane edge. The cave stuck out 1.85 studs and was moved.
- **Why:** the render looked clear.
- **Effect:** the layout file and the renders now agree.
- **Why missed before:** I had judged clearance by eye.
- **Rule:** measure the steering path from the final layout before handing it over.

### Gameplay and UI: fixes from the new-player review

Frames: `games/snowball-for-yetis/media/cycle9/fix_*.jpg`. Economy run: `games/snowball-for-yetis/sims/ride_sim_cycle9.luau`.

#### A throw is one deliberate hold
- **What:** a press belongs to the screen, finger or key that started it. A hold under 0.35 s packs nothing. Sliding off the button, Q, Backspace or B cancels, and the screen says so. Buttons ignore the second click of a double click after a screen change.
- **Why:** PEN IT and THROW are the same button in the same place, and release always threw.
- **Effect:** the old build threw on a 50 ms tap and on a double click of PEN IT. The same steps now throw nothing. Slide-off works with mouse and with simulated touch.
- **Why it was missed before:** tests pressed each button once, on the right screen, for long enough.
- **Rule:** test every button with a double click, a tap, a slide-off, and a press held across a screen change.

#### Steering is taught until it is done
- **What:** A and D keys, or a thumb to drag, stay on screen until the player has steered both ways. The ball rolls slower until then. Only one message shows at a time.
- **Why:** nothing on the first ride said the ball could be steered.
- **Effect:** seen on desktop and in both phone orientations. The stick version has not been tested.
- **Why it was missed before:** the builders and the test bot already knew the controls.
- **Rule:** a control counts as taught when the player has used it, not when a text has been shown.

#### The first ride always pays
- **What:** on ride 1 the ball cannot break, no critters fall off, the lift is as wide as the slope, and $20 is added. Rides 2 to 4 have fewer rocks and a wide lift, but a broken ball loses the haul.
- **Why:** the reviewer earned $0 on four rides. With the old build I got $0, $0 and $4.
- **Effect:** no simulated first ride paid $0, including a player who never steers. First rides I played paid between $28 and $476, counting the critter offered to keep.
- **Why it was missed before:** the test bot steered well from the first second.
- **Rule:** every economy run includes a player who does nothing.

#### Shorter waits between upgrades
- **What:** lower prices (the first is $40), and a repeatable upgrade, TOP PRICES: +10% cash per level.
- **Why:** the first upgrade cost $120, and late players ran out of things to buy.
- **Effect:** 100 simulated 30-minute sessions per skill level, saved as place version 114. First purchase, median and worst: weak 36 and 92 s, mid 34 and 35 s, good 32 and 33 s. Longest wait in a session, median and worst: weak 160 and 228 s, mid 144 and 215 s, good 139 and 195 s. A player who never steers still waits up to 752 s. In my own play the first purchase came 38 s after joining.
- **Why it was missed before:** averages were reported, not the worst case.
- **Rule:** report the median and the worst gap for each skill level.

#### Paid items followed to the end
- **What:** the golden visitor never falls off and is offered first, followed by the best other catch. Raid dodges count as they happen, and winning pays cash plus x2 luck. Upgrades can be bought with Robux at three prices, and the levels are kept.
- **Why:** a caught visitor was turned into cash, and nobody had seen the raid prize.
- **Effect:** all items except Lucky Snowball and the large upgrade were delivered in Studio and checked in the server log. Tough Snowball, Extra Pen and Blizzard were bought through the shop panel, the rest through test triggers. The visitor was penned at $1.40/s with x2 Cash on. The raid paid $1,280 and x2 luck. The raid's x2 luck survived a lost ride. Lucky Snowball (x5), the large upgrade, real purchases and saving across servers are untested.
- **Why it was missed before:** tests stopped at "granted" and never checked what the player ended up with.
- **Rule:** a paid item passes only when the promised thing is seen in the player's hands.

#### Phones and covered text
- **What:** upright phones get their own camera and layout. Details for the chosen gate moved to one readable line. The shop tiles start below the last event line. Roblox's player list is hidden in Ride. The payout headline counts only cash received.
- **Why:** tiles covered gate names, messages piled up, and event text covered Passes.
- **Effect:** a full touch cycle upright on a simulated iPhone 13 had no overlaps, with three events running.
- **Why it was missed before:** screenshots leave out Roblox's own interface. The player list covering Passes showed up only by chance, while Studio was minimised.
- **Rule:** list Roblox's own interface (player list, chat, jump button) in every layout check.

#### Smaller fixes
- **What:** the YetiRig:107 error, three different critters on the gates, a visible buddy, a star on wanted critters beside the green or red ring, zone and lift signs apart, no walking after a ride until the key is let go, a SPACE label on HOP, and no reaction from upgrade pads that are still hidden.
- **Why:** review findings, plus three found while retesting.
- **Effect:** no script errors in a session of almost six minutes, or when the Yeti's wind-up was forced while he slept.
- **Why it was missed before:** the error came from Classic code running in the background of Ride.
- **Rule:** read the error log at the end of every play session, not only after a visible fault.

### Character Modeler: snow bunny and penguin chick (v5 family)

Files: `exports/critters_v5/SnowBunny_v5.glb` (9,140 triangles), `PenguinChick_v5.glb` (8,960), nine finish textures, `petlib6.py`. Pictures: `media/models/critters_v5/`. Not yet seen in the game or by an independent reviewer.

#### Two new animals in the fox's style
- **What:** a low bunny with one ear up and one folded, buck teeth and a lumpy snowball tail; an egg-shaped penguin with wide flippers, a raised beak and a crown tuft.
- **Why:** the old pair had ringed eyes, soft paint edges and small features, and did not match the new fox.
- **Effect:** in my own renders each outline reads as its animal in black at 60 px from the front, side and three-quarter view. Colours stay apart from snow, except the bunny's pale tail in the brightest side view.
- **Why it was missed before:** v4 shared one painted face and realistic proportions across all animals, and nobody compared them as a set.
- **Rule:** judge each animal in a line-up with the finished ones, in black first.

#### Thin parts disappear when turned
- **What:** ears were widened by about a quarter and thickened by about a third, and the folded ear now twists toward the front at its tip.
- **Why:** the first folded ear was a thin hook in three-quarter view.
- **Effect:** it reads as a broad ear from the front and three-quarter view. From straight behind at an angle it is still narrow.
- **Why it was missed before:** the shape was planned from the front only.
- **Rule:** check every flat part from four angles before painting.

#### White on cream vanished
- **What:** a dark open mouth behind the teeth, and a tan lower half on the tail.
- **Why:** white teeth on a cream muzzle could not be seen in the line-up.
- **Effect:** the teeth are clear in close views. At 60 px they still melt into the cream, and the dark mouth corners look like two small fangs. The tail is better, not solved.
- **Why it was missed before:** it looked fine in the first large render.
- **Rule:** small pale features need a dark shape directly behind them.

#### Finishes from roles
- **What:** Frosted, Golden and Aurora textures for all three animals, from the same paint code with other colours. The first Aurora repeated its stripes and looked like camouflage, so it became four wide bands.
- **Why:** the old finish textures do not fit the new UVs.
- **Effect:** all four looks can be told apart at 60 px in renders. The fox's repaint differs from its shipped texture by 0.0004, so its finishes fit.
- **Why it was missed before:** finishes were made per model afterwards, so every new model broke them.
- **Rule:** write paint by role (coat, light, deep, accent) so each new animal gets its finishes in the same step.

#### Blinking without scaling
- **What:** closed eyes wait inside the head on their own bones and slide out as the open eyes slide in.
- **Why:** the fox's eyes are fixed to the head, so it cannot blink or sleep.
- **Effect:** blink, wink and sleep work in Blender, including from the re-imported GLB. Untested in Roblox.
- **Why it was missed before:** the rig was planned for walking, not expressions.
- **Rule:** list the expressions an animal needs before rigging it.

### Character Modeler: v5b/v5d fixes and shared rare add-ons
Why: the isolated review scored fox 64, penguin 52, bunny 48. Rare versions read as recolours. Not yet reviewed again.

| What | Why | Effect | Why it was missed before | Rule for next time |
|---|---|---|---|---|
| Bunny: one round muzzle, two separate teeth in a dark mouth, oval bib under a coat-colour band, one round tail | Teeth read as a fang, bib as a smudge, tail as popcorn | At 60 px the teeth show as a pale pair and the tail shows from the side | Teeth were judged at render size | Model teeth as separate pieces on dark |
| Bunny: wider hip weights | Skin stretched in the run push | Maximum stretch 6.75 to 3.69. The test pose's lower-leg angle was also cut from 25 to 8 degrees, so weights are only part of this | The first pass accepted the number | Keep the test pose fixed when comparing |
| Penguin: separate head, closed scarf band, snowflake on the back of the head, three-point crest, fan tail | Back was an empty egg, body one piece | Head, back and tail each read at 60 px | Only the front had a design | Give every rear view one bold mark, clear of the tail |
| Fox: blue band under the chin, night-sky tail tip, blink bones | Cheeks and chest merged; nothing to show off | Outline unchanged, chin separates | White on white passed in close-up | Put a dark band between two white areas |
| Eight add-on GLBs and `rare_fitting.json` | Paint alone didn't feel rare | 376-816 triangles per finish; they follow the bones in one test pose | Finishes were planned as textures only | Rare means a new outline |
| Golden metal maps; Frosted changed from blue to mint | Gold was flat yellow; ice fox looked like the normal fox | Gold reflects; the two foxes no longer share a main colour | Finishes were compared side by side, not against the normal animal | Compare each finish with the normal version first |

Fixes after looking:
1. Aurora stars and zigzag burned to white on snow: glow cut from 1.6 to 0.55, stronger colours.
2. Golden set was 1,028 triangles: cut to 816.
3. The bunny's crown was lost between its ears: moved to the upright ear tip.
4. Antlers were a single line from the side: swept backward and thickened.
5. Zigzags lay where nobody could see them, one of them hanging off the fox's tail: turned to face backward.

Still visible: chin icicles on fox and bunny can look like drool; bunny medal sits half hidden; the fox's crown is partly lost between its ears in solid black; Aurora stars are small at 60 px. The penguin's UV layout has one overlapping texel.

Not checked: anything in Roblox (metal, glow and transparency on import), dusk light, full animation clips.

### Character Modeler: reindeer calf, snow owl and add-on corrections
Not yet reviewed by anyone else.

| What | Why | Effect | Why it was missed before | Rule for next time |
|---|---|---|---|---|
| Chin icicles removed from fox and bunny; fox gets a cluster on one cheek | They read as drool | Mouths are clean | The design said "under the chin" and I followed it after noticing the problem | Nothing hangs from a mouth |
| Fox crown on one ear; bunny medal in front of the chest; stars 1.4x bigger | Crown was lost between the ears, medal hidden, stars tiny | All three show at 60 px or in the family sheet | Fitted by position, not by outline | Check each add-on in solid black |
| Reindeer calf, 9,440 triangles: teal antlers in bloom, dark matte nose | New animal, must not read as Rudolph | Antlers and blossoms show front and back | New work | Name the one feature before modelling |
| Owl, 9,040 triangles: folded wings open to show giant golden eyes; second face on the back of the head | New animal, wings must open wide | 0.79 m span, no stretching in the wing poses | New work | Build the open pose as a calculated rotation, not by eye |

Fixes after looking:
1. Owl chest bars looked like a rib cage: changed to pale wavy lines.
2. The owl's first wings were too short when open: rebuilt along a backward diagonal.
3. A dark spot on the owl's back came from the tail paint reaching too high: limited by height.
4. The reindeer's blossoms only showed from the front: two added behind.
5. Aurora stars on the reindeer's blossoms were cluttered: moved to the antler tips.

Still visible: the reindeer looks smaller than the others because its antlers count toward the shared 0.56 m height; its foreleg creases against the chest ruff in the run pose; Aurora changes it least of the five in solid black; the Frosted penguin still has icicles under its beak; folded, the owl's wing eyes barely show.

Not checked: Roblox import, dusk light, full animation clips.

## Cycle 9 (simple build): words and choices removed
- **What:** rules (bigger ball always better, no buddy, no Wanted, auto hop/dash, auto-sorted haul, one event, one upgrade at a time), then home, ride and shop screens cut to a goal button, one HOLD button, a clover, a SHOP tile and short signs.
- **Why:** the owner said there were too many words and too many things to figure out. Words per screen (counter): home first screen about 85 to 9, holding about 87 to about 9, ride about 23 to 3, after-haul about 50 to 16.
- **Effect:** 3 rides with real keys, a 50 ms tap, a double click and a slide-off gave 1 throw (the asked one) and cancels only; shown and rolled odds match over 10,000 rolls with and without the lucky gate. Costs went x0.7 so the sim passes on median; the weak worst case (340 s longest gap) still fails the 240 s target.
- **Why it was missed before:** every new mechanic added a label, and nothing counted words.
- **Rule for next time:** keep the temporary word counter running during every UI change and hold each screen to its budget before adding a feature. Check arrow directions in a capture (the steering arrows shipped pointing the wrong way and were fixed late, not re-captured).

## Cycle 9 (finish pass, builder agent)

- Ball looked see-through. What: RideClient.makeBall now finds the kit mesh recursively (`FindFirstChildWhichIsA("MeshPart", true)`), then sets colour, outline, lumps, contact shadow. Why: the old non-recursive search returned nil, so the greybox sphere was used as "the snowball". Effect: solid white ball with blue outline and lumps seen in play. Why missed: earlier checks looked at kit pieces in isolation, never at which object the client actually drew. Rule: after wiring a kit piece, print the class and name of the object on screen and capture it in play.
- Arrow direction. What: kept A left, D right; lift edge arrow +180. Why: the arrow image points DOWN at rotation 0. Effect: seen correct. Why missed: I assumed "up". Rule: capture a new image asset at rotation 0 before rotating it.
- Powder patch invisible. What: SurfaceGui on a Transparency 1 part did not render; a Decal did. Rule: use Decals for flat ground pictures; check a high-contrast test colour first; white powder on white snow needs blue shading or the ball loses contrast.
- Sky: a grey band came from the gradient passing peach to blue and from Atmosphere Haze 1.2. What: lavender-white bridge stop, Haze 0. Rule: add a bridge stop between warm and cool, and check the horizon in four directions.
- Stalls pop, luck 2, bad-luck ease on two smashes: done in code, stalls and luck seen; streak ease not tested in play. Simulation (weak, 30 seeds): worst gap median 234 s, p90 275 s, max 293 s, so the tail is still over 240 s.

## Cycle 9 (finish pass 2 and v5 animals, Sonnet builder)

- **Luck, powder, ball, ease.** What: HUD number now prints the rolled luck (`mul` with up to 2 decimals); powder picture v3 (body #CFE0FF, hollows #9FBEF5, white tops) plus a 14/s white spray; ball outline #2F55A8, lumps #5F8FE0, shadow #3F5FA8 at 0.35; HOME sign raised above the lift roof. Why: plan 2. Effect: 10,000-roll clone test gave home 2, lucky gate 4, Forest lift 3 (max shown-vs-rolled gap 0.0027 / 0.0096 / 0.0090); ride 7 after two smashes was an ease ride on server and client, no desync. Why missed before: nobody rolled the HUD number against the server number; the lift sign hid behind its own roof. Rule: print the shown value beside the rolled value in a test, and check every sign from the camera, not from the part list.
- **v5 animals.** What: uploaded 13 models and 30 maps (ids in ANIMAL_IMPORT_PROGRESS.md), replaced Fox, Bunny, Penguin, Reindeer, Owl in Assets.Critters (Root, HitBox, 2.0 high, Reindeer 2.5 so its back matches the fox back), new `CritterModels.applyV5` (SurfaceAppearance) and add-ons riding Bone attachments from `CritterAddons`. Why: plan. Effect: all five x four versions seen at gate size in the yard, on the slope and in the haul; Frosted, Golden and Aurora read clearly. Why missed before: old finishes were tinted shells over one texture. Rule: never rename or scale a skinned mesh without checking bone positions; place add-ons from the bone-relative offset in the fitting file, not from the model origin.
- **Own slips.** I destroyed the old Penguin before it was backed up (rerunning a half-finished script); rebuilt the backup from its asset id (mesh only). Rule: make the backup in its own call and check it before the next call. The first import centred the mesh on the Root part; fixed by lifting it half its height.
- **Not proven.** Golden metalness and roughness have no visible effect in Studio captures (EnvironmentSpecularScale 0.2 or 1 looked identical, and Studio logged "Failed to upload TexturePack ... Referenced Asset 3 is NOT found"); Golden reads as bright glossy gold, not dark. Rule: check PBR in a published test place before promising metal.

## Cycle 9 (character Modeler: lynx, seal, walrus, narwhal, bear cub, golem)

Six of seven animals finished; the Frost Dragon is not started (usage limit). Not yet reviewed by anyone else.

| What | Why | Effect | Why it was missed before | Rule for next time |
|---|---|---|---|---|
| Every shape went through a black 60 px line-up with the finished animals before paint | Cheapest place to fix an animal | Lynx had rabbit ears and a dog's ruff; walrus moustache read as horns; golem stood on points. All fixed in clay | Earlier animals were mostly judged in colour | No paint until the black line-up names the animal |
| Seal mouth is sculpted in, not painted | Laugh is its feature | Chest then poked into the mouth in squash and sleep; chest made smaller | Only the rest pose was checked at first | A hollow needs checking in every pose that moves its neighbour |
| Polar bear wears a green jumper | A white bear vanishes on snow | Reads at 60 px and adds a colour no other animal has | The first brief used raspberry, close to the dragon's red | Check a new palette against the planned animals too |
| Golem carries a pine sapling, not the flower in my first brief | A golem with a flower belongs to other games and films | Own idea: a mountain that woke up | The brief was written before the originality check | Do the originality check on the brief |
| `Aurora_Tusk` add-on, 76 triangles | Animals with their own tusks, horns or flukes should not get antlers | Light grows from walrus tusks, narwhal flukes and golem back | Antlers were the only big Aurora shape | Extend the animal's own feature |
| `petlib8.py`: one call builds, checks, re-imports, fits and renders | Speed | Two or three builds per animal | Steps were run by hand | Keep one command per animal |

Mistake: a `sed` that updated the finished list also renamed three fitting keys. The family build failed on it and I repaired them. Rule: anchor edits to one line.

## Cycle 10
- **Animation builder, step 1 only (Sonnet).** What: new ReplicatedStorage.LoopProto.Motion (SheetText with the 74 sheets, Sheets parser, Species, Calm, Motion driver, TestRow with frozen-moment strips) and RideClient hooks (gate, pen, buddy, course and haul animals handed to Motion; old abs(sin) hops removed; Motion.step at the end of frame). Light values from fix 1 set. Why: every state needs motion, driven from the sheets, writing Bone.Transform on the client only. Effect: animals in the live yard have moving bones (7 of 20 bones off identity on each gate animal); fox HW 40 turns to its own left (media/cycle10/anim_01_*). Why missed before: nothing drove bones in Ride mode (rigs were static poses). Rule for next time: Studio MCP execute_luau has its own module instance, so rig lists cannot be read through require; check bone Transforms on the models instead. Editing scripts needs play stopped, so batch edits. The sheet file has 74 sheets, not 79. Steps 2 to 6 and fixes 2 to 7 not done: see ANIMATION_PROGRESS.md.

## Cycle 10, one hill run 1 (2026-12-16, v155)
- **What:** freeze after a haul fixed; one gate; every animal can be grabbed.
- **Why:** a haul with a shiny animal called a write that Studio refuses at run time (`SurfaceAppearance.ColorMap`). The error killed the line-up, so HOLD never returned.
- **Effect:** five rides in a row, HOLD back within 8 s each time, no errors of ours. First screen now has one button and one gate.
- **Why missed before:** the bug only appears with a rare finish, and tests mostly saw plain animals. The coordinator blamed the newest code (Motion); the log showed otherwise.
- **Rule:** test the rare path on purpose; anything hiding the main button gets a time limit; read the log before naming a cause.

## Cycle 10, one hill run 2 (2026-12-16, v160)
- **What:** the hill always ends at a lift across the whole width; a clear path exists on every hill (1,600 seeds, 0 failures); rarer animals stand beside danger; ball size changes grab and turning.
- **Why:** choosing when to go home and MISSED! confused new players; risk should be something they can see.
- **Effect:** the ride has one goal. A small and a big ball are plainly different.
- **Why faults were missed:** the builder checked its own steps, not the seconds between them. The launch camera flew through the gate's scarf and filled the screen with red; the lift's beam was repeated four times.
- **Rule:** watch the moments between states, especially camera moves. Repeating a kit piece repeats its lights and signs too.

## Cycle 10, one hill run 3 (2026-12-16, v168)
- **What:** one LONGER HILL upgrade; shown and rolled odds come from one function (largest gap 0.7 points over 10,000 rolls); prices down 30%, animals worth 25% more; Long Throw removed.
- **Why:** three upgrades were one idea; rarer animals had lowered income; the client showed the first zone's luck while the server paid the last zone's.
- **Effect:** first purchase median 23 s. Longest wait still 231 to 265 s (target 240).
- **Why faults were missed:** the builder couldn't play its own clip and reported a bank in "the right third". The clip showed the ball completely hidden. The deeper zones had never been ridden in full.
- **Rule:** the coordinator watches every clip. Ride every metre of a new track at both edges.

## Cycle 10, one hill run 4 (2026-12-16, v178)
- **What:** nothing stands between the camera and the ball on the whole hill; one lift beam; words beside the ball; test buttons Studio-only; MORE CASH x1.25 per level.
- **Why:** background mountains, not the snowbanks, stood across the longer track; they were placed for the old short hill.
- **Effect:** a full ride at both edges is clear. Longest wait 152 to 220 s, but the shop is empty after about 17 minutes.
- **Why missed before:** we only measured the longest wait. Fixing it alone made the game run out.
- **Rule:** measure both ends of the economy. After changing the playfield's size, recheck the background too.

## Cycle 10, zone art (2026-12-16, Blender only)
- **What:** Forest, Lake and Glacier each got their own ground, light, edges and landmark; one wide lift with one tower.
- **Why:** the main upgrade bought more of the same place.
- **Effect:** in renders each zone is recognisable at thumbnail size and shows the next. Not yet seen in the game's light.
- **Why missed before:** the zones were only ever built and judged one at a time, in the Meadow. Nobody put stills of all four side by side.
- **Rule:** compare all places in one sheet at thumbnail size. If two could be swapped without anyone noticing, one isn't finished.

## Lifecycle gap (2026-12-16, found by the user)
- **What:** no custom loading screen, no designed transitions, no plan for rejoining, interruptions or leaving.
- **Why it was missed:** each role owned a thing (models, screens, loop). Nobody owned the moments between things, and playtests always started inside Studio, after loading.
- **Fix:** `docs/system/LIFECYCLE.md` for any game, `LIFECYCLE_PLAN.md` for this one; UI owns it; audit line added.
- **Rule:** record from pressing Play, not from the first frame of play. Leave and rejoin in every review.

## Cycle 10, zones in the game (2026-12-16, v194)
- **What:** the Forest, Lake and Glacier ground, light, edges, landmarks and the wide lift went from Blender into the game.
- **Why:** the main upgrade has to take the player somewhere new.
- **Effect:** each area is clearly its own place in a real ride, and the next landmark shows ahead. **Missed:** triangles (212K to 308K against a target of 150K), a flat sky band in three zones, a launch puff covering half the screen, and the Forest's tree standing exactly behind the gate.
- **Why missed before:** the zones were judged in Blender's own sky with no gate, no puff and no other animals in front, and weight was counted per piece, not per view.
- **Rule:** a place isn't done in the modelling tool. Judge it through the game's camera, with the game's sky, effects and first-screen objects in view, and give every view a triangle budget before modelling.

## Animation plan trimmed (2026-12-16)
- **What:** sheets for choosing gates, red rings and lifts removed; all twelve animals now use bones; 14 build steps became four batches of three.
- **Why:** the design changed after the sheets were written, and an earlier 14-step brief used a whole run on one and a half steps.
- **Effect:** not built yet.
- **Rule:** when a design changes, trim the build plans the same day, before anyone builds from them.

## Cycle 10, one hill run 5A (2026-12-16, v200)
- **What:** animals past the gate, small launch puff, signs, empty platform gone, painted skies, HOME fills its sign.
- **Why:** the first screen gave no reason to press, and the launch hid the ball.
- **Effect:** the loop now reads in stills: hold, let go, ride, home, haul. **Still wrong:** yard camera so wide that the player is a speck; sky still beige; snowflake under the sign, not on it; haul small.
- **Why missed:** I painted the sky's colour from 14 degrees up, but the game camera sees only 0 to 15. The builder moved the camera sideways to pass one check and nobody measured how big the player was. The builder reported "yes" to words it had only partly met.
- **Rule:** preview a sky as the game camera sees it, not as a flat picture. Give the first screen sizes in percent (player, goal, reward) and measure them. The person who designed the step checks the pictures, never only the builder.

## Cycle 10, one hill runs 5B and 5C (2026-12-16, v204 and v212)
- **What:** yard camera moved in and measured, skies redrawn, snowflake on the sign, endless cash upgrade, haul seen at eye level, gate bulbs fixed, fewer triangles.
- **Why:** the player was a speck, the haul was seen from above, and average players ran out of things to buy after about 17 minutes.
- **Effect:** the first screen is the best picture of the game so far. Longest wait for an average player about 3 minutes over a simulated hour. Forest 309K to 229K triangles. **Not proven:** everything after v204 lacks final captures, because Studio was minimized.
- **Why missed before:** "fits on screen" was the only camera rule for the haul, so a view from above passed. The bulbs fell because the pieces were saved unanchored, which a still render never shows.
- **Rule:** collectibles are seen at their own eye level, faces first. Check after 10 s of physics that nothing has fallen. Before a capture run, check that the window really draws.

## Saving was missing (2026-12-16, v215)
- **What:** a builder's side remark showed that Ride keeps nothing but paid items between sessions. Saving moved ahead of the animations.
- **Why missed:** the game mode began as a throwaway prototype with "session only" written in its code, and it became the real game without anyone going back over what prototypes leave out. "Saving" sat as the seventh step of a later plan, and tests always started with a fresh profile.
- **Rule:** the day a prototype becomes the game, list what it skips (saving, joining late, leaving, errors, several players) and put those first in the queue.

## Cycle 10, one hill run 5E (2026-12-17, v223)
- **What:** saving (own module, store passed in, 23 mock tests), gate sign, sky back to blue at home, buddy hidden in the haul, one pen number at a time.
- **Why:** nothing earned was kept, and small leftovers made good screens look unfinished.
- **Effect:** a mock rejoin brings everything back; corrupt or locked records never get overwritten. Not yet tried on the live store. Still wrong: haul step, launch edge, one flash of Roblox's default sky.
- **Why missed before:** the sign was "fixed" twice without finding the cause: its plate sat inside the gate's body. The haul step was restyled three times instead of asking whether it was needed.
- **Rule:** after a second failed fix, find the cause before trying a third. When a prop keeps looking wrong, try the screen without it.

## Empty haul showed the old game (2026-12-17, v223)
- **What:** getting home with no animals pointed the camera at the first prototype's base, with "+$0". Found by the coordinator in the clip; being fixed.
- **Why missed:** every haul test used 1, 3 or 6 animals. Nobody tested none, and the builder said it had not watched its own clip.
- **Rule:** test each result at zero, one and the maximum. Watch the whole clip, not just the planned moments.

## Cycle 10, animation batch A (2026-12-17, v230)
- **What:** effects and camera helpers, snowball packing and rolling, animals noticing, scooped and riding; haul as one row.
- **Why:** the ride worked but nothing reacted to anything.
- **Effect:** the ball reads clearly and the haul row is clean. **Wrong:** new ground poked through the yard's deck, spray looked like popcorn, riders small.
- **Why missed:** the launch edge fix was checked only during the ride, never from the yard. The spray reused the snowball mesh because it was at hand.
- **Rule:** after adding or moving anything big, look at every screen that shares that space. Powder is soft sprites; solid lumps are only for breaking things.

## Cycle 10, animation batch B part 1 and 2 (2026-12-17, v237 and v246)
- **What:** Yeti dive with a landing ring, hit; smash with animals tumbling out; home with cheering; the player packs, throws, cheers and slumps.
- **Why:** the three moments that matter most (danger, loss, safety) were only words on the screen.
- **Effect:** danger can be read before it lands, and losing is funny. **Wrong:** the home camera swung past poles and got too close; near snow is pink with a hard line; near miss not seen yet.
- **Why missed:** the camera swing was designed on paper without the lift's posts. One edit had also deleted the line that advances the ride; it was found only because rides were played to the end.
- **Rule:** plan a camera move only after checking what stands along its path; prefer staying behind the player's object. After every edit to the main loop, play one ride to its natural end.

## Cycle 10, animation step B3 (2026-12-17, v252)
- **What:** the haul arrives as snow lumps, animals pop out one by one, the Frosted one freezes and shatters, coins fly to the counter, a tap skips. Home camera stays behind the ball. Pink snow gone.
- **Why:** the haul is the reward, and it was a row of animals that simply appeared.
- **Effect:** the strongest sequence in the game so far; a haul of five takes 3.9 s, as before. **Wrong:** rings become thick tubes near the camera, the Frosted star is cut off at the edge, the roof still covers the first moment of home.
- **Why missed before:** pink snow was blamed on tints for several runs; it was a warm top light that only flat ground faces, plus a lamp left on after its gate had faded.
- **Rule:** for a colour that differs between two surfaces, compare which way they face and list every light that reaches them. A single-step builder run finished in a third of the calls of a three-step run.

## The Yeti couldn't be dodged (2026-12-17, v257)
- **What:** he now commits to his dive 38 studs away instead of 26 (`R.DIVE_GAP`).
- **Why:** the warning lasted 0.36 to 0.48 s. With a 0.3 s human reaction, 0 to 10% of dodges worked.
- **Effect (simulated, 200 hills each):** with a 0.3 s reaction, 100% in Meadow and Forest; with the biggest ball in Lake and Glacier 37%, so ball size is a real gamble. The economy simulator hasn't been re-run with this change.
- **Why missed:** earlier checks used perfect steering with no reaction time. It came up only because a builder could not film a dodge; its own test was also wrong.
- **Rule:** test every dodge, catch and timing with a human delay of 0.2 and 0.3 s. Any warning must last at least 0.6 s from when it can be seen.

## Loading screen, and a first screen that slipped (2026-12-17, v260)
- **What:** own loading screen (snowball grows with real progress and picks up three animals) and a reusable snow wipe. The same stills showed that the gate animals have been tiny since v230.
- **Why:** the first seconds were Roblox's default screen.
- **Effect:** the game has a face before it starts. The first screen lost its reason to press; fix queued first.
- **Why missed:** "fit the three widest animals" was tested only with the widest ones, and later yard pictures were checked for the deck, not against the first-screen picture set as the bar.
- **Rule:** keep one approved picture per screen and compare every new capture of that screen with it, whatever the capture was for.

## Gate animals and the near miss (2026-12-17, v263 to v266)
- **What:** gate animals sized from their visible body; the near miss filmed for the first time; economy re-run.
- **Why:** every animal carries the same invisible hit box, so the old measurement shrank all of them. The near miss could not happen before the dodge fix.
- **Effect:** the first hill's animals fill the gate again. The dodge reads without sound. Average longest gap between purchases is 173 s, inside the target.
- **Still wrong:** see-through puffs close to the camera, and the snow pile isn't clearly on the Yeti's head.
- **Why missed:** the effect had been accepted from code without a picture.
- **Rule:** an effect nobody has seen in play counts as not built.

## Lucky hauls were cut short (2026-12-17, v271)
- **What:** rares before the best one now open 0.9 s apart instead of 1.6 s, the time limit follows the planned length, and the home building fades as one piece.
- **Why:** two of three ordinary rides with several rares hit the 8 s safety limit, so the best moment of the game was cut off. The roof rule looked for roof pieces, but the building is one mesh.
- **Effect:** real rides 6.2 and 6.3 s, five rares 7.4 s, no warnings. The fade itself hasn't been seen in a picture.
- **Why missed:** hauls were timed only with common animals, never with several rares. The limit printed a warning that nobody read.
- **Rule:** time every sequence with the luckiest result. A safety limit that fires in normal play is a bug.

## Welcome back (2026-12-17, v273)
- **What:** a returning player's pens pay for time away, shown as coins flying into the counter. No text, no panel.
- **Why:** coming back looked exactly like leaving; nothing said the pens had worked.
- **Effect:** unproven with a real returning join; the formula and a mock store passed.
- **Why missed before:** every test starts as a new player (FreshProfile).
- **Rule:** keep a mock returning profile that loads through the real join, so day two can be tested like day one.

## Never stuck at the gate, smaller puffs (2026-12-17, v276)
- **What:** the client asks again when offers or an answer go missing; ordinary snow puffs are small and short.
- **Why:** one lost message could leave HOLD dead for good. Big translucent puffs hid the ball.
- **Effect:** one dropped message recovered by itself in about 0.8 s. The ride view is clear.
- **Why missed:** every test had perfect messages. The builder then capped every burst in the game, including the smash and the rare stars; caught by reading the change.
- **Rule:** drop each server message once on purpose. When something is toned down, check it didn't also tone down the big moments.
