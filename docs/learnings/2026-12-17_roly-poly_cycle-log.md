# Roly Poly Evolution: cycle log

Format: `CYCLE_LOG_TEMPLATE.md`. Story here; habits go to `docs/system/`.

## Cycle 0: research, brief, grey loop, numbers (2026-12-17)
**Front-page estimate before:** none (fresh build). **Reviews that drove this cycle:** the user's direction (simpler than the inspiration, only the idea from the old place, beat the inspiration, show information creatively), research `2026-12-17_growth-evolution-research.md`, `games/roly-poly/SURPASS.md`.

### Changes
#### Old place cleared, idea kept
- **What:** the old place's ~20K lines, 50 scripts, 7 zones and art were deleted (still in Roblox version history); the idea is in `games/roly-poly/OLD_PLACE_IDEA.md`.
- **Why:** the user said it's very broken and only the idea should carry over.
- **Effect:** the build starts from an empty place with no inherited bugs or complexity.
- **Why I didn't see it before:** HANDOFF still said the place "isn't ours, never touch it", which would have blocked every agent.
- **Rule for next time:** when the user re-scopes a project, rewrite HANDOFF facts first. Old "never touch" rules are the most dangerous stale lines.

#### Food values 10x too fast; plate progress added
- **What:** NEED 12, 30, 60, 210, 430, 1300, 2000; food 1 to 12; bugs 2 to 100 (`sims/growth_sim_results.md`). New: the next form's colour spreads over the 7 shell plates as the bar fills.
- **Why:** the sim showed form 8 at 108 s with the planned values, and a 453 s gap inside the later forms that tuning alone could not fix.
- **Effect:** average molts at 15 s, 44 s, 90 s, 3, 6, 11 and 18 min; the bar now shows on the body, about 7 visible steps per form.
- **Why I didn't see it before:** I set values by feel against sizes, not against "items per second", and I treated a form as one step.
- **Rule for next time:** added to `docs/system/RULES.md` Numbers (sub-steps on the thing that grows; check sim units).

#### The hunter was too punishing for weak players
- **What:** the centipede hunts only form 3 and up, never enters the start area; a bite costs 20% of the bar (was 30%).
- **Why:** the sim showed it caused 87% of weak players' bar loss, about 42% of what they earned.
- **Effect:** young players' first minutes are safe; the hunter still sets up the role reversal.
- **Why I didn't see it before:** the brief only checked the average player against the threat.
- **Rule for next time:** existing rule "simulate weak players"; it worked as intended here.

#### "For children" means simple, not soft: player-versus-player, real loss, paid revive
- **What:** brief Stakes section: green eats / red eats you for bugs and players; eaten = drop one form, the eater gains half your form's bar; curling blocks attackers up to about one form bigger; Respawn (free) beside Revive (Robux); 3 s spawn shield. Ethics and Guardrails, MONETIZATION rule 4, Loss Aversion and research decisions D5, D10 and D11 rewritten or marked replaced. Grey builder told to add it as step 4.
- **Why:** the user: children's games on Roblox have paid revives and PvP; PvP is more fun; "accessible to children" is about simplicity and how paid items feel, not being nice.
- **Effect:** real stakes; the roly poly's curl becomes the PvP skill (protects from the slightly bigger, not the much bigger), so the twist and the social pull are one mechanic.
- **Why I didn't see it before:** I took research on children and persuasion (true facts) and turned it into design limits the user never asked for. Safety guardrails (odds, scarcity, free path) and "softness" got merged into one idea.
- **Rule for next time:** separate hard guardrails (CLAUDE.md: odds, no fake scarcity, free path, never charge for bugs) from design softness. Softness is a design choice that needs the user's say-so, not a default. Saved in memory and Ethics and Guardrails.

## Cycle 1: back to the format's base, and the modeling recipe (2026-12-18)
### Changes
#### Ant Evolution's base kept, ideas on top (brief v2)
- **What:** brief v2: 12 forms, bite with health, curl + ram, MOLT button, death drops one form with Respawn and Revive, ±2-form fights, Shell Traits with Dew, New Garden, centipede boss, server events. Pacing table: each system arrives when it unlocks. Grey loop plan v2.
- **Why:** user: be like Ant Evolution in progression, losses and attacks; add ideas on top; fix its progression flaws; easy comes from progression, not from taking things out.
- **Effect:** a fuller, more challenging game, with the same simple first minute (move, eat, molt) and depth added one system at a time.
- **Why I didn't see it before:** I read "simple" and "for children" as "remove systems", and treated the research's ethics notes as design limits.
- **Rule for next time:** `RULES.md` Simplicity: "Easy comes from pacing, not from cutting" and "Start from the inspiration's base, add on top".

