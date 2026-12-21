# Showing: how to put information on screen without text

Players don't read. They look, follow motion and recognise shapes. Every fact the game must say (progress, the next goal, a choice, a status, a reward) gets the **highest channel that can carry it**, and only drops a step when that one can't.

Background: [[Information Channels]], [[Diegetic UI]], [[UI Juice and Timing]], [[HUD and Font Conventions]], [[Progression Maps and Trees]] (all in `docs/trends/knowledge-graph/`). Reference pictures for the current game: `games/<game>/media/refs/ui_info/`.

## 1. The channel ladder
| Step | Channel | Carries | Costs | Example (two different games) |
|---|---|---|---|---|
| 1 | **World** | Where, how big, what changed, what's next | Building it | The character is visibly bigger; a gate you can see past |
| 2 | **Motion** | Something happened, look here, it's ready | Timing work | A full bar starts to pulse; a door shakes before it opens |
| 3 | **Shape and icon** | What kind, how many, locked or owned | Drawn art | Masks for health; a silhouette for a locked form |
| 4 | **Number** | Exact amounts, odds, comparisons | Attention | One big score to beat; "1 in 2,500" |
| 5 | **Word** | Names, one verb, rare explanations | Reading time; younger players skip it | "EVOLVE", "TOSS!" |

**Rules for the ladder**
- Start at the top. Step down only when the step above can't carry the fact, and write why.
- A fact may use two steps (a shape plus a number), never five.
- Colour is a layer on any step, never alone: pair it with shape or motion (colour-blind players, small phones).
- Sound backs every step: each state change has its own sound family, pitch rising with value, and the mute test still passes.

## 2. Patterns
Each pattern names what it **protects**: if you drop it, protect that some other way.

| Pattern | Use when | Protects | Make it look good |
|---|---|---|---|
| **Body as progress** | Something the player owns grows or changes | The player sees their own progress without looking away ([[Competence and Mastery]]) | Change the outline, not only the colour; compare against a fixed object in view |
| **Ruler and before/after** | Size or power is the point | The jump is felt, not read ([[Exponential Numbers]]) | Old and new side by side at the reveal's settle; one known object (a hand, a door, a tree) as the ruler; one big number |
| **Now → next bar** | There is always one next step | The next goal is always in view ([[Goal Gradient Effect]], [[Future-Self Framing]]; start a new ladder partly filled, [[Endowed Progress Effect]]) | Portrait of now and next at the ends; the next one is a lit silhouette that clearly differs; the full bar *becomes* the action button; never shows more than full |
| **Locked silhouettes and "?" slots** | There is a set to complete | Gaps become goals ([[Completion and Collection Drive]], [[Curiosity Gap]]) | Owned = full colour and light; seen = silhouette; unknown = "?" in the same frame; count "12 / 30" once, at the top |
| **Progression map or tree** | Choices branch, or the path is long | The player sees where they are, where they could go and what they gave up | See section 3 and [[Progression Maps and Trees]] |
| **Ghost preview** | A choice has a visible result | The player sees the result before committing | A translucent preview of the result in place; confirm turns it solid with a pop |
| **Position rail** | Progress is a place (height, depth, distance, zone) | "How far" at a glance | A thin rail at the edge with zone marks and a "you" icon; marks light up as passed |
| **Number pop and roll-up** | An amount changes | Each action feels like it counted ([[Juice and Sensory Feedback]]) | Pop at the source, fly to the counter, counter rolls and bumps; bigger gains get bigger, slower pops |
| **Reveal sequence** | A big change or reward | The best moment lands and is remembered ([[Reward Prediction Error]]) | Build, pause, burst, settle; hide the HUD; the subject stays visible; end on before/after and hand straight to the next action |
| **Choice cards** | Two or three options | The choice is quick and readable | Two or three cards, each one picture, one name, one gain with its size; the best-for-you is not pre-picked |
| **In-world signs and gates** | Something belongs to a place | No HUD space spent; the world explains itself | Same font and colours as the screen UI; readable on a phone from the approach distance |
| **Quiet notifications** | Something happened off-screen | The player hears about it without being interrupted | Edge, not centre; one at a time, queued; duplicates merged ("+5 ×3"); rare events for everyone are one short line |

