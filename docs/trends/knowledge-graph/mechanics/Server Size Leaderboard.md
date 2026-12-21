---
type: mechanic
tags: [mechanic, evergreen]
first_seen: 2026-12-17
---
# Server Size Leaderboard

> **In one line:** The biggest player in the server is shown to everyone, in the world, not only in a list.

## How it works
agar.io's live top-10 list is the whole meta-game (TOLD). Bug Evolution promises "become the King of the server" (SEEN description). Ant Evolution names the top boss hunter in a banner (TOLD). Fish Evolve shows the server leaderboard on its start menu and in the corner (SEEN).

## Why it works
Size is already status ([[Size as Status]]); a crown makes it permanent for the session and gives everyone a target ([[Social Comparison]]). It also tells new players what "the top" looks like ([[Future-Self Framing]]).

## How to build it in Roblox
- Server keeps the size ranking; give the top player a crown accessory and a beam visible across the map; put a world sign "Biggest bug: <name>" near spawn.
- Use leaderstats for the in-session list; for an all-time board use an OrderedDataStore keyed by UserId and Roblox's Friends/Global leaderboard tabs.
- Only show names through Roblox's filtered display names.

## Tuning tips
- Crown changes hands often in a good server (every few minutes). Add a small bonus for knocking the crown holder down.

## Pitfalls
- A crown that can be bought. A board that only shows all-time totals nobody new can reach.

## Seen in
[[Fish Evolve]], [[Ant Evolution]], [[Bug Evolution]]; agar.io, slither.io.

## Imagine further
- **Farm:** the biggest pumpkin in the server glows from across the map.
- **Racing:** the longest drift trail paints the sky.
- **Building:** the tallest tower gets a flag only one player can hold.
- **Choir:** the loudest singer's note is the server's background music.
- **Pets:** the fluffiest pet gets a spotlight at spawn.

## Related
[[Public Status Displays]] · [[Boss Gates]] · [[Size Gating]]