#### First bug model looked worse than game one's animals
- **What:** `docs/system/MODELING.md` written from game one's critter recipe; toolkit copied to `tools/blender/creature_kit/`; BIAS_CHECK has "craft carries over, content doesn't"; CLAUDE.md links it. The modeler was resumed with a redo brief.
- **Why:** the user asked why the new bug looked worse. It was built as math (sphere wedges) with a glossy default material, a ball head stuck on, and peg legs.
- **Effect:** later characters start from the recipe that took game one from 47/100 to a set the user liked.
- **Why I didn't see it before:** the recipe lived in `games/snowball-for-yetis/` (ignored by git and by the docs), and my bias instruction told the modeler to ignore that folder. I also didn't open the first renders before the agent continued.
- **Rule for next time:** move craft out of a game folder into `docs/system/` or `tools/` before the game ends; open the first render of any new character myself before the next step.

#### The bug got a cartoon face it shouldn't have
- **What:** the realism level is now the first decision in `STYLE.md` and `MODELING.md`, chosen from the inspiration's and top games' screenshots, the fantasy and the audience. Cartoon-only rules (big lens eyes, head 45 to 60%, expressions) moved under "Cartoon level only". Roly poly set to stylised-real; the modeler was redirected to real pill bug anatomy and real morph colours.
- **Why:** user: "it should be more realistic... the other game was obviously cartoony and this one is supposed to be realistic", and the agent should have decided this itself.
- **Effect:** a new game's look follows its own fantasy, not the last game's.
- **Why I didn't see it before:** the style bible (mine) said "no realism" to avoid one rival, and MODELING.md stated game one's cartoon rules as universal. Moving craft over also moved a style.
- **Rule for next time:** when moving craft from a game, split it into "every style" and "this style only". Decide the realism level from evidence before any model.

## 2026-12-19: hero bug v6, isolated 46/100 (v5: 30)
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| Shell rebuilt from its look, curl fitted after | v5 solved the ball first | Curl became the best part (60) | | Shape first, then the motion that fits it |
| Pale head against a dark shell | To read at 60 px | Reads as a "potato" stuck on another bug (face 30) | Judged small and in three-quarter view, not as a portrait | Give the face its own large front render and judge it alone; separate head and body by value inside one hue |
| Line-up showed five recolours | Paint was the cheapest way to show forms | "Someone moved a colour slider" (35) | The proof list was never checked against the brief's "a real new body" | Check a proof list against the brief's promises before building; show forms in black too |
| Limbs hidden in the curl by shrinking | To keep the ball clean | "Parts being switched off" | Only the end of the curl was checked | Loose parts fold by rotating; look at every stage for parts that vanish |

## 2026-12-19: grey loop v3, isolated gameplay 7/100
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| Fights were built before the first 90 seconds were taught | The brief's riskiest guess was the fights | The player left before any fight mattered | Every test was run by someone who knew the controls | Before any other loop work, a cold player must know what to do at 0, 5 and 15 s |
| Camera distance scaled exactly with body size | Keeps framing steady | Growth, the whole fantasy, was invisible | Checked by numbers, not by two pictures from one spot | In a growth game, prove each step with a before and after picture; the camera follows slower than the body |
| Pickup reach 1 stud, food 14 studs apart | Bot times were on target | A person walks past food and nothing happens | A bot aims perfectly | Pacing bots need a clumsy mode; check reach by walking roughly at things |
| No choice until a later system | Planned for a later stage | "Which ball to walk to" | The gate asked whether fights work, not whether choices exist | The grey loop must hold the game's main choice, or the gate can't pass |
| Placeholder button shown to a reviewer | Left from the HUD step | Read as a broken paid button | Not on the setup checklist | Hide anything that doesn't work yet before a review |

