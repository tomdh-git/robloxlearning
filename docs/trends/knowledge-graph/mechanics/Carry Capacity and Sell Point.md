---
type: mechanic
tags: [mechanic, evergreen]
---
# Carry Capacity and Sell Point

> **In one line:** You can only hold so much before walking to a sell spot, a deliberate rhythm-breaker that also creates upgrade and pass demand.

## How it works
A bag, hand or basket cap (15 balls; a 10-slot hotbar plus a basket). Full → walk to a sell bin or sorting bins → cash. Upgrades raise the cap. Passes remove it (Infinite Bag, Auto Sell).

## Why it works
It creates a short goal-gradient within each trip (bag filling up), a moment of payoff at the sell point, and a natural friction that players will pay to remove (convenience monetization).

## How to build it (Roblox)
- Server-tracked carry count; sell zone = Touched or ProximityPrompt.
- Show capacity next to the crosshair ("0/15").
- Sorting variant: different bins pay different multipliers (×2 / ×1) and reject wrong items.

## Tuning tips
- Early cap about 10–20 actions, so a trip is 20–40 s.
- Sell point close to the start area, getting farther as areas grow.

## Pitfalls
- A cap too small with a sell point too far feels like a chore in the bad sense.

## Seen in
[[Clean The Ballpit]] (bag 15, sell $0.10/ball at the laundry basket), [[IT HELPS YOU CLEAN]] (hotbar, ×2/×1 bins, "that doesn't go here"), [[Steal An Egg]] (carry eggs home)

## Related
[[Convenience Passes]] · [[Sorting Rules]] · [[Core Loop Collect Sell Upgrade]]
