---
type: craft
evergreen: true
tags: [craft, vfx, evergreen]
---
# VFX Recipes

> **In one line:** Most "viral sim" effects are a handful of ParticleEmitters, Beams, Trails and tweens with sensible values. Fire bursts with `Emit(n)`, and scale the effect up with rarity.

Values below are **starting points**. Tune them by eye in Studio, at phone size.

## Core rules
- **Bursts, not streams.** Keep emitters `Enabled = false` (or `Rate = 0`) and call `emitter:Emit(n)` on the event. Constant `Rate` emitters cost frames all the time.
- **Reuse emitters.** Keep one effect Attachment per effect type, move it to the hit point and `Emit`. Don't clone new emitters per hit.
- **Mobile budget:** about 20–40 particles per burst, and under ~200 alive on screen. Short `Lifetime` (0.3–1 s). Avoid huge transparent particles filling the screen (overdraw is the real cost).
- **Escalate with rarity** (see table at the end). Common results get a small pop; rare ones get rays, confetti, shake and sound together.

## Recipes

### Puff burst (impact on the ground)
`ParticleEmitter` on an Attachment at the hit point. Texture: soft round puff.
- `Emit(20)` · `Lifetime` 0.4–0.8 · `Speed` 8–14 · `SpreadAngle` (180, 180) · `Drag` 6 (fast out, then hangs) · `Acceleration` (0, −8, 0)
- `Size` NumberSequence: 0 → 1.2 at 0.15 → 2 at 1 · `Transparency`: 0.1 → 0.3 at 0.6 → 1 at 1
- Colour: the ground's own material, a little darker underneath (on a pale ground: white with a faint blue, 0.9, 0.95, 1). `LightEmission` 0 so it reads on a bright ground.

### Shards
Second emitter fired with the puff. Texture: a sharp shard in the material's colour.
- `Emit(8)` · `Speed` 18–28 · `SpreadAngle` (60, 60) upwards · `Acceleration` (0, −40, 0) so they fall · `Lifetime` 0.5–0.9
- `Size` 0.4 → 0.2 · `RotSpeed` −360…360 · `LightEmission` 0.4 for a glint.

### Sparkle / confetti for rarity
- **Sparkle:** star texture, `Emit(15–40)`, `Speed` 4–8, `LightEmission` 1, `Size` 0 → 0.6 → 0 (twinkle), colour = rarity colour.
- **Confetti:** square texture, `Emit(40)` from above the card or character, `Speed` 15–25 upward, `Acceleration` (0, −30, 0), `Drag` 2, `RotSpeed` ±300, `ColorSequence` of 3–4 saturated colours. For UI cards, fake it with a few dozen small `Frame`s tweened along random arcs.

### God rays behind a card or pet
- **2D (cheapest, most common):** an `ImageLabel` with a ray texture behind the card, `ZIndex` below it, rotating slowly (360° per ~8 s via `RenderStepped` or a looping tween), tinted rarity colour, `ImageTransparency` 0.3. Two layers rotating opposite ways look richer.
- **3D:** a `Beam` from the ground to above the pet with a soft gradient texture, `LightEmission` 1, `FaceCamera` true, `Width0` 4, `Width1` 8, `TextureSpeed` 0.5.

### Trails on projectiles
`Trail` with Attachment0/Attachment1 a stud apart on the projectile.
- `Lifetime` 0.3–0.6 · `WidthScale` NumberSequence 1 → 0 · `Transparency` 0 → 1 · `LightEmission` 0.5–1 · `MinLength` 0.1
- A rainbow `ColorSequence` is the signature of "distance" games (the [[Throw an Egg Into Space]] thumbnail sells its rainbow trail).

