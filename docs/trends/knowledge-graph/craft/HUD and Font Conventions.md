---
type: craft
evergreen: true
tags: [craft, ui, hud, fonts, evergreen]
updated: 2026-12-18
---
# HUD and Font Conventions

> **In one line:** Front-page sims share one visual grammar: a currency pill and an objective along the top, a left-side stack of square icon buttons with red badges, nothing in the phone's thumb corners, and white or tier-coloured rounded text with a thick dark stroke and a drop shadow.

Evidence tags: **[DOC]** Roblox docs · **[LOCAL]** checked in the installed Roblox client · **[OBS]** seen in screenshots or fan-wiki styling · **[KG]** our own play notes · **[CONV]** convention, unverified.

## HUD layout pattern
- **Top:** currency pill(s) next to the Roblox buttons, a "next area"/progress bar or the **giant objective line** in the centre. (PS99 redesigned HUD [OBS]; Throw an Egg Into Space, Snipe For Animals [KG])
- **Left edge, vertically centred:** 3–5 square icon buttons with a label under the icon (Shop / Index / Rebirth …). Steal a Brainrot: Index, Rebirth, Shop [OBS]. PS99 uses a small 2-column grid top-left plus a labelled column on the right [OBS].
- **Red count badges** on buttons with something to claim [OBS PS99].
- **Big money number** with a dark outline. Steal a Brainrot puts it bottom-left on PC in huge green ("$638.53B") [OBS].
- **In-world billboards** carry the rest: name / rarity (coloured) / "$X/s" (yellow) stacked above each unit [OBS Steal a Brainrot]. See [[Diegetic UI]], [[Public Status Displays]].
- During reveals and cinematics, **hide the HUD except the objective** [KG Snipe For Animals].

