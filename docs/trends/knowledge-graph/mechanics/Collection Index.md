---
type: mechanic
tags: [mechanic, evergreen]
---
# Collection Index

> **In one line:** A catalogue of everything collectible, showing silhouettes for what you're missing and rewards for finishing each set.

## How it works
Tabs per world or type. Each set holds about 8 entries shown as "???" until found. Completion rewards (cash + stat boost) have a CLAIM button. There's a global counter (0/142).

## Why it works
Uses [[Completion and Collection Drive]], [[Curiosity Gap]] and [[Zeigarnik Effect]]. It also gives long-tail goals after the core loop is mastered.

## How to build it (Roblox)
- Index = data table of collectibles per world. Store owned IDs per player.
- Silhouette = the same model with a black material, or an image with a dark tint.
- Claimable rewards per completed set.

## Tuning tips
- Sets of 6–10. Include a few rare "secret" entries per set.
- A separate *Limited* tab for event items adds urgency without blocking base completion.

## Pitfalls
- One 300-entry flat list is overwhelming. Group it.

## Seen in
[[Steal An Egg]] (8 per world, 142 total, World/Limited tabs), [[Roll a Mei Mei]] (207), [[Jule's RNG]] (300 auras), [[Clean The Ballpit]] (Collection tab)

## Related
[[Completion and Collection Drive]] · [[Curiosity Gap]] · [[Layered RNG Reveal]]
