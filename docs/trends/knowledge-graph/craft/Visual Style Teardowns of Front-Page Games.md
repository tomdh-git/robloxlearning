---
type: craft
evergreen: false
tags: [craft, art, ui, vfx, modeling, teardown, games]
updated: 2026-12-14
evidence: mixed (workspace play notes 2026-12-13/14, Roblox creator docs, public game pages/wikis; live web fetch was unavailable in this session so claims are marked observed vs inferred)
---
# Visual Style Teardowns of Front-Page Games

> **In one line:** Front-page Roblox games look "premium" because every visible choice is consistent: one shape language, one material story, one font/outline system, readable silhouettes, and feedback VFX that celebrate the player's action. The art is simple on purpose, not unfinished.

This note is a builder-facing teardown for Pet Simulator 99, Grow a Garden, Steal a Brainrot, Adopt Me, Blox Fruits, and Throw an Egg Into Space (the trending throw/collector pick). Evidence tags used in tables: **[OBS]** directly observable in-game/on public pages captured in this workspace; **[DOC]** stated by Roblox creator docs or official/public studio material; **[INF]** inferred from observation (use as a starting budget, verify in Studio/Blender).

## How to read this note

- "Premium" here means readable, coherent, and intentional at phone size. It does not mean high poly or realistic PBR.
- "AI-made" in player language usually means *incoherent*: mismatched materials, mushy silhouettes, generic fonts, over-detailed textures, and feedback that does not match the action.
- Polycount ranges are working budgets for mobile Roblox, not vendor specs. Confirm by importing the mesh and checking triangle count in Blender/Studio.

## 1. Pet Simulator 99 (BIG Games)

**Snapshot:** Long-running collector/hatch simulator (BIG Games / Preston). Core loop: hatch pets, equip/fuse, farm coins/diamonds, unlock zones. [OBS workspace refs: [[Character Modeling for Roblox Pets]], [[Next Trend in UI and Visuals]]]

| Aspect | Teardown |
|---|---|
| Art style (words) | "Digital toy box." Chunky, rounded, low-detail forms with smooth bevels and candy colors. Shapes read as plush vinyl toys, not animals. Worlds are clean themed dioramas (grass, desert, lava, candy) with big landmarks and glowing interactables. [OBS/INF] |
| Shape language | Primary shapes are rounded cubes, capsules, and squashed spheres. Hard edges are beveled; no spiky realism. Pets are near-symmetrical with one exaggerated identity feature (horn, wings, ears). |
| Proportions | Pet head is ~45-55% of body mass; limbs are stubby; feet are pills. Player avatar stays default Roblox-adjacent while pets carry the personality. |
| Outlines | Mostly silhouette/contrast-driven rather than drawn outlines. Rarity and value read through glow, scale ("Huge"), and color treatment, not black line art. UI uses thick dark strokes. |
| Shading/materials | Mostly `SmoothPlastic`/plastic look with bright flat colors; selective `Neon` for glow, enchants, coins, and Huge auras. Almost no rough PBR surfaces. [INF] |
| Texture approach | Predominantly flat color / vertex-color style with simple face decals or small baked details. Rarity variants are material/color swaps (normal, gold, rainbow, shiny) over the same base model. [OBS/INF] |
| Palette | High-saturation candy primaries (cyan, lime, pink, gold, purple) on clean light/dark value separation. Gold/rainbow reserved for value and rarity. UI uses strong tier colors with dark text strokes. |

**Pets/characters (model)**
- **Construction:** Simple part-merged meshes: head blob + body blob + 2-4 limbs + one signature prop. Eyes are graphic shapes (oval/dot) rather than realistic eyes. "Huge" pets reuse the same silhouette language at exaggerated scale. [OBS/INF]
- **Poly budget (working):** Common pets ~800-3,000 tris; featured/Huge pets ~3,000-10,000 tris depending on accessories; environment props kept low and instanced. Budget goes to silhouette and face readability, not surface detail. [INF]
- **Workflow:** Blender is the common workflow for this style (model low-poly -> clean normals -> export GLB/FBX -> import MeshPart). BIG Games is a studio pipeline (concept -> model -> variant materials -> icon render -> animation/VFX hookup), not one-off handmade placement. [INF]
- **Who:** Developed by BIG Games; founded/led by Preston (Preston Jacobs). Specific pet modeller credits are not consistently public per-asset; treat as BIG Games in-house art team unless a specific artist is credited. [OBS public credits/DOC studio credit]

