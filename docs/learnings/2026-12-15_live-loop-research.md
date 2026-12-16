# Live loop research (2026-12-15): what keeps players for an hour

**For:** tonight's builders and the Reviewer of Snowball For Yetis. **Brief:** `2026-12-14_third-user-review_depth-intent-and-spam.md`.

**The answer in four lines**
1. Our E key is an aimbot. It picks the most valuable critter in range, can't miss, fires every 0.45 s, **and the same key skips every reveal**. The boredom comes from the code, not from missing content.
2. Live games ask for one small act of skill per catch (aim, stop a meter, reel, carry home), and a catch takes roughly 10–30 s. Ours takes under 1 s.
3. They sell rarity with a climbing "1 in N", a word that escalates, and a giant trophy other players can see.
4. They switch activity every 20–60 s: catch → place → train or buy → catch. At our range there is nothing to switch to.

## How to read the evidence

| Label | Meaning |
|---|---|
| **[VIDEO]** | Seen in a frame of a recent video (link + time) |
| **[API]** | Read from Roblox's public endpoints |
| **[CLAIM]** | A guide or the game's own description says so |
| **[CODE]** | Read in our own place |
| **[INFER]** | Our reasoning, not observed |

**Limits**
- Nothing was played hands-on, and no sound was heard. Every sound recommendation is inference or comes from our older audio notes.
- Most frames are YouTube preview frames (320×180), one every 5–10 s. Durations are therefore ±2 s for Snipe (2 s sampling) and ±5 s elsewhere.
- Creator videos are edited. Only the Cast For Sea Monsters 52-minute video looks unedited, so it is the best evidence for pacing.
- Snipe's and Throw An Egg's "60 minutes" is inferred from late-game footage in 21–33 minute videos.

## Live game table

Read 2026-12-15, 00:35–00:45 ET, from roblox.com/charts and its public API. Raw data: `docs/trends/snapshots/2026-12-15/`.

| Game | Players now | Chart rows | Created | Like % | Trend vs 2026-12-13 |
|---|---|---|---|---|---|
| Snipe For Animals | 165,507–167,161 | Up-and-Coming, Top Playing | 2026-11-14 | 96 | Flat (166,323) |
| Throw An Egg Into Space | 71,245–71,616 | Top Trending, Top Playing | 2026-11-10 | 95 | No earlier count |
| Chop a Tree and Grow an Egg | 53,470–53,682 | Top Trending, Top Playing | 2026-11-04 | 98 | No earlier count |
| Cast For Sea Monsters! | 5,594 | Top Trending | 2026-10-30 | 95 | No earlier count |
| Be a Sniper! | 6,122–6,266 | Top Trending, Up-and-Coming | 2026-11-15 | 82 | **Down** from 15,393 (other time of day) |

- **Be a Sniper is a contrast case only:** the deepest skill in the set, but the lowest like % and fewer players than two days ago.
- Cast is small. It is here because its verb (cast, then reel) is closest to ours and an unedited hour of it exists.
- Excluded as asked: Grow a Garden, Steal a Brainrot. Also skipped: Fisch and Fish It! (older hits).

**Videos used:** Snipe `AOx3poKoWjM` (no-Robux restart, 33 min) · Throw An Egg `l3VaZcwK38s` (21 min) · Chop `0SAmzM5OJzs` (13 min), `drAuNVDnYck` (25 min) · Cast `CRu2sd7fkmI` (52 min, unedited), `jppkek8LvNQ` (11 min) · Be a Sniper `amzbmmAHXrQ` (first 5 min only; the rest is other games).

---

## Per-game findings

### 1. Snipe For Animals
**What the player does**
- **1 min:** catches a first animal within 20 s, then shoots a training dummy for Range [VIDEO 0:10–0:50].
- **10 min:** loops scope → catch → pen → buy gun or fence → dummy. A blizzard is running [VIDEO 7:30–12:00].
- **Late (20–32 min, stands in for 60):** same loop with a 5-dice gun, Luck x3,600, a 162-entry index (27 found), and quests paying "10 minutes of your animals' money" and a Mystery Egg [VIDEO 17:30, 20:10, 20:40, 24:40].

