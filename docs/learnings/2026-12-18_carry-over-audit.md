# Carry-over audit: game one's processes into the shared docs (2026-12-18)

**What:** game one went through about ten build-and-review cycles, and many of its *processes* lived only in its own folder (ignored by git). Agents on game two were told to ignore that folder, so they lost the craft with the content. The user asked for "just the stuff we can apply to the new game, which is most of the processes".
**Why:** craft carries over, content doesn't (`docs/system/BIAS_CHECK.md`). Modeling had already been moved (`MODELING.md`, `tools/blender/creature_kit/`); this pass did the rest.
**Effect:** one new page (`docs/system/WORLD_KIT.md`), a motion-system section in `ANIMATION_AND_EFFECTS.md`, additions to nine other pages, three image tools and one Blender helper. No loop, characters, palette, offers, screens or names were copied.
**Why it was missed before:** progress logs and specs were written for the game in hand, with general findings mixed into step reports. Nobody had a step that moved findings out when a plan finished.
**Rule for next time:** when a plan or spec is finished, its general findings move to `docs/system/` or a craft note the same day, with no theme words (already in `CLAUDE.md`: "After every cycle, move lessons that hold for any game into `docs/system/`"). This audit shows what happens when that step is skipped.

Source files are named by their role; game one's folder is `games/<game one>/`.