**UI / VFX / premium read**
- **UI:** Dense but legible mobile HUD. Top currency pills (coins/diamonds), left-side icon stack, big inventory grid, large reward popups. Fonts are chunky rounded sans (FredokaOne/LuckiestGuy-style genre convention); white fill + thick dark outline + bright gradient button faces. Icons are glossy, high-contrast, and oversized. [OBS]
- **VFX:** Hatch beams, coin bursts, confetti, rainbow trails, floating number popups, Huge pet ground glow. Effects are short, bright, and centered on reward moments. [INF/OBS genre convention]
- **What makes it premium:** Ruthless consistency across thousands of pets; every rarity variant reads instantly; icons match models; animations are bouncy and timed to sound; no mixed art styles.
- **Why it works on 9-17:** Collecting is visual and social (show off Huge pets). Rarity is legible in one glance. Numbers go up constantly. The world feels safe, bright, and toy-like.

## 2. Grow a Garden (The Garden Game / community-facing dev: Jandel)

**Snapshot:** Cozy idle farming collector with mutations/weather events. Core loop: plant, wait, harvest, sell, chase mutated crops. [OBS workspace refs: [[Next Trend in UI and Visuals]], [[Live Events and Weather]]]

| Aspect | Teardown |
|---|---|
| Art style (words) | "Cozy toy farm." Soft, rounded, low-poly garden props with saturated natural colors. It looks like a printable board-game farm: friendly, calm, and readable. [OBS] |
| Shape language | Round fruits/veg, chunky plots, simple crates, signage, and blocky-but-soft trees. Forms are bulbous and friendly; almost no sharp danger shapes. |
| Proportions | Crops are oversized for readability (a tomato is a landmark). Player avatars are standard Roblox; the garden props carry the charm. |
| Outlines | Minimal 3D outline; readability comes from value contrast and scale. UI text uses dark strokes. Important interactables have bright highlights/glow. |
| Shading/materials | Mostly plastic/smooth plastic with matte-friendly colors. Some neon/glow for rare mutations, weather effects, or event items. Low specular, low texture noise. [INF] |
| Texture approach | Mostly flat colors with small surface details. Produce reads by silhouette + color first (red tomato, orange carrot), not by photoreal texture. [OBS/INF] |
| Palette | Dominant grass green + soil brown + sky blue, punctuated by saturated produce colors (red, yellow, purple). Rare mutation/event colors (gold, neon, icy, rainbow-like) are reserved for payoff. |

**Pets/characters (model)**
- **Construction:** Crops and pets are simple stylized meshes with exaggerated proportions and clear color blocking. Mutation variants reuse base meshes with color/material/particle changes. [INF]
- **Poly budget (working):** Small crops/props ~200-1,500 tris; larger plants/decor ~1,500-6,000 tris; characters/pets in the same low-poly toy range. Heavy instancing across plots keeps performance stable. [INF]
- **Workflow:** Likely Blender-based low-poly mesh workflow (standard for this style): blockout -> bevel/subdivide lightly -> color materials -> export GLB/FBX. Live-ops cadence favors reusable base models with variant skins/effects. [INF]
- **Who:** The experience is associated with the Garden Game team/community-facing developer Jandel; live updates have involved multiple collaborators. Public per-asset modeller credits are limited; avoid attributing individual models without a credited source. [OBS public attribution/DOC]

**UI / VFX / premium read**
- **UI:** Big shop/seed panels, clear price buttons, inventory and mutation indicators. Flat colorful panels with thick text, simple icons, and obvious buy/equip actions. The UI prioritizes "what can I plant/buy now?" over dense stats. [OBS]
- **VFX:** Growth sparkles, harvest pops, mutation glows, weather overlays (rain, snow, aurora-like event cues), floating currency/reward feedback. Event weather is a major visual signal. [OBS/INF]
- **What makes it premium:** The cozy tone is consistent. Mutations feel special because the base is calm and restrained. The garden is legible even when full of plants.
- **Why it works on 9-17:** Low stress, clear ownership ("my garden"), visible progress, social comparison by garden value, and event FOMO without complex controls.

