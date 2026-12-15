---
type: learnings
game: Snowball For Yetis
date: 2026-12-14
tags: [build-loop, playtest, juice, camera, onboarding]
---

# Snowball For Yetis: build loops

Each loop goes build → playtest in Studio (screen capture, video, scripted input) → critique → change. The media for each loop is in `games/snowball-for-yetis/media/iterations/loopN/`.

## Loop 0: the world (terrain and contrast)
- **v1, all white:** a snow map in pure white reads as nothing. There is no depth and no goal. The fix is temperature contrast: cool blue-white snow, warm wood, red and green Christmas accents.
- **v2, cotton-ball hills:** big terrain blobs swallowed the play space. The play space (the lane and the plots) has to be cleared *first*, with decoration only outside it. Check the result with `ReadVoxels`; the screenshots hid snow left in a band at x 50–70.
- **v3, corridor:** dark pine walls frame a bright lane. Glowing zone pillars and a landmark (the Yeti) at the far end give a goal you can see from the very first second. This is the "future self" frame the trending lane games use.

## Loop 1: core loop playtest
**What worked straight away**
- Tap → whoosh → arc → puff and shockwave → ice cube → +$ popup → orb flies to the shelf → $/s starts. The first catch pays on screen within 2 seconds.
- Endowed first catch (guaranteed BIG): the first reveal always shows a ×2 stamp, so the first roll feels lucky.
- The silhouette-first portrait (black, then colour on the name stamp) is a cheap trick borrowed from "who's that…" reveals. It adds one beat of suspense at zero cost.

**Problems found and fixes**
| Problem seen | Cause | Fix |
|---|---|---|
| Every object outlined red | A `Highlight` with `Adornee = nil` highlights its **Parent**, which was the whole workspace | Keep it in its own folder and toggle `Enabled` |
| Lane view low and blocked by the avatar | Default follow camera at head height | A lane camera: stepping onto the deck switches to a Scriptable camera 20 studs up and 22 back, with FOV 70→52 (zoom pulls the far zones in). Re-assert `CameraType` every frame, because the PlayerModule resets it |
| Reveal card showed only text | The reward was named, not shown | A ViewportFrame portrait of the critter, spinning |
| Critters too small at 100+ studs on a phone | Unit scale tuned for close-up | Lane scale 1.8 → 2.4 |
| Players spawned far from the action | Spawn at z −30 | Spawn at z −8. The first objective is "Walk up to the THROW DECK!" with an arrow beam |
| Saves fail in Studio | "Enable Studio Access to API Services" is off | The code already degrades gracefully. Switch it on in Game Settings → Security |

**Design rules confirmed**
1. **Gate the full reveal by value.** Commons get a popup and a coin sound. Only new, rare (1 in 25+), Huge/Colossal or Golden/Aurora catches get the cinematic. Otherwise reveals stall the throw rhythm, the same lesson as Throw an Egg's pacing, where every hatch is an event because hatches are rare.
2. **A designed first failure.** A throw at a critter past MAX RANGE visibly falls short with "OUT OF RANGE!", and the upgrade button pops. The player learns the progression rule from the world, not from a tutorial.
3. **One instruction at a time:** walk to the deck → tap a critter → catch more → buy a bigger snowball. Each step finishes in seconds.

## Pipeline lessons (craft)
- Assets come from Blender or Sculta only. Part-built models are placeholders (user rule, 2026-12-14). See [[Character Modeling for Roblox Pets]].
- Audio comes only from the free Creator Store. Preload it and check `TimeLength > 0`. See [[Audio Sourcing and Mixing]].
- Studio's `video_capture` + ffmpeg `fps=2,tile=6x2` makes a one-image contact sheet of a playtest. It is the cheapest way to review timing.

## Loop 2: real art, real audio, publish (03:50–04:40)
**Pipeline, end to end:** Blender/Sculta GLB → Open Cloud upload → insert → fix colours, orientation and scale → `ReplicatedStorage.Assets` → code clones from Assets, with part-built placeholders only as a fallback.
- **Colours arrive grey** in an Open Cloud GLB import. Read `baseColorFactor` from the GLB JSON and apply it per MeshPart (converted to sRGB).
- **Blender −Y "front" exports as glTF +Z.** The importer also applied a shared rotation of about −135°. Always check orientation with a screenshot from −Z, using an asymmetric feature such as eyes, a raised arm or sign text.
- **`Model:ScaleTo` is absolute.** Use `ScaleTo(GetScale() * k)`.
- **Inserted assets are packages.** Editing them triggers a "modifying packages" dialog. Clone the parts into plain Models.

