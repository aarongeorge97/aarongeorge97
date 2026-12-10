"""Rewrite the 'Now' block of README.md from live GitHub data. Stdlib only.

Runs daily in GitHub Actions. Shows the latest releases and the most recently
pushed public repos, so the profile never claims something stale.
"""
import json, os, re, sys, urllib.request
from datetime import datetime, timezone

USER = os.environ.get("GH_USER", "aarongeorge97")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
START, END = "<!-- NOW:START -->", "<!-- NOW:END -->"
SKIP = {USER, f"{USER}.github.io"}

def api(path):
    req = urllib.request.Request(f"https://api.github.com{path}", headers={
        "Accept": "application/vnd.github+json", "User-Agent": "profile-now",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)

def ago(iso, now):
    d = (now - datetime.fromisoformat(iso.replace("Z", "+00:00"))).days
    return "today" if d == 0 else "yesterday" if d == 1 else f"{d} days ago"

def build(repos, releases, now):
    pushed = sorted((r for r in repos if not r["fork"] and not r["private"] and r["name"] not in SKIP),
                    key=lambda r: r["pushed_at"], reverse=True)[:5]
    lines = ["| Latest releases | Latest changes |", "|---|---|"]
    rel = sorted(releases, key=lambda x: x[1]["published_at"], reverse=True)[:5]
    for i in range(max(len(rel), len(pushed))):
        a = f"[{rel[i][0]} {rel[i][1]['tag_name']}]({rel[i][1]['html_url']}) · {ago(rel[i][1]['published_at'], now)}" if i < len(rel) else ""
        b = ""
        if i < len(pushed):
            msg = pushed[i].get("_msg", "")
            msg = (msg[:57] + "…") if len(msg) > 58 else msg
            b = f"**[{pushed[i]['name']}]({pushed[i]['html_url']})** {msg} · {ago(pushed[i]['pushed_at'], now)}"
        lines.append(f"| {a} | {b} |")
    lines.append(f"\n<sub>Updated {now:%b %d, %Y} by a scheduled GitHub Action reading the GitHub API ([script](scripts/now.py)).</sub>")
    return "\n".join(lines)

def main(readme="README.md"):
    now = datetime.now(timezone.utc)
    repos = api(f"/users/{USER}/repos?per_page=100&type=owner")
    releases = []
    for r in repos:
        if r["private"] or r["fork"] or r["name"] in SKIP:
            continue
        try:
            for x in api(f"/repos/{USER}/{r['name']}/releases?per_page=3"):
                if not x["draft"]:
                    releases.append((r["name"], x))
        except Exception as e:  # one repo failing must not blank the section
            print(f"skip {r['name']}: {e}", file=sys.stderr)
    for r in sorted((r for r in repos if not r["fork"] and not r["private"] and r["name"] not in SKIP), key=lambda r: r["pushed_at"], reverse=True)[:5]:
        try:
            c = api(f"/repos/{USER}/{r['name']}/commits?per_page=1")[0]["commit"]["message"].split("\n")[0]
            r["_msg"] = c.replace("|", "/").replace("[", "(").replace("]", ")")
        except Exception as e:
            print(f"no commit for {r['name']}: {e}", file=sys.stderr)
    text = open(readme, encoding="utf-8").read()
    if START not in text or END not in text:
        sys.exit("markers missing")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: f"{START}\n{build(repos, releases, now)}\n{END}", text, flags=re.S)
    if new != text:
        open(readme, "w", encoding="utf-8").write(new)
        print("README updated")
    else:
        print("no change")

if __name__ == "__main__":
    main(*sys.argv[1:])
