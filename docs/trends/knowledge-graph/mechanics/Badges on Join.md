---
type: mechanic
tags: [mechanic, evergreen]
---
# Badges on Join

> **In one line:** Award a badge the instant someone joins: a free "you've started" stamp.

## How it works
A "Welcome to <game>!" badge notification on first join.

## Why it works
Pure [[Endowed Progress Effect]]. It also places the game in the player's profile badge list, a small passive advertisement.

## How to build it (Roblox)
- `BadgeService:AwardBadge(userId, id)` on PlayerAdded (check ownership first).

## Tuning tips
- Add a few more achievable early badges (first sale, first rare) to stack small wins.

## Pitfalls
- None significant.

## Seen in
[[Clean The Ballpit]], [[Steal An Egg]]

## Related
[[Endowed Progress Effect]] · [[First 60 Seconds]]