## Safe areas (phone first)
- Put interactive UI in a ScreenGui with `ScreenInsets = CoreUISafeInsets`; use `None` only for decoration. [DOC](https://create.roblox.com/docs/reference/engine/enums/ScreenInsets.md)
- **Top bar = 58 px on desktop** (it was 36 px before the experience-controls redesign; reportedly 48 px on small phones, 0 on console). Read `GuiService.TopbarInset` or `GuiService:GetInsetArea()`, and wait for the change signal, because it can be 0 on the first frame. [DOC](https://create.roblox.com/docs/reference/engine/classes/GuiService) · [forum](https://devforum.roblox.com/t/studio-beta-for-experience-controls-available-now/2567355)
- **Jump button:** 70 px (small screens, min axis ≤ 500 px) or 120 px, at about 95 px from the right and 90 px from the bottom on phones. **Dynamic thumbstick zone: left 40 % × bottom 2/3.** [LOCAL] `PlayerModule/ControlModule/TouchJump.lua`, `DynamicThumbstick.lua`.
- Put your main action **next to the jump button**, at 80 % of its size, 20 px to its left. [DOC](https://create.roblox.com/docs/ui/cross-platform-design)
- Minimum ~48 px touch targets, minimum 14 px text on phone [CONV]. Scale the HUD with one `UIScale` from viewport height, boosted on small screens.

## ScreenGui layers
One `ScreenGui` per layer, all `ResetOnSpawn = false`, `ZIndexBehavior = Sibling`:
| Layer | `ScreenInsets` | `DisplayOrder` | Holds |
|---|---|---|---|
| HUD | `CoreUISafeInsets` | 10 | Buttons, counters, timers |
| Popups | `CoreUISafeInsets` | 20 | Shop, index, upgrade panels |
| Reveal | `DeviceSafeInsets` | 30 | Reveal card, stamps |
| FX | `None` | 40 | Flash, letterbox, vignette, rays; nothing you can press |
- Design in offset pixels at a 1920 x 1080 reference and scale the whole HUD with one `UIScale`: `s = viewportY / 1080`, times 1.45 when the shorter side is 500 px or less (the same small-screen rule as the jump button), clamped 0.45 to 1.4. That gives about 56 px buttons on a 844 x 390 phone.
- Strokes on panels: `StrokeSizingMode = ScaledSize` (thickness as a fraction of the shortest side, 0.04 on a 104 px button is about 4 px). On text keep `FixedSize` and multiply by the HUD scale in code. Keep under about 300 strokes on screen for low-end devices.
- Nothing interactive in the thumbstick zone (bottom-left 40% x lower two thirds) on phones, except a left button stack at vertical centre on the far left edge.

## Newer engine UI features worth using (checked 2026-12)
| Feature | Use |
|---|---|
| `UIShadow` (`Mode` Shape or Text, blur, spread, offset; full release 2026-11-05) | Text drop shadows and panel shadows without duplicate labels or 9-slice images. Offset 0, tier colour, blur about 12 px = a glow behind rare text |
| `UIGradient.Type` Linear, Radial, Conical, Elliptical with `TileMode` Repeat or Mirror (full release 2026-10-29) | Conical + Repeat = sunburst rays with no image; Radial = card glow and vignette. Watch for banding on dark gradients |
| Several border `UIStroke`s per object | A die-cut sticker outline: inner light stroke 3 px (`ZIndex` 2) plus outer dark stroke 5 px (`ZIndex` 1, `BorderOffset` 3 px). Only one text stroke |
| UI Styling (`StyleSheet`, tokens; full release 2026-01-20) | Rarity colours, fonts, stroke sizes and corner radii as tokens, so a re-skin is one sheet swap |
| Rounded clipping | Not shipped as stencils: clip shine sweeps with `CanvasGroup` + `UICorner` (text inside can blur) |

## Fonts
Built-in families present in the client [LOCAL]: FredokaOne, LuckiestGuy, Bangers, DenkOne (one weight each); **BuilderSans** (up to Extra Bold 800); **Montserrat** and **Nunito** (up to Black 900). [DOC: Enum.Font](https://create.roblox.com/docs/reference/engine/enums/Font)

| Role | Pick | Notes |
|---|---|---|
| Display (objective, stamps, buttons, currency) | **FredokaOne** | The genre's rounded default (community guides recommend it for sims [CONV]). |
| Short punch stamps | **LuckiestGuy** | ≤ 3 words, all caps. |
| Body, lists, odds | **BuilderSans Extra Bold** | Roblox's platform font; good digits at small sizes. Grow a Garden rows use a plain bold sans with a stroke [OBS]. |
| Avoid | **Gotham / GothamBlack, Arial** | Deprecated; remapped to Montserrat / Arimo. [forum](https://devforum.roblox.com/t/introducing-builder-font-deprecating-gotham-and-arial/2868222) |

**Update 2026-12-15 [OBS]**, matched against Roblox's own font files:
- **Fredoka One:** Snipe For Animals, Chop a Tree and Grow an Egg, Cast For Sea Monsters (HUD).
- **Montserrat Black:** Throw An Egg Into Space, Be a Sniper, Cast For Sea Monsters (reveal cards).
- Fredoka One is not an AI tell by itself. Using it for every size, in all caps, is. The font is a per-game style decision; pick a display font that fits the references and avoid the most-used defaults.

PS99 / Adopt Me exact fonts are **not documented publicly**, so treat any claim about them as unverified.

## "Sticker text" recipe
- White or tier-colour text; `UIStroke` `ApplyStrokeMode = Contextual`, `LineJoinMode = Round`, dark colour, **thickness ≈ 6–7 % of text size** (64 → 4, 26 → 2).
- **Drop shadow** = a native `UIShadow` with `Mode = Text` (fully released 2026-11-05, [forum](https://devforum.roblox.com/t/full-release-upgraded-uishadow-capabilities/4934553)), black, 45 % transparent, offset 4 px down at 1080p, blur 2 px. The old way (still the fallback) is a duplicate black label.
- **Strokes scale now:** `StrokeSizingMode = ScaledSize` (thickness = a fraction of the parent's shortest axis), and an object can have several border strokes ([forum](https://devforum.roblox.com/t/studio-beta-uistroke-improvements-scaling-offsets-and-more/3958036)).
- **Vertical `UIGradient`** on headings, currency and rarity words only; base `TextColor3` white so the gradient colours come through. [forum](https://devforum.roblox.com/t/creating-rainbow-text-with-gradient/710923)
- Money colours: prices in **lime**, rates "$X/s" in **yellow**, with a black outline [OBS Steal a Brainrot wiki CSS].
- Number format: 2 decimals on the main counter ("$638.53B"), 1 decimal or 3 significant figures on pops and billboards ("$1.7K", "$425M/s") [OBS]. Odds are never abbreviated ("1 in 2,500,000") → [[Rarity as Status]], [[Odds Display]].
```lua
local SUFFIX = {"", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc"}
local function abbreviate(n: number, decimals: number): string
	if n < 1000 then return tostring(math.floor(n)) end
	local i = math.min(math.floor(math.log10(n) / 3), #SUFFIX - 1)
	local v = n / 10 ^ (i * 3)
	local s = string.format("%." .. decimals .. "f", v):gsub("%.?0+$", "")
	return s .. SUFFIX[i + 1]
end
-- main counter: abbreviate(cash, 2)   pops and prices: abbreviate(gain, 1)
```
Brand the currency with its own icon; a bare "$" with no coin reads as unfinished.

## Panels and buttons
`Frame` + `UICorner` (≈ 18 px, or 0.15 scale for small squares) + a Border `UIStroke` (4 px, darker shade) + a vertical gradient + a white top highlight at 82 % transparency + an offset "lip" frame underneath for a pressable 3D key. 9-slice (`ScaleType.Slice`) only when you have drawn panel art. Grey out what you can't afford. [DOC](https://create.roblox.com/docs/en-us/production/game-design/ui-ux-design) Button motion: [[UI Juice and Timing]].

## Rarity colour conventions
- **PS99** (wiki styling): Basic grey · Rare green · Epic light blue · Legendary orange · Mythical red-pink · Exotic pink · Divine yellow · … Celestial pastel multi · Secret dark-to-pink multi; tiers carry star icons. [OBS](https://pet-simulator.fandom.com/wiki/Rarities_(Pet_Simulator_99))
- **Steal a Brainrot:** Common green · Rare cyan · Epic purple · Legendary yellow · Mythic red · **God = animated rainbow** · **Secret = animated black/white bands** · **OG = animated yellow/black bands**. [OBS](https://stealabrainrot.fandom.com/wiki/Rarities)
- Rule: **colour order varies between games, but the top tiers always move**, and the very top uses a *strange, high-contrast* animation rather than "more rainbow". Animate with a `UIGradient` `Offset` tween (-1,0) → (1,0), Linear, 1–3 s loops; shine sweeps with a 25° transparency band every ~2.5 s. [forum](https://devforum.roblox.com/t/4-uigradient-animations-including-rainbow/557922)
- Reveal treatments by tier → [[VFX Recipes]] (rays, sparkle, shake) and [[Layered RNG Reveal]].

## Built-in particle textures [LOCAL]
`rbxasset://textures/particles/` contains: `sparkles_main.dds`, `smoke_main.dds`, `fire_main.dds`, `fire_sparks_main.dds`, `explosion01_shockwave_main.dds`, `explosion01_smoke_main.dds`, `explosion01_core_main.dds`, `forcefield_glow_main.dds`, `forcefield_vortex_main.dds`, `SquareParticle.png` (+ `_color`/`_alpha` variants). Stable paths, though the images may change. [forum](https://devforum.roblox.com/t/the-smoke-texture-i-was-using-is-gone/45917)

## Front-page HUD teardown (2026-12-14)
Looked at real in-game screenshots, not UI kits. Sources: guide screenshots on allthings.how for Throw an Egg Into Space ([starter guide](https://allthings.how/throw-an-egg-into-space-starter-guide-roblox/)), Snipe For Animals ([luck and range guide](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/)) and Grow a Garden ([beginner guide](https://allthings.how/how-to-play-grow-a-garden-beginners/)), our own Throw an Egg capture, and the older PS99 and Steal a Brainrot images. Copies were kept in game one's folder (not in git). [OBS] unless marked.

| Game | Elements on screen (normal play) | Icon style | Panels | Font | Where things sit | "What next" |
|---|---|---|---|---|---|---|
| **Throw an Egg Into Space** | ~7: left rail (Shop, Index, Trade), currency stack (strength 80, $1.04M + "+$169K/s", 2x CASH toggle), TOSS button, event chip top-right, Pets button right | **Painted/rendered 3D objects** (gift box, blue book, green swap arrows, egg) that **overflow the tile edge**; tiles are a 2-tone square with a dark outline | Square tiles with a slight bevel, not flat rounded boxes; the TOSS button is a wide orange gradient pill with a **3D egg breaking out of its left end** and a key hint "E" chip | Chunky rounded display face, white with a black outline; label sits **on the bottom edge of the tile**, half overlapping it | Rail left-centre; currency **bottom-left**, each line led by a small 3D icon (bicep, cash stack); main action **bottom-centre**; top-centre kept free for a promo/reward chip | One big verb button ("TOSS!") is the next step. Floating white arrows in the world lead back to the pen. Red count badges ("!", "5") on rail tiles. |
| **Snipe For Animals** | ~6: Shop + Index rail, range ("808K x2") and cash ("2278") bottom-left, hotbar bottom-centre, LUCKY SNIPE event card top-right, "2X TRAIN" + weather timer bottom-right as a small line | Same rendered-object style (pink gift box, blue book, gold paw); currency lines use tiny 3D icons (crosshair, cash) | Event card is a dark rounded panel with a 3D clover overflowing it; little else is a panel | Same rounded heavy face; the weather timer is a **tiny one-line chip**, never a banner | Same corners as TEIS: rail left, numbers bottom-left, event top-right | Scope view replaces the HUD with a single centred **"SHOOT AN ANIMAL!"** and a world "MAX RANGE" marker. The luck roll is full-screen: 3 gold dice + "Luck x1", everything else hidden. |
| **Grow a Garden** | ~6: three top teleport tabs (SEEDS / GARDEN / SELL), Shop + Pass left buttons, money bottom-left ("20¢"), hotbar | Shop rows show **a painted seed-packet/crop render in a recessed slot**, never a flat circle | **Textured wood**: planked brown panel with a stud/nail border, recessed darker row cards, green title bar; top tabs are colour blocks (blue / wood / red) | Plain bold sans, white, black outline; prices lime green | Navigation tabs top-centre, currency bottom-left | A tutorial banner at the top names one step ("Talk to Sam!"); the NPC carries an E prompt |
| **Pet Simulator 99** (redesign) | Cut from ~15 to ~9: currency moved into one top bar next to "Next Area", right column of labelled tiles with red badges | Rendered 3D item icons (gift, rewards) | Rounded tiles with a coloured fill and outline | Rounded display | Top bar = progress + currencies; buttons collapsed to one right column | "Next Area" progress bar is the goal |
| **Steal a Brainrot** | ~5: Index / Rebirth / Shop rail, huge money bottom-left, hotbar | Painted icons in square tiles | Square tiles, dark outline | Huge green money number with a thick outline | Rail left-centre, money bottom-left | The in-world conveyor and base are the goal; the HUD says almost nothing |

**Reveal screens.** Throw an Egg and Snipe hide the whole HUD for the reveal: the pet stands big (about 40–50 % of screen height) in the world, name on top in two colours (rarity word coloured, "Diamond **Chimera**"), "1 in 8,802" under it, one info card top-right (egg + luck). Throw an Egg uses cinematic letterbox bars; that works for them because the bars are part of a full-screen takeover, not a card floating inside a framed box.

**What they all share (the pattern to copy, not the art).**
1. **5–7 elements in normal play.** Nothing in the top centre except a single goal/event chip.
2. **Icons are rendered objects with volume, light and an outline**, bigger than their tile so they break the frame. No emoji, no flat glyphs, no flat circles.
3. **Currency bottom-left (or top-left), led by a 3D icon**, rate "+$X/s" in a smaller second colour, only when non-zero.
4. **One dominant action button** with its own object icon and a key hint. Status ("range", "timer") is small text, never a button.
5. **Labels sit on the tile's bottom edge**, white, all caps, black outline.
6. **Panels have material**: wood planks, bevels, recessed slots. When they are plain, they are dark and simple, never "rounded box + 3 px stroke" everywhere.
7. **Next step = one verb** (TOSS!, SHOOT AN ANIMAL!, Talk to Sam!) plus a world pointer. Badges ("!", counts) on the button that needs a tap.
8. Timed events are a **small chip** (Snipe weather timer, TEIS event chip), not a banner.

Icon outline helper: `tools/images/sticker_outline.py`.

## Related
[[Craft Index]] · [[UI Juice and Timing]] · [[VFX Recipes]] · [[Art Direction for Viral Roblox Sims]] · [[Audio Sourcing and Mixing]] · [[Juice and Sensory Feedback]] · [[Diegetic UI]] · [[Flow and Low Cognitive Load]] · [[Next Trend in UI and Visuals]]
