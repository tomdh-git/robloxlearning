---
type: mechanic
tags: [mechanic, evergreen]
---
# Core Loop Collect Sell Upgrade

> **In one line:** The spine of almost every short-session Roblox game: do a simple action → get stuff → turn stuff into money → buy something that makes the action stronger.

## How it works
1. **Act** (click, shoot, vacuum, roll, steal).
2. **Collect** into a limited carry or into a plot.
3. **Convert** at a sell point, or automatically as income per second.
4. **Upgrade** the tool, capacity, range, speed or multiplier.
5. The upgrade unlocks a **new area or tier** where the same action pays more.
Every format in this vault is this loop wearing a different costume.

## Why it works
Each turn of the loop hits several needs at once. You see yourself get stronger ([[Competence and Mastery]]). There's always a bar about to fill ([[Goal Gradient Effect]]). Numbers grow in multiples ([[Exponential Numbers]]). With an RNG layer, rewards also arrive unpredictably ([[Variable Ratio Reinforcement]]).

## How to build it (Roblox)
- Server-authoritative currency and inventory in a DataStore keyed by UserId.
- A tool or stat table (`Upgrades = {{name, cost, mult}}`) drives everything, so new tiers are just data.
- One `Sell` remote, validated on the server. Never trust client-sent amounts.
- Use suffix number formatting from day one (K, M, B, T, Qa…).

## Tuning tips
- The first loop should finish in **under 30 s** and the first upgrade cost should be reachable in it.
- Each tier should multiply throughput by roughly ×3–×10, with cost rising a bit faster than income.
- Introduce a new area or twist about every 5–10 minutes of early play.

## Pitfalls
- A loop with no visible state change (only numbers) feels hollow. Add [[Juice and Sensory Feedback]].
- Too many currencies early confuses new players. Start with one and add a second after about 10 minutes.

## Seen in
Every game in [[Games Index]]: [[Clean The Ballpit]], [[Snipe For Animals]], [[Steal An Egg]], [[Build an AI]], [[+1 Heat a Knife]], [[IT HELPS YOU CLEAN]]

## Related
[[Carry Capacity and Sell Point]] · [[Tool Upgrade Ladder]] · [[Passive Income Plot]] · [[Area Gating]] · [[Rebirth and Prestige]]