## 3. Steal a Brainrot (DoBig Studios / SpyderSammy / BRAZILIAN SPYDER)

**Snapshot:** Meme-tycoon collector where "brainrot" characters generate money and can be stolen. Core loop: buy/steal, place in base, earn, defend, rebirth. [OBS workspace refs: [[Next Trend in UI and Visuals]], [[Meme Skin Recolor]]]

| Aspect | Teardown |
|---|---|
| Art style (words) | "Meme toy factory." Bright, chunky, slightly absurd 3D characters that look like collectible figurines of internet jokes. The world is simple so the characters and their nameplates pop. [OBS/INF] |
| Shape language | Blocky bodies, exaggerated heads/props, simple limbs, and bold silhouette gags (props, hats, animal parts). Readability beats anatomy. |
| Proportions | Chibi/cartoon proportions with oversized heads or signature props. The joke silhouette matters more than realistic scale. |
| Outlines | Strong value contrast and billboard/nameplate framing. Characters often sit on bases/pedestals that frame them like products. UI uses heavy black-outline text. [OBS] |
| Shading/materials | Mostly smooth plastic materials with selective neon/glow for rarity, income, or event variants. Not PBR-heavy. [INF] |
| Texture approach | Flat colors plus simple face/detail textures/decals where needed for meme identity. "Skin" variants are often recolors/material swaps over one base mesh. [OBS/INF, see [[Meme Skin Recolor]]] |
| Palette | Loud saturated primaries and warm base tones (red/orange/gold) against neutral base floors. Rarity tiers use loud color coding; top tiers use special treatments (rainbow/banded/glow). [OBS] |

**Pets/characters (model)**
- **Construction:** Character figurines built as simple mesh assemblies: body + head + a few prop meshes + name/money billboard. The base/pedestal is part of the product silhouette. [INF]
- **Poly budget (working):** Typical character ~1,000-6,000 tris; hero/event variants can go higher if they carry props/particles. Keep collision simple (box/capsule), not mesh-accurate. [INF]
- **Workflow:** Fast meme-to-model pipeline: pick a recognizable joke silhouette -> blocky model in Blender -> simple color/face pass -> rig/pose or idle animation -> rarity variant recolor. Speed and recognizability are the priorities. [INF]
- **Who:** Associated with DoBig Studios / SpyderSammy (BRAZILIAN SPYDER community identity). Public, per-asset modeller credits are not consistently exposed; credit the studio/team publicly and avoid guessing individual artists. [OBS public attribution]

**UI / VFX / premium read**
- **UI:** Big money counters, buy buttons, base income labels, and loud event/shop prompts. Text is chunky with hard outlines. Billboards above units act as in-world UI (name, income, rarity). [OBS]
- **VFX:** Cash popups, steal/hit feedback, rarity glow, event effects, spawn/purchase bursts. The key feedback is economic: when money changes, the screen and world react. [INF]
- **What makes it premium:** The meme is packaged as a clean collectible product. Consistent pedestals, labels, and rarity treatments make chaos feel curated.
- **Why it works on 9-17:** Instantly readable humor, social stealing drama, visible wealth, and collectible absurdity. Players understand the joke in one screenshot.

## 4. Adopt Me (Uplift Games)

**Snapshot:** Long-running pet care/roleplay/trading game (Uplift Games). Core loop: hatch/raise pets, decorate home, roleplay, trade. [OBS workspace refs: [[Character Modeling for Roblox Pets]], game note]

| Aspect | Teardown |
|---|---|
| Art style (words) | "Soft premium plush." Rounded, gentle, toy-like 3D with suburban storybook environments. Everything feels safe, polished, and touchable. [OBS] |
| Shape language | Big spheres/ovals, soft cylinders, rounded rectangles. Corners are padded; silhouettes are calm and friendly. |
| Proportions | Pets are extreme chibi: huge heads, big eyes, tiny bodies/limbs. Accessories are oversized so they read at a distance. [OBS] |
| Outlines | Rarely hard black line art in 3D; edges are softened by shape and lighting. UI uses friendly rounded strokes/shadows rather than harsh technical borders. |
| Shading/materials | Soft plastic/matte look, gentle specular, clean light response. Neon/Mega Neon parts are controlled accent glows, not full-body bloom spam. [OBS/INF] |
| Texture approach | Mostly smooth materials with hand-authored/baked details where needed (faces, patterns, accessory trims). Not photoreal PBR; detail is stylized and sparse. [OBS/INF] |
| Palette | Pastel-to-saturated friendly colors: mint, pink, sky blue, peach, warm yellow. Rarity/event colors are brighter but still "toy safe," not grimdark. |