## 3. Recipe: a progression tree that looks good
1. **Decide the shape from the meaning.** A ladder for one path, a branching tree for choices, a ring or constellation for many small upgrades around one centre, a map for routes. Never a grid of boxes in a window.
2. **Put it in a place.** Draw it on a backdrop with depth (a sky, a wall, a page, the world itself) rather than a flat panel. The current position sits in the middle third.
3. **Three states, three treatments.** Owned: full colour, lit, slight glow. Next: full outline, soft pulse, the one you can act on. Later: dark silhouette or "?". Light means owned; nothing else glows.
4. **Line weight carries the path.** Owned links thick and lit, possible links thin and dim, impossible links absent. Links curve; they don't cross nodes.
5. **Nodes are pictures.** Each node is a rendered object or portrait, bigger than its frame, never an emoji or a letter. Size grows along the path, so later nodes look worth more.
6. **One description area.** Selecting a node shows one picture, one name, one line and one button. Nothing else on the screen talks.
7. **Motion tells the story.** On open, the path draws from the start to "you", then the next node pulses. On unlock: node fills, link lights toward the next, small burst, sound rising in pitch along the path.
8. **Show what was given up.** For exclusive choices, the closed branch dims rather than vanishing.
9. **Test:** a stranger, from one still, points to "you", "next" and "best", and says what the next one gives.

## 4. Making any of it look good
- **Depth:** at least three layers (backdrop, content, highlight), separated by shadow and blur, not boxes and strokes.
- **One accent:** one colour means "press this", one means "good", one means "danger". Everything else is calm.
- **Line weight:** thick for what matters now, thin for context, none for decoration.
- **Rendered icons** from the game's own models, lit like the world, breaking their frame slightly.
- **Motion on change only.** Idle screens are still; whatever just changed moves.

## 5. How to build it in Roblox
Check current APIs with the Studio MCP first (`get_best_practices`, engine docs). Checked 2026-12-17:
- **3D previews:** `ViewportFrame` with its own camera; set `Ambient`, `LightColor` and `LightDirection` to match the world's light. Rotate the model slowly; render static icons once.
- **Connectors:** `Path2D` (control points with tangents, `Thickness`, `Color3`) for curved links; tween colour or transparency to "light" a link.
- **Depth and glow:** `UIShadow` (`BlurRadius`, `Spread`, `Offset`, `Inset`, `Mode`), several `UIStroke`s, `UIGradient` (`Type` linear, radial, conical; `TileMode`; `Offset` tweens for sweeps).
- **Fades of whole groups:** `CanvasGroup` with `GroupTransparency`. It costs texture memory and goes blank past the client's cap: use it for short transitions, with fixed sizes.
- **Panels:** 9-slice (`ScaleType = Slice`) only with drawn panel art.
- **Motion:** `TweenService` with Back or Quad easing; a timeline table for reveals (`UI Juice and Timing`). A calm version under Reduced Motion.
- **In the world:** `BillboardGui` and `SurfaceGui` with the same fonts and colours as the screen UI.

## 6. Checklist
- [ ] Every fact on screen lists its channel and why the step above couldn't carry it.
- [ ] Hide the HUD: can a stranger still tell where they are, what changed and what's next?
- [ ] Every number can be named from the picture. No bar shows more than full. No zero is shown.
- [ ] The next reward looks clearly different from the current one.
- [ ] One message at a time; one layer at a time.
- [ ] Each state has a picture, a motion and a sound.
- [ ] Phone, upright: every icon and number readable at about 380 px wide.

## 7. Anti-patterns
| Don't | Why it fails | Instead |
|---|---|---|
| "You grew bigger!" while the body barely changes | Tells what it should show | Change the body; ruler at the settle |
| A tree as small grey boxes in a dark window | Reads as a spreadsheet; the next step isn't a promise | Section 3 |
| Three unlabelled currencies | Nobody knows which matters | One number in view; others appear when spent |
| Multipliers on screen from minute one ("2.25x") | Meaningless until compared | Show the effect (bigger pops), not the factor |
| Badges on every button | Nothing stands out | One badge, one real thing |
| Key legends in a corner | Teaches by reading | Teach each verb when first needed |
| Rainbow or glow on everything rare | Glow stops meaning "owned" or "best" | Each tier adds a new kind of thing (`RULES.md` Motion) |
