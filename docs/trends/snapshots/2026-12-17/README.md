# Snapshot 2026-12-17: grow, eat and evolve games

Pulled 2026-12-18 00:01 UTC (7 pm US Eastern on 2026-12-17) with `python -I docs/trends/tools/fetch_games.py`. Focus: games where you grow a body or evolve a creature, for the roly poly game.

## Files
| File | What |
|---|---|
| `queries.txt` | 41 search names, grouped (bug evolution, animal evolution, eat to grow, animal survival) |
| `search_discovery.json` | Raw top 10+ hits for 24 keyword searches (evolution, bug, insect, grow, eat, size, roly poly, pill bug ...). Used to find the names |
| `raw_api.json` | Search, details and game-pass responses from the public API |
| `games.csv` | 39 games (one duplicate and one wrong match removed: "Be The Biggest Streamer" came back for "Be The Biggest Insect") |

## Checks done
- Top hits checked by name and creator. "Illegal Bugs" is a vehicle sim, kept only as a name signal.
- Player counts are one moment. Compare with `../2026-12-13/games.csv` (Ant Evolution had 3,325 then, 2,245 now; visits 34.31M to 35.22M).
- Extra history (peak, 7-day average, session length) came from rotrends.com pages and is **TOLD**, not measured by us.

## Groups (players at the moment of the pull)
| Group | Games | Players | Leaders |
|---|---|---|---|
| Animal survival (long sessions, contrast) | 3 | 39,618 | Creatures of Sonaria 23,146 · FERAL 13,442 · Savannah Life 3,030 |
| Grow a body part / pet (+ collect) | 2 | 24,119 | Grow Wings! 16,384 · Evolve A Pet 7,735 |
| Eat and evolve animal (forms, shared world) | 7 | 10,412 | Fish Evolve 6,744 · MorphUp! 1,149 · Eat to Evolve 901 |
| +1 evolution (click a stat) | 7 | 8,771 | +1 Arm Evolution 2,392 · Brainrot Evolution 1,528 · +1 Scary Evolution 1,538 |
| Ant colony / ant life | 3 | 8,693 | Raise an Ant Colony 4,794 · Be an Ant 2,592 · Build an Ant Army 1,307 |
| Eat to grow size (round or map) | 9 | 6,771 | Eat the World 1,963 · Grow Every Bite 2 1,803 · +1 Size Per Step 1,135 |
| Bug evolution (direct rivals) | 7 | 5,610 | Spider Evolution 2,326 · Ant Evolution 2,245 · Bug Evolution 357 |

## What it says in one line
Grow-and-evolve is a mid-sized, crowded format: no game over 7K except long animal-survival sims; several "X Evolution" games share the same text and game passes; the first leader (Bug Evolution) collapsed, the second (Ant Evolution) is falling, the rising one (Fish Evolve) has a different look and round shape.

Report: `docs/learnings/2026-12-17_growth-evolution-research.md`. Hub note: `knowledge-graph/snapshots/Snapshot 2026-12-17.md`.
