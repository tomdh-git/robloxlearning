# Animation and effects standard

**Base for every game:** an animation for every state and every interaction, alive, never clipping, in every situation the object can be in. With the sound off, you can still tell what just happened. Spectacle scales with rarity or step size: the rarest moments get maximum thrill, never sloppy. Motion style (bouncy, heavy, snappy, realistic) and how far effects go are this game's decisions (`docs/system/DECISIONS.md`, recorded in `STYLE_BIBLE.md`).

**Owners:** Animator builds, Gameplay exposes the states, UI animates the screens, Modeler makes rigs that can move, Reviewer checks.

## 1. Nothing is ever dead
- **State table first.** Before animating, list every object and every state it can be in. Every cell needs an animation, or a written reason why not. An empty cell is a FAIL.

Rows are kinds of object most games have; examples are illustrations from different formats. Each game keeps its real table in its own animation sheets: one table per actor with the columns **State | Motion (sheet names) | Effect (recipe names)**, and a "none" always gives its reason ("none: ears and head already say it"). Above the tables, list what can actually move today (which models have bones, which are one solid mesh, which are far copies), so nobody specifies a door that doesn't exist.

| Object | States that need motion | Examples |
|---|---|---|
| Creatures and characters | idle (several, random), look at player, move, notice, react (dodge, panic, cheer), get picked up or used, land, reveal pose, at home (eat, sleep, play), bought or sold, follow | Collector: characters picked up, carried, at home. Grow game: the player's own creature at every size and form. Tycoon: customers and workers |
| Threat or rival | idle, notice, chase, feint, attack, miss, hit, stunned, win, entry, defeat | Boss: entry and attack. Horror: the monster's search. Obby: moving kill parts |
| The thing the player controls (vehicle, pet, tool, own body) | get ready in steps, cancel, go, move, turn, grow, change form, near miss, hit, lose, arrive safely | Racer: charge, launch, drift. Grow game: each growth step and evolution. Obby: jump, land, fall, respawn |
| Player | idle, main action (prepare, do, cancel), watch the result, cheer, lose, buy, can't afford | |
| World | things that select and deselect, open and close, arrive and leave, build or unlock; ambient life (flags, lamps, smoke, trees in wind, weather) | Hub: gates, stalls, storage. Tycoon: a new machine dropping in. Obby: platforms easing in |
| Screens | open, close, hover, press, cannot afford, count up, new item, empty | |

- **Transitions count.** No popping between states. Interrupting any animation at any moment must still blend.
- **Idle is layered:** breathing, blinking, weight shifts and glances at random times. No two neighbours in sync.

## 2. Believable
- Anticipation, action, follow-through. Weight matches size: a giant doesn't move like a mouse, and a grown-up form doesn't move like its baby form.
- Feet plant; nothing slides. Tails, ears and loose cloth drag behind.
- Whatever the motion style in the style bible, physics still makes sense.

## 3. No clipping
Test each animation in the worst cases: smallest and largest size, every form and finish, next to a neighbour, against walls and fences, on a slope, inside its home or container, turning sharply, with headwear, two animations at once. Check frame by frame from at least three angles. A visible clip at play distance is a FAIL.

## 4. The mute test
Play with no sound. A viewer who has never seen the game must be able to say what just happened after every event in the game's state table. Illustrations: a collector's list might be picked, stored, lucky, lost, bought, could not afford; a grow game's might be ate, grew, evolved, too small, hurt, bought, could not afford. If they can't, add an effect **at the place it happened**.

## 5. Scale the spectacle to the rarity or the size of the step
For luck games the ladder is rarity; for progress games it is the size of the step (small gain, level, evolution, rebirth). Same budget either way.

| Moment | Budget |
|---|---|
| Every press | Small squash, a puff |
| Common result | Burst in the ground's material, pop, number |
| Good moment | Adds camera kick, trail, ring |
| Rare | Adds light change, slow motion, unique pose |
| Very rare | The world reacts: sky, ground, every creature nearby |
| Rarest | One-of-a-kind sequence for that item or form, seen by the whole server |

Each step must look obviously bigger than the last. Commons stay short so rares feel huge.

