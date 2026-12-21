---
type: craft
evergreen: true
tags: [craft, vfx, ui, audio, psychology, evergreen]
---
# Why Effects and Juice Work

> **In one line:** Juice works because the brain is a prediction machine: timed anticipation, punchy impact, and readable follow-through turn invisible game state into felt cause and effect, so actions seem to matter.

## Why it works (perception, not decoration)

"Juice" is feedback that makes an event legible to the senses. It is not polish layered on top of a finished mechanic; it is how the mechanic communicates.

- **The brain predicts, then checks.** A wind-up creates a prediction; the impact confirms or violates it. The gap is what makes a hit feel heavy or a reward feel earned ([[Reward Prediction Error]], [[Variable Reward Schedules]]).
- **Cause must map to effect within one perceptual moment.** Below roughly 100 ms, action and response feel fused; above roughly 100–200 ms, the link starts to feel sluggish or disconnected (the "input latency" feel problem described by Steve Swink, *Game Feel*, 2009). Juice keeps the mapping obvious.
- **Perception overweights change.** Motion onset, flashes, scale pops, pitch rises and silence breaks are change detectors. A static +10 number is easy to miss; a +10 that pops, rises and chimes is a registered event.
- **Meaning needs redundancy.** Important events should hit more than one channel at once (shape, motion, colour, sound, camera). Redundant cues make feedback readable on a noisy phone screen and for players with different sensory strengths.
- **Juice teaches value.** When a rare outcome gets more sound, light, time and screen space, players learn "this matters" without reading text ([[Rarity as Status]], [[Collection and Completion]]).

The classic demo is Martin Jonasson and Petri Purho's "Juice it or lose it" (Nordic Game / GDC-adjacent talk, 2012): a bare Breakout clone and a "juiced" version share identical mechanics, but the juiced one adds easing, tweened scale, trails, particles, shake, sound and colour. The mechanic does not change; the felt meaning does.

## Anticipation, impact, follow-through (timing in milliseconds)

From animation's 12 principles (Disney) into game feel: anticipation tells the player something is about to happen, impact confirms it, follow-through shows the consequences settling.

| Phase | Typical duration | What it does | Concrete example |
|---|---:|---|---|
| Anticipation | 40–120 ms (UI press); 100–300 ms (big wind-up) | Builds a prediction and aims attention | A button squashes 1 → 0.9 over ~40 ms before the action fires ([[UI Juice and Timing]]). A boss wind-up holds 200–300 ms so the player reads danger before the swing. |
| Impact / contact | 16–50 ms (1–3 frames at 60 fps) | Marks the exact moment of contact | The hit frame: flash, sound onset, scale pop. In Celeste (Maddy Thorson), a dash that hits stops the action for a few frames so contact reads as solid rather than slippery. |
| Follow-through / settle | 150–500 ms (small); 1.5–3 s (reward beat) | Shows energy dissipating; gives the eye time to read | A pop-up overshoots 1 → 1.2 → 1 over ~150 ms. A reward card holds 1.5–3 s per stage so one thing is readable before the next ([[Layered RNG Reveal]]). |

Rules of thumb:
- **Fast in, slower out.** Impacts arrive quickly; settles ease out (Quad/Back). A linear 300 ms motion feels robotic.
- **Total reward beat = readable, not indulgent.** [[Throw an Egg Into Space]] spaces reveal stages at ~1.6 s, ~3.6 s, ~6.6 s and ~10.6 s from tap to next action (measured 2026-12-14) - each beat long enough to read one thing, short enough not to stall.
- **Never steal control longer than the emotion justifies.** Small actions get 100–200 ms of feedback; legendary reveals can earn seconds, but should become skippable after the first viewing.

## Hit-stop

Hit-stop (also "hit pause" / "freeze frame") briefly freezes motion at contact so the brain registers impact as force, not a blur.

