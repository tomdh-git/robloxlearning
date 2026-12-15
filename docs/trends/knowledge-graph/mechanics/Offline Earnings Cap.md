---
type: mechanic
tags: [mechanic, evergreen]
---
# Offline Earnings Cap

> **In one line:** You keep earning while away, but only up to a limit. This rewards coming back regularly without demanding a daily streak.

## How it works
On return, a screen like "Welcome back — you were away 43 h 51 min — earned $274,230" itemises income and costs ("Power bill −$2,250"). It states the cap ("earns 5% while away, up to 8 hours"; "time past 8 hours did not count"). It usually offers a paid multiplier on the payout ("Claim 5×: +$1,105,920 — 99 R$").

## Why it works
The return screen is an [[Endowed Progress Effect]] moment (free money on arrival). The cap is gentle [[Loss Aversion]] that sets a *natural* return rhythm (come back every ~8 h). The paid claim multiplier is an [[Anchoring and Decoy Pricing]] upsell at a moment of high goodwill.

## How to build it (Roblox)
- Save `lastSeen` (os.time) on leave. On join, compute `min(now-lastSeen, cap) * rate`.
- Show an itemised breakdown and the cap rule. Free "Collect" is always the primary button.

## Tuning tips
- Cap between 4–12 h. Offline rate 5–25% of online.
- An optional premium cap extension or claim multiplier is acceptable if the free claim is generous.

## Pitfalls
- Making the free button small or hidden is a dark pattern.

## Seen in
[[Build an AI]] (observed screen), [[Steal An Egg]] (eggs grow offline), [[AFK Sorting]], most incrementals (descriptions promise offline earnings)

## Related
[[Come-Back Without Dailies]] · [[Multi-Horizon Timers]] · [[Loss Aversion]] · [[Skip Time Products]]
