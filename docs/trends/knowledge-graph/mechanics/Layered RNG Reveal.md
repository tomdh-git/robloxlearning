---
type: mechanic
tags: [mechanic, evergreen]
---
# Layered RNG Reveal

> **In one line:** One action rolls several independent dice (what, how big, what modifier), each revealed in sequence, which multiplies both suspense and the space of rare outcomes.

## How it works
Example sequence observed: luck banner ("Luck ×5") → egg spins with its odds shown ("1 in 30") → size roll ("LARGE") → creature card with rarity tier, income per second and confetti → toast with combined odds ("1 in 667 — GREAT LUCK!").

## Why it works
Each stage is its own [[Reward Prediction Error]] moment. Combining layers creates astronomically rare combos to brag about ([[Rarity as Status]]) while keeping common results frequent and fun.

## How to build it (Roblox)
- Roll each layer on the server: `species = weighted(zoneTable)`, `size = weighted(sizeTable)`, `mutation = weighted(mutTable)`. Compute and display the product odds.
- Client plays a 2–4 s reveal with escalating effects. Allow skip after the first few.

## Tuning tips
- 3 layers is the sweet spot (thing × size × mutation/colour).
- Make luck a visible, buffable stat (weather, passes, friends).

## Pitfalls
- Never let the action key also skip the reveal (see [[Rarity Presentation Ladder]]).
- Reveal time that can't be skipped becomes a tax. Rarity that is only cosmetic, with no gameplay value, gets ignored. Tie it to income.

## Seen in
[[Snipe For Animals]], [[Steal An Egg]], [[Roll for Cars]], [[Roll a Username]], [[Dream Car Collection]]

## Related
[[Variable Ratio Reinforcement]] · [[Odds Display]] · [[Cinematic Moments]] · [[Roll and Collect RNG]]
