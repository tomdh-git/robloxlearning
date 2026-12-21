---
type: craft
evergreen: false
tags: [craft, ui, vfx, trends, proposal]
updated: 2026-12-14
evidence: Roblox Home page (2026-12-14), public screenshots of PS99 / Steal a Brainrot / Grow a Garden, fan-wiki styling, our played notes (2026-12-13/14), DevForum release posts (2025-12 → 2026-11)
---
# Next Trend in UI and Visuals

> **In one line:** The front page all looks alike: flat sticker text, a black outline, rainbow for "rare", blocky worlds and "???" thumbnails. Roblox has just shipped (Oct–Nov 2026) native soft shadows, glows, radial and conical gradients, scalable multi-strokes and style tokens, and almost no hit game is built with them yet. The opening is a **soft-3D, material-themed UI** that keeps the genre's thick outline (so it still reads on a phone) but adds depth, light and weather.

Evidence tags: **[OBS]** seen in screenshots or on the Home page · **[KG]** our play notes · **[DOC]** Roblox release posts or docs · **[CONV]** my judgement, unverified. Screenshots were saved in a game's reference library at the time.

## What is saturated now (with evidence)
| Pattern | Where we saw it | Why it's saturated |
|---|---|---|
| **Sticker text**: FredokaOne-style rounded face, white, black outline, flat colour fills | Steal a Brainrot money "$638.53B" and billboards [OBS]; Grow a Garden shop (plain bold sans + black stroke) [OBS]; PS99 HUD [OBS]; Throw an Egg / Snipe objectives [KG] | It is the genre's default; it no longer signals "new". See [[HUD and Font Conventions]]. |
| **Rainbow = rarest** | Steal a Brainrot "Brainrot God" animated rainbow [OBS wiki CSS]; Throw an Egg Into Space's rainbow-swirl egg icon and rainbow trail on the Home page today [OBS + KG]; PS99 "Rainbow" pet variants [OBS] | Every game's top tier and every distance trail is rainbow. Steal a Brainrot already moved *above* rainbow to strange black/white and yellow/black bands (Secret, OG) [OBS], a sign that rainbow has worn out. |
| **"???" mystery + gold-outlined chunky title** thumbnails | Home page 2026-12-14: Throw an Egg Into Space "???" with a rainbow egg on black; "CHRISTMAS UPDATE" event card with a "??" mystery box [OBS] | Curiosity-gap thumbnails are everywhere this month → [[Thumbnail Patterns]], [[Curiosity Gap]]. |
| **Left icon stack + red badges + top currency pill** | PS99, Steal a Brainrot [OBS] | Good usability, zero distinction. Keep it (players expect it), but don't expect it to stand out. |
| **Flat wood / plank panels** | Grow a Garden and its many copies [OBS] ("GaG-style" UI packs are sold on itch.io and BuiltByBit) | Copied so widely that it now reads as "a GaG clone". |
| **Blocky stud worlds, saturated palettes** | Snipe For Animals, Throw an Egg Into Space [KG] → [[Art Direction for Viral Roblox Sims]] | Cheap and readable. The world style is fine; the *UI layer* is where there's room. |

## What is under-used
1. **The new native UI rendering features.** All live as of 2026-12 [DOC]:
   - `UIShadow`: soft drop shadows, **text shadows** (`Mode = Text`), coloured/gradient shadows, inset shadows. Full release 2026-11-05. https://devforum.roblox.com/t/full-release-upgraded-uishadow-capabilities/4934553
   - `UIGradient.Type` **Radial / Conical / Elliptical**, `TileMode` Repeat/Mirror, linear-space blending. Full release 2026-10-29. https://devforum.roblox.com/t/full-release-upgraded-ui-gradients/4846594
   - **Multiple border UIStrokes**, `ScaledSize` strokes, inner/centre/outer positions. Live 2025-12-04. https://devforum.roblox.com/t/studio-beta-uistroke-improvements-scaling-offsets-and-more/3958036
   - **UI Styling** (StyleSheets + tokens + Style Editor). Full release 2026-01-20. https://devforum.roblox.com/t/full-release-ui-styling-is-officially-released/4275082

   The front-page sims we looked at predate these, so they fake depth with images or duplicate labels or don't have it at all. Roblox itself says creators asked for native drop shadows "for over ten years" (https://create.roblox.com/docs/learn/more/rounded-corners). **A game built on them now looks a generation newer, for free.** [CONV]
2. **Diegetic, in-world UI as the main HUD.** Build an AI's OS-style screens and RIGSTOCK website, Snipe For Animals' floating MAX RANGE marker, Steal a Brainrot's per-unit billboards [KG + OBS]. Few games go all in. → [[Diegetic UI]], [[Public Status Displays]]
3. **Material and weather in the UI.** Panels are flat colour or wood. Almost nobody frosts, wets, glows or cracks their UI to match the world's state (blizzard, night, event). [CONV: none seen in our sample]
4. **Top-tier treatments that aren't rainbow.** Only Steal a Brainrot's band patterns hint at it [OBS].
5. **Theme-swappable UI.** Seasonal updates re-skin the world and thumbnail, but the HUD stays the same. Style tokens make a full UI re-skin a single data change. [CONV]

## Proposals (buildable, phone-safe)
Each keeps the genre's non-negotiables: **thick dark outline on text, ≥ 48 px targets, one objective line, saturated tier colours**. Freshness comes from light, depth and material, not from thin "clean" minimalism, which reads badly on a phone.

