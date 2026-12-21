# Rules library: lessons sorted by craft

Each rule was paid for by a real mistake. The stories are in `docs/learnings/`. Rules here must make sense for **any** game. Read the section for your job before starting it.

**Adding one:** write it as a habit with a check, no theme words, and merge it with an existing rule if it's the same idea. Keep each section under 15. If it only holds for some formats, start it with its scope ("For luck-result games:", "For anything aimed or steered:"), and say what it protects so other formats can protect the same thing their own way. Scoped rules are optional for other formats until their own evidence asks for them. Where a rule came from a mistake, write the rule and when it applies; the story belongs in `docs/learnings/`. Choices that change per game are not rules: they go in `DECISIONS.md`.

## Loop and fun
- Start from the player fantasy and the format's core verb, never from the last game's mechanics. Keep the inspiration's base, write three different twists on top, grey-box two versions (`IMAGINATION.md` part B).
- The user's ideas point a direction. Research adds to and removes from them, and the brief records why.
- Reasons to stay come from the loop (one clear next goal, a near miss, a new place, a visible growth step), not from more things on screen.
- Prove the loop in grey blocks before any art. If it isn't fun as blocks, art won't help.
- The whole game fits in one sentence.
- **The player sees their choice cause the result.** For luck-result games: the player decides something, then luck decides the result, and shown odds move with the choice.
- No waiting for a marker that moves by itself, unless timing is the format's fun (rhythm, jumps, fighting). Elsewhere skill means choosing well, not catching a swing. Which kind of skill a game has is a decision (`DECISIONS.md`).
- What's highlighted is exactly what happens.
- First reward or visible progress on the first or second try, even after failing.
- A good and a bad player must get different results, and even the worst gets something.
- Controls are introduced one at a time. The control set may grow through progression, but each new control arrives only after the last is used well. Powers that work by themselves or open new places cost the player nothing to learn.
- Compare the first and last upgrade in play. If nothing looks different, the upgrade isn't real.

## Simplicity
- **Easy comes from pacing, not from cutting.** Simplicity rules govern what's on screen at once and how things are taught; they never remove a core part of the format (fighting, losing, a tech tree, rebirth). Keep the genre's proven base, then introduce each system one at a time as the player is ready.
- **Start from the inspiration's base, add on top.** Copy the format's proven loop, stakes and progression first; put the new ideas on top of it; fix the inspiration's flaws (`SURPASS.md`). Don't redesign the base to be "nicer" or "cleaner" without evidence it's more fun.
- One obvious thing to do, one next goal.
- Word budgets per screen, set in the brief (starting values: home 12, action 5, reward 6, instruction 3). Count them with a script on every change.
- Something needing a sentence needs changing.
- Every addition to a screen removes something from that screen.
- Count ideas as well as words: at most five things to understand in the first minute.
- Cause test: show a stranger the screen before and after each choice. If they can't say what it changed, cut the choice or make the effect visible.
- One kind of thing means one thing. Never make the same object good sometimes and bad other times.
- Put choices inside the fun part, where the player can see them, not in a menu before it. For run or ride games: as risk on the route (rarer prizes near hazards).
- A control is taught when the player has used it, not when text was shown.

## Numbers
- Simulate at least 25 minutes with weak, average, good and idle players. Report the middle and the worst case.
- Check the simulator against one real session before trusting it.
- Separate how much progress comes from skill, from luck and from time.
- Check both ends: the longest wait AND when everything has been bought. Keep one upgrade that never runs out.
- **A long wait inside one step needs visible sub-steps, not just tuning.** Put them on the thing that grows (plates, rooms, parts that change one by one), so progress shows in the world, not only in a bar. Simulate the gap again afterwards.
- **Check the sim's speed in units before trusting the targets.** If an item takes about a second at any size, bar per second equals item value; values copied from a bigger scale make the whole game ten times too fast.
- An upgrade must feel like something (starting value: at least 25% more per step). If cost grows much faster than its gain, waits grow without end.
- Shown odds and rolled odds come from the same function, and a test rolls it 10,000 times.
- After repeated bad luck, quietly make the next try easier. Never announce it.
- **Test timing with human reactions.** Simulate every dodge or catch with a 0.2 and 0.3 s delay. A warning needs at least 0.6 s from the moment it can be seen. "Possible with perfect input" is not fair.
- **Time sequences with the luckiest result,** not the common one. A safety limit that fires in normal play is a bug, and it usually cuts off the best moment.