**Pets/characters (model)**
- **Construction:** Pets use a clear body plan: head shell, eye planes/meshes, small muzzle, stub limbs, tail/ears, optional accessory set. Neon variants swap specific emissive regions. [OBS/INF]
- **Poly budget (working):** Pet bodies often land around ~2,000-8,000 tris; hero/event pets and accessories can go higher but stay silhouette-clean. Animation rigs are simple and expressive (idle bounce, sit, trick poses). [INF]
- **Workflow:** Professional Blender/Maya-style character pipeline is plausible for studio scale: concept art -> sculpt/blockout -> retopo -> UV/bake simple textures -> rig/animate -> import. Uplift has a full art team; assets are production-managed, not ad-hoc kitbashes. [INF]
- **Who:** Uplift Games (studio). Public-facing credits exist at studio level; specific modeller names vary by asset and are not reliably public in-game. Use "Uplift Games art team" unless a named portfolio credit is verified. [OBS/DOC]

**UI / VFX / premium read**
- **UI:** Rounded cards, big icons, friendly typography, soft gradients, clear task prompts. Inventory/trade UI is dense but polished and consistent. Buttons look tappable and safe. [OBS]
- **VFX:** Sparkles, hearts, hatch effects, potion glows, Neon emissive accents, gentle reward bursts. Effects support care/fantasy, not combat impact. [INF]
- **What makes it premium:** Animation polish, consistent scale language, soft lighting, and "no ugly parts." Even simple objects feel intentionally designed.
- **Why it works on 9-17:** Nurture fantasy, identity expression, social trading, cute collection, and a safe world that still has status rares.

## 5. Blox Fruits (Gamer Robot Inc)

**Snapshot:** Long-running anime-inspired action RPG (Gamer Robot Inc). Core loop: grind levels, unlock fruits/fighting styles, fight bosses/players, travel seas. [OBS workspace ref: game note]

| Aspect | Teardown |
|---|---|
| Art style (words) | "Anime adventure Roblox." More grounded than toy-sim games: larger terrain, readable combat arenas, and stylized but less cutesy props. The fantasy comes from powers/VFX, not from chibi proportions. [OBS/INF] |
| Shape language | Mix of blocky environment primitives and simplified character/weapon meshes. Islands use broad readable landmarks (towers, ships, arches). Combat shapes prioritize clear hit/read space. |
| Proportions | Characters closer to Roblox/avatar or stylized anime proportions than chibi pets. Fruits/props are oversized for pickup readability. |
| Outlines | Less "sticker UI" in-world; clarity comes from strong silhouettes, glowing effects, and UI contrast. Damage/combat readability relies on VFX color and animation. [INF] |
| Shading/materials | Practical mix: plastic/smooth plastic for environment, neon/emissive for powers, occasional metal/glass accents. Less uniform than toy sims because it is an older, larger live game. [OBS/INF] |
| Texture approach | Mixed: flat materials plus texture decals/meshes where needed (terrain, clothing, fruit icons, UI art). Not full realistic PBR; textures serve identity and faction/theme. [INF] |
| Palette | Natural environment bases (sea blue, sand, stone, jungle green) with high-energy ability colors (cyan, purple, red, yellow). UI uses dark panels + bright accents for legibility. |

**Pets/characters (model)**
- **Construction:** Player uses Roblox avatar systems plus game weapons/accessories/VFX. NPCs/enemies are stylized rigs with simple clothing/props. Fruits are iconic prop meshes with strong color/shape identity. [INF]
- **Poly budget (working):** Weapons/accessories ~500-5,000 tris; NPCs vary widely; environment meshes are modular and chunked for streaming/performance. Combat VFX must budget for many players in one server. [INF]
- **Workflow:** Mixed pipeline over long life: Roblox parts + MeshParts + imported assets; Blender/Maya-style mesh work is standard for custom weapons/props. Because the game is old and updated for years, asset consistency is "good enough and readable," not perfectly uniform. [INF]
- **Who:** Gamer Robot Inc (developer group/studio). Individual modeller credits are not consistently public; attribute to Gamer Robot Inc/team. [OBS public credit]

