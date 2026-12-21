# Third user review (2026-12-14 evening): depth, intent and the spamming player

> **Partly replaced (2026-12-16):** simplicity outranks stacking on-screen reasons to stay (seventh and eighth reviews).

The user played build v42 themselves. This file records what they saw, **why our process missed each point**, and the **process rules** that follow.

The game-design answers are deliberately **not** decided here. The user said: "I don't want you to just blindly add these things… these should be rules you derive from researching." Every design rule must come from the live-data research described below. The hypotheses section lists what that research has to confirm or reject.

## What the user observed

| # | Observation (user's words, condensed) | Area |
|---|---|---|
| 1 | It welcomes new players with a reward every few seconds, but nothing keeps anyone past a few minutes: "just sitting there pressing E at the range and not really doing anything else." | Gameplay loop |
| 2 | Throwing has no variation, so spamming E is optimal and gets boring. | Core verb |
| 3 | Wants better progression and things that feel rewarding: something from hitting the Yeti; farther critters giving a rarer, unskippable reveal; variants such as shinies or alternate versions; a "rarity facade"; maybe different worlds. These are **examples to research, not a spec**. | Progression, rarity |
| 4 | "What is it someone might want from a game like this?" Probably a really rare animal. Imagine players' journeys from joining to playing an hour straight. What do they want to see or feel they've achieved, tangibly? | Player motivation |
| 5 | Information is shown as big centre text (e.g. MAX RANGE). Visualise it so it takes less screen but still informs. "Think about this for all elements" and document why it works. | Information design |
| 6 | Claude-made Roblox games have lots of bloom and few *intentional* effects. Think about what this environment would really have and what makes it look real. | Lighting, VFX |
| 7 | The UI agent should have checked several viewpoints of the common map spots, and the font, wording and what information the user needs. It should also add Roblox purchases that give an advantage. | UI scope, monetisation |
| 8 | Spammers skip the animations, so they miss the reward moments we built. "People want a dopamine fix or they want to rush through… expect them to spam," and design so they actively chase the rush. This affects gameplay, animation and review. | Spam-proof reward design |
| 9 | Research must use **live data**. Grow a Garden and Steal a Brainrot are old and no one plays them now. | Research sources |
| 10 | "The font reads as AI still… the normal default one that AI uses." The UI agent didn't change it, and the reviewer should have caught it from its knowledge of real games. | Font, AI tells |
| 11 | "Above all else… document all of this," so the first pass of the next game is as good as the last pass of this one. | Process |

**Verified fact for #10:** `GameClient` line 25 is `local FONT = Enum.Font.FredokaOne`, and `AliveClient` uses it too. Fredoka One is the go-to font for AI-generated "cute game" UIs.

## Why each was missed

| # | Root cause in our process |
|---|---|
| 1, 2, 4 | **We designed the first 60 seconds and stopped.** Every brief, review persona and capture covered the first screen and first minute ("would I stay?"), and nobody simulated minutes 5–60. The economy simulation measured *time to each tier*, not *what the player does* between tiers. The Researcher studied visuals and the first 60 seconds of other games, not their full loop. |
| 2 | **Nobody owned the core verb.** Gameplay tuned the economy, UI tuned the button and Animator tuned the critters, but no role asked whether pressing E the 500th time is still interesting. No rubric line covered verb depth: aim, skill, timing, choice or risk. |
| 3 | **Rarity existed only as numbers.** We had odds and finishes, but no *felt* rarity ladder: escalating reveals, unskippable top tiers, visible variants, collection gaps. Our reviewers judged the static look of a reveal, not how the 1-in-5000 feels compared with the 1-in-2. |
| 5 | **We added a message per feature instead of designing information.** Each feature added its own centre-screen text. No rule asked which channel each piece of information should use (in-world marker, edge chip, icon, sound, colour). |
| 6 | **Default effects plus a bloom "polish" pass.** Glow was treated as quality. No one asked what light and air a real snowy evening has (low sun, blue shadows, breath fog, snow sparkle, wind-blown powder), or limited bloom to things that would really glow. |
| 7, 10 | **The UI brief was a list of layout fixes.** It asked for centring, sizing and overlaps, so the agent did exactly that. Font choice, wording, viewpoints of the common spots, information needs and purchases weren't in the brief. The reviewer's list of AI tells had no font entry, and nobody gave it the list of fonts AI defaults to. |
| 8 | **Animations were reviewed in isolation, at human pace.** Captures fired one throw at a time and waited. No playtest held E down. Tap-to-skip applied to every reveal, so a spammer skipped all of them, including the ones meant as the payoff. |
| 9 | **Stale examples in memory.** The researcher defaulted to famous titles from memory and old trend notes, not to the live chart. |
| 11 | **Lessons were stored as fixes, not as principles.** The cycle log recorded what changed, but the agent briefs for the next game didn't change shape, so a new game would repeat these misses. |

