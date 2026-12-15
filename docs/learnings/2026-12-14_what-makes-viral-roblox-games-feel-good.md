---
type: learnings
date: 2026-12-14
scope: capstone of the overnight research and build run
games_studied: [Snipe For Animals, Throw an Egg Into Space]
game_built: Snowball For Yetis
tags: [learnings, psychology, craft, audio, vfx, ui, ethics, design-rules]
---

# What makes viral Roblox games feel good (and how to make better ones)

This note gathers what one night of research and building taught us. It covers why the viral short-session games look, sound, feel and play the way they do; what that does to the people playing them; and how to turn it into better games. It is based on two games we played by hand ([[Snipe For Animals]], [[Throw an Egg Into Space]]), on the game we built (Snowball For Yetis, see `games/snowball-for-yetis/CONCEPT.md`) and on the build loops written up in [[2026-12-14_snowball-for-yetis_build-loops]].

The short version: **a viral game is a promise kept quickly and often.** The player is shown a goal, given one easy action, and paid back loudly within seconds. Then the game shows a bigger goal they can see but not yet reach.

---

## 1. The 60-second contract

A new player decides in under a minute whether to stay. Roblox's discovery algorithm watches that decision closely: early leavers sink a game, and players who stay and come back lift it ([[First 60 Seconds]], [[Session Shape]]). The first minute is a contract with four clauses:

1. **Show me the goal before I do anything.** (Future self.)
2. **Give me one thing to do and make it impossible to fail.** (Competence.)
3. **Pay me, loudly, within seconds.** (Reward.)
4. **Show me the next thing before I get bored.** (Momentum.)

### Throw an Egg Into Space, second by second (observed)
| Time | What happens | Clause | Why it works |
|---|---|---|---|
| 0 s | One giant "THROW! [E]" button, an arrow, "Throw your Egg!" | 2 | Nothing to read, one choice ([[Flow and Low Cognitive Load]]) |
| tap | Timing meter: "Tap at the TOP!", rainbow bar, a "GOOD" grade | 2 | A little skill, almost no failure ([[Competence and Mastery]]) |
| +1.6 s | Impact, "GREAT LUCK!", three progress pips | 3 | Anticipation is made visible ([[Goal Gradient Effect]]) |
| +3.6 s | Luck card | 3 | Second beat of the reveal ([[Layered RNG Reveal]]) |
| +6.6 s | Egg hatches, size stamp "BIG!" | 3 | The payoff, with a surprise size ([[Reward Prediction Error]]) |
| +10.6 s | "Click to place your Pet!", a giant arrow to the hotbar, a badge toast | 4 | The reveal hands straight off to the next action ([[Badges on Join]]) |
| ~+15 s | Money goes $2 → $9 at +$2/s | 3 | Instant passive income ([[Passive Income Plot]]) |
| next | "Walk to the bar to get stronger!" with floor chevrons | 4 | One instruction at a time ([[Onboarding Guide Path]]) |

### Our onboarding in Snowball For Yetis
| Time | What happens | Clause |
|---|---|---|
| 0 s | Spawn close to the deck (z −8, moved from z −30 after loop 1), facing a bright corridor. The giant Yeti stands at the far end. | 1 |
| 0–5 s | Giant objective "Walk up to the THROW DECK!" with an arrow beam | 2 |
| on the deck | Lane camera eases in (20 studs up, FOV 70 → 52) so the far zones look reachable | 1 |
| tap a critter | Whoosh → arc → puff and shockwave → ice cube → "+$" popup | 2, 3 |
| < 2 s | The first catch pays on screen, and the first reveal is guaranteed BIG with a ×2 stamp | 3 ([[Endowed Progress Effect]]) |
| next | The globe flies to the shelf and $/s starts ticking | 3 |
| target ~45 s | The first upgrade (Packed Snowball) becomes affordable, and a throw past MAX RANGE falls short with "OUT OF RANGE!" | 4 ([[Designed First Failure]]) |

**The lesson:** in both games the first reward lands within about two seconds of the first tap, and there is never a moment without a clear next step.

---

## 2. Why they look the way they do

Every visual choice in these games solves one problem: **the player is a child on a 6-inch phone, glancing.** See [[Art Direction for Viral Roblox Sims]].