**Core verb:** aim through a zoomed scope and *choose* a target. Each animal wears its rarity word in the lane [VIDEO 2:40, 5:30]. Distance limits choice. Whether aim quality changes luck is unknown.

**Rarity**
- Dice roll a luck multiplier (Luck x1 → x20 → x8,640), then an egg shows "[1 in 32] BIG" → "[1 in 80] LARGE" → "[1 in 280] HUGE", then the name card with $/s and "CLICK TO CONTINUE" [VIDEO 3:10–3:28].
- **Timing:** HUGE took about 14 s from shot to free movement (3:12–3:28). MASSIVE (1 in 2,160) took about 14–16 s (26:32–26:48). So the *steps climbed* increase; total length barely does.
- Variants: sizes up to Colossal; Silver, Gold, Ruby, Rainbow, Frost [CLAIM allthings.how, 2026-12-12].
- Skippable: the final card ends on a click. Whether the dice or egg can be skipped is **not verified**.

**Information:** range as a floating red "MAX RANGE" in the world; "NEXT: JUNGLE 984 / 3K" as a bar *only while training*; weather as a small icon with a timer, bottom right; HUD hidden in the scope.

**Server line:** "An Eternal Antenna Elk is spawning in Alien Planet!" reaches players who can't get there yet [VIDEO 2:20, 8:30, 12:30].

**Look:** saturated noon, hard colour blocks. A blizzard turns the *whole world* grey-white. Glow sits on lights, trails and reveal rays, not on terrain.

**Paid [API]:** x2 Range 149, x2 Money 149; Super Lucky Snipe 14 each; Rainbow/Void/Glitch Dice 69/299/499; eggs 79–599; money packs 24–199; Christmas Pass 499/1,299. Free equivalent: training, guns, catches.

### 2. Throw An Egg Into Space
**What the player does**
- **1 min:** toss, hatch, "Walk to the bar to get stronger!", lift, "Toss again!" [VIDEO 0:10–0:30].
- **10 min:** toss → place → better bar or trail → toss into the next named sky zone.
- **Late (15–20 min, edited):** Triple Toss, 100x luck tosses, index claims, trading.

**Core verb:** one timed tap. "Tap the meter at the top for a PERFECT throw" [CLAIM store page; VIDEO 5:00, 15:30]. "FRAME PERFECT" gives +20% height [CLAIM allthings.how, 2026-12-04]. In flight, a present gives x2 luck [VIDEO 2:10, 4:40].

**Rarity:** black silhouette first, then tier word and "1 in N", then colour and name. Number and word climb together (our older strip: 1 in 415 → 1 in 24,359,160 in about 5 s). Mutations: Gold x2, Diamond x3, Rainbow x8, Dark Matter x20 [CLAIM progameguides].

**Information:** the zone name and 3 pips sit at the top during flight; altitude is a line crossing the world; the egg and luck sit in one corner card. Center screen belongs to the flight.

**Paid [API]:** 2x Cash 149, Auto Throw 199, Triple Throw 199, Lucky X5 199, Mega Lucky X20 499; Super Lucky Throw 9–12; bars and trails up to 2,999. Free: same bars for cash, codes, playing by hand.

### 3. Chop a Tree and Grow an Egg
**What the player does**
- **1 min:** chop, pick up a fruit bigger than yourself, run it home.
- **10 min:** feed the egg, train, reach the next zone, buy a mount.
- **Late:** Zone 16–19, trading, stacked mutations, 14 per egg at most [VIDEO `drAuNVDnYck`; CLAIM].

**Core verb:** chopping is **automatic** ("Auto Swing"). The tension is elsewhere: the zone closes with a 10 s warning and you lose the fruit if you're inside, and other players can take it [CLAIM allthings.how, 2026-12-11/12; store page].

**Rarity:** mutations Shiny 1 in 50 up to Rainbow 1 in 600 [CLAIM]; egg contents listed as % beside the egg [VIDEO `drAuNVDnYck` 13:30]. The carried fruit is the advert.

**Information:** "New trees in 3:58", bottom right (highest seen 4:49, so about a 5-minute cycle [INFER]); one quest chip with a bar, top right; zone names on arches; "Recommended Strength" on the gate itself.