## Hypotheses for research to confirm or reject (NOT yet rules)

- **H1:** Front-page collectors keep hour-long players with several overlapping loops: seconds (hit), minutes (an upgrade or a rare catch), a session (a new zone, world or event), and days (dailies, limiteds, collection).
- **H2:** The core verb needs at least one skill or choice axis (aim, charge, timing, target choice, risk), or it collapses into spam.
- **H3:** Rarity is sold through escalating presentation: a longer and louder reveal as the tier rises, top tiers unskippable, server-wide announcements, and visible variants (shiny, sized, mutated).
- **H4:** Reward moments must be designed for players who spam. Input is buffered or ignored while a high-tier moment plays; common tiers resolve instantly; spamming doesn't skip what matters.
- **H5:** Information is shown in the cheapest channel that works: in-world first, then edge chips and icons, then sound and colour; centre text only for a rare top moment.
- **H6:** Paid advantages on the front page are mostly speed, luck and auto-play multipliers sold as gamepasses or products, always with a free path. This must be checked against our Ethics and Guardrails note.

## Research brief for the Researcher (next window)

- **Live data only:**
  - **Sources:** the current Roblox Charts (Top Trending, Top Playing Now, Up-and-Coming); live player counts; 2026 games, not 2025 hits.
  - **Excluded:** Grow a Garden and Steal a Brainrot are explicitly out, as is anything past its peak. Name the sources and dates.
- **Pick 4–6 live games** adjacent to our format: throwing, sniping, catching, collecting, idling. For each, document the **full loop at 1 minute, 10 minutes and 60 minutes** from real gameplay: long videos, live streams and the store page, plus playing them where allowed. Never buy or exploit.
- **For each game, capture:**
  - the core verb's skill or choice axes;
  - the rarity ladder and how each tier is *presented*, with frame strips;
  - what is skippable and what isn't;
  - information channels: what is said in-world, at the edges, in the centre;
  - the font and wording;
  - lighting and effects intent;
  - the gamepasses and products and what they give.
- **Write 3–5 player journeys** for our game: a 13-year-old grinder, a rare-chaser, a social player, and a player who spams E. Cover join → 1 min → 10 min → 60 min: what they want, what they feel they've achieved, what they can show others.
- **Output:**
  - the hypotheses above confirmed or rejected with evidence;
  - new, evidence-backed rules in the knowledge graph (`docs/trends/knowledge-graph/`);
  - visual refs in `media/refs/loops/`, `media/refs/rarity/`, `media/refs/info_design/`, `media/refs/lighting/`, `media/refs/fonts/`.

## Addendum: the user's framing of the list, and "every second"

**How to treat the user's list.** It is *directional*: a way of thinking, so nothing is missed. It is not a spec. Research findings should **add to it and delete from it**. Record each addition or deletion with its evidence in the research output, under "Changes to the user's list".

**Core insight to research and expand:** front-page games pull the player in *every second*. There are only one or two real tasks, but many on-screen and in-world signals keep saying:
- **stay:** something is about to happen;
- **do this next:** a clear, near goal;
- **opportunity:** there's something here if you stay.

These are layered so that at any moment there's a reason not to leave.

**The Researcher must catalogue these signals** in the live games. Examples of the kind to look for, to confirm or reject:
- countdown chips;
- progress bars that are nearly full;
- "!" badges;
- server-wide rare-catch announcements;
- other players' visible rewards;
- glowing un-collected items;
- event teasers;
- the next-unlock preview;
- streaks;
- nameplates showing others' rares.

For each, explain the **psychological mechanism**:
- the goal-gradient effect;
- variable-ratio reward;
- the Zeigarnik effect (unfinished tasks stick in the mind);
- social comparison;
- loss of a streak;
- anticipation;
- collection completion.

Then explain how strongly it works for **13–17-year-olds**.

**Ethical guardrail.** These players are minors. Engagement signals are fine when they point at **real** things: real timers, real other players, real odds. Anything fake fails, and so does pressure that targets spending:
- fake scarcity;
- fake players or announcements;
- countdowns to nothing;
- loss-aversion pressure on purchases;
- dark patterns in purchase flows.

Every "keep playing" signal must pass `docs/trends/knowledge-graph/principles/Ethics and Guardrails.md`. The Reviewer checks this explicitly.
