---
type: mechanic
tags: [mechanic, evergreen]
first_seen: 2026-12-17
---
# Size Gating

> **In one line:** One rule runs the whole world: you can eat anything smaller than you, and anything bigger can eat you.

## How it works
Every creature (player or not) has one size value. Touch or bite something smaller and it becomes food; get close to something bigger and you are in danger. Winners add a **protection band**: Ant Evolution blocks attacks on ants 3+ stages smaller ("Too small to fight!", TOLD). agar.io makes bigger cells slower so small ones can escape (TOLD).

## Why it works
It turns every creature on screen into a readable question, "food or threat?", without any text. It drives [[Size as Status]] and [[Power Fantasy and Role Reversal]], and keeps [[Social Comparison]] close (you only fight people near your size).

## How to build it in Roblox
- Store size as an attribute on each character (`SetAttribute("Size", n)`); check eat/hurt on the server, with Server Authority (`Workspace.AuthorityMode`) so speed or size can't be faked.
- Show the answer before contact: outline or name-tag colour per viewer (green = edible, red = danger, white = equal), set on the client from the size difference.
- Protection band: reject damage if the attacker is 2+ forms bigger. Bigger = slightly slower so small players can escape.
- Soft death: respawn in the same form with part of the bar lost. Never drop a form for young audiences.

## Tuning tips
- About 1 in 3 creatures near the player should be edible at any time; one danger in view, not five.
- Each form should make one previous danger edible.

## Pitfalls
- Without a protection band, the biggest player farms new players and they quit.
- Paid power that lets someone skip the size rule breaks the game for everyone else.

## Seen in
[[Ant Evolution]], [[Bug Evolution]], [[Fish Evolve]], [[Eat the World]]; outside Roblox agar.io, slither.io, Hungry Shark.

## Imagine further
- **Kitchen:** a crumb that grows into a meatball; you can absorb any food smaller than you, avoid the spoon.
- **Space:** an asteroid that pulls in smaller rocks and must dodge planets until it is one.
- **Music:** a sound that grows louder by absorbing quieter sounds; loud ones drown you out.
- **City traffic:** a scooter that "absorbs" smaller vehicles into a convoy and avoids trucks.
- **Friendship:** a growing crowd where smaller groups join bigger ones (co-op version, nobody dies).

## Related
[[Form Ladder]] · [[Server Size Leaderboard]] · [[Loss Aversion]] · [[Ethics and Guardrails]]