**Over the top, not sloppy:** one clear focus at a time; build up, pause, burst, settle; two or three colours; the subject (the creature, item or the player's own form) stays visible and is the star; effects end cleanly.

## 6. Limits
- No rapid full-screen flashing (photosensitive players). Respect Reduced Motion with a calmer version that still passes the mute test.
- No blanket bloom. Spectacle comes from motion, shape, scale and colour.
- Smooth on a phone: pool particles, cap counts, drop detail before frame rate.
- Excitement follows the real result. No fake near-misses, and no celebration to push a purchase.

## 7. How to build the motion system
A design that worked in a full build (74 sheets on twelve rigged characters, a large threat character, the player and the world), checked against Studio's best practices on 2026-12-16. Check `get_best_practices` again before building: animation APIs change.

### Who drives what
| Subject | Driven by | Why |
|---|---|---|
| Rigged characters and creatures | Our own sheets, writing `Bone.Transform` on the client | No uploaded clips needed; motion can follow a path the game decides at run time, which a fixed clip can't know |
| The player's avatar | Roblox's normal animations stay. Our pose is multiplied on top: `joint.Transform = offset * joint.Transform` in `RunService.PreSimulation`, skipped while `Animator.EvaluationThrottled` | Works with the new `AnimationConstraint` joints. Never write `C0`, `C1` or a `RigAttachment` |
| Hands on a held object that changes size | Two `IKControl` objects | Palms stay on it at every size |
| World pieces | Sheets on `Model:PivotTo` | |
| Screens | `TweenService` on a `UIScale` inside each button or panel | |

Animation Graphs are Roblox's tool for blending uploaded clips. Use them if the game has clips and a graph; with neither, the sheet system below is the simpler path.

### Modules (one folder)
| Module | Job |
|---|---|
| `Sheets` | The sheet text and its parser: `Sheets.get(name)` |
| `Species` (or `Cast`) | One row per character: limits, gait, foot box, blink distance, drag |
| `Motion` | The driver: `add(model, kind)`, `remove`, `base(rig, loopName)`, `play(rig, name, opts) -> bool`, `stop`, `look(rig, target)`, `travel(rig, pathFn)`, `hold(rig, seconds)`, `step(dt)` |
| `FX` | Pooled effects: `FX.play(recipe, cframe, opts)`, `FX.clear(group)` |
| `Cam` | Adds to the camera the game already sets: `kick`, `shot`, `release` |
| `Calm` | Reduced Motion: `on()`, `changed` |

**First, find everything that already moves these models** and switch it off for any model given to `Motion`. Two writers on one bone looks like shaking.

### Axes and units
- Every model's own axes: forward is -Z, right is +X, up is +Y. P (pitch, about X): + is nose up and swings a hanging limb forward. W (yaw, about Y): + turns to the model's own left. R (roll, about Z): + tips to its own left.
- Pairs (ears, arms, wings): the sheet gives the right side; the left uses (P, -W, -R).
- Bones point in odd directions; never use their own axes. Convert once, with B the bone's rest rotation in model space read while `Transform` is identity: `bone.Transform = CFrame.new(B:VectorToObjectSpace(offset)) * (B:Inverse() * CFrame.fromEulerAnglesYXZ(rad(P), rad(W), rad(R)) * B)`.
- **Check with one model:** a head yaw of +40 must turn it to its own left. If it goes right or tilts, the root frame is wrong.
- **Use YXZ everywhere.** `CFrame.Angles` turns in another order, and a flat spin becomes a barrel roll.
- Sheet distances are written for one reference height (for example 2 studs) and multiplied by `rig.height / reference`. Degrees never scale.
- **Foot guard:** after pitch and roll, rotate the foot-box corners and lift the body by the deepest one. On for every sheet unless it says `noguard`. Tilt the ground frame to a slope's normal, smoothed over 0.15 s.
- Squash by lowering the spine and head bones (worked: spine 0.11 x Sq, head a further 0.14 x Sq studs at 2 studs tall). **Never scale a bone or a skinned mesh.**

### One frame (`Motion.step(dt)`, called once, at the end of the game's own frame; `dt` capped at 0.1 s)
1. Drop rigs by distance and screen (limits below).
2. Sample the base loop, then the one-shot on top, into one table of channel numbers.
3. While a blend runs, mix from the **stored last drawn pose**: `v = old + (new - old) * smoothstep(t / blend)`. Never blend from zero. This is what makes every interruption safe.
4. Add extras: look-at, blink, springs, small flicks.
5. Clamp with the character's limits **after** adding, never before.
6. Write bones, and move whole models with one `workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)`.
7. Add-on pieces (hats, crowns, horns) are anchored, unwelded, and placed in the same `BulkMoveTo` from the body frame times the bone pose times a fitting offset.

### Sheets as text
Paste the timing sheets as strings and parse them; never retype them into tables.
```
@Name length once|loop in=0.10 out=0.15 pri=3
CH  time:value[ease]  time:value[ease] ...
```
- The ease is how the value **arrives** at that key: none = Sine InOut, `l` Linear, `o` Quad Out, `i` Quad In, `c` Cubic Out, `b` Back Out, `h` hold then jump. Evaluate with `TweenService:GetValue`.
- An unlisted channel is 0 (back to rest). Before the first key and after the last, hold that key's value.
- `opts.length` stretches every time; `opts.flip` mirrors side channels and swaps left and right.
- Springs give follow-through: smooth the body's acceleration over 0.1 s, cap it (60 studs/s² worked), feed it to a spring (3.2 Hz, damping 0.35) and add the result to ears, tail and similar parts, capped at 18 degrees.
- Blink: shut for 0.10 s every 2 to 6 s, one in six a double, 0.12 s apart. With closed-eye geometry hidden inside the head, slide the open and closed eye parts past each other by the measured distance in one frame.

### Priority and never in step
| Priority | What | Rule |
|---|---|---|
| 0 | Base loops | Always underneath |
| 1 | Fidgets, character acts | Refused if anything else plays |
| 2 | Notice, cheer, look | |
| 3 | Panic, hit, land | |
| 4 | Pick-up, escape, reveal, a threat's attack | |
- Equal or higher priority replaces what plays, blending over the new sheet's `in`. Lower is dropped, not queued. `out` blends back to the base.
- A one-shot that carries a **result** (attached, landed) finishes the result even when its picture is cut.
- Each rig gets its own random seed: random loop start, loop speed 0.90 to 1.10, own waits for fidgets and blinks. When one event hits a group, each member starts 0 to 0.25 s late.
- Motion is for the eyes only. It never changes the simulation's speed, positions, hit sizes, rewards or input; server and client must still agree.

### Limits (numbers that held in a full build; desktop / phone or slow)
| | Desktop | Phone or slow |
|---|---|---|
| Full motion | nearest 24 within 60 studs | nearest 10 within 45 |
| Base loop only, 15 times a second | to 140 studs | to 80 |
| Beyond that, or off screen (`Camera:WorldToViewportPoint`, 4-stud margin) | no updates | no updates |
| Live particles, all together | 220 | 90 |
| Pooled mesh debris | 16 | 8 |
| Swaying scenery | 12 | 0 |
| Point lights from effects | 2 | 1 |
Start in phone mode when `UserInputService.PreferredInput` is touch. Switch any device to it when the mean frame time over 3 s is above 22 ms, and don't switch back until the next round. The star of a reveal always gets full motion. Far copies without bones (`docs/system/MODELING.md`) get whole-body motion only; never start an act on one.

### Reduced Motion
`Calm.on()` = `GuiService.ReducedMotionEnabled` (read inside a `pcall`, listen for changes) **or** the game's own calm switch (a picture, no words). When on:
- Camera kicks do nothing; camera moves cut with a 0.3 s fade through a dark tint at 0.6 transparency, never to black or white.
- One-shots of priority 2 or more play at half size; spins over 90 degrees become 0. Idles, blinks and walking stay.
- Particles x 0.3, no trails. Ground rings stay: a ring is a mark, not a flash.
- Screens fade over 0.2 s, no bounce or shake. The result is still shown by pose, outline, number or mark.

### Camera
- **Kick:** push along the view axis and back, out in 25% of the time (Quad Out), back in 75%. A nudge, not a shake. Never turns the view, one at a time, the larger wins.
- **Shot:** aim at the target and pick the distance `d = size / (2 * fill * tan(FOV / 2))`, `fill` = share of screen height; in portrait use `fill x 0.7`. Cast a ray from the subject to the camera and move nearer, higher or lower until nothing blocks it.
- **Reveal light:** fade a **separate** `ColorCorrectionEffect` (steps of about -0.06 brightness with a cooler tint) so the game's own lighting is never changed; destroy it at the end inside `pcall` clean-up, also after an error. One soft `PointLight` on the star keeps it readable.
- **Never:** a white or black full screen, more than one brightness change per event, raised `Bloom`, or a tint over the whole screen during play.

### Reveals and skipping
- The result is decided by the server before the first reveal opens; nothing earlier may hint at it.
- One full show per batch: the highest tier gets its full version, last; other special results in the same batch get the short version. After a player has seen a tier five times, shorten its start.
- **Skip always works.** First press jumps to the landing step (which still shows item, tier and value; blend 0.1 s); a second press at least 0.3 s later ends at once. Skipping never changes the result and runs the same clean-up as a normal end. Ignore presses in the first 0.3 s: they're left over from the action before.
- Commons overlap and keep the batch's total time the same as before, because the economy simulation counts on it.

### Build order
- **Make a test row first:** a Studio-only script (switched by an attribute) puts every character in a row on flat ground and on the steepest slope, at the smallest and largest size the game can make, in every finish, with a thin dark line at ground level and a wall panel 1.6 x height away. It plays a named sheet in a loop at speed 1 or 0.25. A Studio-only slow-motion attribute that slows the stage clock, effects and rigs makes strips possible.
- **CLIP check:** speed 0.25, smallest and largest size, plain and rarest finish, flat and slope; front, side and three-quarter at the start, the widest pose and the end. Pass: no foot more than 4% of height under the line, nothing through the wall, a neighbour or its own head.
- One batch of three steps per builder run; save and log after each. A check that fails twice: write what you saw, switch that piece off, go on. Log what you **saw**, not what the code should do.
- Every effect call is guarded: a failing recipe switches itself off and logs once, and the game goes on.
- Before Roblox, run every sheet on the real model files outside Roblox at about 30 moments each and measure depth under flat ground. It finds sign errors cheaply but proves nothing about springs, add-ons, slopes or timing by eye.
- Every time and amount is a starting value. Tune by at most 20% and log it.

## Reviewer
Fill in the state table from play, not from code. Report empty cells, pops, clips and mute-test failures, each with a frame.
