---
type: mechanic
tags: [mechanic, evergreen]
---
# Percent Complete Meter

> **In one line:** A big on-screen percentage of how much of the current space or task is done. It turns any chore into a countdown.

## How it works
Shows the share of the map, room or object that is cleared, erased, explored or collected. It often carries milestone rewards (gift icons at 25/50/75/100%). It may also gate doors ("0% to open").

## Why it works
Applies the [[Goal Gradient Effect]] and the [[Zeigarnik Effect]] directly. An unfinished % lingers in memory and pulls players back. Milestones make several "almost there" moments per area.

## How to build it (Roblox)
- Count the destructible or collectable instances at map load and track the cleared count on the server.
- Use 2 decimal places early (0.10% per ball) so *every* action visibly moves the number.
- Put milestone gift icons *on* the bar.

## Tuning tips
- Small areas first (finishable in about 3 min). Huge areas later, once tools are strong.
- Make the last few % findable. Add a highlight or tracker for leftovers.

## Pitfalls
- Hunting the last 0.5% with no help is the #1 frustration in clean/erase games. Provide a leftover finder (also a good pass product).

## Seen in
[[Clean The Ballpit]] (0.10% per ball), [[IT HELPS YOU CLEAN]] (clean dial with gift milestones, "190 left here", "12 rooms left"), [[Sweep The Moon]], [[Burn Every Pixel]]

## Related
[[Goal Gradient Effect]] · [[Order From Chaos]] · [[Clean Everything]] · [[Erase Everything]]