## Where each process went
| Process found | Source | Where it went |
|---|---|---|
| Who drives what (bones from sheets, avatar pose multiplied on top, IK for hands, world pivots, UI scale tweens) | ANIMATION_SHEETS Part 1 | `docs/process/ANIMATION_AND_EFFECTS.md` section 7 |
| Module layout and driver API; switch off old movers (two writers shake) | ANIMATION_SHEETS 1.1 | same, section 7 |
| Axes, bone-space conversion, YXZ, scale by height, foot guard, squash by bones | ANIMATION_SHEETS 1.2, 3.1 | same |
| One-frame pipeline (blend from last drawn pose, clamp after adding, BulkMoveTo, add-ons) | ANIMATION_SHEETS 1.3 | same |
| Sheets as parsed text, ease letters, springs, blink | ANIMATION_SHEETS 1.4, 3.1, 3.2 | same |
| Priority table, result survives a cut, never in step | ANIMATION_SHEETS 1.5 | same |
| Motion limits per device, frame-time fallback | ANIMATION_SHEETS 1.6 | same |
| Reduced Motion behaviour | ANIMATION_SHEETS 1.7 | same |
| Camera kick, shot distance formula, separate reveal light, "never" list | ANIMATION_SHEETS 4.2, 4.3, 5.1 | same |
| Reveal staging rules and skipping | ANIMATION_SHEETS 5.1 | same (theme-free parts only) |
| Test row, CLIP check, batches of three, guarded effects, offline sheet check, 20% tuning | ANIMATION_SHEETS Part 6, "What was checked" | same |
| State table per actor with State / Motion / Effect, "none" with a reason, "what can move today" | ANIMATION_SHEETS Part 2 and header | same, section 1 |
| Effect material pictures by script | ANIMATION_SHEETS 4.1, effect generator | `tools/images/gen_fx.py`; `VFX Recipes` field notes |
| Pooling, debris, soft sprays, effect size cap, flat rings, weather near a fast camera, number pops | ANIMATION_SHEETS 4.1, 4.3; ANIMATION_PROGRESS; LIFECYCLE_PROGRESS (puff caps) | knowledge-graph `VFX Recipes` |
| Sculta vs Blender: which tool for which piece | MODELS.md | `WORLD_KIT.md` intro (already partly in `Production Tools Evaluation`) |
| Join keeps first transform; low-segment details; blob clumps | MODELS.md | `MODELING.md` "Working in the live Blender" |
| Importer keeps TextureID, Color ignored, tint scripts break | MODELS.md (painted rebuilds) | `Importing GLB Models into Roblox`, new section |
| Picking from the Creator Store with two backups, paste-ready table, listen to hero slots, takedown risk, credits | AUDIO_PICKS | `Audio Sourcing and Mixing` "Picking method" |
| AudioAnalyzer loudness method | AUDIO_PICKS | already covered in `Audio Sourcing and Mixing`; theme words removed |
| World kit spec (pieces, axes, attach points, states, layout file, light table, budget, rebuild) | world kit v2 KIT_SPEC | `WORLD_KIT.md` section 2 |
| Assembly order: check earlier work, one piece first, templates, grey box keeps collision, art module in pcall, client copy | world kit v2 ASSEMBLY_PLAN/PROGRESS | `WORLD_KIT.md` sections 3 and 4 |
| Importer turned GLBs 180 degrees; first-use ContentId error | world kit PROGRESS, zones BUILD_PROGRESS | `WORLD_KIT.md` section 3; import note |
| Light per place: config table, 0.8 s fade, fixed ClockTime, "change the light not the texture" | zones BUILD_PLAN step 5 and progress | `WORLD_KIT.md` section 5 |
| Beam not drawn beyond about 600 studs; Highlight limit | zones BUILD_PROGRESS; KIT_SPEC | `WORLD_KIT.md` section 5; `VFX Recipes` |
| Signs: SurfaceGui on the real face, TextScaled 100 px cap and PixelsPerStud, one word once | zones BUILD_PROGRESS; ONE_HILL_PROGRESS | `WORLD_KIT.md` section 4 |
| Streaming window, landmarks always, next place shown, shadows only on landmarks | zones BUILD_PLAN; ASSEMBLY_PLAN step 12 | `WORLD_KIT.md` section 6 |
| Performance measured with SceneAnalysisService, numbers per place | zones BUILD_PROGRESS; ANIMAL_IMPORT_PROGRESS | `WORLD_KIT.md` section 6; `MODELING.md` far copies |
| Fallback table for placement problems | zones BUILD_PLAN | `WORLD_KIT.md` section 7 |
| End checks: runs along both edges and the middle, subject-camera ray, clearance box scan | zones BUILD_PROGRESS | `WORLD_KIT.md` section 8; audit rubric |
| Hiding a ground piece shows empty sky; tint instead | ONE_HILL_PROGRESS | `WORLD_KIT.md` section 4 |
| Rare versions = texture + add-on set + surface; fitting table; placement lessons | character set v5 STYLE Parts 4 and 5 | `MODELING.md` "Rare versions" (`STYLE.md` already had the one-line rule) |
| Metal needs reflection; glow strength on pale ground | STYLE Part 5C | `MODELING.md` |
| Rig notes: legs under Root, weights, measured limits, root lift, blink by sliding bones | STYLE Parts 3, 5; character pipeline v3 | `MODELING.md` "Rig and weights" |
| Open a .blend in its own call; never save over others' files | STYLE Part 3 | `MODELING.md` |
| Extra common mistakes (AO per moving part, pinched holes, region masks, tips, knobs) | character pipeline v3 | `MODELING.md` mistakes table |
| Far copies: tool, swap with a gap, bind-pose jump, measured saving | STYLE Part 6, ANIMAL_IMPORT_PROGRESS | `MODELING.md`; `tools/blender/creature_kit/farlib.py` |
| Finish and map uploads as Image; SurfaceAppearance PBR warnings; textures late in Edit; backups in their own call; scale to visible size; rename search | ANIMAL_IMPORT_PROGRESS | `Importing GLB Models into Roblox` |
| ScreenGui layers, HUD scale formula, stroke modes, thumb zone | archived UI/VFX spec 1.1 to 1.3 | `HUD and Font Conventions` "ScreenGui layers" |
| New engine UI features (UIShadow, gradient types, multiple strokes, styling tokens, CanvasGroup clipping) | archived UI/VFX spec 1.5 | `HUD and Font Conventions` |
| Number format function, branded currency | archived UI/VFX spec 4.3; AI-tells review | `HUD and Font Conventions` |
| Button hover, press, disabled; release-to-cancel; input lockout after results | archived UI/VFX spec 4.1; cycle 8 new-player review | `UI Juice and Timing` "Button states" |
| Fly-to-counter coins with rising ticks | archived UI/VFX spec 4.2; LIFECYCLE_PROGRESS | `UI Juice and Timing` |
| Sound and effect sync rules | archived UI/VFX spec 7 | `UI Juice and Timing` |
| Sticker text recipe, panels, rarity colours, built-in particle list | archived UI/VFX spec 2, 3, 5 | already covered in `HUD and Font Conventions` |
| Screen shake, hit-stop, god rays, rarity ladder | archived UI/VFX spec 5, 6 | already covered in `VFX Recipes` |
| Reference library: folders by topic with INDEX, role lists with gaps, reviewer pairs, top five gaps, frame quality, dated batches | reference library README | `docs/system/RESEARCH.md` section 8 |
| AI tells: mixed construction languages, pasted accessory, code-only UI, colour per button, casing, letterbox, thumbnail sparkles | AI-tells review | `SEEING.md` section 5 |
| World defects: detached ground details, sky under backdrop, corridor, prize outshone by frame, hazard colour = reward colour | world kit v1 review | `SEEING.md`; audit rubric; `RULES.md` Worlds |
| Ordinary frame vs peak frames | cycle 7 comparison grade | `RULES.md` Reviewing; audit rubric |
| Grader inside the workspace isn't blind | cycle 7 comparison grade | already in `REVIEWER_BRIEF.md` |
| New-player report format; agent limits (reaction delay, click offset, screenshots stall, fixed seed runs) | cycle 8 loop and new-player reviews | `ELEMENT_AUDIT_SYSTEM.md` "Play it as a new player"; `SEEING.md` traps |
| Cold-start test after the first playable build | cycle 6 cold start | already covered (audit rubric "Cold start"; hide the test-only toast) |
| Test code marked and removed; real path testing; stale Edit-mode require | ANIMATION_PROGRESS, ONE_HILL_PROGRESS, FINISH_PROGRESS | `RULES.md` Agents and tools |
| Save module, mock store, max-not-sum, away earnings, watchdog, loading screen limits | ONE_HILL_PROGRESS, LIFECYCLE_PROGRESS | `LIFECYCLE.md` build notes |
| Builder budget and steps per run; record proof after the last change | ONE_HILL_PLAN, progress files | already in `RULES.md` and `AGENT_TEAM.md` |
| Sky drawn for the camera strip | sky generator | `tools/images/make_skies.py`; rule already in `RULES.md` |
| Icon sticker outline | UI art scripts | `tools/images/sticker_outline.py` |
| No desktop control (user, relayed 2026-12-18) | coordinator message | `RULES.md` Agents and tools (also in `HANDOFF.md`, `AGENT_TEAM.md`) |

