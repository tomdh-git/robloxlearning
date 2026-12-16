# Animation and effects standard (user direction, 2026-12-16)

**The user wants:** an animation for every state and every interaction, realistic and alive, never clipping, in every situation the object can be in. Effects well over the top. With the sound off, you can still tell what just happened. Rare items get *really* over-the-top moments: maximum thrill, never sloppy.

**Owners:** Animator builds, Gameplay exposes the states, UI animates the screens, Modeler makes rigs that can move, Reviewer checks.

## 1. Nothing is ever dead
- **State table first.** Before animating, list every object and every state it can be in. Every cell needs an animation, or a written reason why not. An empty cell is a FAIL.

| Object | States that need motion |
|---|---|
| Critters | idle (several, random), look at player, walk, notice the ball, dodge or panic, get scooped, stuck on the ball, land, reveal pose, in pen (eat, sleep, play), bought or sold, buddy follow, buddy cheer |
| Yeti | idle, notice, chase, feint, dive, miss, hit, stunned, win, raid entry, defeat |
| Snowball | pack step 1-3, cancel, launch, roll, grow, graze, crack, smash, bank |
| Player | idle, pack, throw, watch the ride, cheer, lose |
| World | gates select and deselect, lift arrives and leaves, stalls open and buy, pens open, flags, lamps, smoke, trees in wind, snowfall |
| Screens | open, close, hover, press, cannot afford, count up, new item, empty |

- **Transitions count.** No popping between states. Interrupting any animation at any moment must still blend.
- **Idle is layered:** breathing, blinking, weight shifts and glances at random times. No two neighbours in sync.

## 2. Believable
- Anticipation, action, follow-through. Weight matches size: a mammoth doesn't move like a bunny.
- Feet plant; nothing slides. Tails, ears and scarves drag behind.
- Style is bouncy cartoon, but physics still makes sense.

## 3. No clipping
Test each animation in the worst cases: smallest and largest size, every finish, next to a neighbour, against walls and fences, on a slope, inside a pen, on the ball, turning sharply, with headwear, two animations at once. Check frame by frame from at least three angles. A visible clip at play distance is a FAIL.

## 4. The mute test
Play with no sound. A viewer who has never seen the game must be able to say what just happened after every event: picked, packed, threw, scooped, too big to scoop, hit, lucky, banked, lost, bought, could not afford. If they can't, add an effect **at the place it happened**.

## 5. Scale the spectacle to the rarity
| Moment | Budget |
|---|---|
| Every press | Small squash, a puff |
| Common catch | Snow burst, pop, number |
| Good moment | Adds camera kick, trail, ring |
| Rare | Adds light change, slow motion, unique pose |
| Very rare | The world reacts: sky, ground, every critter |
| Rarest | One-of-a-kind sequence for that critter, seen by the whole server |

Each step must look obviously bigger than the last. Commons stay short so rares feel huge.

**Over the top, not sloppy:** one clear focus at a time; build up, pause, burst, settle; two or three colours; the critter stays visible and is the star; effects end cleanly.

## 6. Limits
- No rapid full-screen flashing (photosensitive players). Respect Reduced Motion with a calmer version that still passes the mute test.
- No blanket bloom, an earlier user complaint. Spectacle comes from motion, shape, scale and colour.
- Smooth on a phone: pool particles, cap counts, drop detail before frame rate.
- Excitement follows the real result. No fake near-misses, and no celebration to push a purchase.

## Reviewer
Fill in the state table from play, not from code. Report empty cells, pops, clips and mute-test failures, each with a frame.
