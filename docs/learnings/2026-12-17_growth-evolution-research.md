---
title: Grow-and-evolve research for the roly poly game
date: 2026-12-17
role: Researcher
data: docs/trends/snapshots/2026-12-17/
knowledge_graph_snapshot: docs/trends/knowledge-graph/snapshots/Snapshot 2026-12-17.md
references: games/roly-poly/media/refs/ (with notes), games/roly-poly/media/refs_clean/ (no notes, for the isolated reviewer)
---
# Grow-and-evolve research: roly poly game

> **In short.** Eat-to-grow bug games are a crowded, mid-sized format. The first big one (Bug Evolution) collapsed from a 45.9K peak to 357 players; the copy that beat it (Ant Evolution) is bright, cute and fast at the start, but is now falling and is cluttered. The rising game (Fish Evolve) has a cleaner screen and a fresh shape. To win we need: three body changes in the first 90 seconds, a bright giant-garden world, one stat (size), soft deaths, a twist only a roly poly has (rolling into a ball), and no paid power that eats other kids.

Labels: **SEEN** = I saw it (link, time). **TOLD** = a page or person says so. **GUESS** = my inference. Nothing was played; no sign-in, purchase, chat or exploit. Videos were read as silent storyboard frames (no audio played).

## 1. Questions asked before looking
1. What does a new player do at 0, 5, 15, 30, 60 s, 10 min and 60 min?
2. What makes them start the next growth step?
3. What does the best moment (the form change) look like, frame by frame?
4. Why did Bug Evolution fail and Ant Evolution win with the same idea?
5. What do players complain about, and what is sold?
6. What can we cut and still keep the fun (the game must be simpler than Ant Evolution)?

## 2. Live data (2026-12-17, 7 pm US Eastern)
Full table: `docs/trends/snapshots/2026-12-17/games.csv` (39 games). Highlights:

| Game | Players now | Like % | Visits | Created | Updated | Notes |
|---|---|---|---|---|---|---|
| Creatures of Sonaria | 23,146 | 92 | 2.35B | 2020-06 | 2026-12-16 | Long-session survival, 75 per server (contrast) |
| Grow Wings! | 16,384 | 96 | 31.6M | 2026-11-07 | 2026-12-17 | Grow one body part; 2x Growth pass 599 R$ |
| FERAL Animal Survival | 13,442 | 85 | 53.7M | 2026-10-19 | 2026-12-15 | Realistic animal survival |
| Evolve A Pet | 7,735 | 94 | 9.8M | 2026-10-21 | 2026-12-17 | |
| **Fish Evolve** | 6,744 | 82 | 3.6M | 2026-11-09 | 2026-12-17 | Rising fast; 7-day average +1,834% (TOLD, rotrends) |
| Raise an Ant Colony | 4,794 | 85 | 13.5M | 2026-10-19 | 2026-12-17 | Colony, not body growth |
| **Spider Evolution** | 2,326 | 90 | 0.85M | 2026-11-06 | 2026-12-17 | Same text and passes as Ant Evolution |
| **Ant Evolution** | 2,245 | 94 | 35.2M | 2026-10-28 | 2026-12-09 | Was 3,325 on 12-13 (SEEN, our snapshot). 7-day average −33.6% (TOLD) |
| **Eat the World** | 1,963 | 95 | 645M | 2024-02-22 | 2026-12-12 | Long-lived eat-to-grow |
| **Bug Evolution** | 357 | 85 | 46.1M | 2026-10-09 | 2026-12-10 | Peak 45.9K (TOLD); 0 passes on sale |
| Worm Evolution | 300 | 69 | 4.4M | 2026-11-17 | 2026-12-05 | Same template, worst rated |

What it says:
- **Stage: crowded.** At least four "X Evolution" games (Ant, Spider, Worm, Bug Survival) use near-identical descriptions and the same pass list (Keep Power, Mega Magnet, +1 Mutation Slot, Lucky roll, 2x DNA/Genes, VIP) (SEEN, `raw_api.json`). Copies don't win: Worm 300 players, 69%. See [[Clones Lose Twists Win]].
- **Decay is fast.** Bug Evolution: 45.9K peak to 357 in about 2 months (TOLD peak, SEEN now). Ant Evolution: 65.9K peak (TOLD, rotrends; another site says 38K) to 2,245, not updated for 8 days (SEEN API).
- **Session length tracks the look and clarity, not the idea.** Fish Evolve 20.3 min, Ant 16.3, Eat the World 14.3, Spider 13.2, Bug Evolution 9.7 (all TOLD, rotrends).
- The only big numbers in "grow" are long survival sims (Sonaria, FERAL) and Grow Wings (one body part + catching pets). GUESS: our ceiling as a short-session bug game is in the low thousands unless the twist and the thumbnail are strong.