**Paid [API]:** Double Income 399, Quick Hatch 467, Bigger Pen 299, mounts 199–1,999; Steal Shield 19–169; cash by time (1 hour 45 … 1 week 2,999). **Do not copy Steal Shield:** it sells relief from loss.

### 4. Cast For Sea Monsters! (best pacing evidence, unedited)
**What the player does** [VIDEO `CRu2sd7fkmI`]
- **1 min:** one Gold Minnow at 0:20, a reel, pull-up bar, shop.
- **10 min:** $75K, first bait tiers, pull-ups with a "x2" bubble to tap.
- **29 min:** first big moment, a GOLD Alligator Snapping Turtle, SECRET.
- **50 min:** still Zone 1, 14 of 232 index entries. Found so far: 3 at 4:50, 11 at 26:00, 14 at 42:30.
- **An ordinary player's hour holds very few new things,** plus one peak they carry around on their back.

**Core verb:** cast, then keep a fish icon inside a moving green bar. The bar turns red when you're losing [VIDEO 4:10, 28:00]. A slider chooses *which zone you land in* [VIDEO 27:30].

**Rarity (the clearest ladder in the set)**

| Odds | Word on screen | Extra |
|---|---|---|
| 1 in 7 | none | plain number |
| 1 in 113 | LUCKY! | |
| 1 in 401 | SUPER LUCKY! | burst behind the word, coloured screen edge |
| 1 in 9,296–64,708 | LEGENDARY LUCK!! | pink world tint, name spelled out letter by letter |
| 1 in 212,562–1,556,230 | GODLY LUCK!! | whole sea recoloured |
| 1 in 29M–40M | IMPOSSIBLE!!! | confetti, rays, sea and shore recoloured |

- Commons get a name and nothing else [VIDEO 11:00, 23:00].
- Top sequence: cast 5:50 → flight 5:55 → underwater 6:00 → IMPOSSIBLE 6:05 → back at base 6:10. About 15–20 s.
- Secret card: "tap to continue" [VIDEO 29:00].

**Server line:** "TITAN EVENT: … CAUGHT RUBY … (#N IN EXISTENCE)", small, top centre. Titan event every 40 min for 10 min [CLAIM store page].

**Look:** the same beach goes noon → rain → crimson night → snow, with torches as the only local glow at night.

**Paid [API]:** x2 Money 99, x2 Power 129, x2 Luck 149 (x4 449, x8 999), Fast Reel 79, Fast Throw 99, +2 slots 95, VIP 199.

### 5. Be a Sniper! (contrast)
- **Loop:** read a photo brief → find the person → one shot → bullet cam → pay slip → Next [VIDEO 0:10–1:10]. Nothing seen past 5 min.
- **Choice:** "NORMAL JOB $78" vs "RISKY JOB $98 +25%" [VIDEO 2:00]. Bonuses: HEADSHOTS, NO MISSES, FAST.
- **Streak:** kept on the pay slip; "Restore Streak" sells for 15 R$ [API]. **Do not copy that.**
- **Lesson:** bonuses on *quality* make one shot interesting. Full puzzle contracts are too slow for a collector.

---

## Every-second pull: the signals, and which are honest

