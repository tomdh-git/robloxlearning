# Lifecycle: every moment a player passes through

Games get built as a loop with the moments around it forgotten. Fill in this table for every game at stage 2, and build it at stage 6 to 9. An empty cell is a fault.

| Moment | What must be true |
|---|---|
| Icon and title | Promise the first ten seconds; same art direction as the game; beats the inspiration's icon side by side |
| Loading | Shows the game's own character doing its own action; tied to real progress; has a time limit |
| First frame | Alive, one thing to press, no menu |
| First win or visible progress | Within two tries |
| Between screens | One motif from the game's own action, under a second. No cuts, no black |
| Opening and closing a panel | Comes from and returns to its button |
| Losing | Funny or quick, straight back to trying again |
| New place or power | The player sees it arrive |
| Buying, with cash or Robux | Visible result at once; failure says so in a few words |
| Going idle, switching apps, rotating, resetting, bad connection | No stuck state, nothing earned is lost |
| Friend joins or leaves | Noticed, never interrupts |
| Leaving, server closing | Everything earned is saved. No guilt |
| Coming back after minutes, a day, a month | Something happy happened; one number, no wall of pop-ups |
| Progress so far | Visible from the world or one screen with no reading (`SHOWING.md`) |
| Save can't be loaded | Says so, lets them play, never overwrites |
| Everything bought | Still something to want |

**Check:** record from pressing Play to the second round, then leave and rejoin. Look at every second, above all the ones between the parts anyone "owns".

## How to build the hard rows (proven patterns, any game)
| Row | What worked |
|---|---|
| Loading | Whole screen inside `pcall` with clean-up that always runs and a 15 s watchdog. Progress from real preload steps (own pictures, then models, then UI, then the world). Shown at least 1.25 s, gone by 12 s. Measure wall time with `DateTime` or `os.time`, not CPU clocks (one ran 2 to 3 x fast in Studio) |
| Save can't be loaded | One save module with a version number and defaults. Session lock inside the record, `UpdateAsync` with retries. A failed, locked or corrupt load means play unsaved and **never write**. Test against an in-memory mock store; never touch the live DataStore in tests |
| Two sources for one level | When a level can come from both the save and a paid grant, take the larger, never the sum, so load order doesn't matter |
| Coming back | What happens while away is a decision (`DECISIONS.md`). For idle-income games: income x time away, capped (cap, rate and minimum chosen per game), nothing if the clock went back, paid into the save at once so a crash can't pay twice, shown as the reward landing on its counter after loading ends; no panel, no button, no words |
| Stuck states | A client watchdog: if the game sits in a waiting state with stale data for over 1 s, or an action gets no answer in 3 s, it asks the server again. The server handler is idempotent, rate-limited to once a second and never grants anything |