**UI / VFX / premium read**
- **UI:** RPG menus: stats, inventory, fruit/shop, quest, teleport. Dark translucent panels, bright button accents, icon+text labels. More information density than a one-button sim, but still mobile-tappable. [OBS/INF]
- **VFX:** The main "premium" signal is combat juice: slashes, auras, explosions, fruit abilities, hit flashes, cooldown feedback. Power fantasy is visual. [INF]
- **What makes it premium:** Scale, breadth, and combat feel. Abilities look powerful and distinct. The world supports mastery and long-term grinding.
- **Why it works on 9-17:** Anime power fantasy, clear progression (levels/mastery), social status (rare fruits), PvP/PvE identity, and big numbers/flashy moves.

## 6. Throw an Egg Into Space (trending throw/collector pick)

**Snapshot:** One-tap throw collector. Throw egg, watch distance/reveal, hatch pet, earn $/s, train strength. [OBS played note 2026-12-14]

| Aspect | Teardown |
|---|---|
| Art style (words) | "Bright toy launchpad." Blocky, cheerful, low-poly world with giant UI and carnival-reward energy. The visual goal is to make distance feel huge and the egg feel valuable. [OBS] |
| Shape language | Simple blocks, ramps, bars, eggs, and pet icons. The lane/path and throw arc are the main composition lines. |
| Proportions | Oversized egg, oversized buttons, oversized text. The player reads the objective from across the map. |
| Outlines | Thick black-outline text everywhere important ("THROW!", luck, size, pet name). This is classic sticker UI. [OBS] |
| Shading/materials | Simple plastic parts, bright sky/world colors, glow/rainbow accents on reward moments. No realistic texture work needed. [OBS/INF] |
| Texture approach | Mostly flat colors and simple icons/decals. The egg/pet identity is carried by shape, color, and UI card art. [OBS] |
| Palette | Saturated rainbow-reward palette (gold, rainbow, bright green/red/blue) over a clean blocky world. Rainbow is reserved for top excitement/trails/reward cues. [OBS] |

**Pets/characters (model)**
- **Construction:** Egg and pet models are simple collectible objects; the reveal card/UI carries much of the personality. Placed pets are readable props with clear size/rarity cues. [OBS/INF]
- **Poly budget (working):** Egg/pet props likely ~300-2,500 tris; training equipment and lane props are primitive/low-poly. Performance headroom goes to reveal VFX and many placed pets. [INF]
- **Workflow:** Fast Roblox-native pipeline: simple MeshParts/primitives in Blender or Studio, bright materials, icon/card art, scripted reveal sequence. This format is buildable by a small team if the feedback timing is polished. [INF]
- **Who:** Public creator credit not captured in the local played note beyond the game listing; verify the current creator name on the Roblox game page before publishing credits. [OBS limitation]

**UI / VFX / premium read**
- **UI:** One giant THROW button, timing meter, giant objective text, floor chevrons, reward card, pet placement prompt. One instruction at a time. [OBS]
- **VFX:** Impact burst, luck/size stamps, hatch pop, sparkles, rainbow/trail cues, badge toast, floating prompts. Audio/SFX are layered louder than music for reward moments. [OBS]
- **What makes it premium:** The reveal sequence is paced and layered. Every throw gets ceremony. The next action is always obvious.
- **Why it works on 9-17:** One-button mastery, immediate payoff, funny/hopeful anticipation, big visible distance numbers, and no reading burden.

## Cross-game comparison