## 3. Five dissections
Sources per game: store page and API (SEEN), promo thumbnails (SEEN, `games/roly-poly/media/refs/`), YouTube storyboard frames (SEEN, silent), guide sites (TOLD, low-quality SEO pages that often disagree).

### 3.1 Ant Evolution: the winner that is now fading
Players 2,245 · 94% · 35.2M visits · created 2026-10-28 · 10 per server · links: https://www.roblox.com/games/123969755970816 · fresh-start video https://www.youtube.com/watch?v=9_erCqct8To (frames every 10 s) · restart video https://www.youtube.com/watch?v=acSkwNMR--Y (every 5 s).

| Time | On screen | What the player does | What pulls them on |
|---|---|---|---|
| 0 s | White egg in tall grass, giant blades and mushrooms, bar "0/17" top centre, glowing orbs (SEEN 9_er 0:00) | Walks to orbs | Bar is almost full after a few orbs |
| 5–15 s | "HATCH!" bubble over egg (SEEN 0:10) | Presses hatch | Body changes in the first 10 s |
| 15–30 s | Larva; yellow arrow path on the ground to food; "BITE AN APHID" (SEEN 0:20) | Follows arrows, bites | Arrow + target name |
| 30–60 s | Larva eats an acorn; then "EVOLVE" button; white cocoon; Baby Ant (SEEN 0:30–0:50) | Presses EVOLVE | Second body by about 45 s |
| 60–90 s | Black worker ant, "ROLL A MUTATION", then leafcutter, "TUTORIAL COMPLETE" (SEEN 1:00–1:10) | Rolls first mutation | Four forms in 80 s |
| 10 min | 18-stage ladder, each step about 2x the last (TOLD, allthings.how). Ants 3+ stages smaller can't be attacked (TOLD). Server events: Golden Aphid, Queen's Feast x2 for 2 min, Rain Storm (TOLD) | Eats, bites bugs and ants within 2 stages | Next stage name + bar; events |
| 60 min | Desert biome, numbers in millions (+19.6M), REBIRTH button, MUTATE menu with "?" slots (SEEN 9_er ~15:00, edited video so real time is longer); Giant Mantis world boss with banner and "top hunter" (TOLD); rebirth raises multiplier 1.5 to 1.75 (TOLD); 20 lost eggs to find (TOLD video title) | Rebirth, roll mutations, hunt boss | Collection slots, rebirth multiplier, leaderboard |

- **First screen:** about 10 left buttons in a 2-column grid, quests and offers on the right, bar and one big button top centre, health bar bottom (SEEN). Far more than our word budget.
- **The choice:** which mutation to equip, when to fight, when to evolve (evolve early because dying drops you a stage, TOLD). Choices matter little early.
- **Best moment, frame by frame (SEEN acSk 3:30–3:45 and 9_er 0:40–0:50):** bar fills → big EVOLVE button → player curls into a glowing white cocoon (build, ~1 frame) → white flash with radial speed lines (burst) → new bigger ant stands where the cocoon was, "+number" flies to top right (settle). Exact timing not readable from 5 s frames.
- **Common vs rare:** mutations by rarity with pity counters (Epic+ at 25 rolls, Legendary+ at 100, TOLD); rare mutations change colour and add effects (purple/blue glows, SEEN).
- **Worst moment:** being eaten: "EATEN BY [player] DOWN TO SOLDIER", drop a stage, refill the bar, or pay **15 R$ to revive** (TOLD). No public reviews found; Reddit search found nothing.
- **Look:** bright saturated grass, oversized flowers and mushrooms, glossy rounded bugs with huge black eyes and white highlights (SEEN thumbnails). Detail on the bug and flowers; ground is flat colour.
- **Money:** 9 passes 199–599 R$ (+1 Mutation Slot 299, Quick Roll x100 249, Flying Wings 349, Infinite Stamina 599, VIP 299, Lucky DNA 249, Mega Magnet 199, 2x DNA 229, Keep Power 249) (SEEN API). 73 developer products (TOLD). A "DEMON KING PACK — LIMITED — 157/500 LEFT" with "+200% power" and "1.85x power forever", and a "CYBER PACK — SOLD OUT" (SEEN acSk 0:25). That is paid power sold with a scarcity counter.
- **Same idea that failed:** Bug Evolution (3.2).

