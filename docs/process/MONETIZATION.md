# Monetization standard

**Base for every game:** paid items that give real advantages at sensible prices, designed with the first UI pass. A calm offer rail on the right side of the screen, always present, with things that happen to the whole server featured. Robux as an alternative way to a bigger advantage on almost every screen, beside the free way. Guardrails: `docs/trends/knowledge-graph/principles/Ethics and Guardrails.md`.

**Decisions per game** (`docs/system/DECISIONS.md` "Money"): the offer list, the prices and the featured item. Record them in the brief's money line and the game's own config; that list wins over any example here. An offer for a limit that no longer exists gets removed.

**Who owns it:** UI places it, Gameplay makes it real, the Checker checks it. A build with no paid options fails the audit.

**Prices** come from the live games of this game's format, written down with the evidence (knowledge-graph `monetization/` notes and `Price Ladder` hold ranges seen in the market). Never copy another game's prices without checking its format matches.

**Simplicity wins:** offers fit the word budgets, so home shows one calm deal tile on the right and the rest live in the shop.

## Find this game's offers
Start from this loop: what is slow (speed), what is random (luck), what is boring to repeat (auto), what is full (space), what can be lost (protection, revive), and what the whole server could enjoy (events). Each can carry one fair offer.

Illustrations of how different the answers are by format (none of these is a default):
| Format (illustration) | Item | Type | Real effect |
|---|---|---|---|
| Collector | x2 Cash | Pass | Doubles all cash earned, forever |
| Collector | Auto Collect | Pass | Plays the simple part for you, never as well as by hand |
| Collector | Lucky Try | Product | Next try at x5 luck, real odds shown first |
| Grow and evolve | x2 Growth | Pass | Every growth step counts double |
| Grow and evolve | Server: Feast | Product | 10 minutes of extra food for everyone |
| Tycoon | Server: Rush Hour | Product | Every shop on the server earns x2 for 10 minutes |
| Obby | Skip Stage | Product | Moves you one stage on; the stage still counts as unbeaten |

Server items are the ones to feature: one player pays and everybody gains.

## Robux option on other screens
| Screen (examples) | Free way | Robux option |
|---|---|---|
| Upgrade | Cash or progress | Buy this upgrade now |
| Prep or ingredients | Found in play | Pack, contents listed |
| Storage: shelf, plot, inventory | Cash | Extra slot that stays |
| Index or collection | Find it | Tracker: marks one already on the map |
| Daily gift | Free | Second gift, contents listed |
| Server event | Join free | A bigger tool for this event |

## Rules
1. **Real gains only.** The server applies the effect. If it can't deliver, it doesn't grant the receipt.
2. **A free path to everything** that affects play. Robux is faster or bigger, never the only way.
3. **Luck and random contents count as paid random items.** Show actual odds before purchase, update them while a boost is active, and check `PolicyService` (`ArePaidRandomItemsRestricted`). Hide them for players who can't buy them. Never mix made-up odds into this.
4. **Never charge for a bug, and never leave or create one to sell the way out.** Anything lost to a bug is returned free. A paid way back after a **fair-play** loss (a revive that keeps your stage, restoring a streak) is allowed when the free way back is shown just as clearly beside it. Selling protection beforehand is often better value; offer both where they fit.
5. **No pressure.** No countdowns, fake discounts, guilt or pop-ups. Players are mostly minors.
6. **Not on these screens:** the first-time lesson, a reveal in progress, right after a loss, or an error message. Everywhere else, one calm button beside the free option.
7. **Same size or smaller** than the free button, with the Robux price on it. Never styled to be pressed by mistake.
8. Read Roblox's current purchase APIs and policy before building (`get_best_practices`). Products are created by the user (`MANUAL_TODO.md`) while the game is private, then tested with Studio's test purchases. Nobody spends real Robux.

## Offers at designed limits
Where things can go wrong for a player, put an option there, so every case is covered. Do it for **designed limits**: rules we chose, that work as intended.

| The player hits | Free way | Robux option |
|---|---|---|
| Target out of range | Upgrade, or pick a closer one | Reach it this time |
| Storage full | Swap or sell one | Extra permanent slot |
| Not enough cash | Keep playing; show how long | Buy this upgrade now, priced by tier |
| A run or life might be lost | Dodge, or bank early | Protection for one hit, sold **before** the run and also found free in play |
| Missing an ingredient | Find it | Ingredient pack, contents listed |
| Event just ended | Wait for the next; show the real timer | Start one for the server |
| Reward limit reached | Comes back tomorrow | x2 on the next one |
| Too small for the next area | Grow more; show how much | Growth boost for 10 minutes |
| Stuck on one stage | Try again from the checkpoint | Skip this stage |

**Not for malfunctions:** an action going to the wrong target, a stuck player or object, a lost save, a purchase that didn't arrive. Those get fixed, and the player is made whole for free.

**The test:** "Would we still want this moment in the game if the code were perfect?" Yes: an offer may go there. No: it's a bug, so fix it and put no offer on it.

**Never tune a limit to be more annoying so the offer sells.** Set the limit for the free player first, then add the offer.

**Checker:** list every limit and dead end you hit. Each needs a clear message, a free way forward, and an offer if one fits. A dead end with none of these is a FAIL.
