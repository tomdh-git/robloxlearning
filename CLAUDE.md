# Roblox games workspace

This folder is the head directory for several Roblox games (each will get its own subfolder).

## Before designing or pitching any game
1. Read `docs/trends/README.md` and follow its read order (primer → newest dated report → knowledge graph → concept playbook).
2. For "make a game like the trending ones about <theme>", follow `docs/trends/concept-playbook.md` and return several scored options.
3. Check format heat against the **newest** snapshot. Evergreen notes explain *why*; snapshots say *what's hot now*.

## Rules
- Run each build cycle as the agent team in docs/process/AGENT_TEAM.md (Researcher with a visual reference library → Modeler, Animator, UI, Gameplay → Reviewer fix loop until zero FAILs). Roles are dynamic guidance.
- Before reporting any build to the user, run the element audit (docs/process/ELEMENT_AUDIT_SYSTEM.md): every element captured alone and in context, judged strictly and absolutely against real-world and front-page references. Every defect the user finds that the audit missed becomes a new rubric line.
- Every review cycle must both raise the game toward front-page production and log each change in docs/learnings/<date>_<game>_cycle-log.md as what / why / effect / why it was missed before / rule for next time (template: docs/learnings/CYCLE_LOG_TEMPLATE.md). Subagents report in the same format.
- Never sign off on your own visuals. Reviewer agents role-play a specific target-audience age range (e.g. 13–17) and judge the first screen, "would I stay?" and what reads as fake or boring, as that player would. Run an independent reviewer agent that hunts for AI-generated tells, and compare against real front-page references (see docs/learnings/2026-12-14_direction-shift_front-page-quality-bar.md).
- The independent reviewer gets no project context (docs, scores, known bugs, intentions), only the running game and pictures of other live games, and it starts negative. Use `docs/process/REVIEWER_BRIEF.md` word for word.
- Copy formats and mechanics, never another game's name, characters, art, music or levels.
- Make detailed and final 3D models in the live Blender through the Blender MCP (execute_blender_code + look; model directly: skin-modifier body, remesh, sculpt-style refinement, painted bake; no generators or libraries needed), not with headless Python scripts. Use the Sculta MCP only for simple objects. Never build from Parts in Studio. Every model gets a silhouette test and a part-count check against an anatomy spec (e.g. 1 tail, 2 ears) before export. GLB → upload → insert, at front-page quality. Audio comes only from the free Creator Store.
- Every state and interaction has an animation and passes the mute test; spectacle scales with rarity. Follow `docs/process/ANIMATION_AND_EFFECTS.md`.
- Every UI pass includes paid options that give real advantages, following `docs/process/MONETIZATION.md`.
- Follow `docs/trends/knowledge-graph/principles/Ethics and Guardrails.md` for monetization (odds disclosure, no fake scarcity, real free path).
- Before writing Luau or using engine APIs, use the Roblox Studio MCP: `list_roblox_skills` / `get_best_practices`. APIs change faster than training data.
- To refresh trends, follow `docs/trends/_TEMPLATE.md`. Never purchase anything in games during research and never use exploit or botting tools.
