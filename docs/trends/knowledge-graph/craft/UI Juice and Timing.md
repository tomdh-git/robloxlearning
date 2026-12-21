---
type: craft
evergreen: true
tags: [craft, ui, evergreen]
---
# UI Juice and Timing

> **In one line:** Every button squashes, every number rolls, rewards arrive in a timed sequence, and the player only ever sees ONE instruction at a time.

## Readability rules (phone first)
- **White text with a thick dark outline.** `UIStroke` with `Thickness` 2–4, `Color` near-black or a dark version of the panel colour. This reads on any background, including pale ground and sky.
- **Rounded, heavy fonts:** FredokaOne (`Enum.Font.FredokaOne`) or other rounded bold fonts (Gotham Black / Builder Sans Bold). Use `TextScaled` with a `UITextSizeConstraint` so text never becomes tiny.
- **Saturated rarity colours**, always the same ones: grey Common, green Uncommon, blue Rare, purple Epic, gold Legendary, rainbow/red for Mythic+. Use `UIGradient` on rare text and frames.
- **Big tap targets:** at least ~44 px on phone. Bottom corners are thumb zones; keep the main action button there.
- Use `UICorner` and a darker `UIStroke` on panels: the chunky "sticker" look of the trending games.

## Micro-juice recipes
### Button squash
Put a `UIScale` in each button. On press: 1 → 0.9 → 1.05 → 1 over ~0.15 s total (≈0.04 s down, 0.05 s overshoot, 0.06 s settle, Quad/Back easing). Play a soft click with ±5 % pitch ([[Audio Sourcing and Mixing]]). Hover (PC) → 1.05.

### Button states (every control has all of them)
- **Hover (PC):** scale 1 → 1.06 in 0.12 s Quad Out; the icon turns −4° in the same tween.
- **Press:** 0.88 in 0.06 s Quad Out; on release 1.08 in 0.08 s Back Out, then 1 in 0.10 s Quad Out. The face moves down 4 px over its lip while held.
- **Disabled or can't afford:** stroke and fill desaturated toward grey (x 0.6), no squash; a low "bonk" at low volume and a ±6 px sideways shake for 0.2 s. Never use the same grey for "equipped" and "disabled".
- Releasing outside the button cancels. After a result or a screen change, ignore the main button until it has been released and about 0.6 s has passed.

### Fly-to-counter coins
6 to 10 coin images (32 px) appear at the screen point of the source, burst out 40 to 80 px (0.15 s Quad Out), then curve to the counter (0.45 to 0.6 s, 0.04 s apart, Quad In). Each arrival plays a tick whose pitch rises 1.00 → 1.30 and pops the counter. Hold the counter at the old number until the coins land. Pop one merged "+N" per source per second, not one per tick.

### Counter roll-up
Never jump a number. Tween a `NumberValue` from old to new over 0.3–0.8 s (longer for bigger gains) and write the formatted value on `.Changed`. Pop the label's `UIScale` 1 → 1.2 → 1 when it finishes. Use short suffixes ($1.2K, $4.5M, $184B).

### Toast stacking
Toasts ("+$9", "Badge earned!", "GREAT LUCK!") slide in from a side into a `UIListLayout` container, stay 2–3 s, then fade. New toasts push old ones; cap at 3–4 visible and drop the oldest. Merge duplicates ("+$2 ×5").

### Giant objective text
One line, centre-top, huge (about 6–8 % of screen height), white with a thick stroke, imperative and specific: "THROW YOUR EGG!", "SHOOT AN ANIMAL!", "Walk to the bar to get stronger!". Gentle bob (±3 px, 1 s loop). Swap it the moment the step is done.

### Onboarding pointers
- **Floor chevrons:** a row of arrow decals or a `Beam` with an arrow texture and positive `TextureSpeed` from the player to the target, so the arrows flow toward the goal.
- **Giant arrow to UI:** a bouncing arrow image pointing at the hotbar slot or button to press next.
- Remove them as soon as the step is done ([[Onboarding Guide Path]]).

## Timing a layered reveal (observed)
Observed in [[Throw an Egg Into Space]] on 2026-12-14, from the tap:
| Time | What happens |
|---|---|
| 0 s | Tap THROW (timing meter graded) |
| ~1.6 s | Impact + "GREAT LUCK!" + 3-stage pips filling |
| ~3.6 s | Luck card |
| ~6.6 s | Hatch, with a size stamp "BIG!" |
| ~10.6 s | Back to the world: "Click to place your Pet!" + giant arrow to the hotbar + badge toast |
| right after | "Walk to the bar to get stronger!" with floor chevrons |

What to copy:
- **Each stage has a beat of 1.5–3 s**, long enough to read one thing, short enough not to bore.
- **Stamps punch in**: scale 2 → 1 in 0.1 s with a thud ("BIG!", "GREAT LUCK!").
- **Pips/steps make the wait visible**, so it feels like progress, not a loading screen ([[Goal Gradient Effect]]).
- **The reveal hands off directly to the next action.** There is never a moment without a clear next step.
- **ONE instruction at a time, each completed in seconds:** throw → place pet → walk to bar → lift. The player never reads a paragraph.
- Allow skipping after the first reveal or two; long unskippable reveals become a tax ([[Layered RNG Reveal]]).

## Sound and effect sync
1. **Same frame:** play the client sound in the same function that fires the effect. Never wait for the server for feedback; the server only confirms (play a correction only if it disagrees).
2. Every visual beat has one sound, starting 0 to 20 ms **before** the visual peak (attack-heavy samples).
3. Build-ups step pitch by a whole tone (x 1.122) or a semitone (x 1.059).
4. Rarer results add sound layers in step with the effect ladder: one chime; two layers and pitch up; a rising three-note run; a rising run plus a pad with music ducked about 8 dB for 3 s.

## How to build it in Roblox
- `TweenService` for everything; keep a small `UIAnim` module (`squash(btn)`, `rollTo(label, n)`, `toast(text, colour)`, `stamp(text)`).
- Script reveals as a timeline table `{ {t = 0, fn = ...}, {t = 1.6, fn = ...} }` so timing is tuned in one place.
- Test in the Device Simulator at phone sizes (`rbx-device-simulator-lua` skill in the Studio MCP).

## Related
[[Craft Index]] · [[VFX Recipes]] · [[Juice and Sensory Feedback]] · [[First 60 Seconds]] · [[Onboarding Guide Path]] · [[Flow and Low Cognitive Load]]
