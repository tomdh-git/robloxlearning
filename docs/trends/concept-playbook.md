---
title: Concept Playbook: Theme → Game Options
type: evergreen
purpose: Procedure an agent follows when asked "make a game like these about <theme>"
---

# Concept Playbook (evergreen)

When the user says **"I want a game like the trending ones, but about <theme>"**, follow this procedure and return **several distinct options**, each scored and grounded in the knowledge graph. This doc doesn't change week to week. Inputs that do change (which formats are hot) come from the **newest snapshot**.

## Step 0: Load context (5 minutes)
1. Read `roblox-primer.md` if you're new to Roblox.
2. Open the **newest** `YYYY-MM-DD_*.md` report and `knowledge-graph/snapshots/Snapshot <date>.md`. Note which formats are **rising** (best), **in variant phase** (need a twist) or **saturated** (avoid unless the twist is huge).
3. Skim `knowledge-graph/Formats Index.md`.

## Step 1: Mine the theme
Write down, for the theme:
| Prompt | Example answers |
|---|---|
| **Verbs**: what do people *do* in this world? | type, prompt, debug, ship, deploy, scale |
| **Objects / collectibles**: what can be piled up, ranked or owned? | apps, bugs, prompts, AI models, GPUs, users |
| **Messes**: what's chaotic and satisfying to clean? | spaghetti code, bug infestations, tangled cables |
| **Places**: where could it happen, absurd scale welcome? | bedroom desk → garage → startup office → datacenter → the cloud |
| **Status symbols**: what would players brag about? | unicorn valuation, a 1-in-a-million app, a 10× engineer title |
| **Fears / tensions**: what's scary or stressful? | deadline at 3 am, production outage, the bug that won't die |
| **Humour hooks**: what's absurd about it? | AI confidently writing nonsense, "it works on my machine" |
| **Audience literacy**: will a 10–14-year-old get it? | partially, so lean on universal jokes (bugs, robots, money) |

## Step 2: Map the theme onto formats
For each format in [[Formats Index]], ask: *does one of the theme's verbs naturally fit this format's core verb?* Keep the 4–7 best fits. Use each format note's **"How to re-theme it"** section.

| Format | Core verb | Good fit when the theme has… |
|---|---|---|
| [[Clean Everything]] | grab / sweep / vacuum | a mess at absurd scale |
| [[Erase Everything]] | burn / smash / hammer | a target that's fun to obliterate |
| [[Plus One Evolution]] | click +1 | a stat that's funny to scale absurdly |
| [[Incremental Idle]] | buy generators | a journey or engine (down, up, bigger) |
| [[Build or Sell Tycoon-Lite]] | buy / place / earn | a business or machine to grow, scrappy to huge |
| [[Roll and Collect RNG]] | roll | many collectible variants with rarity |
| [[Steal a Thing]] | sneak / steal | ownable objects worth guarding |
| [[Shoot or Throw Collector]] | aim / launch | targets that could live at a distance |
| [[Co-op Story Horror]] | survive / do tasks | a fear or tension with a story |
| [[Journey and Survival Run]] | travel / survive | a mythic destination |
| [[Job and Role Sim]] | work a role | a recognisable job |

## Step 3: Build each option
For each option fill in this template:

```markdown
### Option N: <Title using a Title Formula>
- **Format:** [[...]] (+ blend if any) · **Trend stage:** rising | variant | saturated (from the newest snapshot)
- **One-sentence premise:** <a kid could repeat it>
- **Core loop:** act → collect → convert → upgrade → unlock
- **Bottleneck stat:** <range/speed/capacity/compute…>
- **Twist (why it isn't a clone):** <new emotion / new fantasy / new mechanic>
- **First 60 seconds:** <scripted steps>
- **Come-back hooks:** <3+ from Come-Back Without Dailies>
- **Signature moments:** <reveal / cinematic / status display>
- **Monetization sketch:** tripwire · convenience · multiplier · consumable (prices)
- **Psychology it leans on:** [[...]], [[...]]
- **Build scope:** S (1–2 wk) / M (3–6 wk) / L (6+ wk), and the hardest tech piece
- **Risks:** <audience fit, IP, saturation, performance>
- **Score:** see rubric
```

Name titles with [[Title Formulas]]. Use [[One-Sentence Premise]] as the bar.

## Step 4: Score and rank
Score 1–5 each. Total out of 40.
| Criterion | 5 means… |
|---|---|
| **Premise clarity** | understood from the title alone |
| **Format heat** | format rising now (from the newest snapshot) |
| **Twist strength** | clearly different emotion or fantasy, not a reskin ([[Clones Lose Twists Win]]) |
| **Loop fit** | the theme's verb *is* the format's verb |
| **Retention hooks** | 4+ natural come-back pulls |
| **Monetization fit** | obvious, fair convenience and multiplier products |
| **Build cost (inverse)** | shippable in ≤2 weeks with fast content drops |
| **Audience fit** | works for kids on mobile without reading |

Present options ranked, recommend one, and say what you'd prototype first (usually the core verb + first 60 seconds).

## Step 5: Guardrails
Check each option against [[Ethics and Guardrails]] and the primer's platform rules. Never reuse another game's name, characters or art. Copy formats, not identities.

---

