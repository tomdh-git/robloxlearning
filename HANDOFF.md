# Handoff: where things stand now

One page, always current. Replace lines that stop being true; history goes to `docs/archive/`. Last full rewrite: 2026-12-17.

## The job
Build a **new roly poly grow-and-evolve game** from scratch for children and young adults, simpler than its inspiration (Ant Evolution's format). Only the *idea* comes from the old "Roly Poly Evolution" place (`games/roly-poly/OLD_PLACE_IDEA.md`); its code and art are thrown away. At the same time, make the docs work for any game (the snowball game had biased them) and grow the research on progression games and why people play them for hours.

Snowball For Yetis is **paused**. Its last state: `docs/archive/2026-12-17_HANDOFF_snowball-paused.md`.

## Read
1. `CLAUDE.md`, 2. `docs/README.md`, 3. `games/roly-poly/README.md` once it exists (the game's map).

## Facts
- Studio place "Roly Poly Evolution", place 129400158681850, universe 10785676243. **This is ours now** (the old rule "never touch it" is gone). The Studio MCP id changes on restart: `list_roblox_studios`. To open it without clicks: newest `%LOCALAPPDATA%\Roblox\Versions\*\RobloxStudioBeta.exe -task EditPlace -placeId 129400158681850 -universeId 10785676243`.
- The old place's content is history: it stays in Roblox version history, and the rebuild clears it.
- The snowball place is 126587065777615 (universe 10787446017). Don't edit it while this job runs.
- `games/` is ignored by git; plans and models for each game live only on this computer.
- Blender 5.3.1 is portable at `C:\Users\Atomi\Tools\blender-5.3.1-windows-x64\` (not in the Start menu). Open it with `tools/start_blender_mcp.ps1`, which starts the MCP server without clicks (fixed 2026-12-19). Then check with `get_addon_status`.
- **Black captures = Studio minimized.** Restore without focus: PowerShell `ShowWindow(handle, 4)` (did so 2026-12-20). Check one capture before any review or visual check.
- **No desktop control (user, 2026-12-18):** never use computer-use, even while the user is away. Work headlessly through the Studio and Blender MCPs, files and shell. Captures that need Studio in front wait for a session with the user present; verify by measurement meanwhile.

## Queue (stages from `docs/system/README.md`)
- [x] 1 Research (2026-12-17): `docs/learnings/2026-12-17_growth-evolution-research.md`, 13 decisions; knowledge graph has Grow and Evolve format plus mechanics and psychology notes
- [x] Surpass pass: `games/roly-poly/SURPASS.md` (17 flaws with checks); `docs/system/SHOWING.md`; reviewer brief now asks what looks amateur and compares against the inspiration's stills
- [x] Docs base-vs-decisions restructure (2026-12-18): `docs/system/DECISIONS.md`, one stage table in `docs/system/README.md`. Log: `docs/learnings/2026-12-18_base-vs-decisions.md`
- [x] Docs bias audit (2026-12-17): `docs/system/IMAGINATION.md` (bias check merged in 2026-12-18), examples generalised, audit rubric merged. Log: `docs/learnings/2026-12-17_docs-bias-audit.md`
- [x] 2 Brief v2 (2026-12-18): `games/roly-poly/GAME_BRIEF.md`: Ant Evolution's base (bite, health, death drops a form, revive, traits, rebirth, boss) plus curl and ram, plate progress, two-half molt; 12 forms
- [ ] 3-9 Built through the finish; loop6 review gameplay 12, models 25, world 35, screens 42, motion 18 (`media/audit/loop6/REVIEW.md`). **User 2026-12-21: usage was reset (weekly 0%, ends 2026-12-26 16:00Z), no strict limit on passes; the game must look front-page ready by then. The UI elements look unclean and have artifacts: verify each one on its own.** The old budget table no longer applies. Done since: roll aim (10/10 hits), hole into the Old Log closed. Camera and gates tested on v268. UI rebuilt and clean (v267), still needs its second checker. Creatures v2, food and form parts modelled, being wired.
  - **User asked 2026-12-21:** send a gameplay video (SendUserFile) once the UI rebuild AND the enemies are finished, wired into the game and checked; show the new UI up close and each new enemy. Look at frames before sending (ffmpeg: imageio-ffmpeg in C:/Users/Atomi/Tools/audio-venv).
  - **User asked 2026-12-21:** redo most visuals with Opus 5.6. Order: creatures and food (modelled), garden (`plans/WORLD2_PLAN.md`, running), then a new player bug and its 12 forms judged blind against the current one; keep whichever wins.
  - **Cut off by the usage limit 2026-12-21 (about 22:55Z).** Two agents were asked to save and stop: creature wiring (a91b4c38a92fa9d8d) and garden rebuild (a2c5fc898a54d268e, `plans/WORLD2_PLAN.md`). To resume: read the end of BUILD_LOG.md, check Studio is in Edit mode and saved, then continue both with SendMessage or fresh agents. Creature modeling is finished (v269). Five heads were replaced in place at 22:51Z (Mantis_Head, Spider_Front, Aphid_Body, Centi_Head, Beetle_Front): clone them again if wired earlier, and look at their eyes in Studio (only checked in Blender). Weak spots: Spike spines and Cow prongs hard to see; seed, petal and leaf food may need scaling up.
  - **Running order now:** (A) UI: element bench, artifact hunt, icons drawn for us, fix, separate checker (`plans/UI_CLEAN_PLAN.md`); (B) Modeler: centipede, beetle, spider, mantis, aphid, then food, then form add-ons (`plans/CAST_PLAN.md`); (C) fight feedback, mutate click queue and replace warning, Rain Storm tile wording; (D) world pass: soil seam lines between floors, empty ground, log stripes; (E) daily quests and gift; (F) fresh review, fix, repeat until gameplay and models pass 40+, then the thumbnail and icon.
- [ ] 4 Numbers: goal pay falls by form (`Config.GOAL_PAY`). Near-perfect play with real walking: forms 2 to 8 at 21, 46, 66, 101, 147, 196, 252 s; a normal player about twice that (brief: form 8 at 13 min, so later forms may still be fast). Forms 9 to 12 not timed. Simulator not updated for goals
- [ ] 5 Hero bug (style bible: `games/roly-poly/STYLE_BIBLE.md`). Reviews in `media/audit/model2` to `model5`. v9 (`exports/bug/bug_hero_v9.glb`, Pebble only): blind 60, v8 56, target 69. Gate (within 3) failed, but v9 is the best body, so it goes into the game and is judged there: `plans/BUG_INTO_GAME_PLAN.md` (done 2026-12-20). Carry into the form work: calmer wrinkles, tapered jointed legs, eye with a lid, softer wider rims, less regular spots; own proportions per form; ball: hollow face slot, lobe teeth
- [ ] 6 to 11 as `docs/system/README.md` says

## Budget to the finish (user, 2026-12-20: finished before the weekly limit reaches 100%)
Weekly 58% used on 2026-12-20 at 13:10 New York; resets 2026-12-26 11:00. A full 5-hour window costs about 14 points, so about three windows are left. Caps in weekly points; when a cap is reached, take the best version and move on:

| Work | Cap | Cut to fit |
|---|---|---|
| Motion A and B | 7 | Run B may drop the rare idle extras |
| One isolated review and one round of fixes | 4 | No second review of the loop |
| World kit and screens, shop included | 11 | One kit for the whole garden; areas differ by colour, light and props |
| Forms 1 and 3 to 12, other creatures | 9 | All forms from the v9 body and rig: own proportions, colours and one new part each; no new sculpt per form |
| Saving, numbers for 9 to 12, sound, phone check | 5 | Only free Creator Store sounds |
| Final audit, review, fixes | 4 | Worst faults only |
| Reserve | 2 | |

User 2026-12-20: keep going until the weekly limit; it must be a finished, front-page-as-possible game by then. Finished = plays from form 1 to 12 with real art and motion, saves, shop wired, no open bugs known, ready for a private publish. Check `get_usage` before each new agent.

## Known problems
- Prices for this game must come from its own format's live games (`docs/process/MONETIZATION.md`).

## Log (newest last, one line each)
- 2026-12-18 00:40: usage limit hit at about 23:00 and reset; both agents resumed with brief v2 and MODELING.md.
- 2026-12-17: place cleared (old content is in version history). Brief written; grey builder and sim started.
- 2026-12-17: new job started. Old place inspected (about 20K lines, 50 scripts, broken); idea recorded.
- 2026-12-18 05:35: usage limit hit about 02:00 and reset; docs restructure (base vs decisions + cold-read fixes), grey loop steps 3 to 5, and bug v5 (realistic) all resumed.
- 2026-12-19 11:10: weekly limit reset; a new session took over from the three cut-off agents. v2 fighting checked, v3 fight plan and hero v6 started, realistic references gathered, simulator v2 written.
- 2026-12-19 16:02: 5-hour limit cut both builders at about 12:25; both resumed. v4 step 1 is built and logged; v7 bug is in step 1 (rebaking). If cut again: read the last entries of `BUILD_LOG.md` and `MODEL_LOG.md`, then go on with the two plans. Video of the current state: `games/roly-poly/media/video/`.
- 2026-12-19 21:02: 5-hour limit cut both builders (game v5 in step 1, bug v8 after baking); both resumed, nothing lost. If cut again: read the last entries of `BUILD_LOG.md` and `MODEL_LOG.md`.