| Choice | Perception or attention reason |
|---|---|
| **Blocky, voxel, stud style** | Big flat shapes survive being shrunk to a phone; fine detail turns into noise. It also reads as "classic Roblox" (familiar = safe), runs on cheap phones, and lets a new biome be a recolour, which keeps the [[Content Cadence]] up. |
| **Saturated colour, one hue per biome** | Colour is processed before shape. One dominant hue per zone (snow blue, desert orange) lets the brain know where it is without reading. It also makes thumbnails pop ([[Thumbnail Patterns]]). |
| **Reserved reward colours** | Gold, rainbow and neon are kept for money and rarity only. If scenery used them, they would stop meaning "valuable". |
| **Thick dark outlines on white text** | A dark stroke gives contrast on any background, whether snow, sky or grass. That's why every viral HUD has it ([[UI Juice and Timing]], [[HUD and Font Conventions]]). |
| **Giant text** | Objective text is about 6–8 % of screen height. Children skim, and many read slowly. A huge imperative line ("SHOOT AN ANIMAL!") is read in one glance. |
| **The readability-at-phone-size rule** | In our build, 2-stud critters vanished at 100+ studs on a phone. Lane targets need about 3.6× scale (≈ 7 studs). The trending games do the same: targets are much bigger than "realistic". |
| **Contrast (temperature and value)** | Our first all-white snow map read as nothing. The fix was temperature contrast: cool blue-white snow, warm wood, red and green accents, white critters given a coloured scarf. The eye goes to warm, saturated things, so make the interactive things warm. |
| **Landmark framing** | Dark pine walls frame a bright lane, glowing pillars mark zones, and a giant Yeti stands at the end. Dark frames push the eye toward the bright centre. A landmark visible from second one is [[Future-Self Framing]] built into the level. Keep fog thin: fog that hides the goal hides the motivation. |

**Cute characters** follow the same logic. A head about 45–50 % of the height, eyes low and wide with matching highlights, blush, and one exaggerated identity feature. These are the "baby schema" cues that trigger care and attachment. One shared accessory (our scarf) makes 15 critters read as one collection ([[Character Modeling for Roblox Pets]]).

---

## 3. Why they sound the way they do

Sound is half of the "feel". The main lessons are in [[Audio Sourcing and Mixing]].

- **Measured mix levels.** In Throw an Egg the music bed sat at about −18 dBFS while gameplay sounds peaked at −4 to −7 dBFS, 11–14 dB above it. **Music is wallpaper; actions are loud.** The brain links a loud sound to the action that caused it, so a loud hit makes the player feel powerful. In Snipe For Animals the music (around 130 BPM, peaks −4 to −9 dBFS) dominated the mix. It's energetic, but it competes with the reward sounds.
- **Layered impacts.** A landing is two sounds on the same frame: a low thud (60–140 Hz, attack ≤ 40 ms) that says *it happened* and a bright sparkle (2.5–3 kHz) that says *it was good*. Our snowball hit is a soft snow impact plus a hard smack.
- **Fast attack.** Anything triggered by a tap must peak within about 150 ms, or it feels laggy however nice it sounds. Our first whoosh peaked 1.2 s after the tap; it had to go.
- **Rising pitch ladders = anticipation.** Throw an Egg's reveal climbs C#4 → D4 → D#4 → F4 → G4 → B4 → D#5 over ≈ 1.4 s, each note a little longer, then a ~10 s shimmer. Rising pitch creates expectation, and the payoff resolves it ([[Reward Prediction Error]]). Rarer results get higher pitch.
- **Small actions, small sounds.** Placing a pet is a single chime. Vary repeated sounds by ±5 % pitch so they don't "machine-gun".