## Skipped as game content
Species briefs and species tables, the loop and its zones, the hazard character's sheets, reveal tiers and their names, the palettes and light values of each place, offers and prices, screen designs, draft feature modules (`src_drafts`: a rare-result feed and a first-reward guarantee are loop features, not process), the panel generator (its frame look is game one's), the icon renderer (each icon is game one's content), simulator scripts (the sim method is already in `RULES.md` Numbers), every asset id.

## Found but not sure
- The ring recipe in `VFX Recipes` still suggests a Neon `Cylinder` part, which game one's AI-tells review flagged as a tell. Left as is; the field note now describes a flat outline ring. Someone should pick one.
- A plain `SurfaceGui` on an invisible part failed to draw once where a `Decal` did, but a later `SurfaceGui` + `UIStroke` ring drew fine. The cause was never found; both docs say "test the one you use".
- PBR finishes through `SurfaceAppearance` were never seen in a published server. Unproven.
- The ColorShift and two-surface lesson was already in `RULES.md`; the specific numbers stay in game one's log.
- The `farlib.py` light preset comes from the existing kit's `readtest.py`, whose preset keys still carry game one's names. Not renamed, to keep the kit working.
- Game one's cycle logs (already shared in `docs/learnings/`) may hold more "rule for next time" lines that never reached `RULES.md`. Not mined in this pass, per the brief.
