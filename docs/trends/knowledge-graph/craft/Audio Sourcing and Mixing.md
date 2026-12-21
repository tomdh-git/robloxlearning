---
type: craft
evergreen: true
tags: [craft, audio, evergreen]
---
# Audio Sourcing and Mixing

> **In one line:** Pick sounds from the free Creator Store library, never make your own; keep music quiet under loud, layered SFX; and build "rising" reveal jingles from one pitched sample.

## Where Roblox devs get sound
Practitioners do not record or synthesize their own sounds. They search the **Creator Store** (Studio: Toolbox → Creator Store → Audio, or creator-store.roblox.com). Everything there that is public is free to use in your experience.

The two uploaders worth searching first are Roblox-licensed libraries:
| Uploader | What it is | How to read a listing |
|---|---|---|
| **ProSoundEffects** | Large licensed SFX library | Names are descriptive and searchable, and the listing shows duration and category (impact, whoosh, UI, foley…) |
| **APMOfficial** | Licensed production music | The description gives genre, source library, album and duration |

### Search tips
- **Search by material + action**, not by feeling: "gravel impact", "glass tinks", "wood thud", "coin pickup", "magic shimmer", "whoosh short".
- **Filter by duration.** UI and hit sounds should be under 1 s. Music beds over 60 s so the loop point is not obvious.
- **Prefer listings with a real description** (uploader, category, duration). Random uploads with no description are risky: some are blocked or moderated, some are silent. On 2026-12-14 we inserted one that reported **0.0 s length**.
- **Always preload and check `TimeLength`.** A sound with `TimeLength == 0` after loading is broken; replace it.
- **Keep a credit list.** One line per asset: name, asset id, uploader, where it is used. It makes swaps, audits and credits easy.

## Mixing rules (measured, not guessed)
Measured on 2026-12-14 with WASAPI loopback capture and `docs/trends/tools/audio_probe.py` (onset, peak dBFS, pitch, attack time).

**[[Throw an Egg Into Space]]: the "polished sim" mix**
- **Music bed ≈ −18 dBFS.** Gameplay SFX peaked **−4 to −7 dBFS**, about **11–14 dB above the music**. Music is wallpaper; actions are loud.
- **Impact/landing = two layers at once:** a low thud (60–140 Hz, attack ≤ 40 ms) for weight, plus a bright sparkle (2.5–3 kHz) for "reward". The thud says *it happened*; the sparkle says *it was good*.
- **Reveal = a rising pitched sequence:** C#4 → D4 → D#4 → F4 → G4 → B4 → D#5 over ≈ 1.4 s, each note a little longer than the last, then the payoff, then a ~10 s sustained shimmer/pad under the result card. The rising pitch is pure anticipation ([[Reward Prediction Error]]).
- **Pet placement = a single chime** (about D4). Small actions get small sounds.

**[[Snipe For Animals]]: the "music-forward" mix**
- Loud, driving music (bass line around 130 BPM) peaking −4 to −9 dBFS. The music dominated the mix and set the energy, while SFX competed with it.
- Works for a hype shooter, but reveals land less clearly. For reward-heavy games, the Throw an Egg balance is the safer default.

### Rules to apply
1. Music bed 10–15 dB under gameplay SFX. In practice: music `Volume` ≈ 0.2–0.3, SFX 0.6–1.0, then check by ear.
2. Layer important hits: one low "weight" sound + one high "sparkle" sound, started on the same frame.
3. Short attack on anything triggered by a tap (≤ 40 ms), or it feels laggy.
4. **Pitch up for rarer outcomes** and use a rising sequence before payoffs ([[Juice and Sensory Feedback]]).
5. **Vary pitch ±5 %** on repeated sounds (pickups, clicks, coins) so they don't "machine-gun".
6. **Duck the music** (drop it 6–10 dB over ~0.2 s) during reveals, and bring it back over ~1 s after.
7. Separate volume groups for Music and SFX so you can tune them, and offer players a music toggle.