### 1. "Soft-3D candy" UI: native depth without losing the outline ★ top pick
- **Look:** chunky FredokaOne text with a *die-cut* double outline (inner white 3 px + outer dark 5 px), a soft coloured glow behind important text, panels that look like glossy candy or frosted glass with real soft shadows, and a radial highlight instead of a flat fill.
- **Build:** text gets `UIStroke` (contextual, dark) + `UIShadow` `Mode = Text` (tier colour, Offset 0, BlurRadius ~10 px, Transparency 0.3) for the glow, and a second `UIShadow` (black, Offset 0/4, blur 2) for the drop. Panels get 2 border `UIStroke`s (white inner, dark outer, `ScaledSize`) + `UIShadow` (Shape, blur 16, Offset 0/8, 0.6) + a `UIGradient` `Type = Radial` (light centre-top → tier colour) + an inset `UIShadow` for a pressed state. Everything is defined as **StyleSheet tokens** (`--tier-epic`, `--stroke-outer`, `--radius-l`).
- **Why it reads on a phone:** the outer dark stroke and big type stay; depth only adds contrast between layers.
- **Risk:** the APIs are weeks old; there is a reported UIShadow layering bug and a dark-gradient banding bug [DOC]. Many shadows may cost frames on low-end phones (keep < 300 strokes, test shadows on a budget Android). Mitigation: a "Lite UI" token sheet that disables shadows, chosen automatically on small/low-end devices.

### 2. A signature non-rainbow top tier (illustration: an aurora)
- **Look:** the top tier is a slow, deep aurora (teal → blue → violet → pink) drifting over a dark, starry card, with a conical shimmer, instead of a fast rainbow. Thumbnails use the aurora too, so the game's top-tier colour becomes its brand.
- **Build:** `UIGradient` Linear aurora keypoints with a 3–4 s Offset scroll; a second gradient `Type = Conical`, `TileMode = Repeat` slowly rotating for rays; a `UIShadow` glow in the tier colour; a dark navy card with 20–30 tiny twinkling `sparkles_main.dds`-style stars. In the world: a `Beam` ribbon in the tier colour over the landmark during a server event.
- **Risk:** rainbow is instantly understood as "rarest". Always pair the aurora with the **odds text** ("1 in 250,000") and the biggest stamp, so meaning never depends on colour alone. → [[Rarity as Status]], [[Odds Display]]

### 3. Weather-reactive UI (the HUD lives in the same world)
- **Look:** when a weather event starts, the HUD panels take on its look from the edges (illustration: frost as a white radial vignette on each panel, the currency pill's highlight turning icy, a few UI particles settling on button tops); at night, panels get a warm lamplight glow. Readability is untouched because text and outlines never change.
- **Build:** one StyleSheet per state (`Day`, `<Event>`, `Night`) swapped through a `StyleLink`/`StyleDerive`; an edge overlay = `UIGradient` `Type = Radial`, `Transparency` 1 at the centre → 0.35 at the edge, white, on a child frame; tween its `Offset`/`Scale` in over 2 s. UI particles = 6–10 small `ImageLabel`s with pooled tweens.
- **Risk:** visual noise during gameplay. Limit to the panel edges, cap at 2 s transitions, and have a setting to turn it off. Live-event hook → [[Live Events and Weather]].

### 4. Diegetic-first HUD
- **Look:** the screen HUD shrinks to cash + objective + left stack. Everything else is in the world: price signs on upgrade stations, a giant range marker in the world, billboards with "$X/s" over each player's collection, a neighbour's best-item billboard, a countdown on a giant clock in the hub.
- **Build:** `SurfaceGui` (`SizingMode = PixelsPerStud`, ~50 PPS) and `BillboardGui` (scale-sized, `MaxDistance` 120) using the *same* tokens and fonts as the screen UI so it reads as one system; `ProximityPrompt` for purchases.
- **Risk:** small world text is unreadable on a phone at distance. Minimum 1.2-stud letters for anything you must read from 30 studs; test in the Device Emulator. Players still expect a Shop button, so keep it. → [[Diegetic UI]]

### 5. Tactile phone feedback (haptics + squash)
- **Look/feel:** each hit gives a short vibration, a reveal gives a rising 3-pulse pattern synced to the 3 pips, and buttons squash.
- **Build:** `HapticService` (check `IsVibrationSupported` / `IsMotorSupported` and `SetMotor`) on touch devices, gated by a setting; same timeline table as the audio. **Check current HapticService guidance with `get_best_practices` first. Unverified:** I haven't confirmed how widely phones support it, or how many top games use it.
- **Risk:** device support varies; overuse annoys. Keep pulses at or under ~60 ms, and only on hits and rare reveals.

## Recommendation
Lead with **Proposal 1 (soft-3D candy UI)** plus **Proposal 2 (Aurora top tier)** as one visual identity: "frosted candy with aurora rares". It is cheap (no art assets, only engine features and tokens), it is phone-readable because the outline stays, it differs immediately from the flat sticker-and-rainbow look of the current front page, and it **first-mover-adopts features that the whole platform will copy within months**. Add Proposal 3 during Blizzard events once the base is stable.

## How to check this note is still true
- Re-scan the Home page and the top 10 of Top Trending: count how many HUDs show soft shadows or glows, or radial/conical gradients. If more than ~3 of the top 10 do, the window has closed: move on to Proposals 3–4.
- Watch DevForum release notes for stencil clipping (still unreleased) and UIShadow bug fixes.

## Related
[[Craft Index]] · [[HUD and Font Conventions]] · [[UI Juice and Timing]] · [[VFX Recipes]] · [[Art Direction for Viral Roblox Sims]] · [[Thumbnail Patterns]] · [[Clones Lose Twists Win]] · [[Trend Lifecycle]] · [[Snapshot 2026-12-13]]
