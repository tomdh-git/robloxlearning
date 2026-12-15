# Snapshot data: 2026-12-13

| File | What |
|---|---|
| `games.csv` | 73 games: players at snapshot time (column `ccu_2026_12_13`), like %, votes, visits, favorites, created/updated, max players, genre, passes and prices. Sorted by players. |
| `raw_api.json` | Raw responses from the public Roblox APIs (search top hit + similar games, details, game passes). |
| `queries.txt` | Names searched to build the dataset. Re-run with `tools/fetch_games.py`. |
| `field-notes.md` | Raw hands-on notes taken while playing. |

Known mismatches in this run: the queries "ROGUE.EXE Idle Takeover", "Paint All Pixels" and "Catch a Colossal" returned different games as the top hit. The ROGUE.EXE hit was dropped. "Burn Every Pixel" was kept because it was seen on the charts anyway. "Catch A Sandworm" was kept as a real same-format game found through search, not a chart sighting.

Report: `../../2026-12-13_short-session-trends.md` · Graph hub: `../../knowledge-graph/snapshots/Snapshot 2026-12-13.md`