- **Typical range:** 30–80 ms (about 2–5 frames at 60 fps) for light/common hits; 100–150 ms (6–9 frames) for heavy/rare hits; 150–200 ms only for climactic moments. Beyond ~200 ms it reads as lag.
- **Why it works:** it separates anticipation from follow-through with a clear "moment of contact", increases perceived weight, and gives the eye a frame to process the collision. It also hides minor collision/animation imperfections.
- **Vlambeer / "The Art of Screenshake" (Jan Willem Nijman, GDC 2013):** the talk's core lesson is that feel comes from stacked, tunable reactions. For weapons, add a pause on fire/hit (a few frames), recoil, knockback, muzzle flash, casing permanence and camera kick - each small, together convincing. In Nuclear Throne-style tuning, even a ~50–80 ms pause makes a gun feel heavier because the player "pays" time for power.
- **Fighting game reference:** light attacks often use ~3–5 frames of hitstop, heavy attacks ~9–11 frames, supers 20+ frames (varies by title; Street Fighter-style values are the common reference point). The heavier the move, the longer the pause.
- **Roblox implementation:** there is no global timescale. Fake it by pausing the target animation (`AdjustSpeed(0)`) or anchoring/tween-pausing for 50–80 ms, then releasing. When hits overlap, extend the freeze rather than restarting it; cap under ~120 ms ([[VFX Recipes]]).

## Squash and stretch

Squash and stretch communicates mass, elasticity and energy without changing the object's real size permanently.

- **Typical deformation:** 10–30% scale. A button press uses 10% squash (1.0 → 0.9). A landing or impact can go 20% (1.2 wide × 0.8 tall) and spring back.
- **Preserve volume (the illusion):** stretch on one axis, squash on the other. Uniform scaling reads as "growing/shrinking", not as elastic motion.
- **Timing:** deform fast (40–80 ms), recover with an overshoot (80–150 ms). The overshoot (past 1.0, then settle) is what makes it feel alive.
- **Examples:** In *Brawl Stars*, characters squash on landing and stretch on fast movement, giving chunky brawlers weight at mobile scale. In Roblox UI, a `UIScale` press of 1 → 0.9 → 1.05 → 1 over ~150 ms total makes a button feel physical ([[UI Juice and Timing]]). For 3D models, `Model:ScaleTo` is uniform; per-axis squash needs a MeshPart scale or bone pose ([[VFX Recipes]]).
- **Pitfall:** too much deformation (>30–40%) turns solid objects into rubber. Apply more to cartoony/cute subjects, less to metal/stone.

## Colour and value contrast for readability

An effect that cannot be read is not juice; it is noise. Readability is perceptual, so it is measured in contrast and size, not taste.

- **Value contrast first.** Check the scene in greyscale: if target and background are the same value, hue changes will not save it. A pale subject on a pale ground disappears; fix value (darker outline, coloured accent) before hue ([[Art Direction for Viral Roblox Sims]]).
- **Text/UI minimums:** white text with a dark outline/stroke reads on any background. [[UI Juice and Timing]] uses `UIStroke` thickness 2–4 px and big rounded fonts; WCAG 2.x uses 4.5:1 contrast as a baseline for normal text and 3:1 for large text/UI components - useful floor, not a ceiling.
- **Reserve "loud" colours for meaning.** Keep gold/rainbow/neon for rewards and goals; use muted/cool backgrounds. If everything glows, nothing is important ([[Art Direction for Viral Roblox Sims]]).
- **Rarity colours must be consistent.** Grey → green → blue → purple → gold → rainbow/red is a common Roblox convention ([[HUD and Font Conventions]]). Consistency lets players decode value in under a glance.
- **Additive glow fails on bright backgrounds.** White additive particles on a white ground vanish; use low `LightEmission` (0–0.25) and carry hue in colour, not brightness ([[VFX Recipes]]). Conversely, additive glow reads well on dark scenes.

## Rarity escalation ladders (common → mythic)

Escalation turns a random outcome into a legible drama. Each tier adds layers, not just a different number.

| Tier | Time budget | Visual layers | Sound layers | Camera/screen | Example pattern |
|---|---:|---|---|---|---|
| Common | 0.2–0.5 s | small pop, 10 particles | single chime | none | quick pickup ding |
| Rare | 0.8–1.5 s | sparkle burst (25), ring, rarity-coloured glow | 2-layer hit, pitch up | light shake (0.2–0.3) | blue flash + brighter chime |
| Epic | 2–4 s | confetti, rays, bigger ring, colour ramp | rising 3–5 note sequence, duck music | shake + flash | purple card, short hold |
| Legendary / Mythic | 4–10 s | everything: rays, confetti, shockwave, aura, trails | rising sequence + pad, music ducked 6–10 dB | shake + flash + hit-stop, letterbox, slow reveal | gold/rainbow, server-wide toast |

