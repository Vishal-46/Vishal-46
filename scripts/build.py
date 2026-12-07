"""Build the pixel-art SVGs used by the profile README.

Pulls everything straight from the GitHub API (no third-party stat
services), so nothing on the profile can go down because someone else's
Vercel quota ran out.

    python scripts/build.py              # writes assets/*.svg
    GITHUB_TOKEN=... python scripts/build.py

Without a token it still works (60 requests/hour, contribution graph is
read from the public contributions page instead of GraphQL).
"""

import datetime as dt
import hashlib
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from font import text, text_width, wrap  # noqa: E402

USER = "Vishal-46"
TZ = dt.timezone(dt.timedelta(hours=5, minutes=30))  # IST
OUT = Path(__file__).resolve().parent.parent / "assets"

# Repos shown as cards, in order. `blurb` is used when the repo has no
# description on GitHub; edit freely.
FEATURED = [
    ("Pulse", "ETL pipeline that picks the right tool for each stage."),
    ("Dataset-analyser", "Python tool for profiling and summarising datasets."),
    ("spotipy-pipeline", "Spotify listening data, pulled with Spotipy and loaded downstream."),
    ("CNN", "Image classifier built as a convolutional neural network."),
    ("HEPZIBA", "JavaScript web app, with its API in hepziba-backend."),
    ("Vishal-Portfolio", "My portfolio site."),
]

# ---------------------------------------------------------------- palette
BG = "#0e1116"
PANEL = "#151a21"
LINE = "#2a313c"
INK = "#e8e2d4"
DIM = "#8a919c"
GREEN = "#7fd18b"
AMBER = "#e8b04a"
HEAT = ["#1c222b", "#1f4a2c", "#2c7a3f", "#4cae5b", "#86e08f"]

LANG_COLORS = {
    "Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6",
    "Java": "#b07219", "HTML": "#e34c26", "CSS": "#663399", "C#": "#178600",
    "R": "#198CE7", "Jupyter Notebook": "#DA5B0B", "Dockerfile": "#384d54",
    "Shell": "#89e051", "SQL": "#e38c00",
}
LANG_SHORT = {"Jupyter Notebook": "Jupyter", "JavaScript": "JS", "TypeScript": "TS"}

W = 840  # every SVG shares this width so they line up in the README


# ------------------------------------------------------------------ fetch
def _get(url, data=None):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "pixel-readme"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read().decode()
    return raw if url.startswith("https://github.com/") else json.loads(raw)