## 2026-12-19: hero bug v7, isolated 46/100; blind mix 51 to 64 (target 67)
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| Two rounds fixed each reviewer's list item by item | It felt like progress | Same score twice | The score was never compared with the target's own score | When two rounds score the same, stop fixing and test the ruler with a blind mix |
| The walking body was shaped by what the ball allowed | Plates could only rotate | A tube with a slab at the front | The limit was set in v6 and never questioned | Question your own constraints before another round; the pose seen most comes first |
| Main form grey-brown on brown soil | Real animal's colour | Vanished for two reviewers | Colour chosen on its own | Choose the main colour on the ground it will stand on |

## 2026-12-19: grey loop v4, coordinator's check before its review
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| Bites missed a creature standing inside the player | The bite counted only in a front cone | 12 s of biting with no hits, then death | Tests always bit from the front at a set distance | Test every attack at zero distance, from behind and while overlapping |
| Legs without a body during the choice | The choice was added in the middle of an animation timed for 1 s | Looked broken for up to 8 s | The animation was checked before the pause existed | After adding a pause to an animation, look at the frame it pauses on |
| Grey stage tinted blue | Default sky light on untextured parts | Form colours read wrong to everyone judging them | Put down to "grey stage" | Set neutral light before judging any colour |
| Card showed loose shapes | The picture was made from the part alone | "Yellow ball" | Judged by its label | Show the part on the creature, enlarged; cover the label and ask what it is |

## 2026-12-19: grey loop v4, isolated gameplay 20/100 (v3: 7)
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| The bar's price was raised, the food's worth was not | A perfect bot was too fast | "Balls worth 1 or 2 for a bar of 76" | Tuned from a bot's clock, not from how far one action moves the bar | Check that one normal action moves the bar at least 3% and one good action 15% before tuning times |
| The guide ended at form 3 | Planned as a first-session lesson | No goal from 2 minutes on | Teaching and goals were treated as one thing | A lesson may end; a visible next goal never does |
| First real loss came on entering the first new area | Two new things at the same form | 2:44 of work gone in 20 s | Each rule was checked alone | Never start a harsher penalty in the same minute as a new danger |
| Any number of creatures could attack at once | Tested one against one | Death in under 10 s | No test with three | Test every fight with three attackers and a player who stands still |

## 2026-12-19: hero bug v8, blind mix 48 (v7: 51, target 68): gate failed
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| The plan made the front plate small | v7's slab looked wrong, so I cut its length | Lost the target's best feature: a big plate wrapping the head | The fix came from our fault, not from the target | Before writing a limit, measure the same part on the target |
| The coordinator thought v8 was a big step up | Compared it with v7 | Score did not move | Judged against our last version | Judge only beside the target, in the same camera and light |
| Eight forms painted on an unproven body | Forms felt like progress | Five pictures with the same faults | | One hero passes first, then its variants |
| Scores of unchanged pictures moved up to 10 points between scorers | Each scorer has their own scale | 3 points up or down mean nothing | | Put the old version in the same mix; compare ranks and gaps, not raw scores |

## 2026-12-19: grey loop v5, coordinator's check before its review
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| Goals waited for a finished lesson | The plan said "after the learning words" | A player who ignored one word never got a goal | Every bot obeys; the pass lines had no disobedient player | Each lesson has a time limit; test with a player who ignores every prompt |
| "Bite 2 ants" counted bites | The plan's wording had two meanings | Two clicks paid a quarter of the bar | The builder logged pay and time, not what filled the count | Write goals as the end state ("2 ants beaten") |
| A goal paid the same share at every form | One number for all forms | Form 8 in 3.5 min, planned 13 | Bots stopped at form 6 | Time at least two forms past the last one you care about |
| A picture-only goal was an empty ring | "No text" taken as a rule | Unreadable | Pass lines checked that it showed, not that it was understood | One plain verb beats a puzzle; pictures support it |

## 2026-12-19: hero v9, blind scale 3
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| Rebuilt one bug against the target picture, outline laid over outline | Written part lists gave two rounds without gain | 60 against v8's 56; target 69 (one scorer, scores move 3 to 5 points with light) | Earlier rounds never measured against the picture | The reference picture is the spec; overlay and sample it |
| v8 and v9 shown on the same stage | Their proof pictures had different ground and light | The 4-point gain is the bug, not the photo | Earlier mixes changed stage and model together | Change one thing between two scored pictures |
| Wrinkles too strong, legs still plain pegs | Relief was copied by direction, not strength | Named as the main faults | Judged close up | Judge relief at the size it is seen |

