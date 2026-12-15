# Docs

Head documentation for every Roblox game in this folder. Research comes first, design docs second. Game-specific docs will live under `docs/games/<game-name>/` once games start.

```
docs/
├── README.md                     ← you are here
└── trends/                       ← market research: evergreen knowledge + dated snapshots
    ├── README.md                 ← START HERE: agent read order + index of every research run
    ├── roblox-primer.md          ← Roblox explained from zero
    ├── concept-playbook.md       ← "make a game like these about <theme>" → several scored options
    ├── _TEMPLATE.md              ← how to run the next trend snapshot
    ├── 2026-12-13_short-session-trends.md   ← dated report (week of 12/13)
    ├── snapshots/2026-12-13/     ← raw data for that run
    ├── tools/                    ← data-pull + play-session helpers
    └── knowledge-graph/          ← Obsidian vault: psychology → mechanics → formats → games → snapshots
```

## Conventions
- **Dates are ISO** (`YYYY-MM-DD`) at the start of dated filenames so they sort by time.
- **Evergreen vs dated.** Primer, playbook and the knowledge graph's psychology/mechanics/formats/monetization/principles notes must stay true for months. Anything about a specific week goes in dated reports, snapshot folders and game notes.
- **Evidence levels** label every game observation:
  - `PLAYED`: joined and used it (shop, sell, upgrades, index…).
  - `INSPECTED`: read the page, description and store.
  - `CHART-ONLY`: chart tile + public API data.
- Future: `docs/games/<game-name>/` (design doc, economy sheet, roadmap) linking back to the formats and mechanics it uses.
