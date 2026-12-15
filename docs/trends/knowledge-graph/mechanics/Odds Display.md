---
type: mechanic
tags: [mechanic, evergreen]
---
# Odds Display

> **In one line:** Showing exact odds ("1 in 667") turns luck into a number players can feel proud of and share.

## How it works
Odds are shown on eggs, crates and rolls, on the result toast, and even in thumbnails ("1 in 98 million").

## Why it works
Exact odds make rarity *legible*, which makes it social ([[Rarity as Status]]). They're also required for paid random items on Roblox ([[Paid Random Items]]).

## How to build it (Roblox)
- Store the weights in one module and generate the displayed odds from it, so they're never out of sync.
- Format large odds with suffixes (1 in 6 Qa).

## Tuning tips
- Show both tier odds (Divine 0.5%) and combined odds on the result.

## Pitfalls
- Displayed odds that don't match the real weights is a trust and policy violation.

## Seen in
[[Steal An Egg]] (39/24/18/12/6.5/0.5 shown in the shop), [[Snipe For Animals]], [[Chop a GIANT Tree]], [[Roll a Username]]

## Related
[[Layered RNG Reveal]] · [[Paid Random Items]] · [[Ethics and Guardrails]]
