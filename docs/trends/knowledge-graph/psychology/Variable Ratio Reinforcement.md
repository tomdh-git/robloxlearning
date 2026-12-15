---
type: psychology
evergreen: true
tags: [psychology]
---
# Variable Ratio Reinforcement

> **In one line:** Rewards that arrive unpredictably keep people acting far longer than rewards that arrive on a fixed schedule.

## What it is
A reinforcement schedule (from operant conditioning research) where a reward follows an action after an unpredictable number of tries. Slot machines are the classic example. The player knows a reward *will* come but not *when*, so every action carries a little hope.

## Why it works on the brain
Dopamine neurons respond most strongly to rewards that are better than expected (see [[Reward Prediction Error]]). An unpredictable schedule keeps expectation uncertain, so each hit stays surprising. Behaviour learned under variable schedules is also the hardest to extinguish: one dry spell doesn't teach the player to stop.

## How Roblox games use it
- Every catch/roll/hatch is a lottery over **species × size × mutation** (see [[Layered RNG Reveal]]).
- Rare objects hidden inside chores (a rare ball in a ball pit, a lost item under pool water, a relic under desert sand).
- Weather events that randomly multiply payouts (Gold Rain, Blizzard).

## Design levers (how to apply it)
- Put a *small* random bonus on the most frequent action, not just on big events.
- Keep the base reward deterministic so progress never feels purely random; layer randomness **on top**.
- Publish odds (see [[Odds Display]]); visible odds do not kill the effect, they amplify it by making rare hits brag-worthy.

## Misuse & guardrails
Pure-chance paid loops aimed at children are the line regulators watch. On Roblox, paid random items must disclose odds and respect `PolicyService` restrictions (see [[Paid Random Items]]). Keep the free loop generous.

## Seen in
[[Snipe For Animals]], [[Steal An Egg]], [[Clean The Ballpit]], [[Roll for Cars]], [[Jule's RNG]]

## Related
[[Reward Prediction Error]] · [[Layered RNG Reveal]] · [[Odds Display]] · [[Collection Index]] · [[Rarity as Status]]
