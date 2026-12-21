---
type: craft
evergreen: true
tags: [craft, engineering, evergreen]
---
# Under the Hood of Short-Session Sims

> **In one line:** Underneath the sparkle these games are small: server-rolled rewards, client-drawn visuals, cheap moving creatures, a per-second income tick, safe saves, and config tables that make new maps cheap.

Before writing Luau, check the Roblox Studio MCP (`list_roblox_skills`, `get_best_practices`): APIs change faster than training data.

## The split: server decides, client shows
- **Server-authoritative rolls.** The server picks species, size and mutation, grants money, and validates every hit or throw (distance in range? cooldown elapsed? target exists?). The client only *asks* via a RemoteEvent/RemoteFunction.
- **Client-side visuals.** The client gets the result and plays the reveal, particles, sounds and tweens locally. Nothing cosmetic needs replicating.
- Rate-limit remotes per player and never trust client numbers (power, distance, luck).

## Moving lots of creatures cheaply
- **One anchored root + welded parts.** Each creature is a Model with one anchored root part; the rest are welded and non-collide (`CanCollide`, `CanQuery`, `CanTouch` off on details). Move it with `PivotTo`, or many at once with `workspace:BulkMoveTo`.
- **Deterministic paths from server time.** Instead of replicating positions, the server sends each creature's spawn time, seed and path once. Every client computes `position = path(seed, workspace:GetServerTimeNow() - spawnTime)` each frame. Zero per-frame network traffic, and everyone sees the same thing. The server uses the same formula to validate hits.
- Avoid Humanoids for crowds; animate with simple bob/rotate tweens or `AnimationController` only on near creatures.

## Plots
- On join, give the player the first free plot (`plot:SetAttribute("Owner", userId)`); free it on leave. Spawn their saved pets/pens on it.
- Plot contents are data first (a list in the profile), models second (rebuilt from data).

## Income ticks
- One server loop every 1 s: `money += sum(petIncome) * multipliers` for each player. Don't run a loop per pet.
- Update a leaderstat/attribute; the client rolls the counter up ([[UI Juice and Timing]]).
- Pets pay **immediately** after placing: in [[Throw an Egg Into Space]] the first pet moved money $2 → $9 at +$2/s within seconds.

## Saving data
- **Key per user:** `"User_" .. player.UserId` (one player per key; supports automated right-to-be-forgotten deletion).
- **`UpdateAsync`, not `SetAsync`**, so a save never blindly overwrites newer data. Wrap in `pcall` with retries.
- **Autosave** every 60–120 s, on leave (`PlayerRemoving`), and in `game:BindToClose` for server shutdown.
- Store a `lastSeen` timestamp (`os.time()`) for offline earnings and a data `version` number for migrations.
- Consider session locking (or a library that does it) to prevent two servers writing the same profile.

## Offline earnings
```
away    = math.clamp(os.time() - data.lastSeen, 0, CAP_SECONDS)   -- e.g. cap 2–8 h
earned  = incomePerSecond * away * OFFLINE_RATE                   -- e.g. 0.25–0.5
```
Show it on return as a "While you were away: +$X" card with a roll-up. The cap is what brings players back regularly ([[Offline Earnings Cap]]).

## Data-driven config: "speed is the moat"
Put everything tunable in ModuleScripts in ReplicatedStorage:
- `Zones` (name, unlock requirement, biome colours, spawn table), `Pets` (income, rarity, model name), `Sizes`, `Mutations`, `Upgrades` (price curve), `Bars`/trainers (price, XP per lift).
- A new map = a new `Zones` entry + a model folder + a spawn table. That makes a 1–2 day map cadence possible ([[Content Cadence]]).
- Odds shown in UI come from the same tables, so [[Odds Display]] can never drift from the real rolls.

## Aiming: lower the skill floor
- **Observed friction:** [[Snipe For Animals]] uses mouse-locked, scoped aiming at moving targets. It was genuinely hard to hit (even for an agent driving the client).
- **Observed fix:** [[Throw an Egg Into Space]] replaced aiming with one big THROW button plus a **timing meter** ("Tap at the TOP!", rainbow bar, GOOD label). One tap, still a bit of skill, far lower floor, perfect for mobile.
- If you do aim: **aim assist** (snap/slow the reticle near targets on touch), **generous hitboxes** (an invisible hit sphere 1.5–2× the creature), and server validation with tolerance for latency.

## Related
[[Craft Index]] · [[Core Loop Collect Sell Upgrade]] · [[Passive Income Plot]] · [[Offline Earnings Cap]] · [[Layered RNG Reveal]] · [[Content Cadence]] · [[Shoot or Throw Collector]]
