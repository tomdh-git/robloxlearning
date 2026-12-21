# <Game name>: game folder map

Copy to `games/<game>/README.md` at the start of a new game and keep it current. This folder holds every per-game decision and record. General method lives in `docs/system/`; nothing here is copied to or from another game's folder.

- **One sentence:**
- **Roblox place / universe:** (created by the user; confirm by name and id before editing)
- **Current stage:** (from the stage table in `docs/system/README.md`)

## Layout
| Path | Holds | Made at stage |
|---|---|---|
| `README.md` | This map | Start |
| `research/OPTIONS.md` | Scored format options and the pick | 1a |
| `research/dissections/` | One dissection per live game (`docs/system/templates/GAME_DISSECTION.md`) | 1b |
| `SURPASS.md` | The inspiration's flaws (worst first) and strengths, each with target and check | 1b |
| `media/refs/<topic>/` | Reference pictures with an `INDEX.md` each; top `README.md` sorted by role | 1b, refreshed each cycle |
| `GAME_BRIEF.md` | One page: base, twist, every play decision with its evidence, lifecycle table | 2 |
| `plans/` | Build plans (`BUILD_PLAN.md` template), kit specs, `layout.json`, state tables, timing sheets | 3 onwards |
| `sims/` | Simulator and `REPORT.md` | 4 |
| `STYLE_BIBLE.md` | Every look decision with its reason, the hero recipe | 5 |
| `art_src/` | `.blend` sources and paint scripts | 5 onwards |
| `exports/` | GLBs, textures, icons ready to upload | 5 onwards |
| `MODEL_LOG.md` | Each model: spec, tests passed, upload ids | 5 onwards |
| `BUILD_LOG.md` | Each build step: what changed, proof, what wasn't seen | 3 onwards |
| `media/audit/<cycle>/` | Captures, `AUDIT.md`, reviewer `REVIEW.md` | Every cycle |
| `archive/` | Finished or replaced plans (moved the same day) | Any |

Unlabelled reference stills for the independent reviewer live **outside** the workspace, at `%USERPROFILE%\reviewer_refs\<game>\<cycle>\`.