### Sourcing discipline (our rule)
- **We never make or synthesize our own audio.** Everything comes from the free **Creator Store** (Toolbox → Creator Store → Audio). Search the licensed libraries first: **ProSoundEffects** for SFX, **APMOfficial** for music.
- **Search by material and action** ("snow impact", "glass tinks"), not by feeling. Literal beats generic: "Snowballs Hit Coat Back" reads as polish.
- **Preload and check `TimeLength > 0`.** We inserted one upload that reported 0.0 s.
- **Measure every asset.** Loudness varies by over 30 dB between uploads. We measure each one with an `AudioPlayer → Wire → AudioAnalyzer` chain in Edit mode, then set `Volume = 10^((target − maxRMS)/20)`, capped so the peak stays under −1 dBFS.
- **Music beds:** rotate 3–4 tracks over 100 s long with an even level. Switch 4 s early, because many APM tracks end in silence. Fade long stings in code at about 2.8 s.
- **Keep a credit list** (name, id, uploader, use). Ours is `games/snowball-for-yetis/AUDIO_PICKS.md`.

---

## 4. Why they feel the way they do

"Juice" is extra feedback that confirms an action happened and makes it feel bigger than it is ([[Juice and Sensory Feedback]]). The rules from [[VFX Recipes]] and [[UI Juice and Timing]]:

| Technique | Timing | What it does to the player |
|---|---|---|
| **Hit-flash** | White `Highlight`, fill 0 → 1 over ~0.18 s | Confirms the hit at a glance, even on a tiny far target |
| **Hit-stop** | Freeze 50–80 ms | A tiny pause reads as weight |
| **Screen shake** | 0.2–0.6 studs, decaying over ~0.25 s; offer a "reduce shake" setting | The body feels the impact. Bigger shake only for jackpots. |
| **Squash** | Buttons 1 → 0.9 → 1.05 → 1 over ~0.15 s | Buttons feel physical and responsive |
| **Stamps** | "BONK!", "BIG!" scale 2 → 1 in 0.1 s with a thud | Turns a result into an event; the random word adds a smile ([[Benign Violation and Absurd Humor]]) |
| **Roll-up counters** | Tween the number over 0.3–0.8 s, then pop | Gains are watched, not just shown. A number that climbs feels bigger than one that jumps. |
| **Particles** | Bursts with `Emit(n)`, 20–40 per burst, under ~200 alive | Celebration without draining a cheap phone |

### Reveal pacing gated by value
A reveal is a small story: setup, rising tension, payoff. Each stage gets a beat of 1.5–3 s, with pips showing the wait is progress. But **a full reveal on every catch kills rhythm.** Throw an Egg's ~10 s reveal will drag by the 20th throw. Our rule: commons get a popup and a coin sound; only new, rare (1 in 25 or rarer), Huge/Colossal or Golden/Aurora catches get the letterboxed cinematic. Juice escalates with rarity: chime → two-layer hit → rising sequence → rising sequence plus ducked music, flash, hit-stop and a server-wide toast. **Big feelings are reserved for big outcomes, so they keep meaning something.**

### The variable-ratio schedule, with honest odds
Every throw is a lottery ticket. Rewards that come after an unpredictable number of tries produce the steadiest, most persistent engagement of any reward schedule ([[Variable Ratio Reinforcement]]). The dopamine signal tracks *surprise*, not reward size ([[Reward Prediction Error]]). That's why a "1 in 2,500" catch feels huge even if it pays little.

The honest version, which we use: the roll is free (it costs a throw, not money), the server decides it, and **the odds are always on screen** ("EPIC · 1 in 150") with the same seven rarity colours everywhere ([[Odds Display]], [[Rarity as Status]]). Showing odds doesn't weaken the thrill. The "1 in N" number becomes the brag.

---

## 5. Why they play out the way they do

