---
type: mechanic
tags: [mechanic, evergreen]
---
# Passive Income Plot

> **In one line:** Your own patch of the map where things you've collected or built earn money per second, even while you do something else.

## How it works
Personal plot or base with slots (pens, pedestals, rigs, ovens). Each placed item pays $/s. There are expansion signs ("Pen 8>10 $20K", "Unlock $250") and an avatar headshot billboard showing income.

## Why it works
Ownership ([[Sunk Cost and Endowment]]) plus constant visible growth. Income keeps flowing while you're away ([[Offline Earnings Cap]]), and neighbours' plots give [[Social Comparison]].

## How to build it (Roblox)
- Assign plots on join (a free plot is chosen and given the player's name). Save placed items as data.
- Income tick on the server every 1 s. Display with a BillboardGui above the plot.

## Tuning tips
- Expansion costs as visible signs in the plot itself, not in a menu.
- Make placed items physically big and readable from a distance.

## Pitfalls
- Plot assignment bugs and lost placements are the #1 review complaint. Test the save path heavily.

## Seen in
[[Snipe For Animals]] (pens, $184B/s neighbour billboards), [[Steal An Egg]] (base with giant pets), [[Build an AI]] (apartment rigs), [[Build a Bakery]]

## Related
[[Public Status Displays]] · [[Offline Earnings Cap]] · [[Steal and Defend]]