**Read-at-distance rule:** 2-stud critters vanished at 100+ studs on a phone view. Lane targets need about 3.6× scale (≈7 studs). Trending lane games do the same, with targets much bigger than "realistic".

**Framing bug:** an invisible HitBox inside a ViewportFrame model inflated the bounding box, so the portrait was tiny. Strip non-visual parts before framing.

**Audio, measured instead of guessed:** loudness varies by more than 30 dB between Creator Store uploads, so each sound's `Volume` comes from an AudioAnalyzer measurement.
- Music is a 4-track rotation, switched 4 s early because some APM tracks end in silence.
- Long APM stings are faded out by code at about 2.8 s.
- The impact is two layers on the same frame: a soft snow hit plus a hard smack.

**Social layer added:** the Yeti Raid is a server-wide boss every 5 minutes. It ignores range, so a brand-new player contributes as much as a veteran. The first version placed the 85-stud Yeti so close that the lane camera ended up between its legs. Bosses must be framed from where the camera already is, so it now stands 190 studs out.

**UI/VFX spec adopted** (see `UI_VFX_SPEC.md` and [[Next Trend in UI and Visuals]]):
- A white hit-flash Highlight plus a random "BONK!/POW!/SPLAT!" stamp.
- A scrolling gradient on the reveal-card outline for Epic and above, and an aurora gradient for Mythic and Aurora finishes.

**Published** privately (File → Publish). The place name and description were set through the Open Cloud `PATCH /cloud/v2/universes/{u}/places/{p}`. Server size is 6, matching the 6 plots.

## Loop 3: structural review fixes
These are the fixes from `games/snowball-for-yetis/REVIEW_2026-12-14.md`. They were verified in a Studio playtest: 5 throws gave 5 catches and cash went from $0 to $135, a cooldown or a gone critter returns a miss with a reason, a throw from a plot is rejected as `deck`, the ShopStall prompt (key F) fires `openShop`, and the console showed no script errors.

**What was fixed**
| Area | Change |
|---|---|
| Data safety (CRIT) | `GetAsync` is retried 3 times. On failure the profile is marked `_noSave`, the server never writes it, and the player is told. `UpdateAsync` refuses to write when the stored `catches` is higher than ours. Loaded data is sanitized: `tier`, `slots`, `arm`, `cash` and the counters are clamped and NaN or inf values are rejected, and globes with unknown critters are dropped. `BindToClose` waits until the pending-save counter reaches 0 (25 s at most). `PlayerRemoving` skips the save when `BindToClose` already took the profile. |
| Join ordering | `CharacterAdded` is connected before the yielding load. If the player left during the load, the server creates nothing, so no plot leaks. The server now pushes the index and offline earnings itself, and "ready" still works. The client shows the welcome popup only once. |
| Economy | `CATCH_BONUS_SECONDS` 8 → 3. Selling a globe pays 30 s → 5 s of income (`SELL_SECONDS`). Shelf base 40 → 150. Ball costs are 0 / 75 / 15k / 600k / 20M / 800M. |
| Rebirth | `Action "rebirth"` needs tier 6. It resets cash, tier, globes and slots, keeps the index and arm training, and adds `rebirths += 1`. The multiplier is ×(1 + 0.5·rebirths), applied in `incomeOf` (and so in the shelf sign, offline earnings and the gift) and to the catch bonus. It shows as a REBIRTH card at the end of the shop ladder with a YES or NOT YET confirmation, a toast, and a `Rebirths` leaderstat. |
| Buried geometry | The deck, ThrowLine, plot floors, rugs, ExpandPads and SpawnLocation are visible now. |
| Lane camera | Trigger volume is `abs(X) < 31 and 6 < Z < THROW_Z + 4` (the deck footprint). |
| Critter leak | Despawn and respawn are scheduled before the flight yield. If the player left mid-flight, the handler returns. |
| Client freeze | Frozen critters save their colours and materials. A non-"gone" miss calls `unfreeze`, which restores them and destroys the `IceShell`. A miss that arrives before the ball lands cancels the freeze. Throws use weak tables. Toasts cover each reason ("Someone beat you to it!", deck, cooldown). |
| Anti-exploit | Throw and YetiHit share one cooldown: server `THROW_COOLDOWN*0.9`, client `THROW_COOLDOWN`. The thrower's HRP must be within 12 studs of the box \|x\|<40, −5<z<40. |
| Misc | The ExpandPad prompt is re-enabled from `slots < SHELF_MAX` and reset when its owner leaves. A player with no free plot is told "Server full of plots — you can still throw!". `hlFolder` is declared before `tryThrow`, so the hit-flash renders. BackWall is 160 tall. The ShopStall prompt uses F. Onboarding after the first upgrade adds "Check your Snow Globe shelf!" with a beam to the player's Shelf, an expand-pad step when they can afford it, and a rebirth hint at tier 6. |

