---
title: Roblox Trend Report: Short-Session ("cash grab") Games
week_of: 2026-12-13
date_collected: 2026-12-13
region: US
platform: Roblox Windows client (Computer)
focus: short-session games that invite you back without a daily-login requirement
sources: Charts (6 sorts), personalised For You + Continue rows, search, public Roblox APIs, hands-on play
knowledge_graph_snapshot: knowledge-graph/snapshots/Snapshot 2026-12-13.md
data: snapshots/2026-12-13/games.csv
---

# Roblox Trend Report: Week of 12/13/2026
### Focus: short-session "cash grab" games

> **TL;DR.** The money this week is in **simple collect → sell → upgrade loops launched fast and updated constantly**. Games 3–8 weeks old hold most of the short-session top spots. The breakouts each added **one strong idea** to that loop:
> - stealing ([[Steal An Egg]], 468K players)
> - rarity mapped to distance ([[Snipe For Animals]], 166K)
> - a timely theme ([[Build an AI]], 53K)
> - an emotional story ([[IT HELPS YOU CLEAN]], 12K at 92%)
>
> "Clean the X" is the most-cloned format of the season and has entered its variant phase. Co-op short horror is the rising genre. Players return because **time closes open loops** (offline earnings caps, growth timers, % meters, new maps), not because of daily-login streaks.

**Evidence levels:** `PLAYED` = launched and played hands-on, visiting shop/sell/upgrade/index. `INSPECTED` = store and page examined. `CHART-ONLY` = chart tile + API data + description.
**Audio caveat:** the research tooling captures the screen only, so **no audio was heard**. Audio observations are marked *inferred*.
**Links:** `[[Wikilinks]]` point to notes in `knowledge-graph/` (open that folder in Obsidian). The evergreen "why" lives there; this file is the dated "what".

---

## 1. What I looked at

| Source | What it showed on 12/13 |
|---|---|
| **Top Trending** | Adopt Me (advent Day 13), **Snipe For Animals**, Road to Area 51, **Build an AI**, Patrol Sim, Anime Pixel Legends (694K), Link Start, **Burn Every Pixel**, Christmas updates |
| **Up-and-Coming** | Make a Story!, **DONT SLIP**, For Glory, **Horror Stories [The Hob]** (62K, 97%), Be a Sniper |
| **Top Playing** | **Steal An Egg** (468K), Brookhaven, Blox Fruits, Dandy's World, MM2, Fisch |
| **Fun with Friends** | dominated by co-op horror |
| **Top Earning** | Rivals, Adopt Me, Anime Pixel Legends, Blox Fruits, Anime Adventures, Fisch, STAND OUT (live-service: contrast group) |
| **Top Rated** | Chicken Farm 99%, Steal a Superpower 99%, Missiles vs Cities 99% |
| **For You** (personalised) | about 35 short-session sims: Roll a Username, +1 Heat a Knife, Burn Every Pixel, Roll for Cars, Clean The Ballpit, Dig the Desert, Ant Evolution, Depth Incremental, Build a Bakery, Sell Lemons, Cosmic Incremental, Larp to Millionaire, Chop a GIANT Tree… |
| **Search "clean"** | 14+ "Clean the X" games. Autocomplete demand: *horror, 2 player, anomaly, backrooms, pool* |

73 games were pulled from public APIs into `snapshots/2026-12-13/games.csv` (players, like %, visits, created/updated dates, max players, passes and prices).

## 2. Big-picture findings

1. **Speed is the moat.** The median top short-session game here was created in **Oct–Nov 2026** and updated **within 48 hours** of the snapshot. Several shipped a new map every 1–2 days at launch. → [[Content Cadence]]
2. **One loop, many costumes.** Almost every game is [[Core Loop Collect Sell Upgrade]]. What differs is the *verb*, the *bottleneck stat* and the *twist*.
3. **Twists beat clones.** In the cleaning cluster, the original holds 92% likes, pure clones get 55–71% and near-zero players, while new-setting or new-emotion variants succeed. → [[Clones Lose Twists Win]], [[Trend Lifecycle]]
4. **Players come back without dailies** through stacked soft pulls: unfinished % meters, capped offline earnings, growth or training timers, limited events, visible next zones, friends. → [[Come-Back Without Dailies]]
5. **Monetization is a ladder**, and the big winners are *not* the most aggressive. Snipe For Animals had only two 149 R$ passes. Steal An Egg runs a full 3 R$ → 3,499 R$ ladder with odds shown. → [[Price Ladder]], [[Ethics and Guardrails]]
6. **Small servers (5–8 players)** are the norm for short-session sims: co-op and visible neighbours, not crowds. → [[Co-op Small Servers]]

