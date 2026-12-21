# Fifth user review (2026-12-15): the loop is wrong and the grader is too soft

> **Partly replaced (2026-12-16):** the independent reviewer now gets no anchor or past score. See `docs/process/REVIEWER_BRIEF.md`.

**User:** the last iteration is "more like a 30 or 25" for models and gameplay, not the mid-40s we reported. "There's something wrong with the entire gameplay loop that you need to figure out", and the grader must be more realistic.

## 1. What is wrong with the loop
**Status: leading hypothesis.** It rests on our code, one scripted run (99 catches in 2 minutes on v54) and video evidence of live games. It is not proven by play. v65-v73 changed targeting, the ring and the raid, but not this structure.

**The player stands in one spot and presses one button, and nothing they catch matters.**

| | Live games in our research | Ours |
|---|---|---|
| Time per catch | roughly 10-30 s | about 1 s |
| After the catch | carry, place, hatch or train | automatic: shelf fills, then it sells itself |
| Movement | out and back, between places | none needed |
| Tension | aim, reel, or getting it home | almost every throw succeeds |
| Getting stronger | an activity you do | a menu button |
| A single catch | an event | 1 of about 50 a minute |

**What follows from that**
- Common catches are noise, so rarity needs ever louder reveals to register.
- Upgrades change a number, not what the player does.
- Timing rings, streaks, auras and headwear all decorate the same one-second action.

**Our mistake:** the live research already said the biggest measured gap was cadence, and that live games switch activity every 20-60 s. We answered with a 0.8 s ring and a longer cooldown, then spent two cycles on presentation.

## 2. Fix the loop before more polish
Freeze new art, reveals and odds layers. Prototype in greybox, in a separate test area, with existing models.

- **A. Roll it home (try first).** A hit packs the critter into a big snowball. You roll it back to your yard yourself; it grows as it rolls, and rarer ones are heavier and slower. A Yeti or rolling hazards threaten the trip. You place it by hand. It suits the theme, the prize is visible to everyone, and one catch becomes a 15-25 s story.
- **B. Ride the throw.** The camera follows the ball, you steer it, it grows and gathers critters on the way. One throw is a 10-15 s run, and upgrades mean longer runs through new zones.
- **C. Hunt.** Few critters with behaviour: they notice, flee and hide. You stalk, lead the throw, and need several hits on rare ones.

**Guardrails:** failing the trip may cost only the catch not yet home, never anything owned, and no protection is ever sold. Copy no live game's characters, art or levels. B is close to Throw An Egg's format, so check it stays distinct.

**How to choose:** build A and B as rough tests, then compare with today's loop.
- Time per catch 10-30 s, and the activity changes at least once every 60 s.
- The player makes at least two decisions per catch.
- An upgrade changes what the player does, not only a number.
- With all reveals and effects off, it is still worth playing for 5 minutes.
- **An independent reviewer picks** by playing every loop against these criteria. (Changed by the user on 2026-12-15: "don't need me to do it. that's what the reviewer is for.") The reviewer states what it could not judge, such as feel and sound.

## 3. A realistic grader
**Why it was too high**
- One average let strong UI and lighting hide a weak loop.
- It scored our own checklist, and a fixed item earned points even if the game was no more fun.
- It judged stills and scripted runs, never fun.
- It had read our specs and history, so it graded effort and intent.
- Nothing tied its numbers to the user's. The user said about 20%, then 25-30%; it said 45%.

**New rules**
1. **Score Loop, Models, World, UI and Feel separately. The overall score is the lowest of Loop and Models**, never the average.
2. **Anchors, from the user:** an earlier build is about 20; v54 is 25-30. 50 means a stranger would choose to play again tomorrow. 80 means it could sit beside today's chart games. Every new score must say why it is above or below v54.
3. **Blind comparison.** Mix our frames, unlabelled, with frames of several live games. The grader ranks them without knowing which is ours. If ours is picked out as the amateur one, Models and World cap at 35.
4. **Loop caps.** One spot and one button: cap 30. Effects off and nothing left to do: cap 30. Catches don't matter individually: cap 35.
5. **Fixing a listed fail earns no points by itself.** Only a better blind rank or better play does.
6. **The grader reads no specs, logs or earlier scores** except the anchors. A separate reviewer does the bug hunt.
7. **Calibrate.** Log the grader's score beside the user's every time. If it runs more than 5 points high, tighten it before its next score counts.

| Build | Grader | User | Error |
|---|---|---|---|
| v54 (Cycle 6 review) | 45 | 25-30 | 15-20 too high |

## Rules for the next game
1. Prototype the loop in greybox and have an independent reviewer play it and pass it **before** any final art.
2. Write one catch as a story with a start, a danger and a payoff. If it can't be written, the loop isn't ready.
3. When research names the biggest gap, the next cycle fixes that gap and nothing else.