## 2026-12-20: grey loop v5, isolated review (gameplay 20, again)
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| A fix made a new hole: lesson ended, goal not yet allowed | Client and server each had their own rule for "lesson over" | Empty screen at 60 s, the reviewer's leaving point | Replayed only with a player who kills early | After a fix, replay the case it was made for **and** the step before it |
| Berries turned grey for good and floated | Weak-key table with Instances as keys | "EAT red" among grey rocks | Bots read size, not colour; my captures were of fresh areas | Never key a weak table by Instance; look at an area again after a minute |
| Goal survived a lost form | State was checked only when created | Trail to a locked gate | Deaths tested for the panel, not for what comes after | After every state change, re-check everything that depended on it |
| I logged a button as broken | Screenshot pixels are not screen pixels | A working button went into the log as a bug until I measured its real position | Trusted one click | Click by object, not by pixel |
| Score did not move though many faults were fixed | Fixes removed confusion, they added no thrill | 20 twice | Plans listed faults, not feelings | Each plan needs one moment a player would tell a friend about |

## 2026-12-20: uploads unblocked
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| I called the upload blocked and asked the user to pick an account | The builder had named the place owner as creator, and the folder was missing from the permission list | Hours of waiting; naming the signed-in account worked on the first try | I offered it as a choice instead of as the normal way; the import guide says: personal place, use the signed-in user's id | Creator = the signed-in user (or the group); a place owned by someone else doesn't stop that. The folder list in `get_permissions` can lag: a refused upload leaves nothing behind |

## 2026-12-20: real bug in, animated, review loop4 (gameplay 15)
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| Reviewer's 3D view was black, so models, world and motion were not judged | Studio's viewport didn't render for its captures (mine worked that hour) | Half the review lost; screens and gameplay findings still useful | No check that the reviewer can see before it plays | Before a review, take one capture in Play yourself and give the reviewer a first step: "capture once; if black, stop and say so" is not allowed in the fixed brief, so the coordinator checks right before and right after |
| Goals named targets only by a 3D icon | Icons were the "show, don't tell" choice | Goals unreadable whenever the icon fails or is small | Never tested with the icon missing | Every icon that carries meaning has a word beside it |
| Goals were optional but looked required | Molt needs only the bar | Reviewer felt goals didn't matter | We knew the rule, the player didn't | An optional task shows its reward |

## 2026-12-21: world, shop, forms, saving; review loop5 (gameplay 25, models 22, world 30, screens 38, motion 22)
| What | Why | Effect | Why it was missed | Rule for next time |
|---|---|---|---|---|
| Opus modeling cost far more weekly than budgeted (12 garden pieces: 4% for half; forms: 1 of 8 parts in 2%) | Each piece got look-after-every-change plus uploads | Form add-ons and 5 creatures cut | Budget table guessed per stage, not per piece | Measure the cost of the first piece of a kind, then scale the plan before starting the rest |
| Saving was missing until the last stage | Grey loop never needed it | Nearly shipped without it | No gate row checks persistence | Saving goes in at the grey loop, not at the finish |
| Death that drops the form felt like a paywall trap next to paid Revive/Shell Guard | Loss rule designed before the shop | Reviewer's worst complaint | Paid items reviewed without replaying a death at full bar | Every paid protection is checked against the worst death moment |
| Creatures left as primitives beside a detailed player | Cut for budget | Models score capped at 22 by enemies | Player model polished long before enemies existed | The cast is planned as one family from the start; the cheapest kit (shared legs, eyes) comes before player polish |
| Studio minimized = black 3D captures | Desktop app window state | One review half blind | No pre-check | Capture once before any review (rule added in HANDOFF) |
| Tap-roll fix made the main verb worse (gameplay 25 to 12) | "Tap rolls 1.2 s" fixed discoverability but made a fixed long dash that overshoots small targets | Core goal ROLL INTO near impossible | The fix was checked for "a tap rolls", not for "can a player still hit a target" | Every control change is checked by doing the goal it serves (hit 3 targets), not only by the input working |
| Camera lock was never in any review's fix list until loop6 | Early design choice, never retested after the world got tall props | Players stare at fences | Treated as settled design | Re-test settled design choices whenever the world around them changes |
