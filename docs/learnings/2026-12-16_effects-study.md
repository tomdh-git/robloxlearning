# Effects study: over the top, not sloppy

**For:** the Animator, then UI, Gameplay and the Reviewer. **Feeds:** `docs/process/ANIMATION_AND_EFFECTS.md`.

**The short version**
1. The critter should *cause* the effects. It shakes, and the snow flies. It calls, and the sky changes.
2. Every big moment starts by taking things away: dark, still, close. Then it bursts.
3. Rarer means a new *kind* of thing happens, not more particles.
4. Every reveal starts the same way. The turn comes partway through, and only for a real result.
5. Clear the burst quickly, then hold on the critter so people can look.

## How to read the evidence

| Label | Meaning |
|---|---|
| **[FRAMES 1s]** | Seen in preview frames one second apart. Times are ±1 s |
| **[FRAMES 2s]**, **[FRAMES 5s]** | The same, two or five seconds apart |
| **[API]** | Player count read from Roblox on 2026-12-15 |
| **[DOC]** | Official documentation |
| **[INFER]** | Our reasoning |

In the examples, "Order" and "Seen" lines are what the frames show. "Why it works", "Why it fails" and "Lesson" lines are [INFER].

**Limits**
- Nothing was played or heard. No video was started: only still preview frames were downloaded.
- Frames a second apart can't show easing, freeze length, shake or frame rate. **Every time under 1 s in this file is our starting value, not a measurement.**
- Some clips are edited, are trailers or are old. Each example says so.
- I found no good frames of two of our moments: scooping many things fast, and losing a haul. Those recipes rest on general rules and inference.

Frames are in `games/snowball-for-yetis/media/refs/vfx/`.

---

## 1. Twelve examples

### Roblox