Strength for ages 13–17 is **our judgement**, not measured. Background: peers raise reward sensitivity in adolescents ([Smith et al. 2018](https://link.springer.com/10.3758/s13415-018-0569-5)), which supports weighting *visible to others* signals highest.

| Signal (seen in) | Says | Mechanism | 13–17 | Ours today |
|---|---|---|---|---|
| Giant catch carried or displayed (all collectors) | look what they have | Social comparison, status | Very strong | Small globes on a shelf behind you |
| "1 in N" climbing with a word (Snipe, Egg, Cast) | it might keep going | Anticipation, variable reward | Very strong | One card; number runs in 0.5 s |
| Server spawn line (Snipe) | something rare is here now | Opportunity, curiosity | Strong | Missing |
| Server catch line with "#N" (Cast) | people here get these | Social proof | Strong | Catch feed exists, no "#N" |
| Next-zone bar "984 / 3K" (Snipe) | nearly there | Goal gradient | Strong | "80M RANGE" on the button |
| Index silhouettes, "14/232" (Snipe, Egg, Cast) | finish the set | Collection, Zeigarnik | Strong for collectors | 15 entries only |
| Unlock pop-up "Fence Level 2, $20K, BUY" (Snipe) | you can afford this | Goal gradient | Medium | Upgrade button pulse |
| Corner weather and reset timers (Snipe, Chop, Cast) | stay for the next one | Anticipation, real appointment | Medium | Blizzard chip (good) |
| "x2" bubble to tap while training (Snipe, Egg, Cast) | stay awake, get more | Small active bonus | Medium | No training station |
| Quest chip that never empties (Snipe, Chop) | do this next | Goal setting | Medium | **Goes blank after 10 quests** |
| Neighbours' $/s signs (Snipe) | you could earn this | Social comparison | Medium | Partly |

**Fails our ethics note, so don't copy:** paid streak restore, paid steal shield, "flash deal" pressure, "guaranteed catch" paid casts without clear odds.

---

## Hypotheses

| # | Verdict | Evidence |
|---|---|---|
| **H1** Overlapping loops | **CONFIRMED** | Seconds: aim, reel, meter. Minutes: next gun, bar, zone. Session: weather, 5-min trees, 40-min Titans. Days: quests, limited passes. But the loops are the *same verb re-dressed*, not many systems. |
| **H2** The verb needs a skill or choice axis | **CONFIRMED, with a correction** | Four of five put skill or choice in the verb. Chop automates it and puts the tension in the *carry home*. Rule: the **loop** needs a tension point every cycle; it need not be the click. |
| **H3** Escalating presentation | **PARTLY CONFIRMED** | Confirmed: number, word, colour, world tint, variants, server line. **Not confirmed:** "longer". Snipe's Huge and Massive ran about the same length; they climb more *steps*. "Louder" unverified (no audio). |
| **H4** Design for spammers | **UNCLEAR** | No frame shows a tier that can't be skipped. Seen instead: the card waits for a deliberate click, and one catch takes 10–30 s, so there is little to spam. Anime Pixel Legends *sells* "SKIP SUMMON ANIMATION" for 99 R$ [API], so some players want out. Our unskippable top tier is the owner's direction plus inference. |
| **H5** Cheapest channel wins | **CONFIRMED, with an exception** | Range, zone and rarity sit in the world; timers in corners. Exception: big centre text is normal for *one* verb prompt ("SHOOT AN ANIMAL!") and for the server spawn line. |
| **H6** Paid = speed, luck, auto | **CONFIRMED** | x2 money 99–149 in Snipe, Egg and Cast (399 in Chop). Luck 99–999. Auto 199. Each has a free version in play; the paid one multiplies it. Paid luck counts as a paid random item under Roblox's current guidance: odds shown before purchase plus a PolicyService check. |

---

## Fonts: the evidence disagrees with the note

Method: rendered Roblox's own installed font files and compared letter shapes (`media/refs/fonts/font_match_sheet.jpg`).

| Game | Font | Confidence |
|---|---|---|
| Snipe For Animals | **Fredoka One** everywhere | High |
| Chop a Tree | **Fredoka One** | High |
| Cast For Sea Monsters | HUD Fredoka One; reveal cards **Montserrat Black** | Medium–high |
| Throw An Egg | **Montserrat Black** | High |
| Be a Sniper | **Montserrat** Black/Bold | High |

- **Fredoka One is not an AI tell by itself.** The biggest game in our format uses it. What gives us away is using it for *everything*: every size, all caps, in the same navy pill.
- The owner wants it gone, and Montserrat Black has equal live proof, so switch. `Font.new("rbxasset://fonts/families/Montserrat.json", Enum.FontWeight.Heavy)`.
- **Wording:** live text is verb-first and short: "TOSS!", "TAP!", "Toss again!", "NEXT: JUNGLE", "CLAIM!", "EQUIP BEST". Ours: "Too far! Get a bigger snowball!", "Swapped out a weaker globe".

---

## Why our game goes boring

All [CODE], read in Studio on 2026-12-15:

1. **E removes the only decision.** `autoTarget()` picks the highest-income critter in range. Clicking one yourself is never better.
2. **E can't fail.** Flight is homing. The only miss is "someone beat you to it".
3. **0.45 s cooldown:** up to about 130 throws a minute. A reveal can only interrupt that rhythm.
4. **The throw key is the skip key.** While a reveal plays, any key sets `skip = true`. A spammer skips the 1 in 66,667 as easily as a bunny.
5. **Luck is invisible before the throw.** Size and finish roll after the hit, so nothing in the lane is worth waiting for.
6. **The goal chain ends at quest 10,** then the chip goes blank.
7. **15 index entries.** Live: 111–232.
8. **Minutes 30–111 hold one purchase** (Blizzard Orb at 30, Avalanche at 111 in the sim).

---

## Changes to the user's list

| User's idea | Research says | Why |
|---|---|---|
| Throwing needs variation | **Keep, first priority** | H2. Use one timing input, not several throw types. |
| Farther critter = rarer, unskippable reveal | **Alter** | Scale by *odds*, not distance. Make only the top two tiers unskippable. |
| Shinies and alternate versions | **Keep, cheaper** | We already have 4 finishes; they just aren't collectable. Index them. |
| "Rarity facade" | **Alter** | The presentation can be theatrical; the number must be the real odds. |
| Reward for hitting the Yeti | **Keep, small** | Perfect throws do more damage. No new loot system tonight. |
| Different worlds | **Delete for tonight** | Our five zones are the worlds. In an hour of Cast the player never left Zone 1. |
| Replace big centre text | **Keep, with an exception** | Allow one verb prompt and the top-tier reveal. |
| Fredoka One reads as AI | **Switch, but correct the reason** | See Fonts. |
| Less bloom | **Keep** | Done in Cycle 5. Next step: weather changes the whole scene. |
| Paid advantages | **Keep, not tonight** | Start with x2 cash and x2 training. No paid luck yet. |
| *Added* | Slower cadence | The biggest measured gap: under 1 s against 10–30 s. |
| *Added* | Server spawn line and a visible visitor | The strongest "stay" signal we lack. |
| *Added* | Goals that never run out | Ours stop at quest 10. |

---

## Player journeys for our game (after tonight's spec)

Times come from the sim; feelings are [INFER].

| | 0–1 min | 1–10 min | 10–30 min | 30–60 min |
|---|---|---|---|---|
| **Grinder** wants numbers up | Catches the fox, sees +$/s | Ice Ball at about 1.5 min, Cannon at about 6. Fills 12 slots | Blizzard Orb at about 20–25. Tries for Perfects because they pay | Avalanche and rebirth at about 56–72. **Shows:** rebirth badge, $/s sign |
| **Rare-chaser** wants one absurd catch | Sees "1 in N" on the board | First T2 (1 in 100+). Learns Perfect = x2 luck | Saves a charged Golden Snowball for a visitor. First T3 | Likely one T4 (1 in 2,500+). **Shows:** server line, rarest board |
| **Social player** wants to be seen | Sees others' globes and a catch line | Chases the same visitor as everyone else | Yeti raids together, compares shelves | **Shows:** a Colossal globe, "#1 this server" |
| **E-spammer** wants speed | Taps E: weak throws, nearest critter, instant pops | Notices holding E pays more | AUTO at 25 catches does the spamming, at a lower rate | Is stopped by T3 and T4 only: about 1 minute of locked time an hour (12 or so T3s, 1–2 T4s). **Shows:** the same rare line as anyone |

---

# BUILD SPEC for tonight (ranked)

Do 1–3 first; they are one change to the player. Stop after any item and the game is still better. All numbers are starting values. Load the Input Action System guidance before writing the input code.

### 1. Hold-to-charge throw with target choice
**Owners:** Gameplay (server), UI (ring), Animator (wind-up). **Evidence:** H2; Egg's meter, Cast's reel, Snipe's target tags.

- **Hold** E, THROW or the mouse button: a ring fills in **0.8 s**, empties in 0.8 s, and repeats. **Release** to throw.

| Result | When | Effect |
|---|---|---|
| WEAK | held under 0.2 s, or ring below 55% | 60% range, luck x1, Yeti damage x1 |
| GOOD | ring 55–86% | full range, luck x1, Yeti damage x2 |
| PERFECT | ring 86–100% (about a 0.22 s window) | full range, **luck x2**, Yeti damage x4, 1 pip |

- **5 pips = one Golden Snowball:** the next Perfect has luck x4. Pips never reset or expire. Total luck is capped at x6, including the blizzard.
- **Target:** the critter under the cursor, or the one you tapped on a phone. With no choice made, it takes the **nearest** critter, never the best. Rare and better critters in range show their rarity word overhead.
- Cooldown **0.45 → 0.9 s** after release.
- **AUTO:** one GOOD throw every **4 s** at the nearest critter. Never Perfect, no pips.
- **Server:** time the hold between the press and release events. If the client's claim differs by more than 0.15 s, score it GOOD.
- **Luck and odds:** show the odds panel at the luck in use. Pick the reveal tier from **base odds**, or luck makes the same catch look *less* rare.

**Reviewer test:** tap E for 2 minutes, then play 2 minutes holding for Perfects. Income from Perfect play must be at least 1.5x. On a phone, a tester hits 3 Perfects in 10 tries after one minute.

### 2. Five-tier reveal that survives spam
**Owners:** Animator, UI. **Evidence:** H3, and Cast's word ladder. The locking is the owner's direction (H4 unclear).

| Tier | Base odds | Share of catches, luck x1 / x2 | Length | Skip | Presentation |
|---|---|---|---|---|---|
| T0 | under 1 in 25 | 76% / 61% | 0.6 s | never blocks | World pop: name, +$/s |
| T1 | 25–99 | 18% / 26% | 1.5 s | any time | In the lane: silhouette → colour, "1 in N" |
| T2 | 100–499 | 4.9% / 9.1% | 3 s | after 1 s | "LUCKY!", number climbs in 3 steps, edge colour |
| T3 | 500–2,499 | 1.2% / 2.8% | 5 s | **locked** | "SUPER LUCKY!", 5 steps, letterbox, name spelled out, server line |
| T4 | 2,500+ | 0.18% / 0.47% | 8 s | **locked** | "IMPOSSIBLE!", 7 steps, sky and snow tinted for everyone for 3 s, server line with "#N this server" |

- **Delete "any key skips".** Skipping needs a *new* press on a visible "tap" prompt. Presses during T3 and T4 are ignored; a held charge is cancelled cleanly.
- A first-time species gets at least T2 length and "NEW!".
- Don't lock anyone during a Yeti fight: queue the reveal until it ends.
- T3 and T4 globes display at 1.5x and 2x size on the shelf.

**Reviewer test:** force each tier while mashing E. T3 and T4 play in full; T0 never delays the next throw. Judge T1 and T4 side by side with the sound off.

### 3. Retune the economy to the slower throw
**Owner:** Gameplay. **Evidence:** sim (`sims/econ_sim.py` plus a scratch variant with Perfect luck and visitors, 12 runs, medians).

| Costs (Packed / Ice / Cannon / Blizzard / Avalanche) | Pace | Ice | Cannon | Blizzard | Avalanche |
|---|---|---|---|---|---|
| Today: 150 / 15K / 2.5M / 300M / 20B | 1.2 s | 1.6 | 7.0 | 30 | 111 min |
| Today's costs, new throw, no Perfects or visitors | 3.5 s | 2.2 | 10 | 50 | 155 min |
| **Use: 150 / 10K / 1.5M / 150M / 8B** | 3.5 s, half Perfect | 1.3 | 5.2 | 20 | **56 min** |
| Same, no Perfects | 3.5 s | 1.5 | 6.0 | 25 | 72 min |
| Same, slow player, no Perfects | 5 s | 1.7 | 8.3 | 30 | 90 min |

The sim always picks the best target and leaves out pips, AUTO and Yeti damage changes. Add those and re-run before shipping.

**Reviewer test:** the re-run sim shows first rebirth at 50–75 minutes for a half-Perfect player, with no gap over 25 minutes between purchases before it.

### 4. Golden Visitor
**Owners:** Gameplay, UI, Animator. **Evidence:** Snipe's spawn line, Cast's Titans.

- First at **60 s**, then every **120 s**, staying **35 s**. Skip it during a raid.
- Pick a random zone that at least one player online can reach, then roll species on that zone's normal weights. Finish is fixed at **Golden**.
- **Needs a GOOD or PERFECT throw.** Each player can catch it once, so nobody steals it.
- Announce on one top line: "A GOLDEN SEAL PUP is at FROZEN LAKE!" with a real 35 s timer, plus a light beam at the critter. Out of range, the line adds "Needs 290m".
- Label it "GOLDEN VISITOR", never "1 in N", and keep it off the rarest board: its finish isn't a roll.

**Reviewer test:** with two clients, both see the same visitor and both can catch it. The timer matches the despawn.

### 5. A collection and goals that don't run out
**Owners:** Gameplay (data), UI. **Evidence:** indexes of 111–232 entries; quest chips in Snipe and Chop.

- Index by species **x finish**: 15 x 4 = **60 entries**, with silhouettes and the real odds on each. Old saves: mark Plain as found for known species.
- Finishing a species' row gives **+2% income** (max +30%). Finishing a zone gives a shelf trim others can see.
- After quest 10, the chip shows the **closest** of: next snowball, next zone, or one missing index entry in reach. It is never blank.

**Reviewer test:** set a profile past quest 10. The chip always names a reachable goal, and completing it shows the next within 2 s.

### 6. Information and type pass
**Owner:** UI. **Evidence:** H5, font sheet.

| Information | From | To |
|---|---|---|
| Range | "80M RANGE" on the button, "MAX RANGE" text | A coloured line across the snow, plus a small flag |
| Next zone | nothing | Thin bar "NEXT: PINE FOREST 80/136" for 3 s after range changes |
| Too far | centre toast | The ball falls short and the line pulses red |
| Sold, swapped | centre toast | "+$" at the cash counter |
| Blizzard, Yeti | chips | Keep: icon + time, right edge |
| Centre screen | anything | Only the first-minute verb prompt, and T2+ reveals |

- Montserrat Heavy for display, Builder Sans Bold for lists. Sentence case for names; caps for verbs and tier words only.

**Reviewer test:** at 1920x1080 and phone size, no centre text during 60 s of normal throwing. No FredokaOne left in a script search.

### 7. Blizzard you can see without reading (only if time allows)
**Owner:** Lighting. **Evidence:** Snipe's blizzard, Cast's weather.

- Over **3 s**: shadows soften, sky goes grey-blue, fog closes to about 350 studs, snow blows sideways, lanterns become the main warm light. Reverse at the end. No added bloom.

**Reviewer test:** with the HUD hidden, a fresh viewer names the blizzard frame correctly. Visitors and rarity words stay readable.

## What NOT to build tonight
- New worlds, new species, trading, stealing, pets that follow.
- Different throw types or a second minigame.
- Gamepasses or paid luck. Passes must be created by the owner in Creator Hub. When ready: **x2 Cash 149 R$** and **x2 Arm Training 149 R$**, both non-random, both with a free path.
- Any sold skip, streak restore or flash sale.
- More centre banners, or more bloom.

## Could not verify
- Any sound, in any game.
- Whether live games lock their top reveals, or let players skip the dice and egg.
- True 60-minute play in Snipe, Throw An Egg, Chop and Be a Sniper.
- What the "x2" bubble gives; "doubles training briefly" is a guess.
- Whether Snipe is still growing: its count was flat over two days.
- Player retention in any game. No public source gives it.
- How the charge throw feels. It needs a human on a phone.

## Sources
- Charts and API: roblox.com/charts; `docs/trends/snapshots/2026-12-15/`.
- [Snipe sizes and mutations](https://allthings.how/snipe-for-animals-animal-sizes-and-mutations-full-list/) · [Snipe luck and range](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/) · [Throw An Egg guide](https://allthings.how/throw-an-egg-into-space-starter-guide-roblox/) · [Throw An Egg mutations](https://progameguides.com/roblox/throw-an-egg-into-space-mutations/) · [Chop axes and trails](https://allthings.how/trails-and-axes-chop-a-tree-and-grow-an-egg-guide/) · [Chop mutations](https://allthings.how/chop-a-tree-and-grow-an-egg-fruits-and-mutations-every-zone/)
- Videos: `youtube.com/watch?v=` + the IDs above.
- Images: `games/snowball-for-yetis/media/refs/{loops,rarity,info_design,lighting,fonts}/INDEX.md`.