### Screen shake
Offset the camera after the default camera runs, decaying over ~0.25 s.
```lua
local function shake(strength, duration) -- e.g. 0.6, 0.25
	local t0 = os.clock()
	RunService:BindToRenderStep("Shake", Enum.RenderPriority.Camera.Value + 1, function()
		local k = 1 - (os.clock() - t0) / duration
		if k <= 0 then RunService:UnbindFromRenderStep("Shake") return end
		local a = strength * k * k
		camera.CFrame *= CFrame.new((math.random() - 0.5) * a, (math.random() - 0.5) * a, 0)
	end)
end
```
Small values (0.2–0.6 studs) for hits, bigger only for jackpots. Offer a "reduce shake" setting.

### Hit-stop and flash
- **Hit-stop:** freeze the hit object's animation/tween and delay the follow-up by 50–80 ms. The tiny pause makes impacts feel heavy.
- **Flash:** a full-screen white `Frame` at `BackgroundTransparency` 0.6 → 1 over 0.15 s, or a `ColorCorrectionEffect` `Brightness` 0.3 → 0 tween. Flash the hit part with a `Highlight` (white `FillColor`, `FillTransparency` 0 → 1 over 0.2 s).

### Material change (turn something to glass, stone, gold)
Over ~0.3 s: lerp each part's `Color` about 70% toward the new material's colour (`color:Lerp(target, 0.7)`), switch `Material` at the midpoint, and **scale pop** the model 1 → 1.15 → 1 (`Model:ScaleTo`). Fire shards + a short "crack" sound at the same time. A painted `TextureID` ignores `Color`: swap the texture instead.

### Number pop-ups (+$9, +60 XP)
`BillboardGui` (`AlwaysOnTop`, `Size` in scale so it shrinks with distance) at the hit point with a `TextLabel`. Tween up 2–3 studs (`StudsOffset`) and fade `TextTransparency` 0 → 1 over 0.6–0.8 s, ease Quad Out. Start at scale 1.3 and settle to 1 in 0.1 s. Use the readability rules from [[UI Juice and Timing]] (white, thick dark `UIStroke`). Pool and reuse labels.

