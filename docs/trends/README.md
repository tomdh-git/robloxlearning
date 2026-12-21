# Trends: Roblox market research

This folder replaces the "research the market" step for any agent or person starting a new Roblox game here. It has two kinds of content:

- **Evergreen knowledge** (true for months): how Roblox works, *why* games work on the human brain, reusable mechanics, game formats, monetization, design principles, and a procedure for turning any theme into game options.
- **Dated snapshots** (true for a week): what was trending on a given date, with data and hands-on notes.

## How agents use this folder
The order of work is set by the stage table in `../system/README.md` (stage 1a). From here, read:
1. **Newest dated report** (see the run index below) and its `knowledge-graph/snapshots/Snapshot <date>.md`: what's hot now. If it is over two weeks old **or** doesn't cover the theme's likely formats, refresh first with `_TEMPLATE.md`.
2. **`concept-playbook.md`**: theme → several scored options → one format.
3. **`knowledge-graph/`** as needed: `formats/` (core verbs, pitfalls, re-theming), `mechanics/`, `psychology/`, `monetization/`, `principles/`, `games/` (dated, evidence-labelled notes on real games). Map: `knowledge-graph/00 Start Here.md`.

New to Roblox itself? `roblox-primer.md` (off the default path).

## Folder map
```
trends/
├── README.md                    ← you are here (entry point + run index)
├── roblox-primer.md             ← evergreen: Roblox for a blank-slate agent
├── concept-playbook.md          ← evergreen: theme → several scored game options
├── concept-playbook-example.md  ← appendix: a worked example (dated format heat)
├── _TEMPLATE.md                 ← evergreen: how to run the next trend snapshot
├── 2026-12-13_short-session-trends.md   ← dated report
├── snapshots/<date>/            ← dated raw data: games.csv, raw_api.json, queries.txt (2026-12-13 also has field notes; 2026-12-15's report is in ../learnings/2026-12-15_live-loop-research.md)
├── tools/                       ← fetch_games.py (public API pull), rel_mouse.py (camera helper), audio_probe.py (measures sound without playing it aloud)
└── knowledge-graph/             ← Obsidian vault (open this folder as a vault)
    ├── 00 Start Here.md  + 6 index notes
    ├── psychology/ mechanics/ formats/ monetization/ principles/   ← evergreen
    ├── games/                   ← one note per game; "Sightings" list grows each run
    └── snapshots/               ← one hub note per run
```
Tip: opening **`docs/trends/`** itself as the Obsidian vault also resolves the `[[links]]` inside the dated reports.

## Run index
Reports filed under `../learnings/` are research data, not instructions.

| Date | Focus | Report | Played hands-on | Games in data |
|---|---|---|---|---|
| 2026-12-13 | Short-session ("cash grab") games | [2026-12-13_short-session-trends.md](2026-12-13_short-session-trends.md) | Clean The Ballpit, Snipe For Animals, Steal An Egg, IT HELPS YOU CLEAN, Build an AI, +1 Heat a Knife (+ Burn Every Pixel inspected) | 73 |
| 2026-12-15 | Full loop (1/10/60 min) of five live throw, shoot and catch games | [../learnings/2026-12-15_live-loop-research.md](../learnings/2026-12-15_live-loop-research.md) | None (video, store pages, public API) | 5 |
| 2026-12-17 | Grow-and-evolve / eat-to-grow games | [../learnings/2026-12-17_growth-evolution-research.md](../learnings/2026-12-17_growth-evolution-research.md) | None (API, promo art, silent YouTube storyboards) | 39 |

## Conventions
- ISO dates at the start of dated files.
- Evidence labels everywhere: `PLAYED` > `INSPECTED` > `CHART-ONLY`.
- Evergreen notes must not depend on a specific week's games except as *examples* in "Seen in" lists.
- When a new run finds a new pattern, add a **new evergreen note** and link it, rather than burying the pattern in the dated report.
