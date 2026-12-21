# Seeing: how to notice small flaws in our own work

The maker sees what they meant to make. These habits force you to see what's there.

## 1. Seven looks at every picture
Do them in order, one at a time. Write down what you see before deciding whether it matters.

| Look | How | Finds |
|---|---|---|
| **Squint** | Shrink to 60 to 400 px wide | What the eye hits first. If it isn't the thing the player needs, the picture is wrong |
| **Black** | Fill shapes with solid black | Lumps, lookalikes, parts that vanish |
| **Grey** | Remove the colour | Pale on pale, dark on dark |
| **Edges** | Follow every border: screen edge, ground contact, where two things touch | Cut-off items, floating, sinking, gaps, tangents |
| **Count** | Words, buttons, ears, legs, identical copies | Clutter, extra parts, copy and paste |
| **Neighbour** | Put it beside a live game and beside the inspiration, at the same size | Too bright, too flat, too plain, wrong amount of detail; anywhere we only match instead of beat |
| **Stranger** | "What is this? What do I do? Why should I care?" answered only from the picture | Meaning that exists only in our heads |

For anything that moves, add a **strip**: 6 to 8 frames in a row with no sound. Can you tell what happened? Does it start, hit and settle, or just appear?

**For gameplay, use the clip test:** record a new player's first 30 to 60 seconds, lay it out as stills 2 seconds apart, and ask at each one: what is being asked of me, and did my last action cause this? Any answer that needs our documents is a fault. When the user says something "feels" wrong, do this before proposing anything.

## 2. From symptom to cause
"It looks off" isn't a finding. Keep asking until you reach something you can change.

| It looks | Usual cause | Change |
|---|---|---|
| Washed out, milky | Too much ambient light; light added to light surfaces | Lower ambient first, then sun; deepen shadows with a colour, not grey |
| Cheap or plastic | One flat colour per part, same roughness everywhere, no contact shadow | Colour by role, darker undersides, a shadow or drift where it meets the ground |
| AI-made | Even spacing, mirrored layout, identical copies, everything the same size, details without a purpose | One large, some medium, many small; break the mirror; every detail must have a reason |
| Empty | One ground texture, nothing near the camera | Path, foreground objects, things that show use |
| Cluttered | Many things at equal strength | Pick the one; make the rest smaller, duller or gone |
| Hard to read at speed | Subject and background share brightness | Dark rim, ring or shadow under the subject; calm the background |
| Like another animal or character | Shares that thing's two most famous marks | Name the nearest lookalike and remove its marks |
| Rare but boring | Only the colour changed | Change the outline, the material and how it moves |
| Stiff | Everything starts and stops together | Offset parts, add wind-up and follow-through, vary timing |
| Confusing | It needs a sentence | Change the thing, not the sentence (`SHOWING.md`) |
| Boring to play | The player's input can't change the result | Give a choice whose effect the player can see. In a luck-result game, a decision before luck decides; in a growth or build game, a visible fork in what grows |

**Fix the cause with the widest reach first.** One light setting can repair forty objects; repainting them can't.

## 3. Traps we fell into
| Trap | What happened | Habit |
|---|---|---|
| Looking at the render, not the game | Lovely in Blender, washed out in Roblox | Judge in the game's light, from the player's camera |
| Scoring progress | "Up from 10%" felt like quality | Score against live games, never against last time |
| Trusting tests | 34 of 34 passed while a new player earned nothing | A person plays it before it counts |
| Trusting reports | "Done" meant the code was written | Done means seen. Open the capture yourself |
| Explaining | Every fix added text | Ask what can be removed first |
| Telling the reviewer | It was given scores and known bugs, and agreed with them | Fixed brief, no context |
| Blaming the thing on screen | A see-through object turned out to be an old placeholder drawn on top | Find out what is actually being drawn |
| Trusting an old copy | A test loaded a stale script and "proved" a bug | Test a fresh copy |
| Fixing the example | The user named one flaw; only that one got fixed | Treat each complaint as one of a family. Search for its relatives |
| Timing while capturing | A reward sequence "took 9.5 s" because each screenshot stalled the game; it was 7.5 s | Time with logged clocks, never during captures. Captures lag about 0.5 to 1 s: slow the game down for strips |
| Trusting our own clicks | Two buttons "did nothing"; the agent's clicks were landing 58 px low | Before reporting a dead control, check where the click landed |
| Blaming the obvious piece | Everyone blamed the walls for hiding the subject; it was a backdrop piece whose bounding box stood over the path | Ray from subject to camera and list what it hits |
| Copying the last game | Examples came from one game, so new designs drifted back toward it | Run `IMAGINATION.md` part A at stages 1b and 2; general pages carry no examples from our games |