### Shockwave ring
**Prototype only:** a flat `Cylinder` part reads as a programmer effect (an AI tell in a strict review). For anything shipped, use a modelled ring MeshPart with a gradient or soft-edge texture (see below) or a ring decal. The motion: an anchored, non-collide ring lying flat at the impact (a Cylinder's axis is its X axis, so rotate it 90° on Z to lie flat). Tween `Size` from (0.2, 2, 2) to (0.2, 20, 20) and `Transparency` 0.3 → 1 over 0.35 s, Quad Out, then destroy or return to pool. `Material` Neon in the rarity colour for rare hits.

### Letterbox bars for cinematic reveals
Two black `Frame`s at the top and bottom of a ScreenGui. Tween height 0 → ~12 % of the screen over 0.3 s when the reveal starts, back to 0 at the end. Hide the normal HUD while they are shown, but keep the one objective line. Combine with a `Scriptable` camera move ([[Cinematic Moments]]).

## Escalate juice with rarity
| Tier | Sound | Particles | Screen | UI |
|---|---|---|---|---|
| Common | single chime | small sparkle (10) | none | small card |
| Rare | 2-layer hit, pitch up | sparkle (25) + ring | light shake | rays behind card |
| Epic | rising sequence | confetti + ring + rays | shake + flash | letterbox, bigger stamp |
| Legendary+ | rising sequence + pad, music ducked | everything, coloured | shake + flash + hit-stop | letterbox, server-wide toast |

## How front-page VFX are authored (researched 2026-12-14)
> Why this section exists: effects get reviewed at 2/10 when every emitter used the stock `sparkles_main.dds`/`smoke_main.dds`, the ring and orb were Part primitives, and hits had no hit-stop. The recipes above give *values*; this section is about *authoring* — what front-page games ship that a programmer default does not.

**The one big rule: never ship the stock textures.** Players recognise `sparkles_main` and `smoke_main` instantly. Front-page effects are mostly the same few instance types (ParticleEmitter, Beam, Trail, textured MeshPart planes) with **custom, shaped, stylised textures**. A DevForum newcomer looking at a popular combat game described its effects as mostly "short lifetime particle emitters with big size and some beams" with the right textures ([How Can I Start With VFX](https://devforum.roblox.com/t/2658727)). The texture does most of the work.

### Flipbook textures (current API, checked against docs 2026-12-14)
- `ParticleEmitter.FlipbookLayout`: `None`, `Grid2x2`, `Grid4x4`, `Grid8x8`, or **`Custom`**, which uses `FlipbookSizeX`/`FlipbookSizeY` (1–64 each). Custom layouts shipped in October 2025. Since then, non-square and non-power-of-two sheets work (for example 512×256 as a 4×4) ([Custom flipbook layouts](https://devforum.roblox.com/t/client-beta-optimize-your-particle-animations-with-custom-flipbook-layouts/4005128); [ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)).
- `FlipbookMode`:
  - `OneShot` plays once over the particle's `Lifetime` and ignores the framerate. Use it for poofs and bursts.
  - `Loop` and `PingPong` use `FlipbookFramerate` (a NumberRange, max 30 fps).
  - `Random` crossfades between frames in random order. Use it for twinkling stars.
- `FlipbookStartRandom = true` with `FlipbookFramerate = 0` makes each particle a **random static frame**. That turns one sheet of 4–16 different chunk or star shapes into variety with no animation. Use it for debris chips.
- `FlipbookBlendFrames` turns the frame crossfade on or off. Leave it on for smoke and turn it off for crisp cartoon frames.
- **Leave transparent padding around every frame.** Mip filtering bleeds neighbouring frames otherwise ([Particle emitters guide](https://create.roblox.com/docs/effects/particle-emitters)).
- **Memory:** flipbooks are switched off automatically on low-memory phones. Reuse a few sheets everywhere, and use 512² or 1024² sheets for 4×4, not 2048 ([Particle emitters guide](https://create.roblox.com/docs/effects/particle-emitters)).

### Shaped textures
- **Stars or sparkles:** a 4-point star with long, thin, slightly curved arms and a hot white core fading to a coloured edge. Authored white or near-white, then tinted by `Color` per rarity.
- **Debris chips:** chunky, flat-shaded polygons with a light top face, a darker side and a dark outline. Put 4–16 shapes on one sheet and pick with StartRandom. Add `RotSpeed` and `Rotation` ranges so no two look the same.
- **Rings:** a soft-edged annulus with a bright inner rim fading outward. Lay it flat on a **textured plane** (a Decal on an invisible flat part, or a Blender plane mesh), or use it as a `ParticleEmitter` with `Orientation = VelocityPerpendicular` and `Speed` ≈ 0 so it lies flat.
- **Cartoon read:** 2–3 flat tones plus a highlight, a saturated hue shift in the shadows (blue or purple on a pale ground), and hard edges with soft falloff only at the very rim. Not photo smoke.

### Mesh shockwaves and textured planes
- The usual workflow: model a ring, cylinder or swirl in Blender, UV it so a gradient texture runs along it, export it (.obj, .fbx or .glb), import it as a MeshPart, and drive `Size`, `Transparency` and `CFrame` with tweens ([VFX Tutorial](https://devforum.roblox.com/t/vfx-tutorial-roblox/872437)). Modifier stacks (Mask, Smooth, Simple Deform 360°) break the ring into wispy pieces ([VFX Tutorial](https://devforum.roblox.com/t/vfx-tutorial-roblox/872437)).
- Roblox has no native mesh flipbook. Community packs swap `TextureID` across frames in a loop ([Open-Source Mesh Flipbook Pack](https://devforum.roblox.com/t/open-source-mesh-flipbook-pack/3635032)). Plugins such as VortexFX emit meshes as particles ([Stoic Bomb VFX recreation](https://devforum.roblox.com/t/stoic-bomb-vfx-recreation-and-personal-workflow-overview/3608056)).
- **Cheapest flat shockwave without a mesh:** a flat `ParticleEmitter` with a ring texture, `Orientation = VelocityPerpendicular`, `EmissionDirection = Top`, `Speed = 0.01`, `Emit(1)`, and `Size` 0 → big. One particle, no Part shape visible.

### Beams and Trails
- **Beams:** a texture between two still attachments. Use them for god rays, aim lines, aurora curtains and lightning. Key properties:
  - `TextureMode` `Wrap`, `Stretch` or `Static`, plus `TextureLength`
  - `TextureSpeed` to scroll the texture
  - `CurveSize0` and `CurveSize1` to bend the beam
  - `Segments`
  - `FaceCamera`
  - `Width0` and `Width1` to taper
- **Trails:** a texture between two moving attachments. Use them for projectile streaks. Combine `WidthScale` 1 → 0 and `Transparency` 0 → 1 with a soft-edged, long-gradient texture and `TextureMode = Stretch`. Front-page games use authored streak textures, not solid colour strips.

### Emission and colour ramps
- `LightEmission` 1 means additive (glow). Use it for sparkles, rings and magic, never for pale particles on a pale ground, where additive white vanishes. Keep them at `LightEmission` 0 with a slightly darker tint so they read.
- `LightInfluence` 0 plus `Brightness` 2–5 makes emissive accents pop at night and under bloom.
- **Colour ramps** (`ColorSequence`) run **hot → hue → dark**. For example white (0) → cyan (0.3) → deep blue (1). The particle "cools" as it dies, which reads as energy loss.
- `ZOffset` layers emitters, for example sparkles in front of the poof.

### Timing curves
- **Bursts:** fast out, then hang. High `Speed`, high `Drag` (5–10), and a `Size` curve that jumps to ~70 % in the first 10–15 % of life, then creeps to 100 %.
- **Transparency:** hold opaque for about 60 % of life, then fade, so the effect doesn't look like it's fading from the start.
- **Twinkle:** `Size` 0 → peak at 0.2 → 0, so stars pop in and pinch out.
- **Squash** (NumberSequence, on ParticleEmitter): positive values stretch along velocity. Use it for streaks and for wind or rain.
- **Staggered layers sell the impact:** flash and ring (0–0.1 s) → poof (0–0.6 s) → chips (0.05–0.8 s) → lingering sparkles (to 1.2 s). Everything starting and ending together looks programmatic.
- Combat devs fire emitters from animation events (`KeyframeReached` → `Emit(attr)`) so VFX land on the frame of contact ([Stoic Bomb VFX recreation](https://devforum.roblox.com/t/stoic-bomb-vfx-recreation-and-personal-workflow-overview/3608056)).

### Hit-stop and impact frames
- Roblox has no global timescale. Fake hit-stop by **holding the camera CFrame for 50–80 ms** (rebind at `RenderPriority.Camera + 1`), pausing the target's tweens and animations (anchor it or set `AnimationTrack:AdjustSpeed(0)`), then releasing. The DevForum "Help with Combat" thread recommends hit pauses, camera shake and impact frames for heavy hits ([Help with Combat](https://devforum.roblox.com/t/help-with-combat/3844625)).
- When hits overlap, **extend** the freeze rather than restart it, and keep freezes under ~120 ms (general game-feel practice, [Godot forum write-up](https://forum.godotengine.org/t/tutorial-hit-stop-and-screen-shake-in-godot-4-autoload-trauma-camera-mit/145240)).
- **Squash and stretch** on the target: scale 1.2 wide × 0.8 tall for ~60 ms, then spring back with an Elastic or Back ease. Use `Model:ScaleTo` for uniform scale, and per-axis scale on a MeshPart or a Bone for non-uniform squash.
- **Impact frame:** a 1–2 frame white or inverted `ColorCorrectionEffect` (`Brightness` 0.3, `Contrast` 0.5) for legendary hits only.

### Field notes (checked in Studio)
Effect textures were made by script (`tools/images/gen_fx.py`), uploaded as Image assets, and reproducible.

**Lessons from the preview pass (checked in Studio):**
- **Additive on a pale ground vanishes.** A white or pale-tinted ring and sparkles at `LightEmission` 1 were invisible on a pale floor. Use `LightEmission` 0–0.25 and the full rarity colour, not a white-to-colour ramp.
- **Coloured Beam textures fight `Beam.Color`.** A teal texture tinted gold came out green. Author beam textures near-white and let `Color` (a ColorSequence) carry the hue. Keep `LightEmission` around 0.6, because 1 washes rainbows out to white.
- **Camera-facing quads clip into the ground** as a hard flat cut. Raise `ZOffset` (4–5 studs) and order the layers by ZOffset: poof < chips < sparkles < impact star.
- **`VelocityParallel` plus `Rotation` turns the stretched quad off the velocity axis.** Horizontal wind streaks rendered vertical. For cross-screen wind, `FacingCamera` with negative `Squash` (wider) reads correctly.
- **Character models carry an invisible HitBox and Root** that are about twice the mesh size. Compute emitter-box and squash bounds from visible parts only (`Transparency < 0.99`).
- **Squash on welded models:** disable the joints, anchor, pose each part (size and offset scaled about the feet), then restore relative to the live Root and re-enable.
- **Pool everything.** One emitter per recipe, moved to the spot and fired with `:Emit(n)`. A phone draws at most about 100 particles a second from one emitter. Guard every effect call: a failing recipe switches itself off and logs once.
- **Debris never fades in mid-air.** Pooled mesh chunks (anchored, no collision, `CastShadow` off) fall with their own gravity (60 studs/s²) and spin; on touching the ground they bounce once at 25% speed, then sink by their own size over 0.4 s.
- **Soft trails, not popcorn.** Hard lumps emitted in two long lines read as popcorn. A continuous spray is soft billboards only (worked: 0.8 to 1.6 studs, 0.5 s, at most 14 alive per side, fading as they grow); keep solid chunks for impacts.
- **A launch or impact effect covers at most 15% of the screen and is gone in 0.35 s.** Cap every puff (worked: 1.2 studs, 0.5 s) and skip any born within 7 studs of the camera.
- **Flat rings:** a `SurfaceGui` with a circular `UIStroke` (line 3% of the radius) on a thin invisible part stays crisp at any size; fade it out between 12 and 6 studs from the camera so it never fills the view. Cap a ring at the subject's own space so it doesn't sweep over neighbours. (A plain `SurfaceGui` image on an invisible part didn't draw for us once where a `Decal` did: test the one you use.)
- **Falling weather near a fast camera:** world-fixed flakes were overtaken by the camera and showed one flake 8% of the screen tall. Emit from slabs around the camera with `LockedToPart`, keep sizes small, and cap screen size.
- **Number pops:** pooled `BillboardGui`, rise about 2.2 studs in 0.6 s (Quad Out), fade in the last 0.15 s; three or more within 0.5 s merge into one number that jumps 1.25 to 1 each time.
- **Beams beyond about 600 studs from the camera are not drawn.** Keep sky curtains closer and smaller.
- **Sound and effect on the same frame,** in the same client function; the server only confirms. Details: [[UI Juice and Timing]].
- **Capturing bursts in Edit:** `Emit()`, wait the target age, then set each emitter's `TimeScale = 0` to freeze the frame. For GUI tweens, clone the frame mid-tween. Heartbeat and tweens run in Edit.

## Related
[[Craft Index]] · [[Juice and Sensory Feedback]] · [[Audio Sourcing and Mixing]] · [[UI Juice and Timing]] · [[Layered RNG Reveal]] · [[Cinematic Moments]] · [[Rarity as Status]]