## Input and bugs
- One press does one thing. Choosing and starting are separate presses.
- Test every button with a tap, a double click, a slide-off, and a press held across a screen change.
- For anything aimed or steered: aim at the target, beside it, behind it, and let go over something else.
- Hiding a feature means stopping its input too.
- Every step that hides the main button, on server or client, has a time limit that brings it back, even if the code errors.
- Test the rare path on purpose (the rarest reward, the biggest growth step, the last level). The common path hides its bugs.
- Read the error log at the end of every session.
- Seeing the wrong thing? Find out what's really being drawn before changing settings.
- **When a prototype becomes the game,** list what prototypes skip (saving, late joining, leaving, errors, several players) and do those first.
- **After a second failed fix, stop and find the cause.** Cast a ray, list what is in front, read the log. A third guess costs more.

## Models
Which tool may make what: `MODELING.md` "Tools".
- Write the brief first: part counts, personality, one feature worth wanting, colours.
- Shape before paint, judged in solid black beside the finished set.
- Search every character name before using it, together with the platform's big games. Generic names are often taken.
- Three flat options, then choose. Reject any that reads as something else.
- No pale colour on the outline against a pale background, and the reverse.
- Small pale features need a dark shape right behind them.
- Check flat parts from four angles. Bend every joint both ways before painting.
- Paint by role, so recolours come free.
- Re-import the exported file and look at it. Renders of the source prove nothing.
- Keep old files until the new ones are seen working.

## Worlds
- Block out from the real cameras first.
- Render tiling pieces A next to B, first and last.
- Anything that changes colour in play is its own untextured mesh.
- When the player pays or plays to reach a new place, it changes ground, light, edges and has one landmark, seen from the place before. Shared walls are what make places look alike.
- Vary outlines, not just colours, in a row of copies.
- For tracks and courses: after lengthening or joining one, ride all of it at the left edge, the middle and the right edge. Check that nothing comes between the camera and the player.
- Contact with the ground is modelled: drift, shadow, scuff.
- Measure the player's path in the final layout.
- The largest object on screen is never a placeholder.
- **Judge a place through the game.** A model sheet proves the model. The game camera, sky, effects and first-screen objects together prove the place. Give each view a triangle budget before modelling.
- **When a prop keeps looking wrong, try the screen without it.**
- **Saturated colour belongs to what the player wants or must avoid.** Ground, walls and backdrop stay calmer, and a hazard never shares a colour with a reward.
- Full method for environment pieces from Blender to a lit Studio scene: `WORLD_KIT.md`.

## Light and colour
- Set light in the game, not in the modelling tool. Expect to redo it.
- Washed out: lower ambient light first.
- Bloom is seasoning. Get spectacle from movement, size and colour.
- White effects on a pale ground need a dark edge or strong colour.
- **Draw the sky for the camera.** Work out which angles the game camera really sees (often only 0 to 15 degrees above the horizon) and put all the colour there. Preview that strip, not the whole picture.
- **Two surfaces, two colours?** Compare which way they face and list every light that reaches them before changing any tint. Turn a lamp off when its object is hidden.

## Screens
- Name the one thing to press on each screen, and measure that it's the largest.
- Labels sit under their own subject when something else can stand behind.
- Include Roblox's own buttons in every layout check.
- Upright phone first: it's where things get cut off.
- No more decimals than a person would say out loud.
- **Give the first screen sizes in percent** (player, goal, reward, empty space) and measure them. "Looks fine" lets the player shrink to a speck.