| System | What we saw or built | Psychology |
|---|---|---|
| **Visible progression ladders** | Snipe's floating **MAX RANGE** marker; our MAX RANGE flag on the slope; a shop showing every tier, locked ones included | [[Goal Gradient Effect]], [[Trained Reach Stat]], [[Tool Upgrade Ladder]]. People work harder as a goal gets closer, and you can only get closer to a goal you can see. |
| **Rarity = distance** | Farther zones hold rarer critters; the next zone is always in view | [[Area Gating]], [[Future-Self Framing]], [[Curiosity Gap]] |
| **Designed first failure** | A throw past MAX RANGE falls short with "OUT OF RANGE!" and the upgrade button pops | [[Designed First Failure]]. The rule is learned from the world, not a tutorial, and the fix is one tap away. |
| **Endowed progress** | First catch always BIG ×2 | [[Endowed Progress Effect]]. A head start makes finishing feel likely, so people continue. |
| **Idle income + capped offline earnings** | Globes pay $/s; offline earnings are capped (the usual pattern is 2–8 h at 25–50 %) | [[Passive Income Plot]], [[Offline Earnings Cap]], [[Come-Back Without Dailies]]. The cap gives a natural reason to return without punishing absence ([[Loss Aversion]] used softly). |
| **Collection completion (Index)** | Silhouettes of uncaught critters | [[Collection Index]], [[Completion and Collection Drive]], [[Zeigarnik Effect]]. Unfinished sets nag the mind. |
| **Social co-op event (Yeti Raid)** | A server-wide boss every 5 minutes; it ignores range, so a new player contributes as much as a veteran | [[Co-op Small Servers]], [[Live Events and Weather]], [[Multi-Horizon Timers]] |
| **Status displays** | Neighbours' shelf billboards; Snipe's income billboards ($184B/s next to your $0/s) | [[Public Status Displays]], [[Social Comparison]] |

### Why co-op beats competition for retention in all-ages games
This is reasoning from the psychology notes, not something we measured:
- **Competition has one winner and many losers.** In an all-ages server, the losers are mostly new and young players, the exact people the first-60-seconds contract is trying to keep. Losing early reads as "this game isn't for me".
- **Co-op gives everyone a win.** The Raid makes a level-1 player useful next to a veteran, which feeds belonging and competence at once ([[Self-Determination Theory]]).
- **A shared goal creates shared moments.** People talk about and return for things they did together ([[Shared Fear]] shows the same effect in horror). Raids also give a timed reason to stay in a server.
- **Comparison still exists, but it's passive.** Billboards show the ceiling without anyone directly beating you.

---

## 6. Effect on the player: an honest look

These games run on compulsion loops: action → unpredictable reward → visible next goal → action. The same machinery can serve fun or exploit people. The line is drawn in [[Ethics and Guardrails]].

**Where the loops serve fun**
- Competence: a simple skill (timing, aim) gets visibly better.
- Curiosity and collection: "what's in the next zone?", "what does the Aurora Yeti look like?"
- Cozy ownership: a shelf of snow globes you built.
- Social warmth: beating a boss together.
- Short, complete sessions: you can stop after 10 minutes having achieved something.

**Where they become exploitative**
- When the variable-ratio roll **costs real money** ([[Paid Random Items]]). Then it works like a slot machine aimed at children.
- **Fake scarcity and pressure** ([[Scarcity and Urgency]]): countdowns on purchase screens, "only 3 left" that isn't true, fake "was" prices.
- **Punishing absence** with destroyed progress or streak loss, turning [[Loss Aversion]] and [[Sunk Cost and Endowment]] into anxiety.
- **Hidden odds**, so players can't judge what they are chasing.
- **No real free path**, so effort only matters if you pay.

**What we deliberately did NOT do in Snowball For Yetis**
- **No paid random items.** Rolls cost a throw, never Robux. The monetization sketch is only ×2 Range, ×2 Cash and Auto-Throw ([[Multiplier Passes]], [[Convenience Passes]]), none of them live yet.
- **Odds are always shown** on every result, in the same format everywhere.
- **A real free path:** every critter, zone and finish is reachable without paying.
- **Soft losses only:** offline earnings are capped, never taken away.
- **The Raid is co-op**, not a paid race.
- **No countdowns on purchase screens and no guilt messages.**

This is not only about being nice. A high like % and good reviews drive the algorithm, so fair design is also the long-term growth strategy.

---

## 7. Lessons from each game

### [[Snipe For Animals]]
- **Aiming friction.** Scoped, mouse-locked aiming at moving targets was genuinely hard, even for an agent driving the client. On phones this is worse. We replaced aiming with tap-to-target and a forgiving lobbed arc. → [[Under the Hood of Short-Session Sims]]
- **Lane cinematic.** Walking into the lane triggers a letterboxed camera move and hides the HUD except the objective and MAX RANGE. Entering the "play space" becomes an event. We copied the idea as our lane camera.
- **Loud music.** A driving ~130 BPM track dominated the mix. It's energetic, but rewards had to compete with it. We chose the Throw an Egg mix instead.
- **Rarity mapped to distance** is the format's core insight: progress is a distance you can see.
- **Restrained monetization** (two 149 R$ passes) on a game with 166K players shows that heavy monetization isn't needed to win.