### 3.2 Bug Evolution: same idea, first, and it collapsed
Players 357 · 85% · 46.1M visits · peak 45.9K (TOLD) · created 2026-10-09, three weeks before Ant Evolution · 15 per server · https://www.roblox.com/games/70650894743738 · video https://www.youtube.com/watch?v=IorbilFg0C4 (361K views, 1 month old; every 10 s).

| Time | On screen | Does | Pull |
|---|---|---|---|
| 0–10 s | Dark forest floor, small objective "Eat 5 orbs" top centre, yellow chevrons on the ground (SEEN 0:10) | Follows chevrons | Orb count |
| 20–40 s | "Attack a Bug", small leaderboard text on the right, tiny bars (SEEN 0:30–0:40) | Bites a bug | Objective list |
| 60–70 s | "+60 XP — Level 5 — you grew bigger!" with green sparkle (SEEN 1:10) | Keeps eating | Level number |
| 80–90 s | **BUG TREE** panel: dark window, many small nodes, coin price, "PURCHASED!" (SEEN 1:30) | Buys next bug with coins | Tree |
| 10 min | Level gates: Grasshopper at level 12 for 200 coins, Jumping Spider level 15 for 450, mid bugs 1,800 coins at level 28, last tier 75,000 at level 80 (TOLD, allthings.how) | Grinds levels and coins | Next node |
| 60 min | 30+ bugs incl. tarantula, prehistoric bugs (TOLD) | Hunts as a big spider | "King of the server" |