## Information
How to choose and draw each channel: `SHOWING.md`.
- **Highest channel first:** world, motion, shape, number, word. Write why a fact steps down a level.
- **Hide the HUD and ask a stranger** where they are, what changed and what's next. Any answer that needs the HUD back is a fault.
- **Every number can be named from the picture.** One main number in view; bars never pass full; zeros hidden.
- **The next reward looks clearly different** from the current one: a new outline, not a new shade.
- **One message, one layer.** Messages queue at the edge; a popup never opens over a popup.
- **Progress is drawn as a place or a body,** not a list: a map, a tree, a rail, the character itself.
- **Each state has a picture, a motion and a sound,** and the three agree.

## Beating the inspiration
- **Every reference gets a flaw hunt** (`RESEARCH.md` section 4). The goal is to surpass it, line by line, with a check per line.
- **Match every strength first,** then beat the flaws. A beautiful game that drops the inspiration's best moment still loses.
- **Judge side by side:** same moment, same size, ours beside theirs. A row we lose is a FAIL, whatever our own rubric says.
- **Look outside the game too:** icon, thumbnails, store text, loading, sound, update rhythm and money get the same hunt.

## Motion and effects
- Table of every object and state first. Empty cells are faults.
- Wind up, hit, follow through, settle. Neighbours never in step.
- Quiet before the burst. One focus. Two or three colours. A clean end.
- Each rarity or milestone step adds a new kind of thing, not more of the same.
- The character causes the effect and stays visible.
- Judge strips with the sound off, from the player's camera.
- Test clipping with the smallest, the largest and the busiest case.
- A calm version for Reduced Motion, and no rapid full-screen flashing.

## Money
- Follow every paid item to the end: does the player hold what they paid for?
- Test it on the failure path, twice in a row, with the store down, and while leaving.
- Offers sit where the player already wants help, and never block the way.
- Odds before any paid luck. A real free path. Bugs are fixed free.

## Agents and tools
- One writer per file set. One agent in each live app.
- Save and log after every step; assume you'll be cut off.
- Fixed facts (ids, names, values) go in files, not messages.
- The plan says what to do when something doesn't fit.
- Record proof after the last change, not before. Check that the picture shows the new version.
- "Done" needs a picture or a number. The coordinator opens the picture.
- **No desktop control.** Work headlessly through the Studio and Blender MCPs, files and shell; never use computer-use or bring a window to the front. If a check needs a window in front, verify by measurement (a ray, bounds, counts, logged numbers) and leave the capture for a session with the user present. A capture of a hidden or minimised window proves nothing.
- **Mark and remove temporary test code.** Prefix it `TMP_`; keep test drivers as text outside the place and inject them into an unsaved state; search for `TMP_` before every save.
- **Test through the real path.** The server overrules client-side forcing: drive real inputs, or stage a rare result from the server by sending the client the message it would really get. Edit-mode `require` can return a cached old copy: test a fresh clone. Screenshots stall the game, so never time anything while capturing.
- Give one builder at most three steps per run. Long briefs stall on the first steps.
- Two failures on one step: stop and move it up a level.
- **Read a builder's small fix before accepting it.** Watch for a magic factor that fits one case, and for code that a comment on the same line has swallowed. Comments go on their own line.
- **Measure the visible body,** never a model's extents: invisible hit boxes are included.

## Reviewing
- The reviewer knows nothing and starts negative.
- Scores are against live games, lowest part counts.
- Review the first one before making ten.
- Calibrate graders against the user's own past scores when available, and compare every time. Graders have scored a build far above the user before. If we're more than 5 above, fix the reviewing before the game.
- **Whoever designed the step checks the pictures.** A builder's "yes" means "I did something about it". Compare the picture with the exact words of the plan.
- **Judge the ordinary frame, not only the peaks.** Peak moments can beat live games while the second-to-second frame ranks near last, and the ordinary frame is what players see most.
- **Keep one approved picture per screen.** Compare every new capture of that screen with it, whatever the capture was taken for. Good screens slip while other things are being fixed.
