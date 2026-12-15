"""Pull public Roblox data for a list of game names into a dated snapshot folder.

Usage (from the repo root):
    python -I docs/trends/tools/fetch_games.py <queries.txt> <snapshot_dir>

queries.txt   one game name per line (as seen on Charts / For You); lines starting with # are ignored
snapshot_dir  e.g. docs/trends/snapshots/2027-01-10  -> writes raw_api.json and games.csv there

Uses only unauthenticated public endpoints (no login, no cookies):
  search     https://apis.roblox.com/search-api/omni-search
  details    https://games.roblox.com/v1/games?universeIds=...
  gamepasses https://apis.roblox.com/game-passes/v1/universes/{id}/game-passes
Check every row afterwards: search returns the *top hit*, which is sometimes a different game
with a similar name (fix the query and re-run, or drop the row).
"""
import csv, json, os, sys, time, urllib.parse, urllib.request
from datetime import date

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 trend-research-script"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))

def main(qfile, outdir):
    queries = [l.strip() for l in open(qfile, encoding="utf-8") if l.strip() and not l.startswith("#")]
    os.makedirs(outdir, exist_ok=True)
    search = {}
    for q in queries:
        try:
            d = get("https://apis.roblox.com/search-api/omni-search?" + urllib.parse.urlencode(
                {"searchQuery": q, "sessionId": "trends", "pageType": "all"}))
            games = [c for g in d.get("searchResults", []) if g.get("contentGroupType") == "Game" for c in g["contents"]]
            if games:
                search[q] = {"top": games[0], "similar": [(g["name"], g["playerCount"]) for g in games[1:8]]}
        except Exception as e:
            search[q] = {"error": str(e)}
        time.sleep(0.4)

    ids = list(dict.fromkeys(v["top"]["universeId"] for v in search.values() if "top" in v))
    details = {}
    for i in range(0, len(ids), 40):
        for g in get("https://games.roblox.com/v1/games?universeIds=" + ",".join(map(str, ids[i:i + 40])))["data"]:
            details[g["id"]] = g
    passes = {}
    for uid in ids:
        try:
            p = get(f"https://apis.roblox.com/game-passes/v1/universes/{uid}/game-passes?passView=Full&pageSize=50")
            passes[uid] = [(x.get("name"), x.get("price")) for x in p.get("gamePasses", [])]
        except Exception as e:
            passes[uid] = []
        time.sleep(0.3)

    json.dump({"search": search, "details": {str(k): v for k, v in details.items()},
               "passes": {str(k): v for k, v in passes.items()}},
              open(os.path.join(outdir, "raw_api.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    ccu_col = f"ccu_{date.today().isoformat().replace('-', '_')}"
    rows = []
    for v in search.values():
        if "top" not in v: continue
        t = v["top"]; d = details.get(t["universeId"], {}); ps = [p for p in passes.get(t["universeId"], []) if p[1]]
        up, down = t.get("totalUpVotes", 0), t.get("totalDownVotes", 0)
        rows.append({
            "name": t["name"], "universe_id": t["universeId"], "place_id": t["rootPlaceId"],
            "creator": d.get("creator", {}).get("name", t.get("creatorName")), ccu_col: t.get("playerCount", 0),
            "like_pct": round(100 * up / (up + down)) if up + down else "", "votes": up + down,
            "visits": d.get("visits"), "favorites": d.get("favoritedCount"), "created": d.get("created"),
            "updated": d.get("updated"), "max_players": d.get("maxPlayers"),
            "genre": f"{d.get('genre_l1', '')}/{d.get('genre_l2', '')}", "n_gamepasses": len(ps),
            "min_pass_robux": min((p[1] for p in ps), default=""), "max_pass_robux": max((p[1] for p in ps), default=""),
            "gamepasses": "; ".join(f"{n} ({p})" for n, p in ps)})
    rows.sort(key=lambda r: -r[ccu_col])
    with open(os.path.join(outdir, "games.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print(f"wrote {len(rows)} games to {outdir}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
