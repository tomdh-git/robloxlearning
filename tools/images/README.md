# Image tools

Small Python (numpy + Pillow) scripts that **make drafts**. The rules that decide when a result is good are in the docs linked below. Colours, names and sizes inside are placeholders: set them from the game's style bible before use.

| Script | Makes | Change before use | Rules |
|---|---|---|---|
| `gen_fx.py` | Effect textures: puff with a darker underside, ring with a grey outer edge, disc, four-point star, petal, branching crack, cartoon eyes, sky curtain. Transparent PNGs | Hex colours, sizes, which shapes you need; output folder (next to the script) | Knowledge-graph `VFX Recipes`; `docs/process/ANIMATION_AND_EFFECTS.md` |
| `make_skies.py` | Seamless skybox faces (side, up, down) per place from (elevation, colour) stops, plus a preview of the strip the camera really sees and a seam check | The `Z` table (one entry per place), `STARS`, image size | `docs/system/WORLD_KIT.md` section 1; `RULES.md` "Draw the sky for the camera" |
| `sticker_outline.py` | One shared sticker look for an icon set: thick rounded dark outline and soft drop shadow, trimmed to a centred 512 px canvas, plus a contact sheet | Outline colour (`NAVY`), `OUTLINE` width, canvas size | Knowledge-graph `HUD and Font Conventions` |

Upload the PNGs as **Image** assets (Open Cloud `assetType: Image`) and log every id in the game's `BUILD_LOG.md`.
