# Monetization standard (user direction, 2026-12-15)

**The user wants:** paid items on the right side of the screen, based on real advantages and on things that happen to the whole server, always present; real gains at sensible prices; Robux as an alternative way to get a bigger advantage on almost every screen.

**Who owns it:** UI places it, Gameplay makes it real, the Reviewer checks it. A build with no paid options fails review.

Prices below are **proposals** based on live games in `docs/learnings/2026-12-15_live-loop-research.md` (x2 money 99-149, x2 luck 149, auto 199, single lucky throw 9-14). Adjust them to the winning loop.

## Right-side rail (2-3 icons, always the same place)
| Item | Type | Real effect | Robux |
|---|---|---|---|
| x2 Cash | Pass | Doubles all cash earned, forever | 149 |
| x2 Pack Speed | Pass | Snowballs pack twice as fast | 149 |
| Auto Collect | Pass | Plays the simple part for you, never as well as by hand | 199 |
| Lucky Snowball | Product | Next throw at x5 luck, real odds shown first | 15 |
| Server: Blizzard | Product | 10 minutes of x2 luck for everyone; the buyer is thanked by name | 99 |
| Server: Summon the Yeti | Product | Starts a raid now, rewards for all who join | 79 |
| Server: Golden Visitor | Product | A golden critter everyone can catch once | 129 |

Server items are the ones to feature: one player pays and everybody gains.

## Robux option on other screens
| Screen | Free way | Robux option |
|---|---|---|
| Upgrade | Cash | Buy this upgrade now |
| Pack the ball | Ingredients found in play | Rare ingredient pack, contents listed |
| Pens or shelf | Cash | Extra slot that stays |
| Index | Catch it | Tracker: marks a critter already on the map |
| Daily gift | Free | Second gift, contents listed |
| Raid | Join free | Giant snowball for this raid |

## Rules
1. **Real gains only.** The server applies the effect. If it can't deliver, it doesn't grant the receipt.
2. **A free path to everything** that affects play. Robux is faster or bigger, never the only way.
3. **Luck and random contents count as paid random items.** Show actual odds before purchase, update them while a boost is active, and check `PolicyService` (`ArePaidRandomItemsRestricted`). Hide them for players who can't buy them. Never mix made-up odds into this.
4. **Never charge for a bug, and never leave or create one to sell the way out.** Anything lost to a bug is returned free. No paid undo after a loss, such as restoring a smashed ball or a streak; sell protection beforehand instead (see Edge-case offers).
5. **No pressure.** No countdowns, fake discounts, guilt or pop-ups. Players are mostly minors.
6. **Not on these screens:** the first-time lesson, a reveal in progress, right after a loss, or an error message. Everywhere else, one calm button beside the free option.
7. **Same size or smaller** than the free button, with the Robux price on it. Never styled to be pressed by mistake.
8. Read Roblox's current purchase APIs and policy before building. Products are created while the game is private, then tested with Studio's test purchases. Nobody spends real Robux.

## Edge-case offers (user clarification, 2026-12-15)
**The user's point:** this is about placement. Where things can go wrong for a player, have an option there, so every case is covered.

**Do it for designed limits:** rules we chose, that work as intended.

| The player hits | Free way | Robux option |
|---|---|---|
| Target out of range | Upgrade, or pick a closer one | Long Throw: reach it this time, 15 |
| Pens or shelf full | Swap or sell one | Extra permanent slot, 49 |
| Not enough cash | Keep playing; show how long | Buy this upgrade now, priced by tier |
| Ball might get smashed | Dodge, or bank early | Tough Snowball: survives one hit, 19. Sold **before** the run, and also found free in play |
| Missing an ingredient | Find it | Ingredient pack, contents listed |
| Event just ended | Wait for the next; show the real timer | Start one for the server |
| Reward limit reached | Comes back tomorrow | x2 on the next one |

**Not for malfunctions:** a throw going to the wrong critter, a stuck ball, a lost save, a purchase that didn't arrive. Those get fixed, and the player is made whole for free.

**The test:** "Would we still want this moment in the game if the code were perfect?" Yes: an offer may go there. No: it's a bug, so fix it and put no offer on it.

**Never tune a limit to be more annoying so the offer sells.** Set the limit for the free player first, then add the offer.

**Reviewer:** list every limit and dead end you hit. Each needs a clear message, a free way forward, and an offer from the table if one fits. A dead end with none of these is a FAIL.