## Worked example: "vibe coding"
*(Example output using the 2026-12-13 snapshot's format heat. Re-run Step 0 with the newest snapshot before reusing it.)*

**Theme mining:**
- **Verbs:** prompt, generate, debug, ship, deploy.
- **Objects:** apps, prompts, bugs, AI agents, GPUs, users.
- **Mess:** spaghetti code, bug swarms.
- **Places:** bedroom desk → startup office → datacenter → the cloud.
- **Status:** unicorn app, 10× dev.
- **Fear:** 3 am deadline, prod outage.
- **Humour:** confident-but-wrong AI, "works on my machine".

### Option 1: **Clean The Codebase** · [[Clean Everything]] (variant phase → needs twist) · *Score 31/40*
- **Premise:** your AI assistant "helped" overnight, and the whole office is buried in bugs. Squash them all.
- **Loop:** squash or vacuum bugs → jar fills → sell to the QA lab → better tools (rubber duck → linter → test-suite cannon → autonomous agent vacuum) → next floor (dev desk → office → server room → the cloud).
- **Bottleneck:** bug jar capacity. **Twist:** a chaotic AI-assistant companion who sometimes *spawns new bugs* when "helping". Comedy plus a light meaning layer about tools you can't fully trust. Rare "legendary bugs" (1 in 10,000) hide in the mess.
- **Hooks:**
  - % codebase clean per floor
  - nightly AI "commits" that add a fresh, rare-rich mess while you're away (capped)
  - new floor every few days
  - co-op with 4 friends
- **Money:** Infinite Jar, Auto-Sell, ×2 Cash, a 15 R$ "Coffee boost" for 10 min.
- **Psychology:** [[Order From Chaos]], [[Goal Gradient Effect]], [[Benign Violation and Absurd Humor]], [[Variable Ratio Reinforcement]].
- **Scope:** S–M. Mass bug instancing is the tech risk.

### Option 2: **Vibe Code a Startup** · [[Build or Sell Tycoon-Lite]] (timely-theme tycoons trending) · *Score 33/40*
- **Premise:** start with a laptop and a prompt. Vibe-code apps, ship them, grow from bedroom to unicorn.
- **Loop:** type a prompt (pick 2–3 idea cards) → AI "generates" an app with a quality roll → ship it → it earns users and $/s → buy GPUs, coffee machines, interns → bigger office.
- **Constraints:** compute, coffee (energy), server load ([[Resource Constraints]]).
- **Twist:** a [[Flavor Text Feed]] of hilarious generated apps and user reviews, plus a launch-day **reveal** (app store rating roll).
- **Hooks:**
  - apps earn offline up to 8 h ([[Offline Earnings Cap]])
  - multi-hour "model training" upgrades
  - "next rival startup: 300 users away"
  - leaderboard of valuations
- **Money:** ×2 Users, Auto-Ship, Skip Training, 3 R$ "Double Coffee" tripwire.
- **Psychology:** [[Sunk Cost and Endowment]], [[Competence and Mastery]], [[Social Comparison]], [[Zeigarnik Effect]].
- **Scope:** M. Content is mostly writing (funny app names and reviews) and data tables.

### Option 3: **Roll an App** · [[Roll and Collect RNG]] · *Score 28/40*
- **Premise:** roll a prompt and get a random app. Collect them all, from "To-Do List" (common) to "Self-Aware Toaster OS" (1 in 50M).
- **Loop:** roll → [[Layered RNG Reveal]] (category × quality × "goes viral" mutation) → place on your phone-shelf plot → $/s → luck upgrades.
- **Twist:** each app has a one-line joke description, and app combos unlock "startups".
- **Hooks:** [[Collection Index]] per category, luck weekends, limited holiday apps.
- **Risk:** RNG formats are crowded and gambling-adjacent. Keep paid rolls optional with odds shown.
- **Scope:** S.

### Option 4: **Snipe For Bugs** · [[Shoot or Throw Collector]] (early variant phase, strong) · *Score 32/40*
- **Premise:** bugs are escaping down the server corridor. Snipe them from as far as you can and keep them in your bug zoo.
- **Loop:** aim down a long server-rack lane with zones (local → staging → production → the cloud) → hit → reveal (species × size × "glitched" mutation) → zoo earns $/s → better debuggers, range training on test dummies.
- **Twist:** bug species are programming jokes (Off-By-One Worm, Null Pointer Moth, Infinite Loop Snake).
- **Hooks:**
  - "deploy storms" (weather) spawn rare bugs
  - visible MAX RANGE line
  - neighbour zoo billboards
- **Psychology:** [[Trained Reach Stat]], [[Variable Ratio Reinforcement]], [[Rarity as Status]].
- **Scope:** M.

### Option 5: **+1 Lines of Code** · [[Plus One Evolution]] · *Score 25/40*
- **Premise:** every click is +1 line of code. Evolve from a calculator to a sentient supercomputer.
- **Loop:** click → LOC → keyboard and monitor evolve visually → rebirth as "Senior", then "10× Engineer".
- **Twist:** your code literally builds a growing tower behind you ([[Future-Self Framing]]).
- **Risk:** thin loop. Needs strong visuals.
- **Scope:** S.

### Option 6: **SHIP IT (3 AM)** · [[Co-op Story Horror]] (rising genre) · *Score 30/40*
- **Premise:** it's 3 am, the demo is at 9. Fix the build with your team before *The Bug* finds you.
- **Loop:** do dev chores (restart servers, fix broken cables, feed the coffee machine) to raise the build % while the lights flicker and The Bug hunts by sound.
- **Twist and meaning:** burnout as horror. The office companion is an AI that "just wants to help" ([[Meaning Layer]], [[Companion Character]]).
- **Hooks:** chapter progress saved, lobby trophies, story logs ([[Lore Collectibles]]).
- **Scope:** M–L. Atmosphere and audio matter most.

**Recommendation (for this example):**
1. **Option 2 (Vibe Code a Startup)** for the timely-theme tycoon slot.
2. **Option 4 (Snipe For Bugs)** to ride a rising format with a fresh skin.
3. Prototype Option 2's first 60 seconds first: laptop → prompt cards → first app reveal → first income.
