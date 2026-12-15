---
type: psychology
evergreen: true
tags: [psychology]
---
# Zeigarnik Effect

> **In one line:** Unfinished tasks stick in memory and nag at us — a half-cleaned room pulls you back more than a finished one.

## What it is
Bluma Zeigarnik observed that people remember interrupted tasks better than completed ones. An open loop creates mild cognitive tension that persists until the loop is closed.

## Why it works on the brain
Leaving a session with a visible *incomplete* state (63% clean, 6h training test pending, egg still growing) creates an itch that resurfaces later — the mechanism that brings players back **without** a daily-login streak.

## How Roblox games use it
- Persistent mess: the map you left at 63% is still at 63% tomorrow.
- Long real-time processes: AI training with a 6-hour test, eggs that grow, crates that grow offline.
- Index silhouettes ("???") — an unfinished set.
- Notify/Favorite prompts and scheduled events.

## Design levers (how to apply it)
- End every natural stopping point with **a new loop already opened** (unlock the next room the moment one finishes).
- Use real-time timers that complete *after* the player leaves (see [[Offline Earnings Cap]], [[Multi-Horizon Timers]]).
- Show the open loop on the game tile/thumbnail if possible ("Day 1 vs Day 99").

## Misuse & guardrails
Too many simultaneous open loops = anxiety and churn. Keep 2–4 visible, not 15.

## Seen in
[[Build an AI]], [[Clean The Ballpit]], [[Steal An Egg]], [[Dream Car Collection]]

## Related
[[Goal Gradient Effect]] · [[Offline Earnings Cap]] · [[Come-Back Without Dailies]] · [[Collection Index]]
