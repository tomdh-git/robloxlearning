# Roblox games workspace

Head folder for several Roblox games; each has its own `games/<game>/` folder (not in git).

## Read order (the only one)
1. `HANDOFF.md`: which game is current and where it stands. It is the only top-level file that names a game.
2. `docs/system/README.md`: the stage table. Each stage names its owner, model, inputs, output files, gate, how to verify it and the page to read. Read only the page the current stage names.

Ignore `archive/` folders. Earlier games' folders and `docs/learnings/` are history, not instructions: never copy a decision from them. Every per-game choice (loop, stakes, look, camera, money) is made from this game's own evidence and recorded in its folder (`docs/system/DECISIONS.md`).

## Rules for every game
- **Order:** research → the playbook picks the format → the inspiration is the top live game of that format (or the one the user names) → flaw hunt into `SURPASS.md` → brief (the inspiration's base plus our twist) → grey loop → the rest, gate by gate. Never polish what might be thrown away.
- **Team:** roles and models per `docs/process/AGENT_TEAM.md` and the stage table. Opus designs and reviews, Sonnet builds from step-by-step plans, Haiku does mechanical work. Set the model on every agent.
- **Review:** never sign off on your own visuals. The independent reviewer gets `docs/process/REVIEWER_BRIEF.md` word for word, no project context, and role-plays the game's target age range (e.g. 13 to 17, from its brief). Before any report to the user, run the element audit (`docs/process/ELEMENT_AUDIT_SYSTEM.md`); every defect the user finds that the audit missed becomes a rubric line.
- **Models:** which tool may make what is stated once, in `docs/system/MODELING.md` "Tools": final models in the live Blender through the Blender MCP, looking after every small change; helper code for drafts only; Sculta for simple hard-surface props; grey Parts only for grey boxes; generators and asset libraries never ship. Every model gets a silhouette test and a part-count check against its spec.
- **Keep it simple:** one-sentence game, one obvious next step, word budgets per screen. Remove instead of explaining.
- **Motion:** every state and interaction animated; mute test; spectacle scales with rarity (`docs/process/ANIMATION_AND_EFFECTS.md`).
- **Money:** every UI pass includes paid options with real advantages (`docs/process/MONETIZATION.md`), within `Ethics and Guardrails` (odds shown, no fake scarcity, a real free path).
- **Engine APIs:** before writing Luau, use the Roblox Studio MCP (`list_roblox_skills`, `get_best_practices`).
- **Play headlessly:** the Studio MCP's play, input, navigation and capture tools are allowed; desktop control (computer-use) is never used.
- **Runs are autonomous:** write picks and reasons into `HANDOFF.md` and continue. Stop only if the user asked to approve, or for publishing, purchases or manual steps (`MANUAL_TODO.md`).
- **Learn:** after every cycle, log what / why / effect / why missed / rule for next time in `docs/learnings/<date>_<game>_cycle-log.md`, and move lessons that hold for any game into `docs/system/` with no theme words.
- **Copy formats and mechanics,** never another game's name, characters, art, music or levels. Audio only from the free Creator Store. Never buy anything or use exploit or botting tools.
- **Phone status:** whenever a step starts or ends, a wait on the user begins or ends, or a turn finishes, run `python tools/status/publish_status.py <game> now="..." next="..." lastDone="..."` (fields and limits at the top of the script). The user's phone widget reads it. Plain words a stranger understands; anyone with the gist's link can read it, so no accounts, ids, paths or secrets. Only the coordinator sends.
- **Docs:** one rule in one place; edit in place; keep `HANDOFF.md` to one page; archive a finished plan the same day.
