# Manual to-do: things only the user can do

Claude keeps this list current. Tick items off, or tell Claude when they're done.

## Workspace move (2026-12-14)
- [ ] **Delete the old empty folder.** Close Notepad, which has the old `roblox games\.gitignore` open. Restart the Claude app, then delete `C:\Users\Atomi\Desktop\roblox games`, which is now empty. Reboot if it's still locked.
- [x] **Studio upload folder.** In Roblox Studio, open the Assistant panel → "…" → Settings → MCP Permissions → Open Cloud upload directories. Add `C:\Users\Atomi\Desktop\tomdh-git\roblox-games\games\snowball-for-yetis`, and remove the two old `Desktop\roblox games\...` entries. Until this is done, model uploads are refused.
- [ ] **Decide on git tracking.** `.gitignore` excludes `games/`, the whole game (about 180 MB; no single file is over 50 MB, so GitHub accepts it). Tell Claude whether to include it.
- [x] **Push.** Push when ready with `git push -u origin main`. The identity and remote are already set to tomdh-git.

## Studio settings
- [x] **Optional: Studio API access.** Turn on Game Settings → Security → "Enable Studio Access to API Services", so saves, the daily gift and the "rarest catch ever" board work in Studio playtests. Right now Studio shows a "Couldn't load your save" toast.

## Creator Hub (optional, a 1-minute legal-hygiene step)
- [x] **Automatic deletion of saved player data.** If a player asks Roblox to delete their data (a "right to be forgotten" request), Roblox can wipe that player's saved data automatically, but only once you register the key pattern the game uses. Steps: go to create.roblox.com → your experience → **Data Stores Manager** → **RTBF Deletion**, and add the template `User_{UserId}` (scope: global). If you don't see RTBF Deletion, the beta isn't on your account yet; skip this.

## Paid items for the Ride mode (2026-12-15)
Nothing is for sale until this is done. Real players see no buy buttons.
- [ ] **Create the items** at create.roblox.com > your experience > Monetization. Prices are proposals.
  - Passes: x2 Cash 149, Extra Pen 49. Leave free trials off at first.
  - Developer products: Lucky Snowball 15, Tough Snowball 19, Long Throw 15, Blizzard 99, Summon the Yeti 79, Golden Visitor 129.
  - Three more developer products, for "buy the next upgrade now": Upgrade Small 19, Upgrade Medium 39, Upgrade Large 79 (`up1`, `up2`, `up3`).
- [ ] **Send Claude the 11 ids**, or put them in `ReplicatedStorage.LoopProto.RideShopConfig`.
- [ ] **Update the maturity questionnaire:** declare paid random items, because luck boosts count as such.
- [ ] **Test > Player Emulator:** check a region that restricts paid random items. Lucky Snowball, Long Throw, Blizzard and Summon the Yeti must be gone.
- [ ] **Automatic deletion of saved player data:** if you use RTBF Deletion, also add the key template `p{UserId}` for the data store `RideShop_v1`.

## At the end, after Claude's review passes
- [ ] **Approve the Roblox Studio card** in the Claude app on the computer, so Claude can publish privately. Or press Alt+P in Studio yourself. Nothing is needed before then.
- [ ] Optional: play it on your phone (Roblox app > your profile > Creations), with sound on. No agent can judge a real phone or hear the audio.

## Claude will do
- **Publish privately** for phone testing, after the next review. Claude never makes the game public.
- ~~Lighting Technology setting~~: no longer needed. Roblox deprecated it, and scripts now set its replacement.
