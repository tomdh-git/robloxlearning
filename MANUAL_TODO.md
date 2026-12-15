# Manual to-do: things only the user can do

Claude keeps this list current. Tick items off, or tell Claude when they're done.

## Workspace move (2026-12-14)
- [ ] **Delete the old empty folder.** Close Notepad, which has the old `roblox games\.gitignore` open. Restart the Claude app, then delete `C:\Users\Atomi\Desktop\roblox games`, which is now empty. Reboot if it's still locked.
- [ ] **Studio upload folder.** In Roblox Studio, open the Assistant panel → "…" → Settings → MCP Permissions → Open Cloud upload directories. Add `C:\Users\Atomi\Desktop\tomdh-git\roblox-games\games\snowball-for-yetis`, and remove the two old `Desktop\roblox games\...` entries. Until this is done, model uploads are refused.
- [ ] **Decide on git tracking.** `.gitignore` excludes `games/`, the whole game (about 180 MB; no single file is over 50 MB, so GitHub accepts it). Tell Claude whether to include it.
- [ ] **Push.** Push when ready with `git push -u origin main`. The identity and remote are already set to tomdh-git.

## Studio settings
- [ ] **Lighting.** Set `Lighting.Technology` = **Future** (Explorer → Lighting → Properties). Scripts can't set it.
- [ ] **Optional: Studio API access.** Turn on Game Settings → Security → "Enable Studio Access to API Services", so saves, the daily gift and the "rarest catch ever" board work in Studio playtests. Right now Studio shows a "Couldn't load your save" toast.

## Creator Hub
- [ ] **Right-to-be-forgotten template.** In Data Stores Manager, add the RTBF template for the per-user `User_<id>` keys (rarest-catch store), so automatic data deletion works.

## Later, only when you decide
- [ ] **Publish.** Not yet, per your instruction. In Studio: Alt+P, then make it private or public as you want.
