# Decisions: what changes from game to game

The general docs hold the **base**: method, stages, gates, tests, measured engine facts and pipelines. They are the same for every game.

Everything on this page is a **decision**: it changes per game. None of these has a default. Each is chosen from *this game's own research evidence* (its dissections, `SURPASS.md`, the newest trend snapshot, its format note) and written down in the game's own folder with the reason. If a decision has no recorded reason, it isn't made yet: do not fill it from memory, from an earlier game or from an example in these docs.

**How to decide any row:** look at what the inspiration and the top games of this format do (SEEN evidence), ask what the player fantasy needs, then write "Because [evidence], we choose [option], and we'll know it's right when [check]" (`RESEARCH.md` section 6).

**Where it's written:** `games/<game>/GAME_BRIEF.md` (play), `games/<game>/STYLE_BIBLE.md` (look), the brief's money line plus the game's config (offers and prices). Templates: `templates/`.

## Play (record in GAME_BRIEF.md; stage 2, tested at stages 3 and 4)
| Decision | Options (not a full list) | How to choose |
|---|---|---|
| Player fantasy | "I grow", "I build", "I escape", "I'm the scary one", "I collect", "I'm the richest" | One line, before any mechanic (`IMAGINATION.md` section 1) |
| Format and core verb | From the format notes in `docs/trends/knowledge-graph/formats/` | The format's own verb, from its note and dissections; not from an earlier game |
| Core loop | Three very different loops written, two grey-boxed | Isolated reviewer picks at stage 3 (`IMAGINATION.md` section 2) |
| What luck decides | Nothing; the result after a choice; drops and reveals; events | Only if the fantasy or format needs it. If luck is used and paid for, odds rules apply (`docs/process/MONETIZATION.md`) |
| What skill is | Choosing well; steering; aiming; timing; building; reading other players | Timing skill (catching a moving marker) only when timing is the format's fun (rhythm, jumps, fighting). Otherwise skill means choosing. This also settles "does a one-button verb need a *when* decision?": in luck-result games the player decides *what* and *where* before luck, with no swaying meter; in skill games *when* can be the decision |
| Stakes and loss | None; lose time; lose a run's haul; real loss to other players (PvP, drops on death); paid revive beside a free one | What the format's winners do. "For children" means simple to understand, not soft: real loss is allowed within `Ethics and Guardrails` |
| Threat or rival | None; environment; timer; a monster; other players | The fantasy decides. Don't add a chasing hazard by habit |
| What grows | Body or form; base or plot; collection; tools; reach; rank | What the player would brag about |
| Session shape and pacing | Round length; first visible progress (base gate: under 60 s); longest gap between progress steps; hour-long arc | Numbers stage (stage 4) simulation against the format's live games |
| Input | One button; hold and release; move only; aim; place; several moves added one at a time | The format's natural input. Controls are introduced one at a time (`RULES.md` "Loop and fun") |
| Camera | Third-person follow; fixed angle; top-down; orthographic or isometric (check `get_best_practices`); first-person | What the top games of the format use, and what makes the subject big on screen |
| Social layer | Solo in a shared server; co-op; PvP; trading; server-wide events | The format's winners, and what others should see when you win |
| Coming back | Away earnings (idle-income games only; cap, rate and minimum chosen here); timers; events; none | The format's evidence. Never daily-login pressure (`Come-Back Without Dailies`) |
| Target audience age range | e.g. 9 to 12, 13 to 17, mixed | The inspiration's audience and the theme. Reviewers role-play this range (`docs/process/REVIEWER_BRIEF.md`) |
| What we leave out | Explicit list | The brief's "leaving out" line |

## Look (record in STYLE_BIBLE.md; stage 5, before a second object is made)
| Decision | Options | How to choose |
|---|---|---|
| Realism level (decide first) | Realistic; stylised-real; cartoon; abstract (no characters) | The inspiration and top 5 games of the format (screenshots), the fantasy, the theme's pull, the audience (`MODELING.md` "First: the realism level"). One level per game |
| Face style | Cartoon (large eyes, highlight, expression); anatomical (real eye size, no expression); masked or hidden; none | Follows the realism level and the references. Cartoon faces on a realistic game, or the reverse, read as two art teams |
| Place and feeling | One place, two feelings that pull against each other | Theme words to pictures (`STYLE.md` section 1) |
| Ground colour | Whatever is the biggest area on screen | Chosen first; everything the player wants must stand out from it |
| Colour roles | Coat, light, deep, accent per object; one colour each for "press this", "good", "danger" | From the place and feeling. No colour meaning is fixed across games |
| Light | Time of day; one warm and one cool source; exact engine values | From the references; set in the game, not the modelling tool |
| Shape family | Soft boxes; sharp wedges; balloons; pebbles; thin platforms | One per game; name who may break it (villains, rares) |
| Size steps, motif, detail budget | Big : medium : small around 1 : 0.4 : 0.15 is a starting point; one repeated motif; where detail goes | `STYLE.md` section 2 |
| Motion style | Bouncy; heavy; snappy; realistic | Follows the realism level and weight of the subjects |
| Lettering | One display font, one outline, two sizes | Match the live references; never an engine or AI default |
| Rarity or progress ladder | What each step adds (surface, then shape, then light, then the world reacts) | Each step adds a new *kind* of thing; the theme supplies the kinds |
| Effect strength and bloom | How far "over the top" goes; bloom level | Base rule: spectacle scales with rarity or step size and bloom stays low. The exact level is a style choice |
| Sound family | Instruments, materials, voice | One family, from the Creator Store, matching the place |

## World (record in STYLE_BIBLE.md and the kit spec; stage 6)
| Decision | Options | How to choose |
|---|---|---|
| Layout | Lane or course; hub with zones; open map; plots; rooms | The format and the camera |
| Clear spaces | Width of paths or lanes, height clear above them | Measured from the player's path in the grey box, not copied |
| Triangle and draw-call budget per view | A number per view, plus the phone drop order | Measure on a phone-mode run (`WORLD_KIT.md` section 6); start from the engine facts there |
| Streaming distances | How far ahead and behind art shows | Measured in the real camera |

## Money (record in the brief's money line and the game's config; designed with the first UI pass)
| Decision | Options | How to choose |
|---|---|---|
| Offer list | Speed, luck, auto, space, protection, revive, server events | From this loop's real limits (`docs/process/MONETIZATION.md` "Find this game's offers") |
| Prices | Robux per item | Prices seen in this format's live games, written with the evidence |
| Featured offer | Usually a server-wide item | What the whole server enjoys in this loop |

## When a decision changes
Edit the line in the game's file, keep the reason, and add the new evidence. A decision changed by a user review is changed for that game only, unless the review says otherwise.