### [[Throw an Egg Into Space]]
- **One button.** "THROW! [E]" replaces aiming. Lowest possible skill floor.
- **Timing meter.** "Tap at the TOP!" keeps a little skill and a grade ("GOOD") without the frustration of aiming.
- **Reveal timeline.** The ~1.6 / 3.6 / 6.6 / 10.6 s staged reveal is a textbook anticipation build, and it always ends by pointing at the next action. The risk is length: about 10 s gets long by the 20th throw, which is why we gate by value.
- **Audio measurements.** The quiet bed with loud layered rewards, the two-layer landing, and the rising pitch ladder gave us concrete numbers to build our mix on.

---

## 8. Lessons from each build loop

Full detail in [[2026-12-14_snowball-for-yetis_build-loops]].

- **Loop 0, the world.** All-white snow reads as nothing; use temperature contrast. Clear the play space *before* decorating, and verify with `ReadVoxels`, because screenshots hid leftover snow. A dark-framed bright corridor with a landmark at the end gives a goal from second one.
- **Loop 1, the core loop.** The tap-to-payoff chain worked straight away (first pay within 2 s). Bugs taught us: a `Highlight` with no Adornee highlights its parent (the whole workspace); the default camera hid the lane, so we built a Scriptable lane camera and re-assert it each frame; rewards must be *shown* (spinning ViewportFrame portrait), not just named; spawn close to the action. Design rules confirmed: gate reveals by value, design the first failure, one instruction at a time.
- **Loop 2, real art, real audio, publish.** The pipeline is Blender/Sculta GLB → Open Cloud upload → insert → fix → `ReplicatedStorage.Assets` ([[Importing GLB Models into Roblox]]). GLB colours arrive grey (reapply `baseColorFactor`); check orientation with an asymmetric feature; `ScaleTo` is absolute; clone parts out of packages. Targets need ~3.6× scale to read at distance. Invisible hitboxes break ViewportFrame framing. Audio volumes come from measurement, not guesses. Bosses must be framed from where the camera already is (the Yeti moved from "between its legs" to 190 studs out). Published privately with a 6-player server matching the 6 plots.
- **Process lesson.** Build → playtest in Studio → critique → change, every loop. A video capture tiled into a contact sheet (`fps=2,tile=6x2`) is the cheapest way to review timing.

---

## 9. How to make better games in general

1. **Pay within two seconds of the first tap.**
   *In Roblox:* make the first target close and impossible to miss, and fire the popup, sound and $ change on the client the moment the server confirms.
2. **Show the goal before the first action.**
   *In Roblox:* spawn facing a landmark at the end of a sightline; lower `Atmosphere.Density`/`Haze` so it stays visible.
3. **One instruction at a time, each finished in seconds.**
   *In Roblox:* a single giant objective `TextLabel` (6–8 % of screen height) plus a `Beam` arrow path; swap the text the moment the step is done.
4. **Remove friction from the core verb.**
   *In Roblox:* prefer tap-to-target or a timing meter over mouse-locked aiming; test on a phone in the Device Emulator.
5. **Design for a 6-inch screen first.**
   *In Roblox:* scale targets up until they read at the far end of the lane on a phone view; white text with a thick `UIStroke`; tap targets ≥ 44 px.
6. **Contrast what matters.**
   *In Roblox:* warm, saturated colours on interactive things; cooler, duller scenery; dark frames around bright play spaces; keep gold, rainbow and neon for rewards.
7. **Make every action loud and every background quiet.**
   *In Roblox:* music bed 10–15 dB under SFX in separate `SoundGroup`s; layer a low thud and a high sparkle on the same frame; attack under 150 ms.
8. **Source audio from the Creator Store and measure it.**
   *In Roblox:* search ProSoundEffects and APMOfficial; preload and reject `TimeLength == 0`; set Volume from an `AudioAnalyzer` measurement; keep a credit list.