Design rules:
- **Add layers, don't replace.** A legendary should contain the common "pop" logic, plus more. This keeps outcomes readable as the same kind of event.
- **Use anticipation to amplify rarity.** *Genshin Impact* wish pulls (miHoYo) telegraph rarity before the reveal: the star/meteor colour and trail shift during the ~6 s sequence (blue/purple for common, gold for 5-star), so the player reads the outcome in the wind-up. The suspense is the reward multiplier.
- **Pet-sim pattern (Pet Simulator X/99 style):** eggs/hatches share one reveal structure, but higher tiers add longer hold, more rays, louder layered audio, bigger screen effects and a broadcast ("X hatched a Huge..."). The ladder makes the economy visible.
- **Make the wait informative.** Pips, rising pitch, and escalating glow turn waiting into progress ([[Goal Gradient Effect]]). A blank wait is a loading screen.

## Sound and visual sync

Sound is half the hit. When sound and image disagree, the brain trusts timing and blames the whole event.

- **Sync window:** trigger sound on the same frame/event as the visual contact. Human perception tolerates very small offsets, but anything noticeably late (>~50 ms after the visual) feels broken; UI sounds triggered by a tap should have attack ≤ 40 ms so they feel instant ([[Audio Sourcing and Mixing]]).
- **Layer by role.** One low "weight" sound (60–140 Hz, fast attack) + one high "sparkle" sound (2.5–3 kHz) fired together makes a hit feel both heavy and rewarding (measured in [[Throw an Egg Into Space]], 2026-12-14).
- **Pitch carries meaning.** Rising pitch = building/anticipation; higher pitch = rarer/lighter/better; lower pitch = heavier. Vary repeated sounds by about ±5% pitch so they do not machine-gun ([[Audio Sourcing and Mixing]]).
- **Duck music for reveals.** Drop the music bed 6–10 dB over ~0.2 s during a reveal, return over ~1 s, so the payoff SFX owns the moment.
- **Silence is a tool.** A brief mute/hit-stop before a big impact makes the impact louder by contrast. Do not fill every millisecond.

## Reward pacing

Pacing is juice over time: how often the nervous system gets a "something happened" signal.

- **Micro (seconds):** every tap/click gets a response (squash, click, small number). No dead inputs.
- **Meso (30–120 s):** a small win, upgrade, or visible progress tick. This is the session heartbeat; idle/sim games often tick income every 1–5 s and surface upgrades every minute.
- **Macro (minutes/session):** a rare reveal, level-up, or area unlock. These carry the long escalation ladder and the biggest juice.
- **Variable ratio, visible progress.** Variable rewards drive repetition ([[Variable Reward Schedules]]), but pure randomness feels unfair. Show progress (pips, meters, pity counters) so the next reward feels approachable ([[Goal Gradient Effect]], [[Fairness and Transparency]]).
- **First-30-seconds rule:** give one guaranteed win early so the player learns the feedback language before asking them to grind ([[Social Proof and Live Server Signals]], [[First 60 Seconds]]).

## What over-juicing looks like

Too much juice destroys the signal it was meant to create.

- **Unreadable state.** Particles, bloom and shake hide the target, health, or next objective. If the player cannot see, they cannot decide.
- **Motion sickness / fatigue.** Frequent screen shake above small offsets (roughly >0.5–1.0 stud-equivalent camera offset on common hits), constant camera bob, and full-screen flashes trigger discomfort. Offer "reduce shake / reduce flashes" settings ([[VFX Recipes]]).
- **Input disrespect.** Long unskippable reveals, hit-stop stacked so often it feels like lag, or animations that lock control turn delight into friction. Keep freezes under ~120 ms and make repeat reveals skippable.
- **Same loudness for everything.** When common and legendary use the same shake/flash/volume, the ladder collapses and the game becomes noisy. Escalate by rarity.
- **Audio clipping and fatigue.** Constant max-volume SFX with no headroom or ducking tires the ear and masks important cues ([[Audio Sourcing and Mixing]]).
- **The "Christmas tree" effect.** Every element animated, glowing and coloured at once. Nothing has priority, so nothing reads.

## Programmer-made vs authored

The difference is not budget; it is intent per frame.

