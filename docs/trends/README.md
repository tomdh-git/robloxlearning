# Trends: Roblox market research

This folder replaces the "research the market" step for any agent or person starting a new Roblox game here. It has two kinds of content:

- **Evergreen knowledge** (true for months): how Roblox works, *why* games work on the human brain, reusable mechanics, game formats, monetization, design principles, and a procedure for turning any theme into game options.
- **Dated snapshots** (true for a week): what was trending on a given date, with data and hands-on notes.

## If you are an agent, read in this order
1. **`roblox-primer.md`**: the platform from zero (skip if you know Roblox).
2. **Newest dated report** (`YYYY-MM-DD_*.md`, see the run index below): what's hot now.
3. **`knowledge-graph/00 Start Here.md`**: map of the evergreen knowledge. Follow links as needed:
   - `formats/`: the game categories (archetypes), each with build effort, pitfalls and "how to re-theme it"
   - `mechanics/`: each mechanic with how to build it in Roblox
   - `psychology/`: why it works on people
   - `monetization/`, `principles/`
   - `games/`: dated notes on specific games (evidence-labelled)
4. **`concept-playbook.md`**: when asked to "make a game like these about X", follow it and return several scored options.

## Folder map
```
trends/
├── README.md                    ← you are here (entry point + run index)
├── roblox-primer.md             ← evergreen: Roblox for a blank-slate agent
├── concept-playbook.md          ← evergreen: theme → several scored game options (worked example: vibe coding)
├── _TEMPLATE.md                 ← evergreen: how to run the next trend snapshot
├── 2026-12-13_short-session-trends.md   ← dated report
├── snapshots/2026-12-13/        ← dated raw data: games.csv, raw_api.json, queries.txt, field notes
├── tools/                       ← fetch_games.py (public API pull), rel_mouse.py (camera helper for play sessions)
└── knowledge-graph/             ← Obsidian vault (open this folder as a vault)
    ├── 00 Start Here.md  + 6 index notes
    ├── psychology/ mechanics/ formats/ monetization/ principles/   ← evergreen
    ├── games/                   ← one note per game; "Sightings" list grows each run
    └── snapshots/               ← one hub note per run
```
Tip: opening **`docs/trends/`** itself as the Obsidian vault also resolves the `[[links]]` inside the dated reports.

## Run index
| Date | Focus | Report | Played hands-on | Games in data |
|---|---|---|---|---|
| 2026-12-13 | Short-session ("cash grab") games | [2026-12-13_short-session-trends.md](2026-12-13_short-session-trends.md) | Clean The Ballpit, Snipe For Animals, Steal An Egg, IT HELPS YOU CLEAN, Build an AI, +1 Heat a Knife (+ Burn Every Pixel inspected) | 73 |
| 2026-12-15 | Full loop (1/10/60 min) of five live throw, shoot and catch games | [../learnings/2026-12-15_live-loop-research.md](../learnings/2026-12-15_live-loop-research.md) | None (video, store pages, public API) | 5 |

## Conventions
- ISO dates at the start of dated files.
- Evidence labels everywhere: `PLAYED` > `INSPECTED` > `CHART-ONLY`.
- Evergreen notes must not depend on a specific week's games except as *examples* in "Seen in" lists.
- When a new run finds a new pattern, add a **new evergreen note** and link it, rather than burying the pattern in the dated report.