## 4. The self-review, before anyone else looks
1. Take fresh captures from the running game: first screen, busiest moment, best moment, worst moment, phone.
2. Do the seven looks, then the amateur tells (section 5). Write at least five flaws. Can't find five? Compare with a live game and with the inspiration, and look again.
3. For each: where exactly, cause, change, and who makes it.
4. Fix the widest cause. Capture again from the same camera. Put before and after side by side.
5. Say out loud what's still weak when showing it. Hiding a flaw costs more than having one.
6. Only then send it to an isolated reviewer (`docs/process/REVIEWER_BRIEF.md`).

## 5. Amateur tells: what makes work look "vibecoded"
Players call a game amateur or AI-made when **nobody seems to have owned the whole**: choices that were never made (defaults), choices that disagree (inconsistency), and things nobody took away (clutter). Use this list on our own captures at every self-review, and on every reference in its flaw hunt (`RESEARCH.md` section 4). Per-element lines: `docs/process/ELEMENT_AUDIT_SYSTEM.md`.

| Area | Tell | What a studio does instead |
|---|---|---|
| **Whole** | Two art directions (icon one style, game another; textured next to flat) | One palette, light and shape family from icon to menu (`STYLE.md`) |
| | The hero is a speck; the middle of the screen is empty ground | Camera and spawn frame the subject; foreground filled |
| | Mirrored layouts, even spacing, identical copies | One large, some medium, many small; hand placed |
| **Defaults** | Stock fonts, stock UI frames, stock particle textures, default materials, flat checker or plain ground | Each one chosen and named in the style bible; nothing in view that ships with the engine unchanged |
| | Emoji or font glyphs as icons | Rendered icons from the game's own models |
| **Screens** | More than about 7 HUD items; badges on everything | 5 to 7; extra items appear when first useful; a badge means one real thing |
| | Several messages in the centre at once; popup on popup; titles colliding | One message, queued; one layer, the one below dimmed |
| | Numbers nobody can name; bars that run past full; zero values shown | One main number; full bar turns into the action; hide zeros |
| | Text walls, legends of keys, labels that contradict the state | Teach by doing; label matches state; word budgets |
| | Buttons with no hover, press or disabled look | Every control has all its states (`UI Juice and Timing`) |
| | The whole UI built in code from rounded boxes with strokes, no drawn art; every button a different bright colour; mixed letter case | Drawn panels and icons; a three-colour UI palette with one colour per meaning; one casing rule |
| | Letterbox bars or black frames nobody asked for; text over text | Look at the real capture before calling it done |
| **World and models** | Floating, sinking or intersecting objects; hard-edged terrain patches; black shadow slabs | Contact on every object; natural edges; soft tinted shadows |
| | Mixed construction languages in one view (faceted, smooth, block-built and low-poly side by side); part-built props beside meshes | One shape family and one construction method per view (`STYLE.md`) |
| | One accessory or feature pasted on every character as "branding" | Each character gets its own feature; shared pieces only as a deliberate rarity set |
| | Ground detail stuck on as a separate disc; sky visible under the backdrop; tiles that are near-identical | Modelled contact; backdrop with mass below its base; tile variants that differ (`WORLD_KIT.md`) |
| | Even rows of trees or walls on both sides of a path, like a corridor | Clusters on one side, gaps on the other, one-sided features |
| | Models with no face, pose or personality; next tier looks like this one | A readable personality; each step changes the outline |
| | Things that say what they aren't (glowing orbs called food) | Collectables look like what they are |
| **Motion and sound** | Things appear and vanish without motion; effects that don't fit the world | Every state animated (`docs/process/ANIMATION_AND_EFFECTS.md`) |
| | Sounds from another style or loudness | One sound family, mixed (`Audio Sourcing and Mixing`) |
| **Outside the game** | Store text copied from a template; loading screen not the game's own; no update in weeks | Own voice and twist; own loading; a visible update rhythm |
| | Thumbnail with evenly sprinkled sparkles, frontal flat light, everything on one depth plane, no avatar doing the action | Two or three depth planes, rim light, one burst at the point of interest, an avatar mid-action |
| **Money** | Countdowns and "only N left" on kids' purchases; paid power over other players | `docs/process/MONETIZATION.md`, `Ethics and Guardrails` |

**Test that sums it up:** would a player in the target age range screenshot this to mock it? If yes, it's a FAIL whatever the rubric says.

**When the user finds something we missed,** ask which of the seven looks should have caught it. If none would, add a look.
