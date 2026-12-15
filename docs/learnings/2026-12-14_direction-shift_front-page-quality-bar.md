# Direction shift: the front-page quality bar (2026-12-14, 07:19 ET)

This note records feedback from the user after the overnight build, and how it differs from the view the build was made with. Read it before judging any game, model, UI or effect as "done".

## What the user said
> models should be researched more as the models you've made are still not good enough. same with ui and the effects, icons, general screen clutter, gameplay like what the next steps are, and more. it still looks like an early ai coded game, not like the ones that are on the front page now. so i also want you to run a reviewer agent, looking at everything that is made but it especially looks for things that look ai generated. you won't be able to tell as the main agent because it's your work.

The verdict: **it still reads as an early AI-coded game, not a front-page game.** The areas named:
1. **Models.** Not good enough; more reference research is needed before modeling.
2. **UI.** Not at front-page level.
3. **Effects.** Not at front-page level.
4. **Icons.** Not at front-page level.
5. **Screen clutter.** Too much on screen at once.
6. **Gameplay clarity.** The player can't tell what the next step is.
7. **"And more."** The gaps are general, not a short list.

The process change: **an independent reviewer must judge the work, looking especially for things that look AI-generated.** The author (the main agent) can't see these tells in its own work.

## How this differs from the view I built with
| Area | My view overnight | The user's view |
|---|---|---|
| **What "done" means** | Every item on my checklist was present: lips, shadows, coins, shine, reveals, a raid. I called the thumbnail "front-page ready" myself. | Presence of a feature isn't quality. The overall impression is what counts, and it reads as AI-made. |
| **Who judges** | I reviewed my own screenshots and passed them. The review agents I ran checked code, structure and economy, not look. | The author can't judge its own work. A separate reviewer has to look specifically for AI-generated tells. |
| **Models** | Chibi critters built from primitives by script in Blender (critterkit.py), plus props in Sculta. I judged them "comparable to mid-tier front-page sims". | Still not good enough. More research on references is needed before modeling. |
| **UI and icons** | Rounded boxes, thick strokes, font glyphs and emoji as icons (❄, 🎁, 📖), and more juice layered on top. | Reads as generic and AI-made. The icons especially need to look drawn for this game. |
| **Amount on screen** | More feedback = better. I added a blizzard timer, cash, $/s, an objective, toasts, a boss bar, three left buttons, three bottom buttons, popups and coins. | Too cluttered. Front-page games show fewer things, each one deliberate. |
| **Next steps** | One objective line at a time, plus beams. | The player still doesn't clearly know what to do next. |
| **Research** | Mostly web sources and docs. The in-game UI capture was interrupted and I moved on without it. | Research has to come from real references, looking closely at what front-page games actually ship, before building. |

## Why I missed it (honest diagnosis)
- **Self-grading.** I judged my own work against my own list. Every check passed, so I kept saying it was ready.
- **Features over finish.** Each loop added more things rather than making fewer things better. Stacking juice on generic parts makes the result busier, not more premium.
- **Procedural shortcuts.** Scripted primitive assembly, font glyphs as icons and default-feeling fonts and boxes are fast. They are also exactly the patterns that make a game look machine-made.
- **Thin references.** When the in-game reference capture failed, I didn't treat the missing ground truth as a blocker.

## New rules (apply from now on)
1. **Independent visual review is required** before any model, UI screen, effect, icon or thumbnail counts as done. The reviewer is a separate agent that didn't make the work and is told to look for AI-generated tells. The author never signs off on its own look.
2. **References first.** Collect real screenshots of current front-page games for the exact thing being made (a pet model, a HUD, a reveal, an icon) and compare side by side before and after building.
3. **Less, better.** Cut on-screen elements to what the player needs right now. Every element must earn its place. Clutter is a defect, not juice.
4. **Next steps must be obvious** without reading: one clear goal, one clear place to go.
5. **Don't call your own work "front-page ready".** Only a review against references can say that.

## Reviewer findings
Independent art-direction pass, 2026-12-14. Full review: `games/snowball-for-yetis/REVIEW_AI_TELLS_2026-12-14.md`. Overall **3.5/10 vs the front page**. The owner is right: the Blender critter and hero renders are passable, and everything around them is programmer-made.

**Scores:** models 4, UI 3, clutter 4, VFX 2, store art 4, clarity 4, world 3.

