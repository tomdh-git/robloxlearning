"""Update the public status file that the phone widget reads, and push it.

  python tools/status/publish_status.py roly-poly now="Animating the walk" lastDone="Bug is in the game"
  python tools/status/publish_status.py roly-poly state=waiting needsYou="Open Studio|Approve the card"
  python tools/status/publish_status.py            (push again with a new time)
  add --dry to only check and print

Only the gist is written (one file, status.json), over the git key of this computer.
This repo's branches, index and working tree are never touched. The gist id is in
games/status_gist.txt (not in git, because this repo is public). ANYONE WITH THE LINK
CAN READ THE GIST: no account names, ids, e-mails, file paths or secrets.
"""
import json, os, re, subprocess, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "status.json")
GIST_ID = os.path.join(HERE, "..", "..", "games", "status_gist.txt")
KEY = "~/.ssh/id_ed25519_tomdh_pro"
# gist.github.com uses github.com's host keys, so check against the one already trusted
SSH = f"ssh -o BatchMode=yes -o HostKeyAlias=github.com -o IdentitiesOnly=yes -i {KEY}"
STATES = {"building", "reviewing", "waiting", "paused", "done"}
LIMIT = {"name": 30, "stageName": 24, "now": 60, "next": 60, "lastDone": 60}
NUMBERS = {"stage", "stages", "score", "scoreGoal"}
PRIVATE = [r"@", r"[A-Za-z]:[\\/]", r"\b\d{7,}\b", r"(?i)token|password|secret|api.?key"]


def git(*args, data=None, env=None):
    # bytes, not text mode: Windows would turn \n into \r\n and spoil the file name
    r = subprocess.run(["git", *args], input=None if data is None else data.encode("utf-8"),
                       capture_output=True, cwd=HERE, env=env)
    if r.returncode:
        sys.exit(f"git {args[0]} failed: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout.decode("utf-8").strip()


args = [a for a in sys.argv[1:] if a != "--dry"]
status = json.load(open(FILE, encoding="utf-8"))
if args:
    game = next((g for g in status["games"] if g["id"] == args[0]), None)
    if game is None:
        sys.exit("unknown game; known: " + ", ".join(g["id"] for g in status["games"]))
    for pair in args[1:]:
        key, sep, value = pair.partition("=")
        if not sep or key not in game or key == "id":
            sys.exit(f"unknown field '{key}'; known: " + ", ".join(game))
        if key in NUMBERS:
            game[key] = int(value) if value else None
        elif key == "needsYou":
            game[key] = [v.strip() for v in value.split("|") if v.strip()]
        else:
            game[key] = value

for g in status["games"]:
    if g["state"] not in STATES:
        sys.exit(f"state must be one of {sorted(STATES)}")
    for key, most in LIMIT.items():
        if len(g[key]) > most:
            sys.exit(f"{g['id']}.{key} is {len(g[key])} characters, at most {most}")
    if any(len(v) > 60 for v in g["needsYou"]):
        sys.exit("each needsYou item: at most 60 characters")
    for text in [g["name"], g["stageName"], g["now"], g["next"], g["lastDone"], *g["needsYou"]]:
        for pattern in PRIVATE:
            if re.search(pattern, text):
                sys.exit(f"looks private, not sent: {text!r}")

status["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
text = json.dumps(status, indent=2, ensure_ascii=False) + "\n"
if "--dry" in sys.argv:
    print(text)
    sys.exit("checked only, nothing sent")

try:
    gist = open(GIST_ID, encoding="utf-8").read().strip()
except FileNotFoundError:
    sys.exit("no gist yet: put its id in games/status_gist.txt")
if not re.fullmatch(r"[0-9a-f]{20,40}", gist):
    sys.exit("games/status_gist.txt must hold only the gist id")
REMOTE = f"git@gist.github.com:{gist}.git"
os.environ["GIT_SSH_COMMAND"] = SSH

blob = git("hash-object", "-w", "--stdin", data=text)
tree = git("mktree", data=f"100644 blob {blob}\tstatus.json\n")
head = re.search(r"ref: (\S+)\tHEAD\n(\w+)\tHEAD", git("ls-remote", "--symref", REMOTE, "HEAD"))
if not head:
    sys.exit("could not read the gist")
REF, old = head.groups()
git("fetch", "--quiet", "--no-write-fetch-head", REMOTE, REF)
env = dict(os.environ)
for who in ("AUTHOR", "COMMITTER"):
    env[f"GIT_{who}_NAME"] = "tomdh-git"
    env[f"GIT_{who}_EMAIL"] = "tomdh-git@users.noreply.github.com"
message = "Status update\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
commit = git("commit-tree", tree, "-p", old, data=message, env=env)
git("push", "--quiet", REMOTE, f"{commit}:{REF}")
with open(FILE, "w", encoding="utf-8", newline="\n") as f:
    f.write(text)
print("sent", status["updated"])
