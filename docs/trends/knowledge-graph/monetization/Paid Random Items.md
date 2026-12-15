---
type: monetization
tags: [monetization, evergreen]
---
# Paid Random Items

> **In one line:** Selling a chance at a random reward (eggs, crates, cases, rolls). It is lucrative, so it gets the most scrutiny.

## What it is
Limited eggs with 1/3/10/50 packs and odds listed. Case-opening games. Roll packs. Gift buttons to buy for friends.

## Why players buy
[[Variable Ratio Reinforcement]] + [[Rarity as Status]] + [[Scarcity and Urgency]].

## How to apply
- On Roblox: **show odds** for paid random items and use `PolicyService` to hide paid random items where they're restricted. Check the current Roblox best-practices doc before shipping.
- Prefer deterministic purchases (passes) as the backbone, with random items as an optional extra.

## Guardrails
This is where ethics and regulation focus, especially with minors. Read [[Ethics and Guardrails]].

## Seen in
[[Steal An Egg]], [[SCASE]], [[Scratch It]]

## Related
[[Odds Display]] · [[Ethics and Guardrails]] · [[Variable Ratio Reinforcement]]
