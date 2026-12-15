---
type: mechanic
tags: [mechanic, evergreen]
---
# Resource Constraints

> **In one line:** Secondary limits such as power, heat, space or RAM that make upgrading a light puzzle instead of just "buy the next one".

## How it works
Build an AI: each GPU needs RAM, draws watts against a power budget (4.7/14.4 kW) and raises room temperature ("Room 30 °C: getting warm, open a door"). Some parts need a rack node or liquid cooling and unlock only in bigger buildings ("Unlocks in the small warehouse"). Room groups (rig wall, workbench, kitchen…) have slot bars.

## Why it works
Adds meaningful choices ([[Self-Determination Theory]] autonomy) and a feeling of systems mastery without much complexity. Each constraint is a natural next upgrade (electrician, bigger place).

## How to build it (Roblox)
- Model each part with stats (compute, watts, RAM, node type). Validate placement on the server. Show load bars.

## Tuning tips
- 2–3 constraints maximum. Show every constraint as a bar.

## Pitfalls
- Hidden or unclear constraints ("why won't it work?") cause churn.

## Seen in
[[Build an AI]]

## Related
[[Diegetic UI]] · [[Build or Sell Tycoon-Lite]] · [[Self-Determination Theory]]
