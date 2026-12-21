---
title: Concept Playbook: Theme → Game Options
type: evergreen
purpose: Procedure an agent follows when asked "make a game like these about <theme>"
---

# Concept Playbook (evergreen)

When the user says **"I want a game like the trending ones, but about <theme>"**, follow this procedure and return **several distinct options**, each scored and grounded in the knowledge graph. This doc doesn't change week to week. Inputs that do change (which formats are hot) come from the **newest snapshot**.

## Step 0: Load context
1. Open the **newest** `YYYY-MM-DD_*.md` report and `knowledge-graph/snapshots/Snapshot <date>.md`. If the newest is over two weeks old **or** doesn't cover the theme's likely formats, refresh first (`_TEMPLATE.md`). Note which formats are **rising** (best), **in variant phase** (need a twist) or **saturated** (avoid unless the twist is huge).
2. Skim `knowledge-graph/Formats Index.md`.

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
| [[ASMR and Satisfying Toys]] | squish / pop / sort | a tactile material or object |
| [[Build or Sell Tycoon-Lite]] | buy / place / earn | a business or machine to grow, scrappy to huge |
| [[Clean Everything]] | grab / sweep / vacuum | a mess at absurd scale |
| [[Co-op Story Horror]] | survive / do tasks | a fear or tension with a story |
| [[Erase Everything]] | burn / smash / hammer | a target that's fun to obliterate |
| [[Grow and Evolve]] | eat / grow / evolve | a creature or thing that changes form as it grows |
| [[Incremental Idle]] | buy generators | a journey or engine (down, up, bigger) |
| [[Job and Role Sim]] | work a role | a recognisable job |
| [[Journey and Survival Run]] | travel / survive | a mythic destination |
| [[Live-Service RPG]] | quest / fight / trade | a deep world worth months (rarely a fit for a small team; contrast only) |
| [[Plus One Evolution]] | click +1 | a stat that's funny to scale absurdly |
| [[Roll and Collect RNG]] | roll | many collectible variants with rarity |
| [[Shoot or Throw Collector]] | aim / launch | targets that could live at a distance |
| [[Steal a Thing]] | sneak / steal | ownable objects worth guarding |

**If no format note fits the theme,** research the closest format first (three dissections, `../system/RESEARCH.md`) and write its note before scoring. When a new format note is added, add a row here and in the Formats Index.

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

Present options ranked, recommend one, and say what you'd prototype first (usually the core verb + first 60 seconds). Save as `games/<game>/research/OPTIONS.md`. The picked format's top live game becomes the inspiration (unless the user named one): next is stage 1b in `../system/README.md`.

## Step 5: Guardrails
Check each option against [[Ethics and Guardrails]] and the primer's platform rules. Never reuse another game's name, characters or art. Copy formats, not identities.

A worked example (theme "vibe coding", with 2026-12-13 format heat) is in `concept-playbook-example.md`. Read it only if the template above is unclear.
