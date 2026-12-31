"""Draw the images for the profile README from live GitHub data.

    python scripts/build.py              # writes assets/**/*.svg

scenes.py holds the animated and data-driven images, art.py the static ones.
The bounty is contributions in the last 12 months x 10,000 berries. Uses
GITHUB_TOKEN when set, otherwise the public API and contributions page.
"""

import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

import art
import scenes

USER = "Vishal-46"
BERRIES_PER_CONTRIBUTION = 10_000
OUT = Path(__file__).resolve().parent.parent / "assets"
API = "https://api.github.com"


def get(url, data=None):
    headers = {"User-Agent": "profile-readme"}
    if os.environ.get("GITHUB_TOKEN") and url.startswith(API):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    req = urllib.request.Request(url, json.dumps(data).encode() if data else None, headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode()
    return json.loads(body) if url.startswith(API) else body


def fetch_calendar():
    """[(date, contributions)] for the last year, oldest first."""
    if os.environ.get("GITHUB_TOKEN"):
        query = """query($u:String!){user(login:$u){contributionsCollection{
                   contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
        res = get(f"{API}/graphql", {"query": query, "variables": {"u": USER}})
        weeks = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
        cal = [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    else:
        html = get(f"https://github.com/users/{USER}/contributions")
        dates = {i: d for d, i in re.findall(r'data-date="([\d-]+)" id="(contribution-day-component-[\d-]+)"', html)}
        cal = []
        for i, label in re.findall(r'for="(contribution-day-component-[\d-]+)"[^>]*>([^<]*)', html):
            m = re.match(r"([\d,]+) contribution", label)
            cal.append((dates[i], int(m.group(1).replace(",", "")) if m else 0))
    if not cal:  # fail loudly rather than publish made-up numbers
        raise RuntimeError("no contribution data found")
    return sorted((dt.date.fromisoformat(d), c) for d, c in cal)


def fetch_commits(repos):
    commits = []
    for r in [r for r in repos if r["name"] != USER][:6]:
        try:
            for c in get(f"{API}/repos/{USER}/{r['name']}/commits?per_page=5&author={USER}"):
                msg = c["commit"]["message"].splitlines()[0]
                if not msg.lower().startswith("merge"):
                    commits.append((c["commit"]["author"]["date"], r["name"], msg))
        except OSError as e:  # an empty repo answers 409
            print(f"skipped {r['name']}: {e}", file=sys.stderr)
    return sorted(commits, reverse=True)


def main():
    cal = fetch_calendar()
    repos = [r for r in get(f"{API}/users/{USER}/repos?per_page=100&sort=pushed") if not r["fork"]]
    followers = get(f"{API}/users/{USER}")["followers"]
    commits = fetch_commits(repos)
    total = sum(c for _, c in cal)

    art.build(OUT)
    for name, image in (
        ("hero", scenes.hero()),
        ("wanted", scenes.wanted(total * BERRIES_PER_CONTRIBUTION)),
        ("stats", scenes.stats(cal, repos, followers)),
        ("unicode", scenes.unicode_lab()),
        ("log", scenes.captains_log(commits)),
    ):
        (OUT / f"{name}.svg").write_text(image, encoding="utf-8")
    print(f"{total} contributions, {len(repos)} repos, {len(commits)} commits read")


if __name__ == "__main__":
    main()
