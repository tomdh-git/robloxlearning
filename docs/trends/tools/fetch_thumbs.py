"""Save the public store thumbnails of live games as reference pictures.

Usage (repo root): python -I docs/trends/tools/fetch_thumbs.py <out_dir> <universeId>:<label> [...]
Unauthenticated public endpoint (thumbnails.roblox.com) only. Writes <label>_<n>.png and links.txt.
"""
import json, os, sys, urllib.request

H = {"User-Agent": "Mozilla/5.0 trend-research-script"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=25) as r:
        return r.read()


out = sys.argv[1]
os.makedirs(out, exist_ok=True)
labels = dict(a.split(":") for a in sys.argv[2:])
d = json.loads(get("https://thumbnails.roblox.com/v1/games/multiget/thumbnails?universeIds=" + ",".join(labels)
                   + "&countPerUniverse=5&defaults=true&size=768x432&format=Png&isCircular=false"))
with open(os.path.join(out, "links.txt"), "w", encoding="utf-8") as log:
    for g in d["data"]:
        for i, t in enumerate(g.get("thumbnails") or [], 1):
            url = t.get("imageUrl") or ""
            if t.get("state") != "Completed" or not url.startswith("https://tr.rbxcdn.com/"):
                continue
            data = get(url)
            if data[:8] != b"\x89PNG\r\n\x1a\n":
                continue
            name = f"{labels[str(g['universeId'])]}_{i}.png"
            open(os.path.join(out, name), "wb").write(data)
            log.write(f"{name} {url}\n")
            print(name, len(data))
