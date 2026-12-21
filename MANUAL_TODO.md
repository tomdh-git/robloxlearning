# Manual to-do: things only the user can do

Claude keeps this list current. Tick items off, or tell Claude when they're done.

## Roly Poly rebuild (2026-12-17), place 129400158681850
- [x] **Upload account:** models go up from the account Studio is signed in with (the user is an admin of the game).
- [x] **Upload folder** for `games\roly-poly`: in place, uploads work.
- [ ] **Later, at the first private publish:** look at the bug in a real server once. The models belong to a different account than the place; if the bug is missing or grey there, the game has to be added under the assets' Permissions (Creator Dashboard).
- [x] **Input setting.** Select Workspace in the Explorer, then in Properties set `PlayerScriptsUseInputActionSystem` to **Enabled**. Scripts can't change it.
- [x] **Studio API access** for this place: Game Settings → Security → "Enable Studio Access to API Services", so saving works in playtests.
- [x] **Blender:** Claude opens it itself now (`tools/start_blender_mcp.ps1`).
- [x] **Status gist for the phone widget:** made 2026-12-20, updates go out by themselves.
- [ ] **Leave Studio open and not minimised** while agents build. Don't play in the same Studio window while a build runs.
- [ ] Paid items, maturity questionnaire and RTBF key: Claude will list the exact items once the design is final. Don't create any yet.

## Workspace move (2026-12-14)
- [ ] **Delete the old empty folder.** Close Notepad, which has the old `roblox games\.gitignore` open. Restart the Claude app, then delete `C:\Users\Atomi\Desktop\roblox games`, which is now empty. Reboot if it's still locked.
- [x] **Studio upload folder.** In Roblox Studio, open the Assistant panel → "…" → Settings → MCP Permissions → Open Cloud upload directories. Add `C:\Users\Atomi\Desktop\tomdh-git\roblox-games\games\snowball-for-yetis`, and remove the two old `Desktop\roblox games\...` entries. Until this is done, model uploads are refused.
- [x] **Push.** Push when ready with `git push -u origin main`. The identity and remote are already set to tomdh-git.

## Studio settings
- [x] **Optional: Studio API access.** Turn on Game Settings → Security → "Enable Studio Access to API Services", so saves, the daily gift and the "rarest catch ever" board work in Studio playtests. Right now Studio shows a "Couldn't load your save" toast.

## Creator Hub (optional, a 1-minute legal-hygiene step)
- [x] **Automatic deletion of saved player data.** If a player asks Roblox to delete their data (a "right to be forgotten" request), Roblox can wipe that player's saved data automatically, but only once you register the key pattern the game uses. Steps: go to create.roblox.com → your experience → **Data Stores Manager** → **RTBF Deletion**, and add the template `User_{UserId}` (scope: global). If you don't see RTBF Deletion, the beta isn't on your account yet; skip this.

## Paid items for the Ride mode (2026-12-15)
**Wait before creating these.** The game is being simplified and the list may still change (Long Throw has been removed). Claude will say when it is final.

Nothing is for sale until this is done. Real players see no buy buttons.
- [ ] **Create the items** at create.roblox.com > your experience > Monetization. Prices are proposals.
  - Passes: x2 Cash 149, Extra Pen 49. Leave free trials off at first.
  - Developer products: Lucky Snowball 15, Tough Snowball 19, Blizzard 99, Summon the Yeti 79, Golden Visitor 129.
  - Three more developer products, for "buy the next upgrade now": Upgrade Small 19, Upgrade Medium 39, Upgrade Large 79 (`up1`, `up2`, `up3`).
- [ ] **Send Claude the 10 ids**, or put them in `ReplicatedStorage.LoopProto.RideShopConfig`.
- [ ] **Update the maturity questionnaire:** declare paid random items, because luck boosts count as such.
- [ ] **Test > Player Emulator:** check a region that restricts paid random items. Lucky Snowball, Blizzard and Summon the Yeti must be gone.
- [ ] **Automatic deletion of saved player data:** if you use RTBF Deletion, also add the key template `p{UserId}` for the data store `RideShop_v1`.

## At the end, after Claude's review passes
- [ ] **Approve the Roblox Studio card** in the Claude app on the computer, so Claude can publish privately. Or press Alt+P in Studio yourself. Nothing is needed before then.
- [ ] Optional: play it on your phone (Roblox app > your profile > Creations), with sound on. No agent can judge a real phone or hear the audio.

## Claude will do
- **Publish privately** for phone testing, after the next review. Claude never makes the game public.
- ~~Lighting Technology setting~~: no longer needed. Roblox deprecated it, and scripts now set its replacement.
- [ ] **Roly Poly, before release:** create the 6 game passes and 7 developer products listed in `games/roly-poly/plans/SCREENS_AND_SHOP_PLAN.md` section 7 (Creator Dashboard → Monetization), send me the ids, and in the experience questionnaire declare paid random items (Lucky Dew, x10 Rolls).
- [ ] **Roly Poly sounds:** play once in Studio with sound on and say which cues sound wrong (eat pop, bite, hit, molt shimmer/crack/stinger, rarity tick/chime/arpeggio/stinger, death, UI taps, the four area ambiences, rain). Nobody else can listen; ids are in `games/roly-poly/BUILD_LOG.md`.