**Design lessons**
1. **A failed read must never become a write.** The dangerous default is "load failed → use defaults → autosave". Treat "could not read" as its own state (`_noSave`) and guard every write with a monotonic field such as `catches`. A sanitize pass on load keeps one corrupt field from bricking every remote call. Next step: a session lock (ProfileStore pattern).
2. **Simulate the economy before tuning it by feel.** A Monte Carlo run showed the whole ladder done in about 1 minute, because each zone pays about 10× more while costs grow at the same ratio, and a full shelf paid *more* per catch (the sell bonus) than an empty slot. Selling must pay less than keeping. A post-ladder goal such as rebirth has to exist before launch, or session two has nothing to do.
3. **Check buried geometry by voxels, not by screenshot.** Smooth terrain renders a *full* voxel's surface half a voxel above its top face. The 0..4 layer here was already Air, and the snow at y=2 came from the full −4..0 layer. `FillBlock(Air)` above the parts changed nothing. What fixed it was lowering that layer's occupancy to 0.55 under each footprint with `ReadVoxels`/`WriteVoxels`, which puts the surface at about y 0.2. Edit-mode `workspace:Raycast` against terrain still reported 2.0 afterwards, so verify with a screen capture.
4. **Camera triggers are volumes, not planes.** A Z-only trigger hijacked the camera at two plots and the shop front. Always bound a camera-mode trigger in X and Z to the real footprint of the area it serves.
5. **Optimistic client effects need a rollback path.** Any local effect applied before the server confirms (freeze, hit flash) must be reversible on a miss, and a miss can arrive before the effect does.

## Loop 4: premium UI polish

What was added (all in `StarterPlayerScripts.GameClient`, no new assets):
- **3D lip on every button** (THROW, upgrade, shop, gift, index, rebirth/close) and the cash pill, made with a `UIShadow` in `Shape` mode with zero blur and a 5 px down offset, coloured as the button colour x0.55. Pressing squashes 0.88, then 1.08 (Back Out), then 1, and the lip shrinks to 2 px while held. Why: the button now reads as a physical key you can press. The tactile press is the single biggest "cheap vs premium" signal in the reference games.
- **Text depth:** a `UIShadow` in `Text` mode (3 px, near-black) on the cash, THROW and upgrade titles. If `UIShadow` ever fails to create, it falls back to a duplicated dark label. The API was verified in Studio (`Enum.ApplyShadowMode` = Shape, Text). Why: the stroke plus a drop shadow gives the "sticker" text weight and keeps it readable over snow.
- **Coins fly to the cash pill** on each catch: 5–8 gold coins (count grows with the log of the payout) burst 40–80 px out, then tween to the pill, staggered 0.04 s apart. Each arrival plays a Coin tick with rising pitch and pops the pill, with a bigger pop on the last coin. Why: the reward travels to where it is stored, so the player sees the money arrive instead of a number changing.
- **Shine sweep** (a `UIGradient` transparency band whose Offset goes −1 to 1 every 1.8 s) on the upgrade button only while it is affordable or Rebirth is ready. The lip colour also follows the afford state. Why: it is a quiet "you can buy this now" cue that never shows when the player can't buy.
- **Tap-to-shake globes:** a raycast against `workspace.Globes`, filtered to globes whose `Owner` is you. The tapped globe wobbles (decaying angle and hop over 0.6 s), plays Tink at a random pitch and bursts 20 snow particles. Why: the shelf becomes a toy you can touch, which gives the idle half of the loop its own small fidget reward (the ASMR object).
- **Aurora card:** Mythic and Aurora reveals get a dark aurora card gradient (teal to blue to violet to pink over navy) whose Offset and Rotation drift slowly. This adds to the stroke rotation that already existed. Why: the top tier gets its own look, which is the "frosted candy with aurora rares" identity.

Notes: UIShadow worked under a gradient-filled button with Sibling ZIndex. The lip renders behind the face. Keep shadow count low for budget phones; a "Lite UI" toggle is still to do. The playtest showed no client errors.