| Programmer-made (default) | Authored (intentional) |
|---|---|
| Stock textures (`sparkles_main`, generic smoke) used as-is | Custom shaped textures/flipbooks tuned to the event (star, chunk, ring) |
| Everything starts and ends at once | Staggered layers: flash/ring (0–0.1 s) → poof (0–0.6 s) → chips (0.05–0.8 s) → sparkles (to 1.2 s) |
| Linear motion, constant size | Eased curves: fast out, hang, settle; size pops then fades late |
| One emitter, one sound | Layered roles: weight + sparkle, low + high, visual + audio + camera |
| Same effect for every outcome | Escalates by rarity/value; common is quiet, legendary is earned |
| Uniform colour, no ramp | Colour ramps hot → hue → dark; hue-shifted shadows, not black |
| No anticipation or recovery | Anticipation → impact → follow-through with overshoot |
| Ignores context (additive white on a white ground) | Tuned for background/value, device size, and readability |
| "Feels like a debug effect" | "Feels like the game is reacting" |

A useful test from Vlambeer's "Art of Screenshake": toggle each layer (shake, sound, pause, flash, knockback, particles) on/off. If removing one layer makes no difference, it was noise. If removing it makes the hit feel dead, it was doing work.

## Related
[[Craft Index]] · [[UI Juice and Timing]] · [[VFX Recipes]] · [[Audio Sourcing and Mixing]] · [[Juice and Sensory Feedback]] · [[Layered RNG Reveal]] · [[Reward Prediction Error]] · [[Variable Reward Schedules]] · [[Goal Gradient Effect]] · [[First 60 Seconds]]

## Sources
- Martin Jonasson & Petri Purho, "Juice it or lose it" (Nordic Game / IndieCade EU, 2012) — talk/video: https://www.youtube.com/watch?v=Fy0aCDmgnxg
- Jan Willem Nijman (Vlambeer), "The art of screenshake" (GDC 2013) — GDC Vault: https://gdcvault.com/play/1018193/The-Art-of-Screen-Shake and slides: https://www.janmakesgames.com/
- Steve Swink, *Game Feel: A Game Designer's Guide to Virtual Sensation* (Morgan Kaufmann, 2009) — book site: http://www.game-feel.com/
- Maddy Thorson, "Celeste & TowerFall Physics" (GDC-style breakdown, 2017) — write-up: https://maddythorson.medium.com/celeste-and-towerfall-physics-d24bd2ae0fc5
- Vlambeer, "A screenshake primer" / Nuclear Throne feel notes — https://www.vlambeer.com/ and Jan Willem Nijman's "30 Tweening Tips" (Art of Screenshake companion): https://www.youtube.com/watch?v=AJdEqssNZ-U
- Roblox Creator Docs, "Particle emitters" / flipbooks — https://create.roblox.com/docs/effects/particle-emitters
- Roblox DevForum, "The Ultimate VFX Guide for Beginners" — https://devforum.roblox.com/t/the-ultimate-vfx-guide-for-beginners/3100140
- GameAnalytics, "Squeezing more juice out of your game design" — https://gameanalytics.com/blog/squeezing-more-juice-out-of-your-game-design/
- In-repo measurements: [[Audio Sourcing and Mixing]] (loopback capture, 2026-12-14) and [[UI Juice and Timing]] / [[Throw an Egg Into Space]] reveal timing (observed 2026-12-14)

## 2026-12-14: observed timing from front-page frames (Researcher)
Frame strips were saved in a game's reference library at the time.
- **Hit (Snipe For Animals, 29.0–32.6 s):**
  - a full-screen white spiky starburst covers about 60 % of the width for about 1–2 frames;
  - the camera then follows the bullet into a swirling speed-line tunnel;
  - a 3D dice rolls "Luck x1/x3" before the reveal.
  This is impact → follow-through stretched to about 3 s, so the result feels earned.
- **Odds counter as the reveal (Throw An Egg Into Space, 62–67 s):**
  - the number climbs 415 → 6,414 → 24,359,160 in about 5 s;
  - each tier jump swaps the word (LUCKY/SUPER/ULTRA), the number colour (green → blue → gold) and the ray colour.
  The *number* is the anticipation device. It doubles as honest odds disclosure.
- **Size roll (Snipe, 34.5–37.0 s):** "1 in N" ticks 4 times in about 2.5 s, and the model steps bigger with each tick. A cheap way to make one catch feel like four.
- **Gap seen in refs:** none of them squash the model on each tick, and none use the target's own material change as the hit effect. A material change spreading over the target in about 200 ms (illustration: frost, paint, gold) is a hero beat the genre doesn't have yet.
