# Sixth user review (2026-12-15): aiming is bugged, prep needs control

> **Partly replaced (2026-12-16):** choices no longer come before every go. They sit in the ride as visible risk. See the eighth review.

**User:** throwing is "a little bugged in certain crosshair placements, and doesnt really do what we want. it needs to be more intentional, not like swaying back and forth. i cant really choose anything. and most of it needs to be luck anyways but it needs to make the player feel like they are somehow in control of the prep part."

## The aiming bug (classic loop)
**Found by reading `ThrowInput.targetFor` (lines 42-56), not yet reproduced in play.**
- The target is worked out again at **release**, not kept from when the hold began.
- A critter under the cursor wins. If the cursor is on snow, sky, HUD or an out-of-range critter, the throw goes to the locked critter or to the automatic pick: the farthest zone in reach.
- A lower-quality throw has less range, so the fallback can change to yet another critter.
- So a small cursor move, or a critter walking under it, can send the ball somewhere the player didn't choose.

**Fix rules, for whichever loop wins**
1. What is highlighted is what gets thrown at. Lock it when the hold begins; only a deliberate aim change moves it.
2. Aiming at empty snow throws at that spot. Never swap in a different critter silently.
3. If the choice is out of range, say so before the throw.
4. Test a grid of cursor positions: on a critter, between two, on snow, sky, HUD, out of range, and while critters cross. Aim and result must match every time. Repeat by touch.

## The design direction
**Remove the swaying timing ring.** Waiting on a meter that moves by itself is a reflex test, not a choice.

**Choice in the prep, luck in the result.** The player makes calm, readable decisions; then the roll decides.

Starting ideas, for the reviewer to add to or cut:
- **Pick the spot or critter,** with a clear highlight.
- **Pack the ball.** Holding makes it grow steadily and never swing back. Bigger means better luck but a shorter or slower throw, so when to stop is a choice.
- **Pick what goes in it:** one of two or three things found in play, such as pine for forest animals, berries for size, or ice for finish.
- **See the odds move** as each choice is made, then throw.

**The control must be real.** Every prep choice changes the server's roll, and the displayed odds show it. A choice that does nothing would be a trick, and players work that out.

**Balance:** luck stays the biggest factor. Prep shifts the odds a moderate amount, and a lazy throw still works.

## Reviewer checks
- With no instructions, can the player say what they chose and how it changed the odds?
- Did every throw go where the highlight was?
- Does anything move by itself that the player must wait for? If so, fail.

## Why we missed it
- Agents aimed straight at critters or tapped E. Nobody tested the cursor in between.
- We treated "more skill" as a timing meter. The user wants intention, not reflexes.

**Rule for next time:** skill can mean choosing well. Ask what the player decides before adding a meter, and test aiming across the whole screen.
