# How to run a trend snapshot (template)

Copy the report skeleton at the bottom to `YYYY-MM-DD_<focus>.md`. Follow the procedure. Expect about 2–4 hours for a full run.

## Procedure
1. **Charts** (Roblox app → Charts): record the top ~10 of *Top Trending, Up-and-Coming, Top Playing, Fun with Friends, Top Earning, Top Rated*, with player counts and like %. Note the region and device filters.
2. **Home feed**: record *For You* and *Continue*. They're personalised, so label them as a sample.
3. **Search** each emerging title formula (e.g. "clean", "steal a", "roll a") and note autocomplete suggestions (they show demand variants) and clone counts.
4. **Data pull**: write the names into `snapshots/<date>/queries.txt`, then run
   `python -I docs/trends/tools/fetch_games.py docs/trends/snapshots/<date>/queries.txt docs/trends/snapshots/<date>`.
   Check that the top hits match. Fix or drop wrong matches.
5. **Play 5–8 games hands-on** (mix of breakout, rising and contrast). In each, go to: spawn/tutorial, first sell, **shop** (screenshot prices, never buy), **upgrades**, **index/collection**, **rebirth**, a **locked area**, and the **welcome-back** screen if you've played before. Note visual, mechanical and (if you can hear it) audio details.
   - Launch directly: `Start-Process "roblox://experiences/start?placeId=<id>"`
   - Mouse-locked camera games: `python -I docs/trends/tools/rel_mouse.py DX DY [STEPS] [click]`
   - Leave: Esc → L → Enter.
   - Hands-on play drives the Roblox client with the mouse and keyboard, which counts as desktop control: do it only when the user has asked for it in that session. Otherwise use silent video, store pages and the public API, and label the evidence `INSPECTED` or `CHART-ONLY`.
   - **Never click Buy. Never use exploits or automation that interacts with Roblox beyond normal input.**
6. **Write the report** (skeleton below).
7. **Update the knowledge graph**:
   - New `knowledge-graph/snapshots/Snapshot <date>.md` hub (format heat table, signals, opportunities).
   - Add or extend `games/` notes. Append a line under *Sightings* for games seen before.
   - New patterns → **new evergreen notes** in psychology/mechanics/formats/monetization/principles. Link them both ways.
   - Regenerate the index notes and check for unresolved `[[links]]`.
8. **Update `README.md` run index.**

## Report skeleton
```markdown
---
title: Roblox Trend Report: <focus>
week_of: YYYY-MM-DD
date_collected: YYYY-MM-DD
region: <US/...>
platform: <device>
focus: <...>
knowledge_graph_snapshot: knowledge-graph/snapshots/Snapshot YYYY-MM-DD.md
data: snapshots/YYYY-MM-DD/games.csv
---
# Roblox Trend Report: Week of MM/DD/YYYY
> TL;DR (5 lines max)

## 1. What I looked at          (table of sources → what they showed)
## 2. Big-picture findings      (numbered, each linked to evergreen notes)
## 3. Categories                (one subsection per format: games + evidence, what it is, hands-on, visual/mechanical/audio, what it takes, right, wrong, why it works, what brings players back, trend stage)
## 4. Cross-cutting mechanics   (table)
## 5. Why these pull people back (psychology summary with links)
## 6. Opportunities             (as of this date)
## 7. Changes since last run    (formats rising/falling, games that grew/died)
## 8. Method and limits
```
