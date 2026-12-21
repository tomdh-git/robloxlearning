# Loop prototypes (2026-12-15)

> **Partly replaced (2026-12-16):** the Ride loop won and is the game. Its gates, size limits and lift choice were removed; see the eighth review.

Greybox tests of a new core loop, from the diagnosis in `2026-12-15_fifth-user-review_broken-loop-and-grader.md`. Only the owner can judge fun. The numbers below are about pace and structure.

**Switching:** Workspace attribute `LoopMode` = `classic` (default, v73), `roll` or `ride`. The "LOOP" button at the top left does the same. Only the place owner sees it, or anyone in Studio. It changes the mode for the whole server.

**Code:** three folders named `LoopProto`, in ServerScriptService, ReplicatedStorage and StarterPlayerScripts. Deleting them removes everything. To add "ride", put `RideServer` next to `LoopHost` and `RideClient` next to `LoopClient`; `LoopHost`'s header lists the functions each needs. The switch finds them by itself.

## Loop A: Roll it home

### How it plays
1. **Find and throw.** Critters bolt when you come within 17 studs, and throws don't home in. Throw while one stands still.
2. **Push the ball home.** It starts small and grows as it rolls. The camera turns to face home.
3. **Pick a line.** Deep snow grows the ball fast but is slow. Ice is quick and slippery. Slush melts it. Rocks chip it.
4. **Deal with the Yeti.** He chases, then leaps at a red circle. Steer out of it, or throw a piece of your own ball during his wind-up to knock him down.
5. **Place it.** A pen cracks it open and pays cash per second. The strength pit uses it up and makes you stronger.

**The main idea: the ball's size is its value, its health and its ammo.**

### What I changed from the brief, and why
| Change | Why |
|---|---|
| Strength comes from feeding a catch to the pit, not from a separate exercise | Every catch becomes a choice: earn now or get stronger |
| No locked zones. A critter above your strength just rolls slowly | Trying a heavy one early is a gamble you may take |
| Size is earned; only the finish is rolled | What you did on the trip decides the result. The label on the ball shows the chance of a special finish, from the same table the server rolls |
| Each strength level adds an ability: grab more critters, smash rocks, flatten the Yeti with a Huge ball | An upgrade should change what you do |

### Measurements
**Basis:** *scripted* = a bot in the real game, with reaction delays, that ignores about 40% of leaps. *Played* = simulated real key presses or touches. *Inferred* = reasoning only. One simulated player throughout.

Final tuning, one scripted run of about 320 s: 13 placed, 1 lost.

| Target | Result | Basis |
|---|---|---|
| Throw to placed, 10-30 s | Median 11 s. Near belt 7-11 s (median 9, **too short**), middle 16-21 s, far 21-25 s with **one at 51 s**. 7 of 13 were inside the target | Scripted |
| Whole cycle, including the walk out | About 25 s per catch | Scripted |
| Change of activity under 60 s | Yes. The longest single stretch was a 46 s roll | Scripted |
| Two or more decisions per catch | Which critter, which line, pen or pit. Dodge or shoot is added when the Yeti arrives | Inferred from the design; the log shows dodges, stuns and both placements |
| Trips that fail | 1 of 14 (7%), with 4 other bites survived | Scripted |
| Upgrades change play | Yes in the log: grabbing extras from level 2, smashing rocks at 3, flattening the Yeti at 4 | Scripted |

**Played**
- **Keyboard:** one throw that hit, and one ball rolled home, steered to the pit and fed in. The bot had caught that critter.
- **Touch, iPhone 17 Pro size:** walking with the thumbstick, and one throw with the button that hit. The Yeti took that ball while I waited on my tools. **Pushing a ball by touch was not completed**; it uses the same movement input as the keyboard.

### Is there still something to do for 5 minutes with effects off?
**Probably yes, but not much beyond that.** The prototype has almost no effects, and through 5 minutes the bot kept meeting new situations: a new belt, a new ability, a fuller yard. But it reached top strength and opened every pen in under 5 minutes. After that only bigger numbers are left.

### What was dull or wrong, and what changed
| Found | Change |
|---|---|
| The Yeti smashed a ball before the player reached it | He ignores an unreached ball for 12 s |
| Shooting him always worked: no bites in about 280 s | He now leaps at a marked spot, and only a hit during his wind-up knocks him down |
| Growth outran his bites, so nothing failed | Bigger balls grow slower and bites scale with size |
| Far trips became up to 50 s of constant leaps | He rests longer, especially after a dodge |
| He never hit a ball that rolled straight on | The server was underestimating ball speed. Fixed, and bites appeared |

