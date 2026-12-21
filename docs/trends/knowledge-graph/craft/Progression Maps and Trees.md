---
type: craft
evergreen: true
tags: [craft, ui, progression, evergreen]
updated: 2026-12-17
evidence: Steam store screenshots (Path of Exile, Hollow Knight, Vampire Survivors, Katamari Damacy Reroll, Balatro), Roblox guide screenshots (Ant Evolution, Bug Evolution, Grow Wings), Roblox engine docs checked 2026-12-17
---
# Progression Maps and Trees

> **In one line:** Draw progress as a place the player can stand in (a map, a tree, a ring, a rail) where owned things are lit, the next thing pulses and the rest waits in silhouette. Then the screen says "you are here, go there" without a word.

Evidence tags: **[OBS]** seen in a picture saved in a game's reference library · **[MEM]** from memory of the game, not re-checked this session · **[DOC]** Roblox docs · **[CONV]** our judgement. General guide: `docs/system/SHOWING.md` section 3.

## Why it works
- **Where am I, where next.** A path with a lit "you" and a pulsing "next" answers the two questions players ask most, so the next step is never in doubt → [[Goal Gradient Effect]], [[Flow and Low Cognitive Load]].
- **Gaps pull.** Dark nodes and "?" slots make the missing part the goal → [[Completion and Collection Drive]], [[Curiosity Gap]], [[Zeigarnik Effect]].
- **The future self is visible.** Seeing the later, bigger nodes makes the player picture who they'll become → [[Future-Self Framing]].
- **Choices feel owned.** A branch you took stays lit and the one you left stays dim, so the build is yours → [[Self-Determination Theory]], [[Competence and Mastery]].
- **Collected progress feels like property.** A filled map or tree is something you made and don't want to abandon → [[Sunk Cost and Endowment]] (keep it fair: [[Ethics and Guardrails]]).

## What separates a good one from a weak one
| Good | Weak |
|---|---|
| Shape follows meaning: ladder, branch, ring, route | Boxes in a grid inside a dark window (Bug Evolution's BUG TREE [OBS]) |
| Light means owned; only owned things glow (Path of Exile's atlas tree: lit path, dim rest [OBS]) | Everything the same brightness |
| Thick lit links for the taken path, thin dim ones for options | Same thin grey line everywhere |
| Nodes are rendered objects, bigger later on the path | Small icons or letters of equal size |
| Empty sockets drawn in place (Hollow Knight charms [OBS]) | Locked items hidden, so there is no goal |
| One description area, one button | Stats beside every node |
| The tree sits on a backdrop with depth | A flat panel over the game |

## How to build it in Roblox
Check current APIs first (Studio MCP `get_best_practices`, engine docs). Checked 2026-12-17 [DOC]:
- **Layout:** a `ScrollingFrame` or a pannable `Frame` with node positions in data (a table of id, position, parents, state), so the shape is tuned in one place.
- **Links:** `Path2D` per link (control points with tangents for curves, `Thickness`, `Color3`). Owned links thick and lit; options thin and dim. Light a link by tweening its colour from the parent to the child.
- **Nodes:** an `ImageLabel` with a rendered icon (made once from the model in a `ViewportFrame` or Blender) inside a socket frame; owned = full colour with a soft `UIShadow` glow in the accent colour; next = a slow `UIScale` pulse (1 to 1.06, 1.2 s); later = the icon at `ImageColor3` near black, or a "?".
- **Backdrop:** a painted image or a `UIGradient` with `Type = Radial` from the "you" node outwards, so the centre of attention is lit.
- **3D preview of the selected node:** `ViewportFrame` with `Ambient`, `LightColor` and `LightDirection` set to the world's light; slow turn.
- **Open and unlock motion:** a timeline table (see [[UI Juice and Timing]]): the path draws from the start to "you" (0.4 s), the next node pulses; on unlock the node fills, a small burst, the link lights toward the next, a rising sound. `CanvasGroup` `GroupTransparency` for whole-tree fades, used briefly (it costs texture memory and goes blank past the client's cap [DOC]).
- **Phone:** nodes at least 48 px, pinch or drag to pan, the "you" node centred on open.

## Seen in
- **Path of Exile** atlas tree: a huge ring of nodes stays readable because only the owned path is lit [OBS].
- **Hollow Knight:** charm screen with empty sockets drawn in the collection, and a map that only exists where you have been [OBS].
- **Vampire Survivors:** a collection grid with "Collected: 124 of 127" [OBS].
- **Ant Evolution** (Roblox): bar with now and next portraits; mutation collection with "?" slots labelled by rarity and a pity line [OBS]. Weak: tiled wood panel, text walls.
- **Bug Evolution** (Roblox): BUG TREE in a dark window with small nodes and a stats sidebar; the same idea lost to Ant Evolution [OBS] (see the research report, `docs/learnings/2026-12-17_growth-evolution-research.md`).
- **Grow Wings** (Roblox): a thin altitude rail with zone marks and a "you" icon [OBS].
- **Katamari Damacy:** size shown in a ruler-like dial with the goal marked on it [OBS].
- From memory [MEM]: Slay the Spire's act map (a route of icons drawn on parchment, the path taken inked in); Ori's skill tree as glowing branches; Hades' Mirror of Night (each upgrade a mirrored pair, one picture each); Spore's stage strip (the life ladder as a row of pictures); Civilization's tech tree as eras left to right.

## Imagine further
Ways to bend it for very different themes (illustrative, nobody has built these with us):
1. **The world is the tree.** The progression map is a real place: a tunnel system, a vine, a city skyline that lights up district by district. Opening the "tree" is just the camera pulling back.
2. **A body diagram.** For a creature, vehicle or robot, the tree is drawn on the thing itself: each upgrade lights a part of a blueprint or anatomy chart.
3. **A family album or museum.** Every past form or item is a framed picture on a wall; the empty frames are the goals. Walking the wall is browsing the tree.
4. **A night sky.** Each unlock is a star; finished sets join into a constellation with a name. Good for slow, calm games.
5. **A recipe board or route map.** For crafting or delivery games: ingredients and stops as pins joined by string; finished routes turn solid.

## Related
[[Information Channels]] · [[Diegetic UI]] · [[UI Juice and Timing]] · [[HUD and Font Conventions]] · [[Percent Complete Meter]] · [[Collection Index]] · [[Form Ladder]] · [[Craft Index]]
