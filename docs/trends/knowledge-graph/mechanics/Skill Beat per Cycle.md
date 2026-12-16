---
type: mechanic
tags: [mechanic, evergreen]
---
# Skill Beat per Cycle

> **In one line:** Every turn of the loop needs one small moment the player can do well or badly. Without it, the best strategy is to spam.

## How it works
The beat can sit in any part of the loop:

| Where | Example |
|---|---|
| Before the action | Aim and choose a target ([[Snipe For Animals]]) |
| During it | Stop a meter at the top ([[Throw an Egg Into Space]]); keep a fish in a moving bar ([[Cast For Sea Monsters]]) |
| After it | The action is automatic, but you must carry the prize home in time ([[Chop a Tree and Grow an Egg]]) |

## Why it works
[[Competence and Mastery]]: the player caused the good result. It also slows the loop, so each reward has room to land ([[Reward Prediction Error]]).

## How to build it (Roblox)
- One input is enough: hold and release. Use the Input Action System so keyboard, touch and gamepad share it.
- Doing nothing special must still work, only less well. Never lock out a young or phone player.
- The default target is the *nearest*, never the best. If auto-aim picks the best, there is no choice left.
- Time the input on the server as well, and cap what a Perfect can give.

## Tuning tips
- Perfect window: start near 0.2 s and test on a phone.
- Perfect play should earn about 1.5x casual play, not 10x.
- A collector catch takes about 10–30 s in live games.

## Pitfalls
- **The same key acts and skips.** Spammers then skip the rewards too.
- Deep puzzles in a collector: [[Be a Sniper]] has the most skill of the five and the lowest like %.
- Streaks that punish a miss, or a paid streak restore ([[Ethics and Guardrails]]).

## Seen in
[[Snipe For Animals]] · [[Throw an Egg Into Space]] · [[Cast For Sea Monsters]] · [[Chop a Tree and Grow an Egg]]

Evidence: five live games studied on video, 2026-12-15 (`docs/learnings/2026-12-15_live-loop-research.md`).

## Related
[[Rarity Presentation Ladder]] · [[Trained Reach Stat]] · [[Shoot or Throw Collector]]