### Still weak
- **Near belt:** short, and the Yeti reached the ball in only 1 of 7 early trips. The first 90 s is the calmest part, which is the wrong way round.
- **Cash has little use.** Pens are its only cost, and v73's incomes jump about 10x per zone, so one far catch makes earlier pens pointless.
- **Cracking open is instant.** There is no moment of suspense.
- **Nobody else sees your ball.** Each player has a private arena drawn on their own device. A real version needs a shared field, since showing off the catch is a strong reason to stay.
- **Small overlaps:** v73's blizzard snow and guide arrows show in the arena, and text crowds together on a phone.
- **v73 keeps running behind it.** Prototype progress is never saved, but the real save still earns its normal shelf income while you play.
- **Not tested:** two players, a real phone, a slow connection, gamepad, or a cheating client. The server does limit ball speed and reject walls, and it alone decides size and rewards.

### What to watch for when playing
1. Do you ever take the deep snow on purpose, and is it tense?
2. Is dodging the leap fun the tenth time?
3. Does pushing feel heavy in a good way, or just slow?
4. Pen or pit: do you stop and think?
5. When it gets smashed, do you want another go?

### Next, if the owner likes it
1. Make the near belt longer and bring the Yeti in by the second catch.
2. One shared field, so others see and react to your ball.
3. A short, tense crack-open at the pen.
4. New income numbers, and something worth buying that changes the trip.

### Frames
`games/snowball-for-yetis/media/loops/`: `roll_1` to `roll_4` show one scripted catch at phone size, from throw to pit, taken before the last two tuning passes. The `roll_x` frames show the Yeti's leap on other trips.

### Rules for next time
- Run a bot that plays badly. A careful one hid that the Yeti could not hit anything.
- Log every event with a time from the first build. Each fix above came from the log, not from looking.

## Loop B: Ride the throw
**Status: playable from throw to payoff and saved (place version 85, not published).** Not done: a run steered by eye, dash and the last two zones in live play, and a ball push by touch in roll mode.

### How it plays
1. **Throw.** The camera goes with the ball down a long slope. Steer with A/D, the thumbstick, or by dragging a thumb anywhere on the screen.
2. **Collect and grow.** Green rings are critters you can grab. Red ones are too big and dent the ball, until it grows. White deep snow grows it fast.
3. **Juke the Yeti.** He slides across to block you, then dives. Fake one way and go the other.
4. **Lift home, or stay out?** Each zone ends in a lift on one side. Take it and the haul is safe. Skip it and the next zone's lift pays more (x1, x1.5, x2, x3, x5), but a smash loses the whole haul.
5. **Open the haul at home.** Critters pop out one by one, best last, and that one may turn out shiny. Spend the cash, pick a buddy, throw again.

**The main idea: every few seconds you choose between safe and greedy, and the ball shows what you stand to lose.**

### What I changed from the brief, and why
| Change | Why |
|---|---|
| Stopping means steering into a lift, not pressing a button | The choice becomes a line you must commit to |
| Zones are opened by abilities: HOP clears the chasm to Lake, DASH breaks the wall to Glacier, a big ball opens Summit | An upgrade changes what you can do |
| A critter from your haul can ride along: wider grab, one free crash, faster turns, or +30% cash | A single catch matters after it is sold |
| One WANTED species pays x3 | A reason to change line each run |
| The Yeti is in the first zone | Loop A's first 90 seconds were too calm |
| The haul opens over 1-4 seconds | Loop A's payoff was instant |

**Different from Throw An Egg Into Space:** you steer downhill through obstacles and choose when to leave. There is no upward toss, altitude or hatching. **Different from loop A:** no pushing, pens or strength pit.

### Measurements
**Basis:** *scripted* = a bot in the real game at phone size, deciding every 0.2-0.4 s with errors. *Headless* = the same bot on the run rules only, without the game. *Played* = simulated touch input. *Inferred* = reasoning only.

Final costs, one scripted session of 312 s: 18 runs finished, 16 banked, 2 lost.

| Target | Result | Basis |
|---|---|---|
| One run, 10-15 s | Median 11.3 s, range 3.9-17.1 s. **7 of 18 were inside the target**, 6 were shorter and 5 longer | Scripted |
| Full cycle, with payoff, shopping and walking | About 17 s | Scripted |
| Longest stretch on one activity | 17 s, then 5-8 s at home. But it is always the same ride | Scripted |
| Decisions per run | Which critters and line throughout, one Yeti juke per zone, one lift choice per zone. Not counted | Inferred |
| Runs that fail | 2 of 18 (11%) live. 9-19% headless, depending on upgrades (160 runs each) | Scripted, headless |
| Upgrades change play | HOP at 50 s opened Lake. LONG ARM at 188 s allowed starting in Forest. DASH was not bought in 312 s | Scripted |
| How long until content runs out | Not reached: the bot was still buying at 19-24 minutes and the test stopped at 25. Gaps of 4-7 minutes before DASH. DASH cost more and HOP and BIG START slightly different amounts in that test | Headless, 4 sessions |

