---
type: index
tags: [index]
---
# 00 Start Here: Roblox Trends Knowledge Graph

An Obsidian vault (open `docs/trends/knowledge-graph/` as a vault) describing **why Roblox games work**, from the human brain up to the shop screen, plus dated snapshots of what was trending.

## Two layers
| Layer | Folders | Changes? |
|---|---|---|
| **Evergreen**: true for months or years | [[Psychology Index]] · [[Mechanics Index]] · [[Formats Index]] · [[Monetization Index]] · [[Principles Index]] | Refine rarely. Add new notes when a new pattern appears. |
| **Craft**: how to actually build the feel (audio, VFX, UI timing, art, code structure) | [[Craft Index]] | Refine as hands-on builds and measurements teach us more. |
| **Dated**: what was seen on a given day | `snapshots/` (e.g. [[Snapshot 2026-12-13]], [[Snapshot 2026-12-17]]) · [[Games Index]] | One snapshot note per research run. Game notes gain a new *Sightings* line each time they reappear. |

## How the notes connect
```
psychology  ──why──▶  mechanics  ──assembled into──▶  formats  ──instances──▶  games  ──seen in──▶  snapshots
     ▲                    │                                                         
     └──── monetization & principles reference all of them ─────────────────────────┘

craft  ──how to build the feel of──▶  mechanics & formats  (audio, VFX, UI timing, art, code)
```

## Reading paths
- **\"Why are these games addictive / fun?\"** → [[Psychology Index]], starting with [[Variable Ratio Reinforcement]], [[Goal Gradient Effect]], [[Zeigarnik Effect]], [[Self-Determination Theory]].
- **\"What should I build?\"** → [[Formats Index]] → pick a format → its *How to re-theme it* section → `docs/trends/concept-playbook.md`.
- **\"How do they keep players without daily logins?\"** → [[Come-Back Without Dailies]] → [[Offline Earnings Cap]], [[Multi-Horizon Timers]].
- **\"How do I make it look, sound and feel like the viral ones?\"** → [[Craft Index]] → [[Audio Sourcing and Mixing]], [[VFX Recipes]], [[UI Juice and Timing]], [[Art Direction for Viral Roblox Sims]].
- **\"How does it work underneath?\"** → [[Under the Hood of Short-Session Sims]].
- **\"What did we learn from building one, and how do we make better games?\"** → `docs/learnings/2026-12-14_what-makes-viral-roblox-games-feel-good.md` (capstone: look, sound, feel, systems, ethics, rules and a production checklist).
- **\"What's trending right now?\"** → the newest note in `snapshots/`.
- **\"Is this ethical / allowed?\"** → [[Ethics and Guardrails]].

## Conventions
- Every note has `type:` frontmatter (psychology, mechanic, format, monetization, principle, craft, game, snapshot, index) for Obsidian graph colouring and Dataview.
- Game notes carry `evidence: PLAYED | INSPECTED | CHART-ONLY`.
- Wikilinks use the exact note title. New concepts get their own note rather than a paragraph buried elsewhere.
