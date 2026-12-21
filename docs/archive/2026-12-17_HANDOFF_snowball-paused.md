# Handoff: where things stand now

One page, always current. Replace lines that stop being true; history goes to `docs/archive/`. Last full rewrite: 2026-12-16 12:00.

## The job
Finish "Snowball For Yetis" as basically a finished game (world, animals, animation, effects, saving, sound, paid placeholders), get an isolated review, fix, document, **publish once, privately**, then **stop** for the user's playtest. The user then says what's next.

## Read
1. `CLAUDE.md`, 2. `docs/README.md` (map of all docs), 3. `games/snowball-for-yetis/README.md` (map of the game), 4. `games/snowball-for-yetis/ONE_HILL_PLAN.md` (the current design; wins over every older plan).

**`games/` is ignored by git,** so the game's plans and models exist only on this computer. A fresh clone has only `docs/`.

## Facts
- Studio place "Snowball For Yetis", place 126587065777615, universe 10787446017. The Studio MCP id changes when Studio restarts: look it up with `list_roblox_studios`.
- **Another window, "Roly Poly Evolution" (place 129400158681850), isn't ours. Never touch it.**
- Before any playtest: ServerStorage attribute `FreshProfile` = true (protects the owner's save) and `ReplicatedFirst.TMP_MuteAll` present (no sound).
- **Before publishing:** delete TMP_MuteAll, set FreshProfile and TestData to nil, check the universe is PRIVATE.
- Blender 5.3.1: `C:\Users\Atomi\Tools\blender-5.3.1-windows-x64\blender.exe`, live through the Blender MCP.
- Code in the place: `LoopProto` folders (Ride mode is the game; Classic mode is the old one). Client and server replay the same seeded run, so change rules on both sides.
- Uploads: `open_cloud_invoke`, only from the game folder. Publishing needs the user's approval card or Alt+P.

## Queue
- [x] ONE_HILL_PLAN run 1 (v155): freeze fixed, one gate, all animals good
- [x] ONE_HILL_PLAN run 2 (v160): home at the end, visible risk, ball size
- [x] ONE_HILL_PLAN run 3 (v168): upgrades merged, odds proven, prices; Long Throw removed
- [x] ONE_HILL_PLAN run 4 (v178): view clear, lift calmer, later prices up
- [x] All twelve animals and their far copies modelled. The dragon is named **Snowdrake** (Frost Dragon belongs to other games)
- [x] Zone pieces and one-tower lift modelled (`exports/zones_v1/`, look: `media/models/zones_v1/zones_finished_sheet.jpg`)
- [x] All twelve animals and light copies in the game, v186 (`media/cycle10/coord_animals.jpg`)
- [x] Zones and wide lift in the game, v194
- [x] ONE_HILL_PLAN run 5A (v200): gate animals, small puff, signs, first skies
- [x] Run 5B (v204): yard camera, snowflake sign, redrawn skies, endless MORE CASH. First screen is now the bar: `media/cycle10/coord_v204_first_screen.jpg`
- [x] Run 5C (v212): haul at eye level, gate bulbs on their string, hill lighter (229K / 204K / 141K)
- [x] Run 5D (v215): haul prices readable, most proof pictures taken
- [x] Run 5E: saving (store `Ride_v1`, 23 mock tests pass, never tried on the live store), sign, sky, buddy, pen numbers
- [x] Animation batch A (v230): effects, snowball, scooping built; single haul row; empty haul fixed. Several pass rules not proven
- [x] B0 leftovers and most of B1 (Yeti dive, mark, hit), v237
- [x] B2 (v246): smash, getting home, player moves (`media/cycle10/coord_animB2_sheet.jpg`)
- [x] B3 parts 1 and 2: home camera stays behind the ball; pink snow fixed (warm ColorShift_Top and the gate lamp)
- [x] B3 (v252): haul with lumps, coins, Frosted reveal, skipping (`media/cycle10/coord_animB3_sheet.jpg`, coordinator looked: good). Buy effect not seen yet
- [x] B4 mostly (v256): thin rings, Frosted fits the screen, smaller stars. v257: the Yeti can be dodged (`R.DIVE_GAP` 38)
- [x] Near miss seen in play, v266 (`media/cycle10/coord_miss_sheet.jpg`): ring, dive, belly-flop, claw lines, +$10 all read
- [x] v271: snow pile removed (it sat beside him); hauls with several rares were cut off at 8 s, now 6 to 7.5 s and the limit follows the plan; two full rides home, HOLD back, no errors
- [ ] Near miss leftovers: claw depth, shake-off and standing up not checked
- [ ] Not seen yet: a picture of the home building fading, Buy effect, bear/dragon/golem at the gate, smash after the puff change
- [x] Economy re-run on v263 (`sims/ride_sim_v263_results.txt`): first buy 22 s; average longest gap 173 s (target 120 to 240); rides lost 40% weak, 9% average, 3% good. The simulated rider has no fixed reaction delay, so real losses may be higher
- [x] Lifecycle A steps 1 and 2 (v260): loading screen and snow wipe (`media/cycle10/coord_life_sheet.jpg`, coordinator looked: good). Not checked: wavy snow edge, Reduced Motion, portrait, slow connection
- [x] v263: gate animals big again, sized from each `_Body` (extents include a big invisible HitBox: never measure those); snow edge is wavy (`coord_v262_first_screen.jpg`)
- [x] Lifecycle A step 3 (v273): pay while away (25% of pen income, 2 h cap, only after 5 min away), coins fly from the pens. Tested on a mock store only; a true returning join, animals waving, coins in flight and Reduced Motion not seen. First real test: the private publish
- [x] v276: a client without offers asks again by itself (proved by dropping one message; a dropped throw answer not tested); ordinary puffs capped at 1.2 studs, smash and stars keep full size; home building reads fully faded on arrival (no picture)
- [ ] **NOW: lifecycle B step 6, interruptions** (Sonnet, started 10:25 Thu, may be cut off; check for TMP_ text first)
- **Week at 99% at 10:05 Thu, v276 saved clean. It resets Sat Dec 19, 11:00 AM.**
- [ ] **THEN, in this order, one step per builder run:** lifecycle B, C (saving is done); C1 Golden, C2 Aurora, C3 Snowdrake; D1 to D3; paid placeholders; sound; phone layouts; audit; isolated reviews; private publish
- [ ] Compare Snowdrake with Murder Mystery 2's "Icey" (dark purple dragon, icy horns); change ours if they look alike
- [x] ANIMATION_SHEETS.md trimmed for one hill; Part 6 has batches A to D
- [ ] Paid placeholders (id 0 = "Coming soon", never charges or grants), free Creator Store sound, phone speed
- [ ] In-house audit, isolated review (REVIEWER_BRIEF.md word for word), fix rounds
- [ ] Move general lessons to docs/system, then private publish, then stop

## Waiting for the user's answer (don't build yet)
From the research comparison: trophy spot, collection book (48), climbing odds in reveals, server Yeti event. Asked: all four, or only the trophy and climbing reveal? Starting over for a bonus is for after the playtest.

## Known problems
- Saving works only against a mock store so far. First real test is the private publish: earn, leave, rejoin.
- Scripts can't write SurfaceAppearance maps at run time: clone templates made in Edit (`ReplicatedStorage.Assets.FinishMaps`). **New species need a template too.**
- Performance (v212): yard 126K triangles, Forest 229K, Lake 204K, Glacier 141K. Aim 150K. Left over: rocks (about 550 each) and logs (972) need lighter far copies.
- Studio logs "Failed to upload TexturePack" for finish maps: Golden looks flat yellow, not metal. Check in the private publish; fallback is Reflectance or a metal Material.
- Never tested: real phone, gamepad, several players, sound.

- Studio's video_capture stops at about 30 s.
- One builder run costs 10 to 19% of a 5-hour window, so at most one Studio agent plus one other at a time.

- **Usage rule (user, Dec 17): always continue until usage runs out; never stop early or hold some back.** Small steps saved one by one; a timer resumes after each reset. Week resets Sat 11:00 AM.
- **Studio must not be minimized** for captures. Never restore it yourself while the user is playing a game; wait.
- Beams more than about 600 studs from the camera aren't drawn.

## Log (newest last, one line each; trim often)
- 11:51: usage reset, two agents started.
- 12:00: docs cleaned, old plans archived. Cold-start test passed 9 of 9; its findings fixed.
- TODO: make the Player and Snowball rows of `docs/process/ANIMATION_AND_EFFECTS.md` match the game when the sheets are trimmed.