9. **Escalate juice with value.**
   *In Roblox:* commons get a popup and chime; rare and above get the letterbox, rays, shake, flash, hit-stop and rising pitch; keep a "reduce shake" setting.
10. **Gate long reveals by value, and always hand off to the next action.**
    *In Roblox:* a data table of reveal tiers; the last frame of every reveal shows the next objective.
11. **Make progression a thing you can see.**
    *In Roblox:* a diegetic MAX RANGE marker (`SurfaceGui`/`BillboardGui`), a shop that lists every tier, an Index with silhouettes.
12. **Teach with a designed failure, not a tutorial.**
    *In Roblox:* let an out-of-range throw visibly fall short, show "OUT OF RANGE!" and pulse the upgrade button.
13. **Give everyone a win together.**
    *In Roblox:* a timed server-wide co-op event that ignores level, framed from the camera's current position, with a reward for every participant.
14. **Show odds, keep a real free path, and never sell random items to kids.**
    *In Roblox:* print "1 in N" on every result; check `PolicyService` before any paid random item; sell multipliers and convenience instead.
15. **Server decides, client shows.**
    *In Roblox:* rolls, money and hit validation on the server; reveals, particles and sound on the client; deterministic critter paths from `workspace:GetServerTimeNow()`; save with `UpdateAsync` under `"User_" .. UserId`.

---

## 10. Production checklist for the next game

**Concept**
- [ ] Read `docs/trends/README.md` and the newest snapshot; follow `docs/trends/concept-playbook.md`.
- [ ] Score several options; pick one with a real twist ([[Clones Lose Twists Win]]); write a [[One-Sentence Premise]] a child can repeat.
- [ ] Write the first 60 seconds as a second-by-second table before building anything.

**Art (Blender or Sculta only; part-built models are placeholders)**
- [ ] Cute-character rules: head ≥ 45 %, low eyes with matching highlights, blush, one identity feature, a shared set accessory.
- [ ] Under 4,000 tris per pet, origin at bottom centre, one mesh per material, sRGB → linear colours.
- [ ] Upload with Open Cloud, insert, reapply colours, check orientation from −Z, clone out of the package into `ReplicatedStorage.Assets`.
- [ ] Block out the world: clear the play space first, temperature contrast, dark frames, landmark at the end, one hue per zone.

**Audio (free Creator Store only, never self-made, always measured)**
- [ ] Shortlist from ProSoundEffects and APMOfficial by material and action words.
- [ ] Preload, reject zero-length assets, measure with `AudioAnalyzer`, set Volume from the formula.
- [ ] Two-layer impacts, a rising pitch ladder for reveals, ±5 % pitch on repeats, ducking during reveals, a 3–4 track music rotation.
- [ ] Write the credit list.

**VFX**
- [ ] Burst emitters with `Emit(n)`, reused attachments, under ~200 particles alive.
- [ ] Hit-flash, hit-stop, shake, stamps, number pop-ups, a rarity escalation table.

**UI**
- [ ] Phone-first safe areas; left button stack; giant objective line; white text with thick outlines; same rarity colours everywhere.
- [ ] Button squash, counter roll-up, toast stacking; odds on every result.

**Playtest loops**
- [ ] Build → Studio playtest (screen capture, video, scripted input) → critique → change. Repeat at least three times.
- [ ] Review timing on a contact sheet; check readability on a phone view; time the first payout and the first upgrade.
- [ ] Check every monetization idea against [[Ethics and Guardrails]].

**Publish**
- [ ] Turn on Studio API access for saves; test saving, autosave and `BindToClose`.
- [ ] Set server size to match plots; set the name and description; publish privately first.
- [ ] Thumbnail and title from [[Thumbnail Patterns]] and [[Title Formulas]].

**Docs**
- [ ] A build-loops learnings note in `docs/learnings/`.
- [ ] Update craft notes with anything newly measured; add game notes and sightings to the knowledge graph.

---

## Related
[[00 Start Here]] · [[Psychology Index]] · [[Craft Index]] · [[First 60 Seconds]] · [[Ethics and Guardrails]] · [[Shoot or Throw Collector]]