---

## 3. Categories

Each category lists what it is, what it takes, what was seen and why it works. Per-game notes in `knowledge-graph/games/` go deeper.

### 3.1 Chore / cleaning sims: "Clean the X"  → [[Clean Everything]]
**What it is:** clear an absurd, giant mess bit by bit with ever-bigger tools. Sell the mess, upgrade, finish rooms and maps.
**Games:** [[Clean The Ballpit]] `PLAYED` (14K, 92%, 59M visits, the original) · [[Clean a Pool]] (33K) · [[IT HELPS YOU CLEAN]] `PLAYED` (12K, 92%) · [[Sweep The Moon]] (5K, 98%) · [[Clean The Bugs]] · [[Clean The Stadium]] · [[Clean The Backrooms Anomaly]] · [[Roomba Clean the Backrooms]] · [[Clean The Foampit]] · [[Clean the Glitter]] · [[Clean The Desert]] · [[Clean all the Leaves]] · [[Clean 'Em All]] · [[Dig the Desert]] (9K)

**Hands-on (Clean The Ballpit):**
- **Premise:** a note from Mom says she ordered a "small box" of balls, and the house is flooded.
- **Controls and progress:** first-person click-to-grab. The room % moves 0.10% per ball. A micro-quest says "Grab 10 balls".
- **Economy:** the bag holds 15. Sell at the laundry basket for $0.10 per ball. Upgrades are priced on the wall: Grabber Claw ×4 for $2, Big Scoop ×24 for $20.
- **Join and menus:** a badge arrives on join. The menu holds Journal, Maps, Collection, Leaders and Map Pass.
- **Store:** best sellers are **Infinite Bag 259** and **Auto Sell 179**. Also a Comet boost (15 R$ for 10 min) and an Everything Bundle (599, "save 20%").
- **Pacing:** a loading tip hints at rare balls before you play.

**Visual:** colourful mess over a realistic space, and the cleaned contrast is the reward. **Mechanical:**
- one verb
- a bag bottleneck
- tool tiers
- % meter
- rare items hidden in the mess

**Audio (inferred):** pops and ticks on pickup, a cash chime on sale.
**What it takes:** low–medium. The hard part is performance with thousands of objects. A first map takes about 1–2 weeks, then each new map is cheap if levels are data-driven.
**Right:** instant premise, a visible % on every click, the next tool priced on the wall, and a map-drop cadence.
**Wrong / risk:** trivially clonable, finite without new maps, and the last-percent hunt gets tedious.
**Why it works:** [[Order From Chaos]], [[Goal Gradient Effect]], [[Flow and Low Cognitive Load]], [[Variable Ratio Reinforcement]] (rares), [[Juice and Sensory Feedback]].
**What brings players back:** the unfinished %, new maps every few days, co-op with friends.
**Trend stage:** **variant phase**. The pure loop is saturated. Winners add a new *place* (pool, Moon, stadium) or a new *emotion* (story horror).

### 3.2 Erase / destroy everything  → [[Erase Everything]]
**Games:** [[Burn Every Pixel]] `INSPECTED` (13K, 94%) · [[Hammer Million Nails]] (11K, 71%) · [[Melt Uranus]] (4K)
**What it is:** cleaning's destructive cousin. Burn, paint, hammer or melt *every* unit of a huge target with escalating weapons and abilities, co-op bosses and worlds.
**Seen:**
- **Thumbnail:** Burn Every Pixel's icon is an hourglass reading "SOON", an update teaser used as the thumbnail.
- **Store:** 15 passes from a 12 R$ Auto-Fire tripwire up to 249. Every pass description reads like a mini-ad.
- **Cross-promotion:** the game points players to a sister game.

**Why it works:** spectacle ([[Juice and Sensory Feedback]]) + total-completion drive ([[Completion and Collection Drive]]). **Risk:** grids that lag. Hammer Million Nails' 71% likes suggests a thin loop.

### 3.3 "+1 per click" evolution  → [[Plus One Evolution]]
**Games:** [[+1 Heat a Knife]] `PLAYED` (14K, 86%) · [[+1 Stand Evolution]] · [[Slayer Evolution]] (97%, 20 passes) · [[Ant Evolution]]
**What it is:** each action adds +1 to a stat that transforms you or your item. Multiplier zones are gated by rebirths.
**Hands-on (Heat a Knife):**
- **Intro:** a cinematic of the maxed knife at **999,999,999°**, which sells the end fantasy before you've done anything ([[Future-Self Framing]]).
- **Event on join:** a popup for a scheduled "Admin Abuse + new content" event with a Notify Me button.
- **HUD and rebirths:** gift timer, Rebirth % and Auto Slice 79 R$. Rebirth pedestals in the world are labelled 1×/15×/60×/300×.
- **Weak onboarding:** I couldn't find what heats the knife in a short session. The objective arrow alone wasn't enough.

**Why it works:** [[Exponential Numbers]], [[Rebirth and Prestige]]. **Weakness:** thin loop, numbers-only progress, and pass ladders up to ×256 power.

### 3.4 Incrementals / idle  → [[Incremental Idle]]
**Games:** [[Depth Incremental]] (7K, 97%) · [[Cosmic Incremental]] · [[AFK Sorting]] · [[Merge and Mine]] · [[Pickaxe Drop]] · [[Capybara Mine]] · [[Potato Empire]] · [[Chop a GIANT Tree]]
**What it is:** numbers go up across layered upgrades, prestige and offline gains, given a *place* to travel through (down a pit, up through cosmic stages: dust cloud → asteroid → … → universe).
**Notable:**
- Offline earnings are near-universal.
- AFK Sorting uses real sorting algorithms as the collectible, and its time boost resets if you're offline more than 2 minutes (a loss-aversion hook).
- Roblox Plus perks (+10–20% cash or luck) appear in descriptions.

**Why it works:** [[Exponential Numbers]], [[Zeigarnik Effect]], [[Offline Earnings Cap]].

### 3.5 Tycoon-lite: "Build / Sell a X"  → [[Build or Sell Tycoon-Lite]]
**Games:** [[Build an AI]] `PLAYED` (53K, Top Trending) · [[Build a Bakery]] (38K, 98%) · [[My Gun Store]] (97%) · [[Sell Lemons]] (512M visits) · [[Build A Rocket]] · [[Fix the Planet]] · [[Larp to Millionaire]] · [[Chicken Farm]] (99%) · [[Missiles vs Cities]] (99%)
**Hands-on (Build an AI):**
- **Welcome back:** "You were away 43 h 51 min, earned $274,230. Earns 5% while away up to 8 hours; time past 8 h did not count." The free **Collect** button sits beside **Claim 5× for 99 R$**.
- **Parts shop:** an in-game computer with a RIGSTOCK parts website. Each card shows compute, watts, RAM, "pays for itself in about 1 min" and warehouse locks. Orders come with a 29-second delivery tracker. The box arrives at the door and you carry it in.
- **Constraints:** a power budget, room heat ("Room 30 °C: getting warm, open a door") and slot bars per room.
- **Training:** "Gen 4 Analyst, about 6 h 15 min" with a **test in 6:14:57**, plus "Next rival: Squiddo, 70 Smarts to go".
- **Personality:** a terminal shows the AI's increasingly competent, joking replies to customers.

**Visual:** warm brick loft and an OS-style UI. **Audio (inferred):** fans and hum scaling with rigs.
**Right:**
- a timely theme
- deep systems shown entirely through diegetic UI
- ROI labels on every part
- textbook return design: capped offline earnings, a multi-hour test, a closable rival gap

**Wrong:** heavy reading for young players. Close buttons were hard to hit. 88% likes is lower than peers.
**Why it works:** [[Sunk Cost and Endowment]] (your named model), [[Resource Constraints]] (autonomy), [[Flavor Text Feed]] (humour), [[Multi-Horizon Timers]].
**Lesson:** tycoons win on **theme timeliness + a fantasy of scrappy-to-huge**.

### 3.6 RNG / roll / case collecting  → [[Roll and Collect RNG]]
**Games:** [[Roll for Cars]] (14K, 99%) · [[Roll a Username]] · [[Dream Car Collection]] · [[Roll a Mei Mei]] · [[Jule's RNG]] (99%, 1M+ votes) · [[SCASE]] · [[Scratch It]] (66%) · [[My Billionaire RaceTrack]] · [[Chop a GIANT Tree]] (odds up to 1 in 6 quadrillion)
**What it is:** press roll, watch the reveal, collect rarities that earn or show off. Collectibles here are cars, usernames, auras, creatures and skins.
**Why it works:** [[Variable Ratio Reinforcement]], [[Reward Prediction Error]], [[Rarity as Status]], [[Odds Display]].
**Risk:** gambling-adjacent loops (cases, scratch cards) get the lowest like rates and the most policy scrutiny. → [[Paid Random Items]], [[Ethics and Guardrails]]

### 3.7 "Steal a X" social theft  → [[Steal a Thing]]
**Games:** [[Steal An Egg]] `PLAYED` (**468K**, 13.2B visits, 91%) · [[Steal a Superpower]] (99%) · [[Criminal Simulator]] (26K, 23 passes)
**Hands-on (Steal An Egg):**
- **Base:** a fenced base with an "Unlock $250" sign and giant pets labelled by weight ("6,402,880 Kg"). It also holds a Fuse Machine (0/3) and a SELL stand.
- **Onboarding:** a red arrow path leads to wild eggs.
- **Designed first failure:** you try to steal, the guardian wakes, and "You don't have enough speed!" tells you exactly what to grind.
- **Gated zones:** some zones say "REQUIRES 2.5M SPEED".
- **Index:** "???" silhouettes, 8 per world, 142 total, with claimable set rewards.
- **Shop:**
  - the full ladder: **2× speed for 3 R$** → speed packs up to 2,999
  - a limited egg with **odds shown** and a 50-pack at 3,499 R$ with the "was 5,959" price crossed out
  - weekly stock with a "BEST VALUE" tag
  - a real plushie + exclusive pet with a "22,593 LEFT" counter
  - treadmill upgrade for **15 R$ or $15K** (dual pricing)

**Why it works:** risk/thrill + [[Loss Aversion]] (defend your base) + [[Collection Index]] + [[Layered RNG Reveal]] + an expert [[Price Ladder]].
**Comes back for:** eggs growing (timers), set completion, limited eggs, protecting and flexing the base.

### 3.8 Shoot / throw / snipe collectors (distance = rarity)  → [[Shoot or Throw Collector]]
**Games:** [[Snipe For Animals]] `PLAYED` (**166K**, 96%, about 4 weeks old) · [[Throw Food for Chiikawas]] (98%) · [[Catch A Sandworm]] · [[Shoot Poop for Monsters]] (72%) · [[Tiny Snipers]] (PvP, contrast)
**Hands-on (Snipe For Animals):**
- **Lane and range:** a long biome lane with a floating **MAX RANGE** marker, so the progression is the visible distance you can reach.
- **The reveal on every hit:**
  1. a luck banner
  2. an egg spin with the odds shown ("1 in 30")
  3. a size roll ("LARGE")
  4. a creature card (+$6/s)
  5. a toast: **"GOLD LARGE CHICK · 1 in 667 · GREAT LUCK!"**
- **Pens and neighbours:** the animal goes in your pen. Neighbours' billboards show **$184B/s** against your $0/s.
- **Timers:** weather ("Blizzard in 5:xx"), an event machine ending in 5 days, a free chest.
- **Monetization:** only ×2 Range and ×2 Money passes (149 each).

**Why it works:** skill + stat + lottery in one action ([[Trained Reach Stat]], [[Variable Ratio Reinforcement]], [[Social Comparison]]).
**Trend stage:** **early variant phase**. Re-skins (poop, food, worms) are already out. A fresh-twist entry still has room.

### 3.9 Short co-op horror / anomaly  → [[Co-op Story Horror]]
**Games:** [[Horror Stories The Hob]] (62K, **97%**) · [[DONT SLIP]] (20K) · [[IT HELPS YOU CLEAN]] `PLAYED` · [[Clean The Backrooms Anomaly]] · [[Make a Story]] · [[13 Days to Escape]]
**Hands-on (IT HELPS YOU CLEAN):**
- **Lobby:** party-queue doors (0/4, "Starting at 0%" chapter progress) and trophy counts over heads.
- **Opening:** a VHS-style cold open in which a glowing, glitchy companion welcomes you back to your messy room.
- **Cleaning:** hold to vacuum, sort into ×2/×1 bins, rooms gated by clean %, a clean dial with gift milestones. The companion praises you ("YOU'VE GOT IT!").
- **Lore:** illustrated storybooks ("The Long Sleep") reveal the theme. People who stopped getting up were changed, and the only way out is to "get up, pick something up". **The horror mirrors the cleaning loop.**

**Why it works:** [[Shared Fear]] + [[Meaning Layer]] + [[Curiosity Gap]] + [[Party Queue Lobby]].
**Insight:** chores inside horror (Horror Stories' "do the chores, play hide and seek, get the power back on") is a repeated pattern. Mundane tasks create the calm that makes scares land.

### 3.10 Journey / survival runs  → [[Journey and Survival Run]]
**Games:** [[Road to Area 51]] (104K, Top Trending) · [[13 Days to Escape]] (20K) · [[Build a Car to Go Far]]
**What it is:** "get to X" or "survive N days" with a crew, upgrading a vehicle or gear. Mythic destinations make good titles.

### 3.11 Job / role sims  → [[Job and Role Sim]]
**Games:** [[Patrol Sim]] (40K, 94%) · [[My Gun Store]] · [[Criminal Simulator]] · [[Be a Sniper]]
**What it is:** recognisable jobs with clear verbs (traffic stops, building and selling, contracts) and rank ladders.

### 3.12 ASMR / satisfying toys  → [[ASMR and Satisfying Toys]]
**Games:** [[ASMR Game]] · [[Squish it]] · [[AFK Sorting]]
**What it is:** small audience on its own. The value is as a **layer** (sound packs, squish feedback) inside other formats.

### 3.13 Contrast: long-term live-service RPG / social  → [[Live-Service RPG]]
[[Anime Pixel Legends]] (694K), [[Adopt Me]] (479K), [[Blox Fruits]] (214K), [[STAND OUT]]. These dominate **earnings** with summons, raids, trading and seasons. They're not short-session, but their retention tools (events, collection) are worth borrowing.

---

## 4. Cross-cutting mechanics seen this week
| Mechanic | Where | Note |
|---|---|---|
| Capped offline earnings with stated rule | Build an AI, most incrementals | [[Offline Earnings Cap]] |
| Designed first failure | Steal An Egg | [[Designed First Failure]] |
| Layered RNG reveal with odds | Snipe For Animals, Steal An Egg | [[Layered RNG Reveal]] |
| Neighbour income billboards / next rival | Snipe For Animals, Build an AI | [[Public Status Displays]] |
| In-world priced upgrades | Clean The Ballpit, Snipe For Animals | [[Diegetic UI]] |
| Map/world drops every few days | Clean The Ballpit, Depth Incremental, Steal a Superpower | [[Content Cadence]] |
| Like-milestone codes or maps | Clean The Bugs, Larp to Millionaire, Roll a Mei Mei, STAND OUT | [[Social Growth Hooks]] |
| Future-self intro cinematic | +1 Heat a Knife | [[Cinematic Moments]] |
| Companion + lore books | IT HELPS YOU CLEAN | [[Companion Character]], [[Lore Collectibles]] |
| Tripwire micro-prices (3–15 R$) | Steal An Egg, Burn Every Pixel, Clean The Ballpit | [[Tripwire Micro-Price]] |
| Convenience passes (infinite bag, auto-*) | Clean The Ballpit, Heat a Knife, IT HELPS YOU CLEAN | [[Convenience Passes]] |
| "Inspired by X on Steam" | Sweep The Moon, Fix the Planet | translating indie PC hits |

## 5. Why these games pull people back (summary of the psychology)
- **Unpredictable rewards** keep every action hopeful → [[Variable Ratio Reinforcement]], [[Reward Prediction Error]]
- **Visible nearness to a goal** speeds people up → [[Goal Gradient Effect]]
- **Unfinished things nag** → [[Zeigarnik Effect]]
- **Free head starts** create commitment → [[Endowed Progress Effect]]
- **Turning mess into order** feels like control → [[Order From Chaos]]
- **Watching yourself get powerful**, in numbers growing by ratios → [[Competence and Mastery]], [[Exponential Numbers]]
- **Seeing others ahead**, with a closable gap → [[Social Comparison]], [[Rarity as Status]]
- **Avoiding loss** beats seeking gain → [[Loss Aversion]] (offline caps, theft)
- **Absurd, harmless humour** makes it shareable → [[Benign Violation and Absurd Humor]]
- **Meaning and shared fear** make it memorable → [[Meaning Layer]], [[Shared Fear]]

## 6. Opportunities (as of this week)
1. **Clean/erase + timely theme + meaning layer.** The cleaning loop is proven but saturated as a pure reskin.
2. **Distance-rarity collector** with a fresh projectile and creature theme. The format is in the early variant phase.
3. **Timely-theme tycoon-lite** in the style of Build an AI: scrappy to huge, constraints, funny output feed, capped offline earnings.
4. **Chore-horror** where the chore *is* the story.

See `concept-playbook.md` for how to turn any theme into concrete game options with these formats.

## 7. Method and limits
- One evening snapshot (US). Player counts swing by time of day.
- The For You feed is personalised. Charts are the market signal.
- Played sessions were short (3–8 minutes each). Late-game systems are inferred from UI, shops and descriptions.
- Audio not captured.
- A misclick opened a pass purchase prompt in one game. It was closed, and **no purchases were made**.