def fetch_calendar():
    """List of (date, count) for the last year, oldest first."""
    if os.environ.get("GITHUB_TOKEN"):
        q = """query($u:String!){user(login:$u){contributionsCollection{
               contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
        res = _get("https://api.github.com/graphql", {"query": q, "variables": {"u": USER}})
        weeks = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
        return [(dt.date.fromisoformat(d["date"]), d["contributionCount"])
                for w in weeks for d in w["contributionDays"]]
    html = _get(f"https://github.com/users/{USER}/contributions")
    dates = dict(re.findall(r'data-date="([\d-]+)" id="(contribution-day-component-[\d-]+)"', html))
    dates = {v: k for k, v in dates.items()}
    counts = {}
    for cid, label in re.findall(r'for="(contribution-day-component-[\d-]+)"[^>]*>([^<]*)', html):
        m = re.match(r"(\d+) contribution", label)
        counts[cid] = int(m.group(1)) if m else 0
    return sorted((dt.date.fromisoformat(d), counts.get(cid, 0)) for cid, d in dates.items())


def fetch_all():
    user = _get(f"https://api.github.com/users/{USER}")
    repos = _get(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed")
    own = [r for r in repos if not r["fork"]]

    commits = []
    for r in [r for r in own if r["name"] != USER][:4]:
        try:
            for c in _get(f"https://api.github.com/repos/{USER}/{r['name']}/commits?per_page=4&author={USER}"):
                msg = c["commit"]["message"].splitlines()[0]
                if msg.lower().startswith("merge"):
                    continue
                commits.append((c["commit"]["author"]["date"], r["name"], msg))
        except Exception as e:  # empty repo etc.
            print(f"skip commits for {r['name']}: {e}", file=sys.stderr)
    commits.sort(reverse=True)

    return {"user": user, "repos": own, "commits": commits[:6], "calendar": fetch_calendar()}


# ----------------------------------------------------------- svg helpers
def svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" shape-rendering="crispEdges" role="img" '
            f'aria-label="{title}"><title>{title}</title>{body}</svg>\n')


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}/>'


def frame(x, y, w, h, fill=PANEL, border=LINE, b=2):
    """Panel with a stepped pixel corner instead of a rounded one."""
    return (rect(x + b, y, w - 2 * b, h, border) + rect(x, y + b, w, h - 2 * b, border)
            + rect(x + b, y + b, w - 2 * b, h - 2 * b, fill)
            + rect(x + 2 * b, y + b, w - 4 * b, b, fill) + rect(x + 2 * b, y + h - 2 * b, w - 4 * b, b, fill))


def shade(hex_color, f):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if f < 1:
        r, g, b = (int(c * f) for c in (r, g, b))
    else:
        r, g, b = (int(c + (255 - c) * (f - 1)) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


def lang_color(lang):
    return LANG_COLORS.get(lang or "", "#8a919c")


# ------------------------------------------------------------- the room
def build_room(data, now):
    H = 340
    o = []
    o.append(rect(0, 0, W, H, "#1a202b"))
    for x in range(0, W, 40):  # wallpaper seams
        o.append(rect(x, 0, 4, 296, "#1d2430"))
    o.append(rect(0, 288, W, 8, "#12161d"))  # skirting
    # floor planks
    o.append(rect(0, 296, W, H - 296, "#3b2a1f"))
    for i, y in enumerate(range(296, H, 12)):
        o.append(rect(0, y, W, 4, "#33241a"))
        for x in range((i % 3) * 56, W, 168):
            o.append(rect(x, y + 4, 4, 8, "#2c1f16"))

    # window: sky follows the hour in Kanyakumari when the image was built
    day = 6 <= now.hour < 18
    wx, wy, ww, wh = 48, 44, 160, 124
    o.append(rect(wx - 8, wy - 8, ww + 16, wh + 16, "#5a4330"))
    o.append(rect(wx, wy, ww, wh, "#7cb6dc" if day else "#0f1a2e"))
    if day:
        o.append(rect(wx + 112, wy + 16, 24, 24, "#f5d76e"))
        for cx, cy in ((wx + 20, wy + 60), (wx + 84, wy + 88)):
            o.append(rect(cx, cy, 40, 8, "#eef4f8") + rect(cx + 8, cy - 8, 20, 8, "#eef4f8"))
    else:
        o.append(rect(wx + 116, wy + 14, 20, 20, "#e9e4c8") + rect(wx + 124, wy + 14, 12, 12, "#0f1a2e"))
        for sx, sy in ((16, 20), (56, 12), (92, 40), (28, 72), (72, 96), (132, 76), (108, 104), (44, 44)):
            o.append(rect(wx + sx, wy + sy, 4, 4, "#c9d3e6"))
    o.append(rect(wx + ww // 2 - 4, wy, 8, wh, "#5a4330") + rect(wx, wy + wh // 2 - 4, ww, 8, "#5a4330"))
    o.append(rect(wx - 16, wy + wh + 8, ww + 32, 8, "#6b5038"))

    # name board
    o.append(rect(334, 28, 172, 52, "#2b2118") + rect(338, 32, 164, 44, "#d9c9a3"))
    o.append(rect(344, 36, 4, 4, "#8a7a5a") + rect(492, 36, 4, 4, "#8a7a5a"))
    o.append(text("VISHAL", 420, 40, 4, "#2b2118", "middle"))

    # clock with the build time on it
    cx, cy = 600, 60
    for dy, half in ((-20, 8), (-16, 14), (-12, 18), (-8, 20), (-4, 20), (0, 20), (4, 20), (8, 18), (12, 14), (16, 8)):
        o.append(rect(cx - half - 4, cy + dy, (half + 4) * 2, 4, "#2b2118"))
        o.append(rect(cx - half, cy + dy, half * 2, 4, "#ece6d6"))
    dirs = [(0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1)]
    hx, hy = dirs[round((now.hour % 12) / 12 * 8) % 8]
    mx, my = dirs[round(now.minute / 60 * 8) % 8]
    for i in range(1, 3):
        o.append(rect(cx - 2 + hx * 4 * i, cy - 2 + hy * 4 * i, 4, 4, "#2b2118"))
    for i in range(1, 5):
        o.append(rect(cx - 2 + mx * 4 * i, cy - 2 + my * 4 * i, 4, 4, "#b0402c"))
    o.append(rect(cx - 2, cy - 2, 4, 4, "#2b2118"))

    # shelf: one book per language, taller = more repos in it
    langs = language_counts(data["repos"])[:7]
    top = max((c for _, c in langs), default=1)
    sx = 664
    for name, count in langs:
        h = 28 + round(28 * count / top)
        col = lang_color(name)
        o.append(rect(sx, 148 - h, 16, h, col) + rect(sx, 148 - h + 6, 16, 4, shade(col, .6))
                 + rect(sx + 12, 148 - h, 4, h, shade(col, .75)))
        sx += 20
    o.append(rect(652, 148, 176, 8, "#6b5038") + rect(660, 156, 8, 8, "#4a3726") + rect(812, 156, 8, 8, "#4a3726"))
    # lower shelf: plant and a box of notebooks
    o.append(rect(652, 216, 176, 8, "#6b5038") + rect(660, 224, 8, 8, "#4a3726") + rect(812, 224, 8, 8, "#4a3726"))
    o.append(rect(676, 196, 24, 20, "#a0522d") + rect(672, 192, 32, 6, "#b8653a"))
    for lx, ly in ((680, 176), (688, 168), (676, 184), (692, 180), (684, 160)):
        o.append(rect(lx, ly, 8, 12, "#4f8a3e"))
    o.append(rect(740, 188, 60, 28, "#4a5568") + rect(744, 192, 52, 4, "#5b6779") + rect(764, 200, 12, 6, "#c7ccd4"))

    # desk
    o.append(rect(232, 232, 408, 12, "#6b4a32") + rect(232, 244, 408, 4, "#4f3524"))
    o.append(rect(248, 248, 12, 48, "#4f3524") + rect(612, 248, 12, 48, "#4f3524"))
    o.append(rect(440, 248, 156, 36, "#5a3d29") + rect(508, 262, 20, 4, "#c9a66b"))  # drawer

    # lamp
    o.append(rect(244, 224, 32, 8, "#3a3f47") + rect(256, 168, 6, 56, "#3a3f47"))
    o.append(rect(244, 156, 44, 16, "#c9873a") + rect(248, 172, 36, 4, AMBER))
    o.append(f'<path fill="{AMBER}" opacity=".08" d="M248 176h36l12 56h-60z"/>')

    # monitor with the latest commits
    mx0, my0, mw, mh = 300, 80, 304, 140
    o.append(rect(mx0, my0, mw, mh, "#2b3038") + rect(mx0 + 8, my0 + 8, mw - 16, mh - 16, "#0b100c"))
    o.append(rect(440, 220, 24, 8, "#2b3038") + rect(416, 228, 72, 4, "#2b3038"))
    o.append(text("$ GIT LOG --ONELINE", mx0 + 16, my0 + 18, 2, DIM))
    max_chars = (mw - 32 + 2) // 12
    for i, (_, repo, msg) in enumerate(data["commits"][:5]):
        tag = repo[:7].upper()
        line = f"{tag:<7} {msg}".upper()
        if len(line) > max_chars:
            line = line[:max_chars - 1] + "~"
        o.append(text(line[:8], mx0 + 16, my0 + 42 + i * 18, 2, AMBER))
        o.append(text(line[8:], mx0 + 16 + 8 * 12, my0 + 42 + i * 18, 2, GREEN))
    # keyboard + mug
    o.append(rect(350, 226, 96, 6, "#3a3f47"))
    o.append(rect(608, 212, 20, 20, "#e8e2d4") + rect(628, 216, 6, 12, "#e8e2d4") + rect(612, 216, 12, 4, "#6b4a32"))
    o.append(rect(614, 200, 4, 6, "#4a5160") + rect(620, 194, 4, 6, "#4a5160"))

    # cat asleep on the floor
    cx, cy = 704, 304
    o.append(rect(cx, cy, 56, 20, "#d9893b") + rect(cx + 48, cy - 8, 24, 20, "#d9893b"))
    o.append(rect(cx + 48, cy - 14, 6, 6, "#d9893b") + rect(cx + 66, cy - 14, 6, 6, "#d9893b"))
    o.append(rect(cx + 54, cy, 6, 2, "#2b2118") + rect(cx + 64, cy, 6, 2, "#2b2118"))
    o.append(rect(cx + 8, cy + 4, 4, 12, "#b86e2a") + rect(cx + 20, cy + 4, 4, 12, "#b86e2a") + rect(cx + 32, cy + 4, 4, 12, "#b86e2a"))
    o.append(rect(cx - 16, cy + 12, 20, 6, "#d9893b"))
    o.append(text("Z", cx + 80, cy - 28, 2, DIM) + text("Z", cx + 92, cy - 44, 3, DIM))

    # plant under the window
    o.append(rect(108, 260, 32, 36, "#8a4a2c") + rect(104, 256, 40, 8, "#a0582f"))
    for lx, ly, lw, lh in ((120, 216, 8, 40), (104, 228, 16, 8), (96, 220, 8, 12), (128, 224, 16, 8),
                           (140, 212, 8, 16), (112, 204, 8, 16), (128, 196, 8, 24)):
        o.append(rect(lx, ly, lw, lh, "#4f8a3e"))

    stamp = now.strftime("BUILT %d %b %Y %H:%M IST").upper()
    o.append(text(stamp, 12, H - 20, 2, "#6f5a46"))
    return svg(W, H, "".join(o), "Pixel room: desk with a monitor showing recent commits, "
               "a shelf with one book per language, a sleeping cat")


# ------------------------------------------------------------ stat strip
def language_counts(repos):
    counts = {}
    for r in repos:
        if r["language"]:
            counts[r["language"]] = counts.get(r["language"], 0) + 1
    return sorted(counts.items(), key=lambda kv: -kv[1])


def build_stats(data):
    cal = data["calendar"]
    tiles = [
        ("CONTRIBUTIONS", sum(c for _, c in cal), "LAST 12 MONTHS"),
        ("REPOSITORIES", len(data["repos"]), "OWN, PUBLIC"),
        ("STARS", sum(r["stargazers_count"] for r in data["repos"]), "ACROSS MY REPOS"),
        ("FOLLOWERS", data["user"]["followers"], "ON GITHUB"),
    ]
    H, gap = 108, 12
    tw = (W - gap * 3) // 4
    o = []
    for i, (label, value, sub) in enumerate(tiles):
        x = i * (tw + gap)
        o.append(frame(x, 0, tw, H))
        o.append(text(label, x + 16, 16, 2, DIM))
        o.append(text(str(value), x + 16, 38, 5, INK))
        o.append(text(sub, x + 16, H - 26, 2, "#5d6570"))
    return svg(W, H, "".join(o), "Stats: " + ", ".join(f"{v} {l.lower()}" for l, v, _ in tiles))


# -------------------------------------------------------------- activity
def streaks(cal, today):
    best = run = 0
    for _, c in cal:
        run = run + 1 if c else 0
        best = max(best, run)
    cur = 0
    days = [c for d, c in cal if d <= today]
    if days and days[-1] == 0:
        days = days[:-1]  # today isn't over yet
    for c in reversed(days):
        if not c:
            break
        cur += 1
    return cur, best


def build_activity(data, now):
    cal = data["calendar"]
    H = 264
    o = [frame(0, 0, W, H)]
    o.append(text("ACTIVITY", 24, 20, 3, INK))
    o.append(text("LAST 12 MONTHS", 24 + text_width("ACTIVITY", 3) + 16, 26, 2, DIM))

    cell, step, gx, gy = 9, 11, 24, 68
    nonzero = sorted(c for _, c in cal if c)
    peak = nonzero[int(len(nonzero) * .9)] if nonzero else 1  # one huge day shouldn't flatten the rest
    first = cal[0][0]
    offset = (first.weekday() + 1) % 7  # GitHub weeks start on Sunday
    last_month = None
    for i, (d, c) in enumerate(cal):
        col, row = divmod(i + offset, 7)
        lvl = 0 if c == 0 else min(4, 1 + int(3 * c / peak))
        o.append(rect(gx + col * step, gy + row * step, cell, cell, HEAT[lvl]))
        if row == 0 and d.month != last_month and d.day <= 7 and col < 51:
            o.append(text(d.strftime("%b").upper(), gx + col * step, gy - 18, 2, "#5d6570"))
            last_month = d.month
    # legend
    lx = gx
    o.append(text("LESS", lx, gy + 7 * step + 10, 2, "#5d6570"))
    for i, col in enumerate(HEAT):
        o.append(rect(lx + 56 + i * 14, gy + 7 * step + 10, 10, 10, col))
    o.append(text("MORE", lx + 56 + 5 * 14 + 6, gy + 7 * step + 10, 2, "#5d6570"))

    # side numbers
    cur, best = streaks(cal, now.date())
    busiest = max(cal, key=lambda dc: dc[1]) if cal else (now.date(), 0)
    sx = 640
    for i, (label, value) in enumerate((
        ("CURRENT STREAK", f"{cur} DAY" + ("" if cur == 1 else "S")),
        ("BEST STREAK", f"{best} DAYS"),
        (f"BEST DAY, {busiest[0].strftime('%b %d').upper()}", f"{busiest[1]}"),
    )):
        y = 52 + i * 46
        o.append(text(label, sx, y, 2, DIM))
        o.append(text(value, sx, y + 18, 3, GREEN if i == 0 else INK))

    # languages bar
    by = 196
    o.append(rect(24, by - 16, W - 48, 2, LINE))
    langs = language_counts(data["repos"])
    total = sum(c for _, c in langs) or 1
    shown = langs[:5]
    other = total - sum(c for _, c in shown)
    if other:
        shown.append(("Other", other))
    x, bw = 24, W - 48
    for i, (name, c) in enumerate(shown):
        w = round(bw * c / total) if i < len(shown) - 1 else 24 + bw - x
        o.append(rect(x, by, max(w - 2, 2), 12, lang_color(name)))
        x += w
    x = 24
    for name, c in shown:
        label = f"{LANG_SHORT.get(name, name).upper()} {round(100 * c / total)}%"
        o.append(rect(x, by + 26, 10, 10, lang_color(name)))
        o.append(text(label, x + 16, by + 28, 2, DIM))
        x += text_width(label, 2) + 30
    return svg(W, H, "".join(o), f"Contribution graph: {cur} day current streak, {best} day best streak")


# ------------------------------------------------------------ project cards
def sprite(name, color, x, y, px=8):
    """8x8 mirrored sprite seeded by the repo name, so each repo keeps its own icon."""
    h = hashlib.sha1(name.encode()).digest()
    o = [rect(x, y, px * 8, px * 8, shade(color, .25))]
    for row in range(8):
        for col in range(4):
            v = h[row * 4 + col if row * 4 + col < len(h) else (row + col) % len(h)]
            if v % 3 == 0:
                continue
            c = shade(color, 1.35) if v % 5 == 0 else color
            o.append(rect(x + col * px, y + row * px, px, px, c))
            o.append(rect(x + (7 - col) * px, y + row * px, px, px, c))
    return "".join(o)


def build_card(repo, blurb):
    CW, CH = 412, 140
    color = lang_color(repo["language"])
    o = [frame(0, 0, CW, CH)]
    o.append(sprite(repo["name"], color, 18, 18))
    tx = 100
    name = repo["name"]
    size = 3 if text_width(name, 3) <= CW - tx - 16 else 2
    o.append(text(name, tx, 20, size, INK))
    desc = repo.get("description") or blurb
    per_line = (CW - tx - 16) // 12
    lines = wrap(desc.upper(), per_line)
    if len(lines) > 3:
        lines = lines[:3]
        lines[2] = lines[2][:per_line - 3].rstrip() + "..."
    for i, line in enumerate(lines):
        o.append(text(line, tx, 48 + i * 16, 2, DIM))
    fy = CH - 26
    o.append(rect(18, fy - 8, CW - 36, 2, LINE))
    lang = repo["language"] or "Mixed"
    o.append(rect(18, fy + 2, 10, 10, color) + text(LANG_SHORT.get(lang, lang).upper(), 34, fy + 4, 2, INK))
    star = ("..#..", ".###.", "#####", ".###.", ".#.#.")
    sx = 220
    for r, row in enumerate(star):
        for c, ch in enumerate(row):
            if ch == "#":
                o.append(rect(sx + c * 2, fy + 2 + r * 2, 2, 2, AMBER))
    o.append(text(str(repo["stargazers_count"]), sx + 16, fy + 4, 2, INK))
    pushed = dt.datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
    o.append(text(pushed.strftime("%b %Y").upper(), CW - 18, fy + 4, 2, "#5d6570", "end"))
    return svg(CW, CH, "".join(o), f"{name}: {desc}")


# ------------------------------------------------------------------ main
def main():
    data = fetch_all()
    now = dt.datetime.now(TZ)
    OUT.mkdir(exist_ok=True)
    (OUT / "room.svg").write_text(build_room(data, now))
    (OUT / "stats.svg").write_text(build_stats(data))
    (OUT / "activity.svg").write_text(build_activity(data, now))
    by_name = {r["name"]: r for r in data["repos"]}
    (OUT / "projects").mkdir(exist_ok=True)
    for name, blurb in FEATURED:
        if name in by_name:
            (OUT / "projects" / f"{name}.svg").write_text(build_card(by_name[name], blurb))
        else:
            print(f"featured repo not found: {name}", file=sys.stderr)
    print("wrote", ", ".join(sorted(p.name for p in OUT.rglob("*.svg"))))


if __name__ == "__main__":
    main()