**1. Throw An Egg Into Space: the clearest ladder** · [l3KRedtHZ7w](https://www.youtube.com/watch?v=l3KRedtHZ7w), edited, 11 days old; the lowest line of text in the frames is the uploader's caption · [FRAMES 2s] · `eggspace_tier_ladder_common_to_ultra.jpg`

| Tier | What happens | Egg to name |
|---|---|---|
| Common (0:08) | Egg glows, then a chick stands there with its name | About 2 s |
| Uncommon, 1 in 507 size (0:18) | Black silhouette with tier word, pale burst, coloured pet | About 4 s |
| 1 in 2,950 (1:52) | Silhouette, number, pale rays, "SUPER LUCKY!" | About 6 s |
| 1 in 335,151 (2:26) | World goes almost black; only the pet's outline shows. Number climbs 27 → 214 → 335,151. Gold rays and "ULTRA LUCKY!", then full colour and a light pillar | About 8 s |

- **Steps up by adding kinds of thing:** silhouette, then rays, then a dark world, then a pillar of light.
- **Muted, you know because:** the number, the word and the ray colour all change together.
- **Weak spot:** the rays and text sit over the silhouette, so the pet is briefly the least visible thing.

**2. Pet Simulator 99: hide it, then fill the screen** · [g1Bbdq0LqxE](https://www.youtube.com/watch?v=g1Bbdq0LqxE), 7 months old · 59,615 playing [API] · [FRAMES 1s] · `ps99_titanic_smoke_then_face.jpg`
- **Order:** normal hatch (0:11) → white smoke ball swells, with a faint outline inside (0:12-0:14) → the pet's face fills the whole screen (0:15-0:16) → name appears → it drops away (0:17) → normal again (0:18). About 6 s.
- **Step up:** ordinary pets are small pictures, several at once. The top one is bigger than the camera. Scale does nearly all the work, with one colour.
- **Muted, you know because:** nothing else in the clip gets that close.

**3. Pet Simulator 99: the messy half** · same clip · `ps99_messy_hatch_grid.jpg`
- **Seen:** mass hatching tiles the whole screen with rows of eggs. The results then sit over other pets, chat and shop text.
- **Why it fails:** no focus. Everything has the same size and colour, and the world vanishes every 3-4 s. After that, the ordinary results mean nothing.

**4. Sol's RNG: an ultra-rare as a short film** · [mIgcPe2RNtw](https://www.youtube.com/watch?v=mIgcPe2RNtw), 10 months old, a replay from the collection menu · 34,876 playing [API] · [FRAMES 1s] · `sols_ultra_cutscene_beats.jpg`
- **Order:** fade to black (0:03-0:04) → three short shots of the same star and crystal, split by darkness or closing black bars (0:05-0:17) → one black-on-white frame (0:18) → **full black with one line of text (0:19)** → white burst (0:20) → long calm hold (0:21-0:31) → colour drains, bars close (0:32-0:33). About 31 s.
- **Why it works:** two colours, one object, and an almost empty screen right before the burst.
- **Why not to copy it whole:** there is no character in it, the story is only text, and 31 s is long. The black-to-white jumps are harsh for photosensitive players.

**5. Roll a Snowball (The Flow Studio trailer): growth and unlocks** · [DXyJD1J19U4](https://www.youtube.com/watch?v=DXyJD1J19U4), a trailer with added captions, 1 month old · [FRAMES 1s] · `rollasnowball_grow_and_unlock.jpg`
- **Unlock:** scene dims, the item sits alone on rays with its name (0:19-0:21), then the player is *using* it in the world (0:23).
- **Growth:** the ball goes from about player height (0:12) to taller than the frame (0:39), with an object stuck to it by 0:42.
- **Lesson, good:** "bought" ends with the thing in use.
- **Lesson, messy:** at full size the ball hides the path and the player, and number pop-ups sit on the glare.

**6. A different snowball-rolling game: growth with no reaction** · [fVDNrfWlSFE](https://www.youtube.com/watch?v=fVDNrfWlSFE), titled "Roll A Snowball!", 10 days old; which listing it is wasn't confirmed · [FRAMES 5s] · no frame saved
- **Seen:** a white ball on white ground under a pale sky. Growth shows mostly as a KG number and a bar. At sell time a small "+249" floats up.
- **Why it fails:** muted and without the text, you couldn't say what happened. Faster effects may be missing from frames 5 s apart. **This is our biggest risk too:** our ball, ground and burst are all white.

**7. Adopt Me: pets that feel alive** · [copyTM78cwY](https://www.youtube.com/watch?v=copyTM78cwY) (8 months), [oM2kSmO0zJ4](https://www.youtube.com/watch?v=oM2kSmO0zJ4) (10 months) · [FRAMES 1s] · `adoptme_pet_tricks_props.jpg`
- **Seen:** each pet has its own little act with a prop. One spins round a candy pole, one hangs upside down with a rainbow tongue, one dives into a toaster and flies out with a waffle, one melts into a teacup and re-forms. Each is on screen for about 4-6 s. In the second clip, pets play in pairs.
- **Why it works:** one clear idea per pet, readable from the silhouette, with hardly any particles.
- **Limit:** these are tricks, shown one at a time. I did not see ordinary idles.

### Other games

**8. Balatro: a score that catches fire** · [S3kUbN_zaLw](https://www.youtube.com/watch?v=S3kUbN_zaLw), 3 years old · [FRAMES 1s] · `balatro_score_climb_flames.jpg`
- **Order:** cards lift out (0:04) → one card at a time gets its own small number (0:06-0:34) → the score box catches fire partway (0:28) → total moves across (0:36) → flames die (0:37-0:39) → the payout lists itself row by row, and the button arrives last (0:40-0:44).
- **Why it works:** the cause (card) and effect (number) are always linked. Escalation happens *on the score*, so the cards stay readable.
- **Lesson for our haul:** one item, one hop, one number, then the total.

**9. Peggle: the last hit** · [yFlfDXIx9TA](https://www.youtube.com/watch?v=yFlfDXIx9TA), 16 years old · [FRAMES 1s] · `peggle_last_hit_slowmo_to_total.jpg`
- **Order:** camera pushes in on ball and last peg *before* contact (0:10-0:11) → hit, big words, burst at the peg (0:12-0:13) → pull back (0:14-0:15) → rainbow and counting total (0:25-0:28) → clear (0:29).
- **Step up:** the bigger version (0:48) flies the words in one at a time and adds a fountain, then the same rainbow.
- **Why it works:** the push-in says "watch this". The words sit at the top, clear of the action.

**10. Vampire Survivors: the chest** · [Jioh5sWZXQQ](https://www.youtube.com/watch?v=Jioh5sWZXQQ), 4 years old · [FRAMES 1s] · `vampire_chest_beam_sequence.jpg`
- **Order:** still box (0:36) → sparks (0:39) → five beams (0:40) → coins pour and the world turns yellow (0:42-0:51) → light drops, five prizes appear (0:53) → rest (0:58). About 22 s, with a ten-second plateau.
- **Why it works:** the *number of beams* tells you how good it is before any prize shows. The world changes but the box stays framed.
- **Too much for us:** ten seconds of bright screen. Keep the beam idea, cut the plateau.

**11. Smash Bros. Ultimate: the finishing hit** · [tGQ2XWFB5zk](https://www.youtube.com/watch?v=tGQ2XWFB5zk), 7 years old, a montage, so cuts are the editor's · [FRAMES 1s] · `smash_final_hit_zoom.jpg`
- **Order:** normal play → the stage disappears, replaced by jagged red and black around the fighters → back to the stage with a long launch trail → one word. About 3 s.
- **Why it works:** everything except the hit is removed. Then the trail shows *where* it went.

**12. Two small ideas**
- **Genshin Impact, the colour turn** · [a3Dew9RoNYU](https://www.youtube.com/watch?v=a3Dew9RoNYU), 7 months old · [FRAMES 1s] · `genshin_same_start_colour_turn.jpg`. Every pull opens with the same blue comet. About 2 s in, it stays blue, turns violet or turns gold. One colour change carries the whole result. Its full white frames are the part to avoid.
- **Alto's Odyssey, the near miss** · [pILYBYx7ue0](https://www.youtube.com/watch?v=pILYBYx7ue0), 5 years old · [FRAMES 1s], tiny frames · `alto_near_ground_ring.jpg`. Flying close to the ground, a thin ring appears *on the flyer*, and the uploader's caption points out sand flying behind. The path stays clear.

**From our earlier notes, not repeated here:** Cast For Sea Monsters (word ladder, world recolour) and Snipe For Animals (white impact star, size steps). See `refs/rarity/` and `refs/vfx/INDEX.md`.

---

## 2. Rules that repeat

| # | Rule | Seen in | What it means for us |
|---|---|---|---|
| 1 | **Take away before you add** | 1, 2, 4, 11 | Stop the snowfall, dim the yard, close in. Then burst |
| 2 | **Same opening, then a turn** | 1, 12 | Every haul item starts as the same snow lump |
| 3 | **Each tier adds a new kind of thing** | 1, 2, 9 | Use the ladder below. Never just raise particle counts |
| 4 | **Link each cause to its effect** | 8, 10 | Critter hops, *its* number pops, the total jumps |
| 5 | **Push in before the hit, not after** | 9 | Start the camera move about 0.3 s early |
| 6 | **Burst short, hold long** | 4, 9 | Burst under 0.5 s, then 1-3 s of clear view |
| 7 | **One or two colours per moment** | 2, 4, 12 | Finish colour plus snow white |
| 8 | **Words stay off the star** | 9 (good), 1 (bad) | Words in the top quarter, never over the critter's face |
| 9 | **End in use** | 5 | Bought gear goes straight onto the player or ball |
| 10 | **Life is a small act, not a wobble** | 7 | One signature act per species, with a prop |

### Over the top or sloppy?

| Over the top | Sloppy |
|---|---|
| One thing is huge | Everything is big |
| The rest of the world goes quiet | The world keeps flashing and popping behind it |
| Effects come *from* the critter or ball | Effects appear near it, for no reason |
| Burst clears and the critter is sharp | Critter is inside glare, smoke or text |
| Snow lands, melts, is gone | Leftover sparkles and half-faded labels |
| Common results are over in a second | Common results get confetti |
| Camera moves once, with purpose | Constant shake |

**Reviewer test:** pause at any frame. Name the star in one second. If you can't, cut a layer.

### The spectacle ladder

| Tier | New thing at this tier | Length | Who sees it |
|---|---|---|---|
| Common | Snow pop, hop, price | 0.6 s | You |
| Good | Small camera push, ring on the snow | 1.5 s | You |
| **Rare** | Light drops, slow motion, species act | 4 s | You and people nearby |
| **Very rare** | Ground and neighbours react, the camera travels | 7 s | Your yard, plus a server line |
| **One of a kind** | Sky changes, the server joins in | 12 s | Everyone |

The 2026-12-15 spec said 3, 5 and 8 s for the top three. These are longer because each now contains an act. **Test them:** if a player looks bored on the third viewing, cut the opening, not the hold.

---

## 3. Recipes for every event in our loop

All numbers are starting values [INFER].

**Shared rules**
- **Freeze** means the ball and critter pose hold still. Keep the camera moving slightly and keep reading input. Never block steering.
- **White on white:** every snow burst needs a blue-grey shadow side, a dark contact mark on the ground, or a finish colour. Otherwise it vanishes.
- **Phone:** use about 40% of the particle counts. Keep the pose, the scale change and the ground mark; drop the mist first. One emitter makes at most 100 particles a second on mobile and 400 elsewhere, and big overlapping transparent particles are expensive [DOC: [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)]. Prefer a few chunky snow pieces over clouds.
- **Flashes:** the web accessibility limit is three a second [DOC: [WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)]. Ours is stricter: **one brightness burst per event, never a full white screen.**
- **Reduced Motion** for all rows: no shake, no slow motion, no camera push, no spin. Replace with a pose change, an outline, a colour fade of 0.3 s or more, and the same words and numbers.

| Event | Timing | Layers, in order | Phone | Reduced Motion | Muted, you see |
|---|---|---|---|---|---|
| **Pick a gate** | 0.35 s | Chosen gate leans in and lights up; its flags snap; the other two sag and dim; snow drops off the top | No falling snow | Light and outline only | One gate awake, two asleep |
| **Pack, steps 1-3** | 0.25 s each | Player squeezes; ball squashes to 85%, springs to 110%, settles. Each step changes the *shape*: lumpy, round, smooth with a shine. 6 / 10 / 16 snow chunks | 3 / 4 / 6 chunks | Ball swaps size and shape | Ball clearly bigger, three marks filled |
| **Cancel** | 0.3 s | Ball slumps into a little pile; player shakes off hands | Same | Fade to pile | No ball left |
| **Launch** | 0.45 s | Lean back 0.15 s, throw, stretched ball, ring of snow at the gate, camera catches up late and settles | Ring only | Straight cut to follow view | Ball leaves through *that* gate |
| **Roll** | Constant | Real rolling, a groove behind it, spray on the outside of turns, longer spray at speed | Groove, half spray | Groove only | Speed and turn direction |
| **Scoop one** | 0.35 s | Critter looks up, gets swept on, limbs wiggle; ball dents then bulges; small price pops from that spot | Same, 4 chunks | Critter attaches, price | Critter is *on the ball*, still wiggling |
| **Scoop many** | Each 0.08-0.12 s apart | Queue the bulges like popcorn. Merge prices into one number that grows. At 5 in a row, a single ring | At most 3 pops at once | One growing number | A chain, not a blur |
| **Too big to scoop** | 0.5 s | Big critter doesn't budge; ball squashes flat against it and bounces off; critter gives a slow, unbothered look; red outline | Same | Red outline, ball stops | Critter won, ball dented |
| **Ball grows a size** | 0.5 s | Dip to 92%, swell to 112%, settle at 100%; camera eases back so the path stays visible; a ring of snow rolls outward; stuck critters hold on | No mist | Size fade, camera steps back once | World looks smaller |
| **Near miss (Yeti)** | 0.6 s | His claw cuts a groove beside the ball; a thin ring on the ball; loose snow peels off; riders lean away; 0.15 s at 70% speed | Ring and groove | Ring and groove | Claw mark *next to* the track |
| **Yeti misses** | 1.2 s | Dives, ploughs face first, legs in the air, snow lands on him, head pops out | Fewer chunks | Same poses, less travel | He's stuck and you're gone |
| **Yeti hits, ball survives** | 0.7 s | 0.08 s freeze; a chunk visibly breaks off; crack stays; one or two critters tumble away, unharmed | Chunk and crack | Chunk gone, crack stays | Smaller ball, missing riders |
| **Ball smashed** | 1.8 s | 0.12 s freeze on the crack; splits into 6-8 real chunks; critters pop up, land, shake and scamper off; camera goes to the player sitting in the snow; haul total crumbles | 4 chunks, 5 critters | Crack, then cut to empty halves and critters leaving | Haul walks away. Sad and funny, not cruel |
| **Reach the lift (bank)** | 1.6 s | Lift doors glow early; ball thuds on, platform dips with its weight; gate shuts; critters cheer from the windows; total flips to green and locks | No glow | Gate shuts, green total with lock | Door closed, Yeti outside |
| **Skip the lift** | 0.6 s | Lift leaves with an empty cabin; next lift's light comes on further down; multiplier ticks up | Same | Lights swap | Lift gone, next one lit |
| **Common reveal** | 0.6 s | Lump hops, pops, critter lands and faces camera, price | 4 chunks | Lump swaps to critter | Who, and how much |
| **Into a pen** | 1.0 s | Critter hops the fence, sniffs, picks its spot, $/s sign flips up | Same | Appears in pen, sign | Pen is occupied |
| **Pick a buddy** | 1.0 s | Others sit; the chosen one runs over, spins, bumps the player's leg | No spin dust | Walks over | It's following you |
| **Buy gear** | 1.2 s | Price tag snaps off, item jumps from stall to player or ball and fits on, one test wiggle. **Same effect for cash and Robux** | Same | Item appears on player | You're wearing it |
| **Can't afford** | 0.35 s | Price tag shakes its head twice; missing amount shows under it. No red screen | Same | Tag turns amber, missing amount | How much more you need |

---

## 4. Three complete reveals

**What is secret:** players already saw which species they scooped, so the surprise is the **finish and size**, hidden under a snow coat. That makes the act the reward, not just the name.

**Honesty:** the server has already decided. The number climbs to the real odds and stops. Never hint at a higher tier that didn't happen.

**Staging for all three**
- The lump sits on the opening spot with the player to one side. The critter faces the camera. The cycle 8 loop review found ours facing away.
- Critter fills 35-50% of screen height at the hold. Nothing crosses its face.
- Total cash updates *after* the reveal.
- Very rare and one-of-a-kind can't be skipped by mashing. If a Yeti fight is on, save the reveal for afterwards.
- Other players never lose control of their camera or movement.

### A. Rare: the Golden Owl, "Someone's in there" (4 s)

| Time | Critter | Camera and world | Layers |
|---|---|---|---|
| 0.0-0.5 | Lump hops like any common one, lands, **doesn't open** | Normal view | Small puff |
| 0.5-1.2 | Two round holes melt open. Two eyes. One slow blink | Pushes in gently. Yard light drops by a third, snowfall slows | "1 in" starts climbing, top of screen |
| 1.2-1.6 | Eyes slide left, right, then straight at you. Stillness | Camera stops | Nothing else moves. This is the pause |
| 1.6-2.2 | Head pops out and turns a full circle, unwinding the snow in one long ribbon | Slow motion, about half speed, for 0.3 s | 24 chunks follow the ribbon; gold shows underneath |
| 2.2-2.6 | Wings snap open toward the camera, then fold | One push back, as if from the wing beat | One gold ring on the snow; number stops at the true odds |
| 2.6-3.6 | Fluffs up to twice its width, shrinks back, hoots, looks pleased | Holds. Light returns | "GOLDEN OWL" and price above. Three or four feathers drift down |
| 3.6-4.0 | Hops onto the player's arm, ready to leave for its pen | Returns to play | All feathers gone by 4.0 |

- **Colours:** gold, snow white.
- **Phone:** 10 chunks, no feathers. The ribbon stays; it is one shaped mesh or trail.
- **Reduced Motion (3 s):** eyes open in the lump, hold, fade to the gold owl with wings open, name and odds. No spin, no slow motion, no camera move.

### B. Very rare: the Crystal Narwhal, "The yard is the sea" (7 s)

| Time | Critter | Camera and world | Layers |
|---|---|---|---|
| 0.0-0.8 | Lump lands and **sinks** through the snow, leaving a round hole | Camera tips down to look in | Ripples cross the snow as if it were water |
| 0.8-1.8 | Only the horn tip surfaces and cruises round the yard in a wide circle | Low camera follows it. Yard dims to deep blue | A carved line behind the horn; number starts |
| 1.8-2.6 | Horn passes the pens | Each critter it passes jumps up in turn and watches | A wave of heads, 0.1 s apart |
| 2.6-3.2 | Horn sinks. Nothing | Camera stops on flat, empty snow | **Full stillness.** Number pauses partway |
| 3.2-3.8 | **Breach.** Bursts out, whole body, arcing over the camera | Slow motion at 40% for 0.5 s; camera tilts to follow it overhead | One crown of 8 large snow pieces; crystal body catches the light |
| 3.8-4.4 | Belly-flops | Heavy landing: one shake, ground dips, pens and player bounce once | Snow ring runs to the fences, shaking each lamp as it passes |
| 4.4-6.2 | Surfaces, rests its chin on the edge, squirts a puff, tilts its head | Slow drift closer. Horn throws a few coloured light patches on the snow | "CRYSTAL NARWHAL", true odds, price. Line sent to the server |
| 6.2-7.0 | Dives, pops up inside its pen | Follows, then hands back control. Snow closes over the hole | Everything cleared by 7.0 |

- **Colours:** deep blue, ice white, with small rainbow patches only at the hold.
- **Phone:** crown of 5, two ripples, 3-4 pen critters react. Horn line stays.
- **Reduced Motion (5 s):** horn rises in the centre, light fades to blue over 0.5 s, critters turn to look, fade to the narwhal at rest with name and odds. No breach, overhead move, shake or bounce.

### C. One of a kind: the Aurora Mammoth, "It breathes in the snow" (12 s)

The rarest result only. **This act belongs to the mammoth. Another species at this tier needs its own.**

| Time | Critter | Camera and world | Layers |
|---|---|---|---|
| 0.0-1.0 | Lump lands. **Thud.** It is heavier than it should be | Yard jumps once. Every pen critter stops what it's doing | Dark dent under the lump |
| 1.0-2.2 | Four stubby legs poke out. The lump stands and takes two wobbly steps | Small, funny, close. Camera at its height | Two deep footprints. No number yet |
| 2.2-3.4 | A trunk tip pushes out, sniffs, finds the player, boops them | Player leans back. Lamps go out one by one, far to near | Trunk is the only thing moving |
| 3.4-5.4 | **It breathes in.** Loose snow, then the falling snow, all streams into the trunk. The lump swells: player size, then house size | Camera pulls back and back. Trees and flags bend toward it. Sky goes dark and clear | Long curved snow streams; "1 in" climbs with each swell |
| 5.4-6.2 | Holds its breath. Cheeks full. Eyes shut | **Snowfall stops for everyone in the server.** Other players keep moving | Number holds. One flake drifts down and lands on its nose |
| 6.2-7.0 | **It sneezes upward.** Its whole snow coat bursts off | One shake. Camera tilts up with the blast | One thick column of snow into the sky; 12 large chunks; number lands on the true odds |
| 7.0-8.6 | Stands revealed at full size, dark against the sky | Where the column hits, aurora spreads outward across the whole sky, over about 1.5 s | Green to violet, slow. Its fur lights up in the same colours, from the feet to the tusks |
| 8.6-10.6 | Rears up, lands, trumpets, then looks down at the player and gives a small, gentle nod | Low hero angle, steady. **The long hold** | "AURORA MAMMOTH", odds, "#1 in this server" if true. Every pen critter copies the trumpet, badly |
| 10.6-12.0 | Lifts the player onto its back and ambles to the pen | Control returns. Soft snow starts again, tinted | Aurora stays 60 s as a server-wide sign, then fades over 5 s |

- **What other players get:** the pause in the snowfall, the column, the aurora, a line with the owner's name, and a marker pointing to the yard. They keep playing.
- **Colours:** night blue, then green and violet. Nothing else is coloured in the dark part.
- **Afterwards:** it stays bigger than any other critter in the yard and leaves faintly glowing footprints. That lasts longer than the show.
- **Phone:** 3 streams, 5 chunks, 4 critters copying. The aurora is 2-3 wide bands, not particles.
- **Reduced Motion (9 s):** legs and trunk appear; sky fades dark over 1 s; the lump grows in three gentle steps; hold; fade to the mammoth; aurora fades in over 2 s; nod. No shake, streams, sneeze or pull-back. Anyone else using Reduced Motion gets only the slow aurora fade and the line.

**Tell them apart with the sound off:** the owl changes *itself*, the narwhal changes *the yard*, the mammoth changes *the sky*.

---

## 5. Starting state table

A starting list to build from [INFER]. **★ = the ten that matter most.**

### Critters (shared rig moves, species flavour)

| State | Animation |
|---|---|
| ★1 Idle | Breathing plus random blink (every 2-6 s), weight shift, ear or tail flick, look around. Random start time, so no two match |
| Species act | One per species, every 20-40 s: owl turns its head round, penguin slides and stands up, fox pounces nose-first, walrus claps, seal balances a snow lump |
| Look at player | Eyes first, then head, then body, if within 12 studs |
| Walk | Feet planted; tail and ears late. Small ones bounce, mammoth sways |
| Notice the ball | Freeze, ears up, head snaps to it, 0.25 s |
| Dodge or panic | Short crouch, then scramble, feet slipping for the first two steps on purpose |
| ★2 Scooped | Swept up, limbs out, sticks with a bulge, 0.35 s |
| Stuck on the ball | Holds on, wobbles late, leans away from danger, waves when the ball slows |
| Too big, not scooped | Doesn't move. Slow look, one huff |
| Land | Squash, recover, shake off snow |
| ★3 Reveal pose | Faces camera. Own pose per species |
| Escape after a smash | Pops up, shakes, looks round, scampers |
| In pen: eat, sleep, play | Nibble; curl up with slow breathing; chase tail, or play with a neighbour |
| Bought | Nuzzles player, hops to pen |
| Sold | Waves, rides off on the gift sled. Never just vanishes |
| Buddy follow | Trots behind and to one side, catches up in hops, sits when you stop |
| ★4 Buddy cheer | Jump and spin on good moments, hides its face on a smash |

### Yeti

| State | Animation |
|---|---|
| Idle | Heavy breathing, scratches, sniffs the air |
| Notice | Head turns before the body; stomp, 0.5 s |
| Chase | Big side-to-side lope; plants hands on turns; throws up snow |
| Feint | Shoulder drops one way, body goes the other. The shoulder must be readable |
| ★5 Dive | Crouch, arms back, 0.5 s wind-up, then full stretch. Landing spot marked |
| Miss | Ploughs face first, legs kick, head pops out with a snow hat |
| Hit | Swipes a chunk, looks at it, pleased |
| Stunned | Sits, sways, dazed eyes, 2 s |
| Win | Pats his belly. No mockery of the player |
| Raid entry | Ridge shakes, hand over the edge, then he climbs up |
| Defeat | Slow fall backward, snow angel, waves a tiny white flag |

### Snowball

| State | Animation |
|---|---|
| ★6 Pack 1, 2, 3 | Squash and spring; lumpy, round, smooth |
| Cancel | Slumps to a pile |
| Launch | Stretches along its path, rounds out in 0.3 s |
| Roll | Spin matches ground speed; riders turn with it; groove behind |
| Grow | Dip, swell, settle, snow ring |
| Graze | Scuff on that side, loose snow peels |
| Crack | Dark line grows from the hit and **stays** |
| ★7 Smash | Short freeze, real chunks, riders leap clear |
| ★8 Bank | Thud, platform dips, gate closes, ball settles |

### Player

| State | Animation |
|---|---|
| Idle | Breath puff, rubs hands, stamps feet |
| Pack | Both hands squeeze; leans in more each step; hands stay on the ball's surface |
| Throw | Whole body, steps forward, arm follows through |
| Watch the ride | Hand over eyes, leans the way the ball turns, flinches at the Yeti |
| Cheer | Three versions, scaled to the result |
| Lose | Sits in snow, shakes it off, stands ready within 1.5 s |
| Wear new gear | Looks at it, one test move |

### World

| State | Animation |
|---|---|
| Gate select and deselect | Leans in and lights; others sag |
| Lift arrives and leaves | Slows, sways, settles; tug, then goes. Cable wheel turns |
| Stall opens, buys | Shutter rolls up, keeper appears; tag snaps off |
| Pen opens | Gate swings, bounces once, sign flips |
| Flags, trees | Wind in gusts, travelling across the yard. Not all in step |
| Lamps | Gentle sway; dim for rare reveals |
| Smoke | Slow curl, bends with the same wind |
| Snowfall | Light and layered; can slow, stop or change direction on cue |

### Screens

| State | Animation |
|---|---|
| Open, close | Grows from its button, 0.2 s; shrinks back, 0.15 s. Reduced Motion: fade |
| Hover, press | 104%, then 94% and spring back |
| Can't afford | Tag shakes twice, missing amount shown |
| ★9 Count up | Number jumps per item, not a smooth blur; each jump settles in 0.2 s |
| ★10 New item | World dims, item alone, name; then placed in use |
| Empty | Pen outline with a sleeping spot and one line saying how to fill it |

**Build order:** 2, 7, 8, 6, 5, then 1, 3, 9, 4, 10. The first five are the run itself. Do the three big reveals after these work.

---

## 6. Before building: check these
1. `GuiService.ReducedMotionEnabled` is listed in the [engine reference](https://create.roblox.com/docs/reference/engine/classes/GuiService), but tagged Hidden and with no description. Test that a LocalScript can read it. Add our own "Calm effects" setting either way.
2. Film our ball on our snow, muted, and ask someone what happened. White on white is the likeliest failure.
3. Time the three reveals on a real phone, with a full yard.
4. Confirm the finish is still unknown when the haul opens. If it shows on the slope, these reveals need a different secret.
5. Check which finishes exist and which are rarest. "Golden", "Crystal" and "Aurora" here are stand-ins; the acts don't depend on them.
6. Watch each reveal five times in a row. Anything irritating by the fifth goes.
