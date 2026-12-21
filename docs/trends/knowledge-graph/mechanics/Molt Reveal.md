---
type: mechanic
tags: [mechanic, evergreen]
first_seen: 2026-12-17
---
# Molt Reveal

> **In one line:** The moment one body becomes the next: a short build, a burst, and a settle that shows how much bigger you are.

## How it works
Ant Evolution: bar fills → EVOLVE → the ant curls into a glowing white cocoon → white flash with radial speed lines → new ant stands in its place, numbers fly to the top right (SEEN, storyboard frames, timing between frames unknown). Bug Evolution: "+60 XP, Level 5, you grew bigger!" with a small sparkle; the model barely changes (SEEN), and players stayed half as long (TOLD).

## Why it works
It is the payoff of the whole loop ([[Reward Prediction Error]]); a held build before the burst makes it feel earned. The new body is a new identity ([[Transformation and Identity]]). A camera pull-back shows scale without words.

## How to build it in Roblox
- Freeze input for 1–1.5 s; tween a shell or cocoon mesh around the character; particle burst plus a short white screen flash; swap the model at peak brightness; tween camera distance out to the new form's distance.
- Leave the old shell on the ground for a few seconds (shows the size difference).
- Bigger effects for later forms ([[Rarity Presentation Ladder]]); the last form changes the world (sky, music).
- Must pass the mute test (`docs/process/ANIMATION_AND_EFFECTS.md`).

## Tuning tips
- Early molts short (about 1 s) because they come fast; late molts up to 3 s with a pause.
- Never hide the new body behind a menu or a text popup.

## Pitfalls
- Text instead of a body change. Popups that cover the new body. A molt that can be interrupted and lost.

## Seen in
[[Ant Evolution]], [[Spider Evolution]] (egg-hatch promo), [[Bug Evolution]] (weak version)

## Imagine further
- **Real biology:** some animals shed in two halves, back then front: a two-step reveal.
- **Cars:** a car drives into a garage shed and bursts out upgraded.
- **Paper:** an origami creature unfolds and refolds into a bigger shape.
- **Stone:** a rock cracks its outer crust to reveal a bigger glowing core.
- **Music:** the beat drops at the molt and the new form adds an instrument.

## Related
[[Form Ladder]] · [[Cinematic Moments]] · [[Juice and Sensory Feedback]] · [[VFX Recipes]]