## How to build it in Roblox
### Which audio system
- Roblox's **current recommended system is the Audio API**: `AudioPlayer` (plays an asset), `AudioEmitter` / `AudioListener` (3D placement and hearing), `AudioDeviceOutput` (your speakers), connected by `Wire` instances; buses and effects (`AudioFader`, `AudioCompressor`, `AudioEqualizer`…) go in between. It replaces `Sound`, `SoundGroup` and `SoundEffect` for new work. Check `get_best_practices` in the Roblox Studio MCP before building, since this API is newer than most training data.
- **Simple 2D UI sounds can still use `Sound`** (parented to `SoundService` or a ScreenGui) with `SoundGroup`s for Music and SFX. That remains fine for clicks and chimes.

### A rising arpeggio from ONE sample
Take one clean pitched sample (e.g. a ProSoundEffects "Tuning Fork, pitched at A") and repitch it. With `Sound`/`AudioPlayer`, `PlaybackSpeed = 2^(semitones/12)` shifts pitch (and shortens/lengthens it).

Relative to A4, the observed reveal is −8, −7, −6, −4, −2, +2, +6 semitones → speeds 0.630, 0.667, 0.707, 0.794, 0.891, 1.122, 1.414.
```lua
local steps = {-8, -7, -6, -4, -2, 2, 6}           -- C#4 → D#5 from an A sample
local gaps  = {0.12, 0.14, 0.16, 0.18, 0.22, 0.26}  -- lengthening, ≈1.4 s total with last note
for i, semi in steps do
	local s = template:Clone()
	s.PlaybackSpeed = 2 ^ (semi / 12)
	s.Parent = SoundService
	s:Play()
	s.Ended:Once(function() s:Destroy() end)
	if gaps[i] then task.wait(gaps[i]) end
end
```

### Small helpers
- **Preload + validate:** `ContentProvider:PreloadAsync({sound})`, then if `sound.TimeLength == 0` warn and fall back to another asset.
- **Pitch variety:** `s.PlaybackSpeed = 1 + (math.random() - 0.5) * 0.1`.
- **Ducking with `Sound`:** tween the Music SoundGroup `Volume` down and back. With the Audio API, put an `AudioFader` on the music bus and tween its `Volume`, or use an `AudioCompressor` side-chained from the SFX bus.

## Pitfalls
- Using an unknown upload in a key moment without checking it plays (silent reveals look broken).
- Music as loud as SFX: rewards get lost.
- The same unvaried pickup sound 500 times a session.

## Choosing sounds that feel premium (field notes 2026-12-14)
These notes come from one audio pass (2026-12-14). About 100 Creator Store candidates were preloaded, and 90 of them were measured with an `AudioAnalyzer`. Examples name the kind of recording, not the theme.

**Search terms that worked**
- *ProSoundEffects:* material + action phrases. "<material> impact" found sets of big hits and short hard smacks; "<material> crackle" found large crackle and liquid-nitrogen freeze recordings. "glass tink", "whoosh" (Wood Whoosh Quick Swings), "rising whoosh", "power up rise" (Synth Power Up Wind Ups), "chime" (Magic Glows Soft Clusters of Chiming Hits) and "paper bag rips" also worked. The PSE listing text is a keyword list, so copy words from one good hit into the next search.
- *APMOfficial:* search an **album name**, not a mood. "Game Show Toolkit" gave Correct and Wrong Answer, Organ Fanfare, Lock-In and Rising Bumper. "Fun Effect" (album PRE-SCHOOL KIDS) gave cartoon dings, rising bubbles and spells. A seasonal or theme word plus "sting" turned up whole APM albums of themed stings: once one hit is found, search its album. "harp glissando" and "Short Fanfare" also returned hits.
- *Roblox's own UI kit:* search `Roblox_UI`. It returned Bright_Click, Small_Click, Cute_Pop, Delete, Paper_Swipe, Whoosh_01 to 04, Tonal_Stinger and loop beds. These are clean, game-ready and come from a reliable uploader.
- *Music:* a theme word with `audioMinDuration = 60` returned mostly APM tracks plus DistrokidOfficial tracks. DistrokidOfficial is also licensed and worth a look, including long ambient beds (a 147 s wind bed looped cleanly at a steady −21 dB).
- **Searches that returned nothing useful:** "wrong answer game show", "magic reveal swell", "game coin pickup". Abstract or feeling words return noise. Also, no licensed arcade "coin" sound exists: PSE coins are real coins on concrete. The popular community "Coin Collect 2" says in its own description that it was taken from another game.