**Played by touch, iPhone 17 Pro size:** one full run by thumb drag: throw, 8 critters, one crash, two Yeti jukes, lift in Forest after 11.4 s, $206. The drag was **planned in advance for a known course**, because my tools cannot react in time. It proves the controls work, not that they feel good. Two earlier tries with bad timing were smashed after 3 s. One keyboard run was also lost, after 3.9 s.

### Is there still something to do for 5 minutes with effects off?
**Probably yes.** There are almost no effects, and at 312 s the bot still had DASH, Glacier, Summit and four other purchases ahead. Whether the same ride stays interesting that long is for the owner to judge.

### What was dull or wrong, and what changed
| Found | Change |
|---|---|
| Over half of first-zone runs died early (headless) | Emptier opening rows, and a fresh ball survives one rock |
| Big balls shrugged off every hit | Hits take a share of the haul: 15% for a rock, 30% for the Yeti. Growth slows with size |
| DASH could still be recharging at the ice wall after use on the Yeti | Shorter recharge |
| The first two purchases came after one run | Higher costs |
| The payoff was tiny on a phone | The camera moves closer |

### Still weak
- **Short runs:** the first lift comes after about 6 s, so cautious players get 6-second runs.
- **Income swings:** hauls ran from $12 to $2,180. One shiny or wanted catch outweighs several runs.
- **One verb:** riding is most of the time. Home is only shopping and a buddy pick.
- **Phone text overlaps:** the buddy prompt covers the 2ND BUDDY pad, and payoff prices crowd together.
- **Nobody else sees your ride.** Each slope is drawn only on its rider's device.
- **v73 shows through:** blizzard snow appears on the slope, as in loop A.
- **Not tested:** two players, a real phone, a slow connection, gamepad, or a cheating client.

### Code
`RideServer`, `RideClient`, `RideConfig` (all rules and the run itself) and the remote `Ride`. The rider sends only steering and button inputs. The server replays them on its own copy of the course and pays from that. The test bot (`RideBot`) was removed from the place; it is in place version 83, and the client still has its Studio-only hook.

### What to watch for when playing
1. Do you ever skip a lift and regret it, then want another go?
2. Is juking the Yeti fun the tenth time?
3. Is it too fast to read on a phone?
4. Do you care which buddy you take?

### Exact next step
1. The owner plays roll and ride.
2. Set ServerStorage `FreshProfile` = true, mute, and restore `RideBot` from version 83. Run ride for 10 minutes to check DASH, Glacier and Summit live.
3. In roll mode at phone size, push one ball home by touch.
4. Clear `FreshProfile`, and remove the mute and the bot.

### Frames
`ride_1` to `ride_4`: one scripted run, throw to payoff (no frame of its lift). `ride_x_touch_run_at_lift` is the touch run. `ride_x_yeti_juked` is another run.

### Rules for next time
- Keep the run's rules separate from drawing. Hundreds of test runs took seconds, and the early deaths were fixed before the first playtest.
- A repeatable course makes a touch test possible even when the tester cannot react.

## Side by side
Classic is from one earlier scripted run of v54 (99 catches in 2 minutes), not v73. Roll and ride are one scripted session each, with different bots, so small differences mean little.

| | Classic | Roll | Ride |
|---|---|---|---|
| One catch or run | About 1 s a catch | Median 11 s | Median 11.3 s, several critters |
| Full cycle | About 1.2 s | About 25 s | About 17 s |
| Inside its own time target | Not measured | 7 of 13 (10-30 s) | 7 of 18 (10-15 s) |
| Failures | Not measured | 1 of 14 (7%) | 2 of 18 (11%) |
| Longest single stretch | Not measured | 46 s | 17 s |
| Decisions | Not measured | Critter, line, pen or pit, dodge or shoot (inferred) | Critter, line, juke, lift or stay, buddy (inferred) |
| Upgrades change play | Mostly numbers (fifth review) | Yes, 3 abilities seen | Yes, 2 seen. DASH not seen live |
| Content runs out | Not measured | Under 5 min (scripted) | Not reached in 25 min (headless, near-final costs) |
| Full run by touch | Not measured | Not completed | Yes, pre-planned input |
| Is it fun? | Owner: the loop is wrong | Owner to judge | Owner to judge |
