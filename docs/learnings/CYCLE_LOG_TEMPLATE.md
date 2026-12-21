# Review cycle log template

Every review cycle has two goals:
1. **Move the game closer to real front-page production quality.**
2. **Document the cycle**, so the next overnight run reaches in one pass the level that took several cycles here.

Copy this into `docs/learnings/<YYYY-MM-DD>_<game>_cycle-log.md` and add one block per cycle.

---

## Cycle N: <short name> (<date>, <time range>)
**Front-page estimate before:** __% → **after:** __%. Say who estimated it: the user, the reviewer agent, or the age-persona reviewer.
**Reviews that drove this cycle:** links to the review files.

### Changes
Write one block per change. Never batch changes without the four parts.

#### <change title>
- **What:** concrete files, instances, asset ids and values.
- **Why:** which review finding or reference it answers. Link the reference screenshot.
- **Effect:** what the player now sees or feels differently. Include before and after captures (paths).
- **Why I didn't see it before:** the blind spot, wrong assumption, missing reference or self-grading that hid it.
- **Rule for next time:** the reusable rule, and where it was added (craft note, checklist or CLAUDE.md).

### What didn't work / was reverted
- What was tried, why it failed, and what the replacement was.

### Process lessons
- Tools, pacing and agent setup: what to do differently in the pipeline itself.

### Carried to next cycle
- Ranked open problems.

### For any game
Which lessons hold for any theme or format? Add them to `docs/system/RULES.md` (habit plus check, no theme words). If a lesson holds only for some formats, start it with its scope ("For luck-result games:") and say what it protects. Any example you add to a doc sits beside one from a very different game (`docs/system/BIAS_CHECK.md`). Which of the seven looks in `docs/system/SEEING.md` should have caught each miss? If none, add one.
