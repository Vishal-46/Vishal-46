"""Draw the images for the profile README. Static ones live in art.py.

The bounty is real: contributions in the last 12 months x 10,000 berries.

    python scripts/build.py              # writes assets/**/*.svg

With GITHUB_TOKEN set the count comes from the GitHub API, otherwise from
the public contributions page.
"""

import json
import os
import re
import urllib.request
from pathlib import Path

import art

USER = "Vishal-46"
BERRIES_PER_CONTRIBUTION = 10_000
OUT = Path(__file__).resolve().parent.parent / "assets" / "wanted.svg"


def fetch_contributions():
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        query = """query($u:String!){user(login:$u){contributionsCollection{
                   contributionCalendar{totalContributions}}}}"""
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": query, "variables": {"u": USER}}).encode(),
            headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-readme"},
        )
        with urllib.request.urlopen(req, timeout=30) as r:
            user = json.load(r)["data"]["user"]
        return user["contributionsCollection"]["contributionCalendar"]["totalContributions"]

    req = urllib.request.Request(
        f"https://github.com/users/{USER}/contributions",
        headers={"User-Agent": "profile-readme"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode()
    m = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
    if not m:  # fail loudly rather than publish a made-up bounty
        raise RuntimeError("contribution total not found on the public page")
    return int(m.group(1).replace(",", ""))


def poster(bounty):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 320" role="img" aria-labelledby="t">
<title id="t">Wanted poster: Vishal N, dead or debugging, bounty {bounty:,} berries</title>
<defs><clipPath id="photo"><rect x="36" y="36" width="292" height="248"/></clipPath></defs>
<rect width="840" height="320" rx="4" fill="#efe1c3"/>
<rect x="14" y="14" width="812" height="292" fill="none" stroke="#4a3322" stroke-width="2"/>
<g clip-path="url(#photo)">
  <rect x="36" y="36" width="292" height="248" fill="#bcd9dc"/>
  <circle cx="272" cy="92" r="22" fill="#f8efd8"/>
  <rect x="36" y="196" width="292" height="88" fill="#3f7f8c"/>
  <path d="M52 214h44M118 228h26M256 212h50M286 232h30M44 246h30" stroke="#8fbcc0" stroke-width="3" stroke-linecap="round"/>
  <path d="M96 290c2-46 30-66 86-66s84 20 86 66z" fill="#33291f"/>
  <path d="M166 200h32v32q-16 10-32 0z" fill="#c98f66"/>
  <path d="M142 150h80v32q-4 32-40 34q-36-2-40-34z" fill="#1f1914"/>
  <ellipse cx="182" cy="154" rx="86" ry="17" fill="#dba63f"/>
  <path d="M132 152c0-46 18-66 50-66s50 20 50 66q-50 14-100 0z" fill="#ebbd58"/>
  <path d="M131 154q1-14 3-22q48 12 96 0q2 8 3 22q-51 14-102 0z" fill="#b5382c"/>
</g>
<rect x="36" y="36" width="292" height="248" fill="none" stroke="#4a3322" stroke-width="3"/>
<g fill="#4a3322" text-anchor="middle" font-family="Georgia, 'Times New Roman', 'Liberation Serif', serif" font-weight="700">
  <text x="578" y="104" font-size="92" textLength="420" lengthAdjust="spacingAndGlyphs">WANTED</text>
  <text x="578" y="142" font-size="20" textLength="250">DEAD OR DEBUGGING</text>
  <text x="578" y="208" font-size="50" textLength="270">VISHAL N</text>
  <path d="M368 230h420" stroke="#4a3322" stroke-width="2"/>
  <text x="578" y="272" font-size="32">{bounty:,} berries</text>
</g>
</svg>
"""


def main():
    count = fetch_contributions()
    art.build(OUT.parent)
    OUT.write_text(poster(count * BERRIES_PER_CONTRIBUTION), encoding="utf-8")
    print(f"{count} contributions, images written")


if __name__ == "__main__":
    main()