| Game | Style family | Material story | Texture strategy | UI voice | VFX job |
|---|---|---|---|---|---|
| Pet Simulator 99 | Toy collectible | Smooth plastic + neon accents | Flat color/variant swaps | Dense, glossy, arcade-collector | Make hatches feel valuable |
| Grow a Garden | Cozy farm toy | Soft plastic/matte | Flat color + light detail | Friendly shop/garden panels | Make growth/mutations feel magical |
| Steal a Brainrot | Meme collectible tycoon | Plastic + glow + billboards | Flat color + meme decals/recolors | Loud money/readout UI | Make income/theft feel dramatic |
| Adopt Me | Soft plush roleplay | Matte/plush-like plastic, controlled neon | Smooth surfaces + sparse detail | Rounded, safe, premium-cute | Make care/trade/rarity feel special |
| Blox Fruits | Anime action RPG | Mixed practical + emissive powers | Mixed simple textures/decals | Dark RPG HUD | Make powers feel strong |
| Throw an Egg Into Space | Throw-and-reveal toy | Simple plastic + rainbow reward cues | Flat/icon-driven | Giant sticker prompts | Make every throw feel like an event |

## What all of them do that a programmer-built game doesn't

These are concrete, checkable rules. A build can pass/fail each one.

1. **One silhouette language per game.** Pick one shape family (plush blobs, blocky toys, anime props) and keep it everywhere. *Check:* put 10 assets in a row; no asset should look like it came from a different game.
2. **One material story.** Define 2-4 allowed materials/finishes (e.g., smooth plastic + neon accent + glass) and ban random PBR mixes. *Check:* a material audit shows no accidental metal/roughness noise on toy assets.
3. **Big readable proportions.** Heads, props, and interactables are oversized on purpose. *Check:* the main object is identifiable in a 128 px-wide screenshot.
4. **Reserved "special" colors.** Gold/rainbow/neon are rewards, not floor paint. *Check:* grayscale/value pass still shows the reward as the brightest/most contrasted thing.
5. **One UI type system.** One or two fonts, one outline rule, one button shape family, one tier-color system. *Check:* every major button shares corner radius, stroke weight, and text treatment.
6. **Text is a texture, not a label.** Big words have stroke, shadow/glow, and hierarchy. *Check:* objective text is readable on a phone at arm's length and against a bright background.
7. **Every action has a 3-part feedback packet.** Action -> anticipation -> payoff (visual + sound + UI). *Check:* record 10 seconds of play; no major action is silent or visually flat.
8. **The next goal is visible.** Distance, next zone, next egg, next crop, next fruit is seen before it is earned. *Check:* a new player can point to the next objective without opening a menu.
9. **The model, icon, and VFX agree.** The inventory icon looks like the in-world object; the rarity glow matches the UI tier. *Check:* show icon and model side-by-side; a player can match them instantly.
10. **Animation and timing are authored.** Buttons squash, pops overshoot, reveals pause, rewards land on a beat. *Check:* disable animation and the game feels worse; that proves the juice is doing work.
11. **Mobile-first contrast.** Important gameplay elements never share value/color with the background. *Check:* blur the screenshot to 25%; the objective, player, and reward still separate.
12. **No "default kit" smell.** Default fonts, mismatched free models, random particle textures, unchanged studs everywhere, and inconsistent scales are removed. *Check:* no two adjacent assets use visibly different texel density or scale logic.
13. **Variants reuse the base, not the idea.** Rarity/event versions are controlled swaps (color, material, accessory, glow) over a strong base silhouette. *Check:* a gold/rainbow variant is recognizable as the same item in silhouette alone.
14. **The world frames the action.** Lanes, plots, pedestals, shops, and arenas are composed to point at the core loop. *Check:* screenshot the hub; the eye path leads to the main action in under one second.

## Sources

Primary/official docs (Roblox):
- Roblox Creator Docs, Mesh modeling specifications: https://create.roblox.com/docs/art/modeling/specifications
- Roblox Creator Docs, SurfaceAppearance / PBR materials: https://create.roblox.com/docs/art/modeling/surface-appearance
- Roblox Creator Docs, Exporting avatar characters / general export guidance: https://create.roblox.com/docs/art/characters/creating/exporting-avatar-characters
- Roblox Creator Docs, Performance optimization for modeling: https://create.roblox.com/docs/performance-optimization/modeling

Public game pages (canonical IDs from workspace notes where available):
- Adopt Me! (Uplift Games): https://www.roblox.com/games/920587237
- Blox Fruits (Gamer Robot Inc): https://www.roblox.com/games/2753915549
- Pet Simulator 99 (BIG Games): https://www.roblox.com/games/8737899170
- Grow a Garden (The Garden Game): https://www.roblox.com/games/126884695634066
- Steal a Brainrot: https://www.roblox.com/games/109983668079237