**Top tells (with evidence)**
- Emoji as icons: ❄️ 🎁 📖 🔒 in `GameClient` (lines 206, 209, 985, 1049). Shop item art is plain flat circles (`shop_panel.jpg`).
- The UI is all `Frame + UICorner + UIStroke` built in code. There are 0 image assets, and the spec itself says this gets "90 %" of the look; the missing 10% is the front-page gap.
- Every particle uses Roblox's default `sparkles_main.dds` or `smoke_main.dds` (the snowfall too). The impact ring and orb are Part primitives, and the aim beam reuses a Roblox UI arrow.
- All 15 critters are one template: the same eyes, blush and **shared scarf**, flat vertex colour, no painted texture, the same pose. They are about 25 px in play, and the reveal card shows the model at about 5% of its area.
- Part-built props still visible: shelf boxes, `ThrowDeck` planks, `Deco/Part` stepped pines and the box hut (541 Parts in Workspace).
- Mixed-case display text reads like a ransom note ("NeXT BLIZZARD In", "Penguin CHICK"). Banners overlap ("THE YETI" ×2 over "+$0/s"), and the reveal has black letterbox bars.
- HUD has 12–14 simultaneous elements, with 6 stacked in the top centre during the raid. The blizzard timer outranks cash.
- The blizzard is only more haze. The Yeti is washed out and translucent, with no contact shadow.
- The lane is two-thirds untextured white plane with corridor-lined pines and mirrored signs, under flat noon lighting.
- Thumbnail: evenly scattered 4-point sparkles, a flat-circle snowball, no avatar, a lineup composition. The icon is a blue burst with sparkles and two competing subjects.

**Top fixes, ranked**
1. A drawn or rendered icon set; delete all emoji and circle placeholders.
2. Textured 9-slice panels, one all-caps display font, a 3-colour palette, a coin icon.
3. Authored flipbook VFX (poof, sparkle, frost ring, wind) plus a hit-stop and squash recipe.
4. De-template the critters: unique features, no shared scarf, bigger coloured eyes, painted textures, Gold and Rainbow variants.
5. Remove every Part-built prop from view.
6. Cut the HUD to about 7 elements: timer chip, hide zero income, one boss bar, one THROW button.
7. Evening Christmas lighting, string lights, hand-placed clusters, a textured lane, landmark gates.
8. Put the globe shelf beside the throw deck so the payoff is in shot; make the first critter close and big.
9. Thumbnail with an avatar mid-throw, depth and rim light; icon with one subject and an extreme expression, tested at 150 px.
10. Make the blizzard and raid read as events (grade, screen snow, frost vignette, a solid Yeti), and use a full-screen rarity-burst reveal.

**Process lesson:** specs listed numbers, not pictures. Each screen needs a reference board and a screenshot review before it counts as done.

## Second user review: through a teen player's eyes (2026-12-14, ~08:20)
After the v2 UI pass, the user reviewed the game as a **16-year-old player** would. The first reaction: they would leave before throwing anything. The full review is in `games/snowball-for-yetis/REVIEW_TEEN_PLAYER_2026-12-14.md`.

**Why this differs from my view, and from the agents' reviewer:**
- The reviewer agent judged as an art director. It listed AI tells per discipline (icons, VFX, models). The player judges **the first screen as a whole, in about 3 seconds**: is there something big, close, rare-looking and alive in front of me? Do I know what to do? Is anyone else here?
- **Symmetry and even spacing** are the strongest AI tell to a player. That means mirrored gates (one name even shown twice), critters in even rows, lights evenly spaced in a repeating rainbow, and identical trees. Procedural placement looks procedural. Hand-made placement is irregular, clustered and asymmetric.
- **Empty foreground is a defect.** The first screen must be filled with the payoff: a big critter close by, your shelf, other players' catches.
- **Social proof is missing:** no catch feed, no leaderboard, no other players. To a teen, an empty server reads as a dead game.
- **Onboarding text that contradicts what's on screen** ("Walk to the throw deck" while standing beside it) reads as broken.
- **The avatar matters.** Seen from behind, the default player is a "brown potato". The camera and spawn should frame the player well.

**New rule:** every reviewer agent plays a **specific age range from the target audience** (e.g. 13–17, or 9–12 for younger sims) and judges the way that player would. That means a first-3-seconds reaction, "would I stay?", and what feels boring, confusing or fake. It runs alongside the art-director pass, not instead of it.
