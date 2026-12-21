# Creature kit

Helper code that runs **inside the live Blender** (exec'd through the Blender MCP) to make drafts of rigged creatures: swept-tube bodies voxel-remeshed into one skin, sculpt-style brushes (smooth, fillet, inflate, grab), lens eyes in sockets, decimate and unwrap, AO and position bakes, role-based hard-edge painting (COAT, MID, DEEP, ACCENT, INK, LIGHT), rigging with blended weights, extreme-pose checks, GLB export and parse.

It makes drafts fast. The rules and tests in `docs/system/MODELING.md` decide when a model is good, and the game's style bible decides what it looks like.

- `critterlib.py`: build stages (`tube`, `build_body`, `build_parts`, `build_low`, `bake`, paint helpers, `rig`, `checks`, `export`). Read its docstrings.
- `petlib*.py`: later layers (head and tail shells, finishes, add-ons, line-ups). Load in order: critterlib, petlib, petlib5b, petlib6, then petlib7/8 if needed.
- `examples/template_quadruped_species.py`: one **template** species file (a generic four-legged creature) showing every key of the species dict. Copy it, set `GAME_DIR`, and change shape, bones, paint and poses to the spec.
- `readtest.py`, `sheets.py`: contact sheets and play-size read tests.
- `farlib.py`: far copies for distance. `make_far(D, name)` turns `<name>.glb` into `far/<name>_far.glb` (under about 1,200 triangles, no bones, same origin, height, facing and atlas); `far_sheet(D, names, out)` renders full against far, in colour and in black, and prints colour and outline differences. Load after the libraries above and `readtest.py`. Rules: `docs/system/MODELING.md` "Far copies".

**Before use in a new game:** set output paths, ground colours and light presets to the game's own. Some identifiers inside the code are leftovers from the kit's first use and are kept only because code depends on them: the light preset key `snow` in `readtest.py` and `petlib7/8.py` means "pale ground", the material name `CritterBake`, the one-off `fox_finishes` helper in `petlib6.py`, and the name tables in `petlib7.py` and `petlib8.py` (finish fitting tables keyed by an earlier cast's file names). Replace those tables with the game's own cast; never reuse their shapes, palettes or finishes.