Public reference wikis (community-maintained, useful for names/updates; verify before citing as primary fact):
- Adopt Me Wiki: https://adoptme.fandom.com/wiki/Adopt_Me!
- Blox Fruits Wiki: https://blox-fruits.fandom.com/wiki/Blox_Fruits
- Pet Simulator Wiki (PS99): https://pet-simulator.fandom.com/wiki/Pet_Simulator_99
- Grow a Garden Wiki: https://growagarden.fandom.com/wiki/Grow_a_Garden
- Steal a Brainrot Wiki: https://stealabrainrot.fandom.com/wiki/Steal_a_Brainrot

Local workspace evidence (observed):
- [[Throw an Egg Into Space]] (played note, 2026-12-14)
- [[Snipe For Animals]] (played note, 2026-12-13/14)
- [[Art Direction for Viral Roblox Sims]]
- [[Character Modeling for Roblox Pets]]
- [[HUD and Font Conventions]]
- [[Next Trend in UI and Visuals]]
- [[VFX Recipes]]

Research note: the user requested web search/fetch (DevForum, YouTube descriptions/transcripts, ArtStation/X, wikis). In this session `websearch` returned 402/429 errors and `execute` fetch was permission-denied, so this teardown is grounded in local workspace research plus canonical public URLs above. For a second pass, add direct DevForum postmortems, creator interviews, and named ArtStation portfolios for the specific modellers credited by each studio.

## Related
[[Craft Index]] · [[Art Direction for Viral Roblox Sims]] · [[Character Modeling for Roblox Pets]] · [[HUD and Font Conventions]] · [[UI Juice and Timing]] · [[VFX Recipes]] · [[Next Trend in UI and Visuals]] · [[Thumbnail Patterns]]

## 2026-12-14: frame-by-frame findings (Researcher, visual ref library)
Images were saved in a game's reference library (85 images, 8 topics, an INDEX.md each). These are observed from 1080p frames at exact timestamps, not from memory.
- **Snipe For Animals, first screen** (`world/snipe_first_screen_lane_hd.png`):
  - a canyon lane with *asymmetric* banks and tunnel mouths;
  - a floating "MAX RANGE" world marker;
  - 2 animals in the near-mid field, each with a yellow ▼ marker;
  - the goal "SHOOT AN ANIMAL!" at top centre.
  The first catch lands in about 15 s. Goal ladder: hunt first animal → buy training dummy → step on the circle → buy new gun.
- **Throw An Egg Into Space HUD** (`ui_hud/eggspace_hud_toss_button_hd.png`). There are about 12 HUD elements, yet it reads clean because everything hugs an edge.
  - The TOSS pill is about 26 % of screen width and 14 % of height; the egg icon breaks out of its left end.
  - A red square AUTO button sits beside it.
  - The left rail has Shop, Index and Trade, with badges.
  - The right edge has a Pets button and a "BLIZZARD mm:ss" event timer.
  - The top centre has a "NEW!" product card.
  - Pets follow the player with nameplates ("Epic Kirin $30.7K/s").
- **Reveal grammar in both throw/snipe games:** silhouette or plain model → a **"1 in N" number that climbs** while you watch → tier word escalates (LUCKY → SUPER LUCKY → ULTRA LUCKY) → ray colour follows the tier. Snipe uses the same pattern for size ("1 in 3 → 1 in 30, LARGE!"), with the model scaling up per step.
- **Store art pattern** (Snipe, Egg Space, Throw Food): one throw arc from avatar to target + one giant $/s number + a rarity word. A black "?" silhouette is used for mystery.
- **Winter worlds** (Adopt Me Christmas 2025, PS99 winter): cool white/blue ground with **dense warm accents** (red roofs, gold, string lights, lamp posts, candy-cane red/white) at varied heights. No two sides of a path match.
- **Menacing big-creature references** (Steal An Egg promo, Sonaria, Blox Fruits): menace = small head (18–22 % of height), shoulders about 2.2× the hips, horns, fangs, glowing eyes, chunky fur clumps. A plush round-headed version reads as a mascot.