- **Why it lost (comparison with Ant Evolution):**
  1. **Look.** Dark, muddy, realistic light and models; small grey HUD text (SEEN frames and thumbnails). Ant: bright, glossy, big eyes, big buttons. Session 9.7 vs 16.3 min (TOLD).
  2. **Two locks per form.** Level *and* coins, in a tree panel. Ant: one bar, one EVOLVE button. First new body at about 90 s via a menu vs about 10 s in the world.
  3. **Growth is a number, not a body.** "Level 5 — you grew bigger" is text; the spider barely changes in frames (SEEN). Ant swaps the whole model every step.
  4. **No passes on sale, no new videos.** 0 passes (SEEN API) and the newest big video is a month old; a creator video two weeks ago is titled "DEVS need to fix this, otherwise the game will be Dead!" (SEEN title, https://www.youtube.com/watch?v=cSzUAWQlTXU). GUESS: less money meant fewer updates, and YouTubers moved to Ant Evolution.
- **Its icon is a realistic roly poly** (SEEN `refs/creature-style/03`). The pill bug is already used on Roblox, in the losing style. We must look nothing like it.

### 3.3 Fish Evolve: the rising one
Players 6,744 · 82% · 3.6M visits · created 2026-11-09 · 22 per server · avg session 20.3 min, 7-day average up about 18x (TOLD) · https://www.roblox.com/games/139928235401175 · guide video https://www.youtube.com/watch?v=4HlW6ydsqUE (every 5 s).

| Time | On screen | Does | Pull |
|---|---|---|---|
| 0 s | A menu before play: name, big orange PLAY, server leaderboard, habitat wheel, Advent Calendar strip (SEEN 0:00) | Picks habitat, presses PLAY | Choice of where to start |
| 15–60 s | Side view ocean (2D in 3D), small fish, sparse HUD: leaderboard top right, XP bar bottom (SEEN 1:15–1:30) | Eats drifting food | Bar |
| on level | "Evolve" picker with several creatures, each with a passive (SEEN 1:25; TOLD guides) | Chooses a creature | Choice |
| 10 min | Biomes: Abyss opens as a squid (TOLD). Death costs DNA (TOLD 4–6) | Hunt or hide | Tier 10 "rule the ocean" |

- **Look:** flat, rounded block shapes, one colour each, huge mouths, thick outlines in thumbnails (SEEN). Very readable at phone size.
- **Money:** only 2 passes: Mosasaurus 285 R$ (a top predator you buy), x2 XP 399 (SEEN). Videos: "SPEEDRUN 1M+ XP MOSASAURUS Destroying the ENTIRE lobby", "The mosasaurus is too DANGEROUS" (SEEN titles). GUESS: the bought predator eating free players is part of why likes are only 82%.
- YouTubers call it "MorphUp but 2D" (SEEN title). It copies a known shape (deeeep.io style) with a new view.

### 3.4 Spider Evolution: the template copy
Players 2,326 · 90% · 0.85M visits · created 2026-11-06 · updated 2026-12-17 · https://www.roblox.com/games/124666159204259.
- Description is Ant Evolution's text with "spider" swapped in ("Hatch as a tiny spider egg and evolve into the ULTIMATE SPIDER!") and the same pass list (SEEN API). Promo art in the same glossy style, same desert-with-cacti set (SEEN).
- Peak only 3.3K, session 13.2 min (TOLD). It survives by updating (2 days ago) while Ant hasn't (8 days).
- Lesson: copying the winner's template buys a small, steady audience, never the peak. GUESS.

### 3.5 Eat the World: the one that lasted
Players 1,963 · 95% · 645M visits · 28.6M favourites · created 2024-02-22 · https://www.roblox.com/games/16480898254.
- You are a Roblox character eating chunks of a voxel map to grow, throw dirt at others; rounds on maps with a timer (SEEN description and thumbnails).
- Description line one: "If you don't like fighting, private servers are free! You can also skip maps and pause the timer" (SEEN). It hands players a way out of PvP.
- Only 3 passes: Eat Players 499, Explosive Chunks 349, Money Magnet 199 (SEEN). Peak 50.7K (TOLD).
- Look: cartoon faces with huge mouths, humour of a giant noob eating the ground (SEEN icon). Comedy carries it for years.

### 3.6 Side by side
| | Ant (won, fading) | Bug (failed) | Fish (rising) | Spider (copy) | Eat the World (lasted) |
|---|---|---|---|---|---|
| First body change | ~10 s, in world | ~70 s as text, new bug via menu ~90 s | at first level-up, picker | same as Ant (GUESS) | constant growth |
| Steps to evolve | 1 bar, 1 button | level + coins + tree | 1 bar, pick 1 | 1 bar | none |
| Look | bright, glossy, big eyes | dark, realistic | flat shapes, outlines | bright glossy | cartoon comedy |
| Death | drop a stage, 15 R$ revive (TOLD) | ? | lose DNA (TOLD) | ? | round-based |
| Paid power that hurts others | limited power packs | none | paid predator | ? | Eat Players pass |
| Session (TOLD) | 16.3 min | 9.7 | 20.3 | 13.2 | 14.3 |

**All winners do:** grow the visible body many times early; bright, readable creatures; a top-centre bar to the next form; a server-wide event or boss; bigger creatures eat smaller ones in a shared world.
**Only winners do:** body swap in the world (not in a menu); one action to evolve; a cute face on the creature; an escape from PvP (Ant's 3-stage protection, Eat the World's free private servers).

## 4. Outside Roblox: the best grow-and-evolve games
- **agar.io (2015)** https://en.wikipedia.org/wiki/Agar.io. One rule: eat anything smaller, avoid anything bigger; bigger is slower (TOLD, Wikipedia and PC Gamer https://www.pcgamer.com/agario-the-dot-gobbling-browser-game-thats-a-hit-on-twitch). Your size *is* your status on the live leaderboard. Teaches: **one readable rule beats a stat sheet; growth must cost something (speed) so small players have a real chance.** Its known weakness: "incredibly frustrating when you're just starting out" (TOLD, MobyGames review https://mobygames.com/game/73859/agario/reviews/). For children we keep the rule and remove the full reset.
- **flOw (2006, thatgamecompany)** https://en.wikipedia.org/wiki/Flow_(video_game). Eat to grow, choose when to go deeper; the player sets their own difficulty by choosing to eat or dive (TOLD, Jenova Chen's thesis on dynamic difficulty, https://www.engadget.com/2006-09-12-flow-in-games-an-interactive-thesis-on-dynamic-difficulty.html). Teaches: **let the player pick the danger level by moving, not by menus;** the body visibly adds segments with every meal.
- Short notes: **Katamari Damacy** (https://en.wikipedia.org/wiki/Katamari_Damacy): what blocked you a minute ago becomes what you pick up; the camera pulls back at each size step. **Spore cell stage** (https://en.wikipedia.org/wiki/Spore_(2008_video_game)): eat, then add a part you can see in an editor; the "small world, bigger world" zoom-out is the reveal.

## 5. Why people play these for hours (psychology)
Sources are linked; inferences are marked GUESS.

1. **Visible transformation and identity: "I became the big one."** Players enjoy games that let them briefly become someone else ("identification", Klimmt, Hefner & Vorderer 2009, https://doi.org/10.1111/j.1468-2885.2009.01347.x), and enjoy them more when the character shows qualities of their *ideal self* (Przybylski et al. 2012, https://doi.org/10.1177/0956797611418676). Each new form is a new self you can see. Ant Evolution swaps the whole model; Bug Evolution's "you grew bigger" text doesn't (SEEN). → [[Transformation and Identity]]
2. **Size as status in a shared server.** People read size as strength and rank (Fessler, Holbrook & Snyder 2012, https://doi.org/10.1371/journal.pone.0032751). Avatar height changed how confidently people negotiated (Yee & Bailenson 2007, Proteus effect, https://doi.org/10.1111/j.1468-2958.2007.00299.x). In a 10–22 player server, being the biggest is visible to everyone without a menu. → [[Size as Status]]
3. **Power fantasy and role reversal: prey, then predator.** The pleasure of power is bigger when you were weak first; failure gives success its meaning (Juul, *The Art of Failure*, MIT Press 2013, https://mitpress.mit.edu/9780262529952/the-art-of-failure/). The moment the spider that chased you becomes food is the emotional peak (GUESS from Katamari and creator video titles: "Destroying the ENTIRE lobby", "I became #1 RANK Ant"). → [[Power Fantasy and Role Reversal]]
4. **Goal gradient with short visible next steps.** People speed up as a goal nears (Kivetz, Urminsky & Zheng 2006, https://doi.org/10.1509/jmkr.43.1.39). Ant's first bar is 17 food (SEEN); each step about 2x the last (TOLD). → [[Goal Gradient Effect]]
5. **Exponential numbers.** We sense numbers by ratio, and young children even more so: they place numbers on a log scale until about age 8–10 (Siegler & Opfer 2003, https://doi.org/10.1111/1467-9280.02438; Dehaene et al. 2008, https://doi.org/10.1126/science.1156540). Doubling feels like steady progress to a child. → [[Exponential Numbers]]
6. **Collection of forms and mutations.** Empty "?" slots in the Mutate menu (SEEN) and a form ladder pull completers. → [[Completion and Collection Drive]]
7. **The "one more level" loop.** Each form shows the next one's name and an unfinished bar; unfinished tasks nag (Zeigarnik) and games that feed competence and autonomy hold people longer (Ryan, Rigby & Przybylski 2006, https://doi.org/10.1007/s11031-006-9051-8). → [[Zeigarnik Effect]], [[Self-Determination Theory]]
8. **Social comparison.** We rate ourselves against people near us (Festinger 1954, https://doi.org/10.1177/001872675400700202). Ant's rule that only ants within 2 stages can fight (TOLD) keeps comparisons close and fair. → [[Social Comparison]]
9. **Loss aversion around dying and shrinking.** Losses weigh about twice gains (Kahneman & Tversky 1979, https://doi.org/10.2307/1914185). Dropping a stage makes players evolve early and play carefully; a paid revive at that moment sells relief from a loss the game created. → [[Loss Aversion]]
10. **Children vs young adults.**
    - Children (about 6–12): strong attachment to a cute character, joy in the body change itself, log-scale number sense (above). Children under about 8 do not recognise persuasive intent, and the understanding is still forming up to about 12 (John 1999, https://doi.org/10.1086/209559). Being eaten by a stranger again and again is likely to feel unfair, not exciting (GUESS; agar.io early-game complaint, TOLD).
    - Young adults (about 16–25): status, mastery, the leaderboard, irony and comedy (Eat the World's humour, "Be an Ant" with a noob head, SEEN). They want real risk to make the top feel earned (GUESS, Juul).
    - So: the same game needs a **safe path** (protection bands, PvP-off place) and a **risk path** (open garden, crown).
11. **Where it tips into unethical design.** Seen in this genre: scarcity counters on paid power ("157/500 LEFT", SEEN), paid revive at the moment of loss (TOLD), paid predators that eat free players (SEEN), paid random rolls with pity counters (TOLD). Regulators have acted on similar patterns aimed at young players: the US FTC's 2022 Epic Games settlement over dark-pattern purchases (https://www.ftc.gov/news-events/news/press-releases/2022/12/fortnite-video-game-maker-epic-games-pay-more-half-billion-dollars-over-ftc-allegations); the UK Age Appropriate Design Code bans nudges that push children against their interest (standard 13, https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/). Paid random items are linked with problem gambling in surveys (Zendle & Cairns 2018, https://doi.org/10.1371/journal.pone.0206767). → [[Ethics and Guardrails]]

## 6. The roly poly itself (real-world facts to build on)
TOLD, from https://en.wikipedia.org/wiki/Woodlouse and https://en.wikipedia.org/wiki/Armadillidiidae: roly polys are land crustaceans, not insects; they **roll into a ball** (conglobation) to defend; they **molt in two halves**, back half first, then front a day or two later; mothers carry young in a **brood pouch** and babies (mancae) walk out as tiny copies; they eat rotting leaves and need damp places. These are free, true and unused by the rivals (GUESS from 7 bug games checked): rolling, half-molts and the damp leaf-litter world.

## 7. What we can cut (simpler than Ant Evolution)
| Ant Evolution has (SEEN/TOLD) | We keep | Why |
|---|---|---|
| 18 stages | 8 forms | Each one a real new body |
| Power, DNA, mutation tokens, coins | Size only | One number on screen |
| ~10 left buttons, quests, offers | Bar, form icon, 1 roll button, 1 shop button | Word budget |
| Mutations with rarity and pity | None at launch (cosmetic shells later) | Random paid rolls not needed |
| Pets, wardrobe, lost eggs | Cut | Not the fantasy |
| Rebirth | One "new garden" reset after form 8, later | Prove the loop first |
| World boss with banner | Keep one | Shared goal, role reversal |
| Paid revive, limited packs | Cut | Ethics, kids |

## 8. DECISIONS
**Notice (2026-12-17, user direction):** D5 (soft deaths), D11 (no-PvP garden) and the "no revive" part of D10 are replaced. Player-versus-player, real form loss and a paid revive beside a free respawn are in. "Made for children" means simple and clear, not soft. See `games/roly-poly/GAME_BRIEF.md` (Stakes).

1. **Because** Ant Evolution hatches and changes body 4 times in the first 80 s (SEEN, 9_erCqct8To 0:00–1:10) and Bug Evolution's first new bug comes via a menu at ~90 s (SEEN), **we will** make the first molt happen by 20 s and three molts by 90 s, each in the world with no menu, **and we'll know it works when** 4 of 5 new testers reach form 3 by 90 s without help.
2. **Because** the same idea lost in a dark realistic style with small text (Bug Evolution, 357 players, 9.7 min sessions) and won in a bright glossy style with big eyes (Ant Evolution, 16.3 min) (SEEN images, TOLD sessions), **we will** make a bright, damp-garden world with saturated leaves and a cute glossy roly poly with big eyes and a readable face, **and we'll know it works when** the isolated reviewer picks our first screen over Ant and Bug Evolution's in a blind three-way.
3. **Because** at least four "X Evolution" games share one template and the copies sit at 300–2,300 players (SEEN API), **we will** build the game around the roly poly's own move, **rolling into a ball** (roll to move fast, roll into smaller bugs to eat them, curl to block a bigger one), **and we'll know it works when** testers describe the game in one sentence that includes "roll".
4. **Because** size is read as rank (Fessler 2012; Yee & Bailenson 2007) and agar.io's one rule is "eat smaller, avoid bigger" (TOLD), **we will** make size the only stat, with every bug's outline green (you can eat it) or red (it can eat you), **and we'll know it works when** new players avoid a red bug without being told within 2 minutes.
5. **Because** being eaten is the main early frustration (agar.io, TOLD) and Ant Evolution drops you a stage and sells a 15 R$ revive (TOLD), **we will** never take a form away: a death costs at most half of the current bar, no paid revive, and players 2+ forms bigger cannot eat you, **and we'll know it works when** no tester loses more than 30 s of progress per death and under-12 testers keep playing after their first death.
6. **Because** Ant Evolution's best moment is the cocoon-flash-new-body swap (SEEN acSk 3:30) and real roly polys molt in two halves (TOLD), **we will** make every form change a two-step molt (back half splits off, then the front, shell left on the ground, camera pulls back to show the new size), **and we'll know it works when** it passes the mute test and testers mention the molt unprompted.
7. **Because** Ant Evolution's first screen has about 10 left buttons plus quests and offers (SEEN) and our users asked for simple, **we will** ship one top bar with the next form's picture, one roll button, one shop button and at most 10 words on screen, **and we'll know it works when** the element audit counts 4 or fewer buttons on the first screen.
8. **Because** role reversal is the emotional peak (Juul 2013; Katamari; "Destroying the ENTIRE lobby" titles, SEEN) and the Giant Mantis is a shared server goal (TOLD), **we will** introduce one hunter (e.g. a centipede) that chases you in minute 1 and becomes the boss you can roll over at the last form, **and we'll know it works when** testers bring up "eating the one that chased me" as their best moment.
9. **Because** all winning promo art shows a tiny creature against huge flowers and grass (SEEN refs/world-scale), **we will** keep the world fixed at one backyard patch and only grow the player, so a leaf that was a roof becomes a snack, **and we'll know it works when** two screenshots from the same spot at form 1 and form 8 read as "I grew" to the reviewer without words.
10. **Because** Fish Evolve sells a predator that eats free players (SEEN titles, 82% likes) and Ant Evolution sells power with "157/500 LEFT" counters (SEEN), **we will** sell only speed, convenience and looks (2x growth, auto-roll, shell skins, a server event), never a form or power that eats others, and no countdowns or limited counts, **and we'll know it works when** every offer passes [[Ethics and Guardrails]] and the like rate in tests stays at or above 90%.
11. **Because** Eat the World has kept 95% likes for almost 3 years and opens with "if you don't like fighting, private servers are free" (SEEN), **we will** give a free no-PvP garden option, **and we'll know it works when** younger testers find it within 1 minute and stay longer there.
12. **Because** size is visible status in shared servers (Size as Status) and Ant uses a "top hunter" banner (TOLD), **we will** put a crown and a world-visible "Biggest bug" sign on the largest player, **and we'll know it works when** players chase the crown holder in playtests.
13. **Because** the clearest growth thumbnails are "small → arrow → big" (Fish Evolve, Eat to Evolve, SEEN) and Bug Evolution's realistic pill bug icon lost (SEEN), **we will** use one tiny cute roly poly, an arrow, and a giant rolled-up one crushing a flower bed, **and we'll know it works when** it beats two other drafts in a blind pick by the reviewer.

## 9. What research could not answer, and the in-game test that will
| Question | Test |
|---|---|
| Real day-1 return and session length for this format (we only have third-party averages) | Grey loop with 5–10 testers, timed |
| How much PvP children accept before quitting | Two grey versions: protection band 1 vs 2 forms; count quits after first death |
| Whether rolling is fun as movement and attack | Grey loop: rolling vs walking-and-biting, isolated reviewer picks |
| Best spacing of forms (seconds per form after form 3) | Numbers simulator, then playtest |
| Exact frame timing and sound of the Ant Evolution molt | Can't from 5 s storyboards; time our own molt against the mute test |
| What players say in comments and reviews | YouTube comments and Roblox reviews need sign-in or an API key; not done |

## 10. Method and limits
- No game was played. Data: public Roblox API (our tool), rotrends.com (TOLD), guide sites (TOLD, often SEO-made, conflicting), YouTube storyboards (SEEN, silent, 5–10 s apart, edited videos).
- YouTube captions now return empty without a session token; storyboard frames (`i.ytimg.com/sb/...`) still work and are the cheapest silent "watch" of a video.
- Many promo thumbnails in this genre look AI-made (smooth glossy render, too-perfect flowers; GUESS). They are still what players click.

## 11. Lesson for the research method (cycle-log format)
- **What:** I could not get transcripts or comments; I used YouTube storyboard frames to build the 0/5/15/30/60 s tables.
- **Why:** captions need a token now; comments need sign-in; playing games was not allowed in this run.
- **Effect:** the timelines are SEEN, silent and cost no audio risk; fresh-start videos gave a second-by-second first minute.
- **Why it was missed before:** `RESEARCH.md` says "unedited play videos, first 5 minutes" but not how to watch them silently and quickly.
- **Rule for next time:** for each dissected game, find one "fresh start" video and read its storyboard (`storyboard3_L3`, 3x3 frames per sheet) before reading any guide; write the 0–90 s table from frames first.
