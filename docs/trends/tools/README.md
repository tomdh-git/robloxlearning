# Research tools

| Tool | What it does | Usage |
|---|---|---|
| `fetch_games.py` | Pulls public Roblox data (players, likes, visits, dates, max players, genre, game passes) for a list of game names. Writes `raw_api.json` and `games.csv` into a snapshot folder. Unauthenticated public endpoints only. | `python -I docs/trends/tools/fetch_games.py <queries.txt> <snapshot_dir>` |
| `rel_mouse.py` | Sends **relative** mouse movement (Windows `SendInput`) so an agent can turn the camera and aim in mouse-locked Roblox games, where absolute cursor moves make the camera spin. Optional click. Ordinary OS input only: it does not touch or inject into the Roblox client. | `python -I docs/trends/tools/rel_mouse.py DX DY [STEPS] [click]` |

## Notes for agents driving the Roblox client by computer use
- Calibration varies per game. Roughly 0.4–1.0 screen pixels per relative unit was observed. Move a little, screenshot, adjust.
- When `left_click` reports that the pointer isn't where it was moved, use `mouse_move` followed by `left_mouse_down` / `left_mouse_up` with short waits.
- UI layouts shift after popups. Re-screenshot before every click by coordinate.
- Escape → `l` → Enter leaves a game.
- **Never press Buy or confirm a purchase prompt.** If one opens by accident, close it.
- No exploit tools, script injectors or auto-farming bots. They violate the Roblox Terms of Use and risk the account.
