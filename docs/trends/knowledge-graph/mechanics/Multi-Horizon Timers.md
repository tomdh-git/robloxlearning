---
type: mechanic
tags: [mechanic, evergreen]
---
# Multi-Horizon Timers

> **In one line:** Several timers running at different scales (seconds, minutes, hours, days) so there's always something about to finish, now and later.

## How it works
Seconds: delivery arriving in 29 s. Minutes: free gift in 4:22, weather in 5:00, day/night in 2:45. Hours: AI training test in 6:14:57. Days: limited egg 5d 16h, weekly stock, event ends.

## Why it works
Each horizon catches a different return occasion: within the session, the same evening, tomorrow, this week. This is the core of [[Come-Back Without Dailies]] and keeps an open loop always active ([[Zeigarnik Effect]]).

## How to build it (Roblox)
- Store timer end times on the server (absolute timestamps), not countdowns.
- Surface the shortest and the longest timer in the HUD. Put the rest in menus.

## Tuning tips
- At least one timer under 1 minute, one under 10 minutes and one over 1 hour, visible at any moment.

## Pitfalls
- Too many timers = pressure and anxiety. Pick 3–5.

## Seen in
[[Build an AI]], [[Snipe For Animals]] (Blizzard 5:xx, Frost Machine 5d), [[+1 Heat a Knife]] (gift 4:22), [[Steal An Egg]] (day/night, limited egg)

## Related
[[Offline Earnings Cap]] · [[Live Events and Weather]] · [[Free Timed Gifts]]
