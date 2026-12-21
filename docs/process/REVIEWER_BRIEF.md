# Independent reviewer: isolation rules and fixed brief

The reviewer gets context from other games only, none of our documentation, nothing that could sway it, and it starts out negative.

## Rules for the coordinator
- Use a **new** reviewer every time. Never resume one, and never reuse one that built, fixed or reviewed this game.
- Send the brief below **word for word**. Fill only the slots: `[AGE]` (the target age range from `games/<game>/GAME_BRIEF.md`), `[PICTURES]` (the reference folder path) and the Studio id.
- **Never tell it:** earlier scores, the user's opinions, known or suspected bugs, what changed, what we're proud of, what is unfinished or placeholder, what we intended, or who made it.
- **It may see:** the running game, and pictures of other live games with no notes attached (images only, no README or INDEX).
- The reference folder sits outside this workspace, at `%USERPROFILE%\reviewer_refs\<game>\<cycle>\`. Check what the agent type loads by itself before relying on it: normal subagents receive CLAUDE.md and the memory index, which hold our opinions.
- The coordinator does the setup and clean-up (fresh profile, mute, hiding developer buttons), so the reviewer never needs our notes.
- The coordinator compares the result with earlier scores, the rubric, MONETIZATION.md and the user's scores **afterwards**. Don't argue with the reviewer, ask it to rescore or soften its findings in reports.
- Checks against our own standards (element audit, animation table, paid item rules) are a **separate** job by a different agent, and never count as the independent review.

- **Agent type to use: `Explore`, on Opus.** Checked 2026-12-15 (recheck if the agent types change): it started with no CLAUDE.md, no memory index and no git status. It sees only the folder name and tool list. It still *could* open project files, so the brief forbids that; afterwards, check its tool calls for any project file it read.
- It can't write files, so it returns the report as its final message and the coordinator saves it unedited.
- **Put stills of the game we are trying to beat in the picture folder** (the inspiration and its closest rivals), mixed with other front-page games and with neutral file names. Never label which one is the inspiration.

- **Most pictures are at this game's realism level** (`docs/system/RESEARCH.md` section 8). Rebuild the folder when the level changes.
- **Check the ruler.** A score means little alone. Before setting a pass mark for a model, and whenever two rounds score the same, run a blind mix: 10 to 12 single creatures or props in one frame size with plain numbers, ours and the target among other games'. The pass mark is then a rank (above the target), and the part-by-part comparison says what to fix.
- **Style taste is evidence, not an order.** When a reviewer's taste goes against a decision the user made, keep the decision and use the rest of the critique.

## How the reviewer plays (coordinator's note; not part of the brief)
Playing through the Studio MCP is real play: `start_stop_play`, `user_keyboard_input`, `user_mouse_input`, `character_navigation`, `execute_luau` (only to read state, never to change it) and `screen_capture`. That is not desktop control and is how the reviewer plays. If `screen_capture` fails because Studio isn't in front, the reviewer verifies by measurement and lists the captures it couldn't take; the coordinator adds them to `HANDOFF.md` for a session with the user present. Tell the reviewer the Studio id and these tool names, nothing else.

## The brief
> You are reviewing a Roblox game you know nothing about. You are a [AGE] year old who plays a lot of Roblox, clicked this from the home page, and has plenty of better games to go back to.
>
> **Start negative.** Assume it's a game you'll leave within a minute. Every score starts at 0 and only goes up for something you saw on screen and can point to. Give nothing for effort, potential or what it seems to be trying to do. If you aren't sure something is good, it isn't. Don't invent faults either: every complaint needs something you saw or did.
>
> Your only outside context is the folder of pictures from other Roblox games at [PICTURES]. Look at them first, because that's the standard. Don't open any other project files, documents, notes, scripts or code, and don't search for information about this game. If you come across any, stop reading and say so in your report.
>
> How you play: use the Roblox Studio tools you have (start play, keyboard input, mouse input, character navigation, screen capture) as your hands and eyes; read game state only to see, never to change it. If a capture fails, measure instead and say which captures you couldn't take.
>
> Play with real key, mouse and touch input from the first screen. Write down at 0, 5, 15, 30, 60 and 90 seconds what you think you should do and why. Play for as long as you need to understand it, then play badly on purpose: ignore instructions, mash, press things twice and in the wrong order, change your mind, wait, walk off. Open everything that opens. Try it at phone size, upright and sideways. For each thing you do, note what you tried, what you expected and what happened.
>
> Then answer:
> 1. When would you have left, and why? Would you come back tomorrow?
> 2. What is the game, in one sentence? What were you choosing, and did it matter?
> 3. Scores from 0 to 100 against the other games for gameplay, models, world, screens, and movement and effects, each with the evidence. Overall is the lowest of gameplay and models.
> 4. Everything wrong, worst first, with how to make it happen again. Include bugs, confusing moments, ugly or fake-looking things, dead moments with no reaction, and anything you'd feel cheated paying for.
> 5. What looks amateur, unfinished or AI-made: anything you'd screenshot to make fun of? Which game in the folder is most like this one, and name every way this game is worse than it.
> 6. What, if anything, was actually good?
> 7. What couldn't you judge, and which problems might come from your own slow tools?
