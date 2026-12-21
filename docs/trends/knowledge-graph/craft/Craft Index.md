---
type: index
tags: [index, craft]
---
# Craft Index

The **practical craft** of making a game *feel* like the viral Roblox ones: where the sounds come from, how effects and UI are built and timed, what the art style is, and how the game works underneath. Psychology says *why*; craft says *how, with which Roblox objects and which numbers*.

- [[Audio Sourcing and Mixing]]: Sounds come from the free Creator Store (ProSoundEffects, APMOfficial), never self-made. Music sits 10–15 dB under SFX; reveals use a rising pitched sequence. Dated section: premium sound-picking field notes (2026-12-14).
- [[VFX Recipes]]: ParticleEmitter, Beam, Trail and tween recipes with starting values (ground puff, shards, confetti, god rays, shake, freeze, pop-ups, shockwave, letterbox), plus mobile budgets. Dated section: how front-page VFX are authored (researched 2026-12-14).
- [[UI Juice and Timing]]: Button squash, counter roll-ups, toasts, giant objective text, readability rules, and a measured reveal timeline.
- [[Why Effects and Juice Work]]: Why juice lands in perception: anticipation/impact/follow-through timing, hit-stop, squash and stretch, contrast, rarity escalation, sound-visual sync, reward pacing, and the line between authored and programmer-made feedback.
- [[HUD and Font Conventions]]: HUD layout grammar (top currency and objective, left icon stack, badges), safe areas and touch zones in px, fonts (FredokaOne / LuckiestGuy / BuilderSans; avoid Gotham), "sticker text", rarity colour conventions, built-in particle textures. Dated section: front-page HUD teardown (2026-12-14).
- [[Information Channels]]: Which channel carries which fact: world first, then corners, then colour; centre screen only for one verb or a rare win.
- [[Social Proof and Live Server Signals]]: Server-wide rare-hatch announcements, leaderboards and serials, visible player pets/bases, big numbers/odds, and a guaranteed first-30-seconds reward - all from real server events, never faked.
- [[Next Trend in UI and Visuals]]: What is saturated in Roblox UI and visuals now, what is under-used, and buildable proposals for a fresher look that still reads on a phone.
- [[Art Direction for Viral Roblox Sims]]: Blocky saturated worlds, long sightlines to the next goal, and contrast rules (e.g. why an all-pale scene fails). Dated sections: store art lessons; hub composition and lighting (researched 2026-12-14).
- [[Visual Style Teardowns of Front-Page Games]]: Per-game art, model, UI and VFX teardown of Pet Simulator 99, Grow a Garden, Steal a Brainrot, Adopt Me, Blox Fruits and Throw an Egg Into Space, plus checkable rules that separate premium craft from programmer art.
- [[Importing GLB Models into Roblox]]: The Blender/Sculta → GLB → Open Cloud → Studio pipeline. What the importer breaks (colours, scale, yaw, anchoring) and the scripted fixes. Dated sections: import pipeline field notes (2026-12-14); environment kit field notes (2026-12-14).
- [[Character Modeling for Roblox Pets]]: What front-page pets do, cartoon face construction, colour rules, GLB export for Roblox and the −Y/+Z orientation trap.
- [[Pro Stylised Creature Modeling Pipeline]]: Pro stage-by-stage creature pipeline (reference to export), species landmark/proportion rules, common amateur artifacts, and what can be scripted in Blender Python (`bpy`) for higher-fidelity stylised animals.
- [[Production Tools Evaluation]]: Desk review (2026-12-15) of the seven TikTok repos plus Blender MCP alternatives, Rigify, flipbook baking, PySceneDetect, UniRig and Roblox animation import, each scored with a use / try later / skip verdict.
- [[Under the Hood of Short-Session Sims]]: Server-authoritative rolls, cheap creature movement, plots, income ticks, DataStore saving, offline earnings, data-driven config, and lowering the aiming skill floor.

- [[Progression Maps and Trees]]: draw progress as a place (map, tree, ring, rail): owned lit, next pulsing, the rest in silhouette; how to build it in Roblox and five ways to bend it for other themes.

## Start here if…
- "Make it feel juicy" → [[UI Juice and Timing]] + [[VFX Recipes]] + [[Audio Sourcing and Mixing]].
- "Why does my map look flat?" → [[Art Direction for Viral Roblox Sims]].
- "How do I structure the code?" → [[Under the Hood of Short-Session Sims]].

Evidence behind these notes: hands-on play with audio capture of [[Throw an Egg Into Space]] and [[Snipe For Animals]] (2026-12-14).

← [[00 Start Here]]
