# Fourth user review (2026-12-15, v54): clarity, hype, skill

> **Partly replaced (2026-12-16):** no timing meters (sixth review), shown odds must be the real odds, and word budgets apply (seventh review).

**What the user said:** "this is actually starting to look really good." First-time players must know how to play. Exaggerate more, effects included. Some games show huge odds (1 in 1 trillion for a 1 in 100 drop). Tweak the gameplay so it is clearer, more intentional and slightly more skill based, "even though its just holding". Most of the gains come from the strict reviewer, and several more review and fix passes are needed. Document everything.

Everything below is a **starting spec, not yet built or tested**. Reviewer evidence may add to it or remove from it.

## 1. First-time players
Teach by doing, one verb at a time. Steps are server data; the UI only renders them. Hide controls that aren't needed yet.

| Step | Player sees | Ends when |
|---|---|---|
| 1 Aim | One slow, close critter with a marker on it. Shop, Index, Auto and timers hidden | The throw starts |
| 2 Hold | Key, finger or gamepad prompt for the device in use; ring fills at half speed | The player holds |
| 3 Release | Gold band pulses, "Let go on gold!" | First GOOD or PERFECT |
| 4 Payoff | Reveal, then coins fly to the cash counter | Reveal ends |
| 5 Why | The critter goes in its globe; camera glances at the shelf earning cash | 2 s |
| 6 Spend | UPGRADE appears when affordable, with what it unlocks | First upgrade |

- A missed throw repeats its step with a specific hint (too early, too late). Nobody can get stuck.
- A returning player never sees it again.
- **Test:** a reviewer given no instructions, judging frames only, can say what to do, why, and what to do next at 5, 30 and 60 s. Test keyboard, touch and gamepad.

## 2. Huge odds that are true
**Decision:** get the huge numbers by adding rolled layers, not by printing a number the server doesn't roll.

**Why:**
- Our own guardrails say real odds, and the players are minors.
- Roblox requires actual numerical odds on random items bought with Robux, directly or through a bought currency, and true updated odds when a paid item boosts luck ([policy](https://create.roblox.com/docs/production/monetization/paid-random-items)). Faked numbers would block selling luck later.
- We found no rule that clearly covers made-up odds on free rolls, so "allowed" is **unconfirmed**, not disproved.

**How:** odds multiply across independent layers. Keep species x size x finish, and add two layers that are visible on the critter:

| Layer | Starting chances |
|---|---|
| Aura | none, Sparkle 1 in 12, Northern Lights 1 in 150, Starfall 1 in 5,000 |
| Headwear | none, Scarf 1 in 10, Earmuffs 1 in 60, Ice Crown 1 in 2,500 |

- Starfall with an Ice Crown is 1 in 12,500,000 before species, size and finish, so the best combinations can truly reach billions or trillions. Compute the real maximum from Config.
- Print the full number with commas: "1 in 1,284,000". Count up layer by layer, naming each one as it lands ("GIANT x ...", "STARFALL x ...").
- Use one function for the roll and the display. Each layer's chances sum to 1. Simulate 10 million rolls before shipping.
- Multiplying layers raises everyone's numbers, so **re-derive the T0-T4 thresholds** to keep the current share of catches per tier.
- The Index shows the best possible odds per species as a goal.

## 3. Bigger effects, still intentional
Exaggerate through contrast, motion and sound. Do not add blanket bloom (third review).

- **Throw:** deeper wind-up, ball grows with charge, camera pulls back then kicks on release.
- **Hit:** 60-90 ms hit-stop, squash, snow burst, flying snow chunks. Perfect is clearly bigger than Good.
- **Reveal:** each tier at least doubles the one below in two of: length, screen area, camera move, particles, sound layers. T0 stays small so T4 feels huge.
- **T4:** world event that others see: sky change, shockwave over the snow, critters stop and look.
- **Limits:** Reduced Motion respected, no rapid full-screen flashes, smooth on a phone.

## 4. Clearer and slightly more skilled
One input stays: hold, release. Skill comes from **when** and **at what**.

1. **Ring on the target**, not only on the HUD, so eyes stay on the critter.
2. **A tell to wait for:** critters pause and look up now and then. A Perfect during the pause is a "SNEAK HIT" with extra luck.
3. **Rarer is harder:** a rare critter has a narrower gold band and moves faster. Common ones stay easy.
4. **Streak:** Perfects in a row raise pitch, trail and a small capped bonus. A miss ends the streak and never takes anything owned.
5. **Say why:** "Too early", "Too late" or "Too far" at the target after a weak throw.

All luck bonuses stay under the existing x6 cap and appear in the displayed odds. Build 1 and 5 first, then 2, then 3 and 4. Re-run `sims/econ_sim.py` after each change.

**Test:** tapping still catches commons. Skilled play earns 1.5-4x tapping (now 4.2x in one scripted run, so don't widen it). A new player lands a Perfect within 10 throws.

## 5. Passes left
At least **three full rounds**: strict review, fixes, independent re-review. Stop on zero FAILs, not on a round count. Each round logs what / why / effect / why missed / rule.

## Why we missed these
- The onboarding was tested by agents who already knew the controls.
- Reveal tiers were checked for length and skipping, not for how much bigger each one *feels*.
- Skill was measured as income, not as decisions the player makes.

## Rules for the next game
1. Test the first minute with a reviewer who has been told nothing.
2. Plan 5 or more independent visible roll layers from day one if the game needs huge odds.
3. Every one-button verb needs a *when* decision and a *which* decision.
4. Compare neighbouring reward tiers side by side; if the step isn't obvious with the sound off, it fails.