**What made a candidate feel cheap versus premium**
- **Attack timing beats timbre.** The old whoosh was a 2.2 s "pass-by" whose loudest point came 1.2 s after the tap. The old fanfare peaked 1.9 s in. Both feel laggy however nice they sound. For anything triggered by a tap, the peak should land within about 150 ms; check `atk` before you judge by name.
- **Literal beats generic.** PSE often has a recording of the exact action (an object hitting a coat, not just "hit"). A named, specific recording reads as polish, while a generic "hit" reads as stock.
- **Read APM descriptions for mood.** The previous event sting was described as a "cunning sting with sly organ melodies", which is the wrong emotion for an event start. The descriptions are accurate, so read them.
- **Length of a music bed matters as much as its style.** A 55 s loop repeats 22 times in 20 minutes. Rotate 3 or 4 tracks of over 100 s each, and prefer tracks with an even level from start to end. A good bed measured −14.8, −15.5 and −15.6 dB RMS at start, middle and end; a rejected one swung from −18.6 to −11.9 dB, which is too dynamic for wallpaper.
- **Check the tail before looping.** Several APM tracks end with about 4 s of fade or silence. Either advance the playlist at `TimeLength − 4` or pick a track whose end is still loud.
- **Stings are 4 to 7 s.** No APM fanfare was 3 s or shorter. To get a reveal that lands within 3 s, pick one with a fast attack and tween its Volume to 0 at about 2.6 to 3 s.

**Picking method (one sheet per game)**
1. List the slots first (hero hit, reward, purchase, UI click, error, garnish, music bed) and give each a loudness tier.
2. For each slot keep **a pick and two backups**, with asset id, uploader, length, attack, maxRMS and Volume. A table ready to paste into the game's sound config (`Slot = { id = ..., vol = ... }`) stops builders retyping.
3. Preload every id (`ContentProvider:PreloadAsync`) and keep only those with `IsLoaded` and `TimeLength > 0`.
4. Read the description: an upload that says it was **taken from another game** is a takedown risk; never use it as a pick.
5. Analyzer numbers are not ears. Give the hero slots a two-minute listen in Studio before shipping, at the moment they play.
6. Keep a credits line per library (ProSoundEffects, APMOfficial, Roblox, DistrokidOfficial) plus every community uploader used.

**Loudness differences between uploads, and how to even them out with Volume**
- Uploads differ by **more than 30 dB.** Measured at Volume 1 (loudest short-term RMS): a PSE liquid-nitrogen freeze was −4.8 dB with a 0 dBFS peak, a PSE hard smack −7.4, Glass Tinks 3 −28.7, Magic Glows −34 to −39. APM stings were all hot, around −9 to −13. Roblox UI sounds were consistent, with peaks near −6 dBFS. Using one default Volume for every sound makes some ear-splitting and others inaudible.
- **Method.** Measure each asset once, then set `Volume = 10^((target − maxRMS)/20)` and cap it so that `peak + 20·log10(Volume) ≤ −1 dBFS`. Targets: hero hits and fanfares −10 dB; gameplay −12 to −13; UI −14 to −16; garnish (tinks, footsteps) −18 to −22; music bed around −28 dB average RMS. The result is quiet PSE uploads needing Volume 2 to 8, and hot ones like that freeze needing 0.4.
- **Measure without using the speakers** with the Audio API, which works in Edit mode: `AudioPlayer` → `Wire` → `AudioAnalyzer`, with no `AudioDeviceOutput`. Then read `PeakLevel` and `RmsLevel` every frame, and `GetSpectrum()` (512 bins) for brightness. Dozens of players can run in parallel, so about 50 assets take about 3 s. This beats loopback recording, which picks up anything else that is playing, such as another playtest.
- **Edit and Play data models.** While a playtest is running, only the Client and Server data models exist. Put temporary audit instances in the Client data model, where they disappear when the test stops. Anything made in Edit stays in the place and must be deleted by hand.

## Related
[[Craft Index]] · [[Juice and Sensory Feedback]] · [[UI Juice and Timing]] · [[VFX Recipes]] · [[Layered RNG Reveal]] · [[Reward Prediction Error]]
