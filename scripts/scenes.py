"""Every image on the profile README, as self-contained SVG.

Artwork in prints/ is public domain: Utagawa Kuniyoshi (ship, straw hat,
strategist) and Utagawa Hiroshige (whirlpools). Lettering: Bangers and Rye,
both SIL Open Font License.
"""

import base64
import datetime as dt
import json
import math
from collections import Counter
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK, NAVY, PAPER, RED, GOLD, MIST = "#14110e", "#10263c", "#f1e3c4", "#c5361d", "#eab543", "#a9c3cf"
SANS = "'Segoe UI', Helvetica, Arial, 'Liberation Sans', sans-serif"
LETTERS = json.loads((HERE / "lettering.json").read_text())


def b64(path):
    return base64.b64encode((HERE / path).read_bytes()).decode()


def svg(w, h, title, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t"><title id="t">{title}</title>'
            f"<style>@font-face{{font-family:Comic;src:url(data:font/woff2;base64,{b64('bangers.woff2')})}}"
            f".c{{font-family:Comic,Impact,sans-serif;letter-spacing:.03em}}{css}"
            f"@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
            f'<defs><pattern id="dots" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<circle cx="3.500" cy="3.500" r="1.500" fill="{INK}"/></pattern><clipPath id="all"><rect width="{w}" height="{h}" rx="5"/></clipPath></defs>'
            f'<g clip-path="url(#all)">{body}</g></svg>\n')


def print_(name, x, y, w, h, extra=""):
    return (f'<image href="data:image/jpeg;base64,{b64(f"prints/{name}.jpg")}" x="{x}" y="{y}" width="{w}" height="{h}" '
            f'preserveAspectRatio="xMidYMid slice" {extra}/>')


def t(x, y, s, size, fill=PAPER, anchor="start", bold=False):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-family="{SANS}" '
            f'font-weight="{700 if bold else 400}">{s}</text>')


def comic(x, y, s, size, fill=PAPER, anchor="start", outline=0, line=INK):
    edge = f' stroke="{line}" stroke-width="{outline}" stroke-linejoin="round" paint-order="stroke"' if outline else ""
    return f'<text class="c" x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{edge}>{s}</text>'


def rye(s, cx, y, width, fill=INK):
    w, d = LETTERS[s]
    k = width / w
    return f'<path transform="translate({cx - width/2:.1f} {y}) scale({k:.4f})" d="{d}" fill="{fill}"/>'


def frame(w, h, size=8):
    return f'<rect x="{size/2}" y="{size/2}" width="{w-size}" height="{h-size}" fill="none" stroke="{INK}" stroke-width="{size}"/>'


def speed_lines(cx, cy, r0, r1, n, fill):
    d = ""
    for i in range(n):
        a, wide = 2 * math.pi * i / n, .012 + .02 * ((i * 7) % 5) / 5
        start = r0 + (i * 37) % 60
        p = [(cx + start * math.cos(a), cy + start * math.sin(a))] + [(cx + r1 * math.cos(a + s), cy + r1 * math.sin(a + s)) for s in (-wide, wide)]
        d += "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in p) + "z"
    return f'<path d="{d}" fill="{fill}"/>'


# ------------------------------------------------------------------ hero
LINES = ["I turn raw data into dashboards and models", "Co-founded a startup. COO and backend, same guy",
         "I stress-test AI until it confesses", "Learning Japanese. The kanji are winning"]


def hero():
    n = len(LINES)
    css = (f".sea{{animation:sea 9s ease-in-out infinite alternate;transform-origin:300px 330px}}"
           f"@keyframes sea{{from{{transform:scale(1.07) rotate(-1.3deg)}}to{{transform:scale(1.07) rotate(1.1deg) translateY(-7px)}}}}"
           f".l{{opacity:0;animation:l {n*4}s infinite}}.l0{{opacity:1}}"
           f"@keyframes l{{0%{{opacity:0}}2%,{100/n-2:.0f}%{{opacity:1}}{100/n:.0f}%,100%{{opacity:0}}}}")
    o = [f'<rect width="840" height="450" fill="{NAVY}"/><g class="sea">{print_("ship", 0, 0, 840, 398)}</g>',
         f'<linearGradient id="g"><stop offset=".5" stop-color="{INK}" stop-opacity="0"/><stop offset=".8" stop-color="{INK}" stop-opacity=".6"/></linearGradient><rect width="840" height="398" fill="url(#g)"/>',
         '<g transform="rotate(-4 650 150)">', comic(659, 151, "VISHAL N", 104, RED, "middle", 14), comic(654, 145, "VISHAL N", 104, PAPER, "middle", 5),
         "</g>", comic(654, 206, "AI &amp; Data Science student", 30, GOLD, "middle", 7),
         comic(654, 240, "from Kanyakumari, where three seas meet", 20, PAPER, "middle", 6),
         f'<rect y="394" width="840" height="56" fill="{INK}"/><path d="M0 394h840" stroke="{RED}" stroke-width="5"/>']
    o += [f'<g class="l l{i}" style="animation-delay:{i*4-1}s">{comic(420, 431, s, 27, PAPER, "middle")}</g>' for i, s in enumerate(LINES)]
    return svg(840, 450, "A red ship climbing a giant blue wave. Vishal N, AI and Data Science student from Kanyakumari. " + ". ".join(LINES), "".join(o), css)


# ------------------------------------------------- poster + character sheet
SHEET = [
    ("Devil Fruit", "Data-Data Fruit", "Raw data in, dashboards out. Fears nulls."),
    ("Observation Haki", "Machine learning", "Sees patterns. Also sees overfitting."),
    ("Armament Haki", "Data pipelines", "Bad numbers stop the whole run."),
    ("Conqueror\u2019s Haki", "Public speaking", "1.5+ years of Toastmasters. No one fainted."),
    ("Weakness", "Kanji and books", "\u201cOne more chapter\u201d ruins my bedtime."),
]


def wanted(bounty):
    o = [f'<rect width="840" height="470" fill="{RED}"/>', speed_lines(170, 235, 150, 1000, 90, INK),
         f'<path d="M352 0H840V470H318z" fill="{INK}"/>',
         f'<g transform="rotate(-2.500 170 235)"><rect x="33" y="25" width="286" height="432" fill="{INK}" opacity=".5"/>'
         f'<rect x="26" y="18" width="286" height="432" fill="#e8d3a3" stroke="{INK}" stroke-width="3"/>',
         rye("WANTED", 169, 78, 244), print_("hat", 46, 92, 246, 196), f'<rect x="46" y="92" width="246" height="196" fill="none" stroke="{INK}" stroke-width="5"/>',
         rye("DEAD OR DEBUGGING", 169, 317, 222), rye("VISHAL N", 169, 368, 226),
         f'<path d="M46 382h246" stroke="{INK}" stroke-width="2"/>', comic(169, 424, f"{bounty:,}", 42, RED, "middle"), t(169, 442, "berries", 15, INK, "middle", True), "</g>"]
    for i, (kind, name, note) in enumerate(SHEET):
        y = 34 + i * 86
        o += [comic(382, y + 14, kind, 18, GOLD), comic(382, y + 42, name, 29), t(560, y + 14, "", 1), t(382, y + 64, note, 17, "#dccfb2")]
        if i:
            o.append(f'<path d="M382 {y-11}h424" stroke="{RED}" stroke-width="2"/>')
    return svg(840, 470, f"Wanted poster with a Kuniyoshi warrior raising a straw hat: Vishal N, dead or debugging, {bounty:,} berries. "
               + " ".join(f"{k}: {n}. {d}" for k, n, d in SHEET), "".join(o))


# ----------------------------------------------------------------- stats
HEAT = ["#23394f", "#6a5f3f", "#9c7f42", "#cf9f40", "#ffd15c"]  # one hue, dark to light


def streaks(cal):
    best = run = 0
    for _, c in cal:
        run = run + 1 if c else 0
        best = max(best, run)
    days = [c for _, c in cal]
    if days and not days[-1]:
        days.pop()  # today isn't over yet
    cur = 0
    for c in reversed(days):
        if not c:
            break
        cur += 1
    return cur, best


def stats(cal, repos, followers):
    total = sum(c for _, c in cal)
    cur, best = streaks(cal)
    top_day, top = max(cal, key=lambda x: x[1])
    tiles = [(cur, "day streak now"), (best, "best streak"), (top, f"on {top_day:%b} {top_day.day}, my best day"),
             (len(repos), "own public repos"), (sum(r["stargazers_count"] for r in repos), "stars"), (followers, "followers")]
    o = [f'<rect width="840" height="510" fill="{NAVY}"/><path d="M0 0H308L278 130H0z" fill="{RED}"/><path d="M0 0H308L278 130H0z" fill="url(#dots)" opacity=".35"/>',
         comic(28, 82, f"{total:,}", 84, PAPER, outline=9), comic(28, 114, "contributions in 12 months", 21, PAPER, outline=5)]
    for i, (v, label) in enumerate(tiles):
        x, y = 336 + (i % 3) * 162, 48 + (i // 3) * 62
        o += [comic(x, y, v, 36, GOLD), t(x, y + 20, label, 14, MIST)]
    nonzero = sorted(c for _, c in cal if c)
    cuts = [nonzero[int(len(nonzero) * q)] for q in (.25, .5, .8)] if nonzero else [1, 1, 1]
    offset, seen = (cal[0][0].weekday() + 1) % 7, None
    for i, (d, c) in enumerate(cal):
        col, row = divmod(i + offset, 7)
        level = 0 if not c else 1 + sum(c > q for q in cuts)
        o.append(f'<rect x="{28+col*14.8:.1f}" y="{182+row*14.8:.1f}" width="12" height="12" rx="2" fill="{HEAT[level]}"/>')
        if row == 0 and d.month != seen and d.day <= 7 and col < 51:
            o.append(t(f"{28+col*14.8:.1f}", 172, d.strftime("%b"), 14, MIST))
            seen = d.month
    o += [t(28, 309, "Calm", 14, MIST), t(154, 309, "Storm", 14, MIST)]
    o += [f'<rect x="{68+i*16}" y="298" width="12" height="12" rx="2" fill="{c}"/>' for i, c in enumerate(HEAT)]
    week = Counter()
    for d, c in cal:
        week[d.weekday()] += c
    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    full = ["Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays", "Saturdays", "Sundays"]
    langs = Counter(r["language"] for r in repos if r["language"]).most_common(7)

    def bars(x, head, rows, gutter, width):
        peak = max((v for _, v in rows), default=1) or 1
        o.append(comic(x, 354, head, 24))
        for i, (n, v) in enumerate(rows):
            y, w = 380 + i * 18, max(3, width * v / peak)
            o.extend([t(x, y, n, 14, MIST), f'<rect x="{x+gutter}" y="{y-10}" width="{w:.0f}" height="10" rx="2" fill="{GOLD if v == peak else "#5f8ba3"}"/>',
                      t(f"{x+gutter+w+8:.0f}", y, v, 14)])
    bars(28, f"I sail hardest on {full[week.most_common(1)[0][0]]}", [(names[i], week[i]) for i in range(7)], 44, 270)
    bars(436, "Main language, by repo", [(n.replace("Jupyter Notebook", "Jupyter"), v) for n, v in langs], 84, 240)
    alt = f"{total} contributions; " + "; ".join(f"{v} {l}" for v, l in tiles) + ". Languages by repo: " + ", ".join(f"{n} {v}" for n, v in langs)
    return svg(840, 510, "GitHub stats: " + alt, "".join(o))


# --------------------------------------------------------- captain's log
def captains_log(commits):
    rows, seen = [], set()
    for when, repo, msg in commits:  # newest commit of each repo
        if repo not in seen and len(rows) < 5:
            seen.add(repo)
            rows.append((when, repo, msg))
    h = 84 + 42 * max(len(rows), 1)
    o = [f'<rect width="840" height="{h}" fill="{PAPER}"/><path d="M0 0H330L312 58H0z" fill="{INK}"/>', comic(28, 41, "Captain\u2019s log", 32, GOLD)]
    for i, (when, repo, msg) in enumerate(rows):
        y = 96 + i * 42
        msg = msg if len(msg) <= 44 else msg[:42].rstrip() + "\u2026"
        o += [comic(28, y, f"{dt.date.fromisoformat(when[:10]):%b %d}", 20, RED), comic(104, y, escape(repo), 22, INK), t(372, y, escape(msg), 17, INK)]
        if i:
            o.append(f'<path d="M28 {y-27}h784" stroke="{INK}" opacity=".25"/>')
    return svg(840, h, "Latest commits: " + "; ".join(escape(f"{r}: {m}") for _, r, m in rows), "".join(o))


# ---------------------------------------------------------- project cards
PROJECTS = [
    ("pulse", "Pulse", ("Streaming pipeline for", "NSE stock market data"), "Kafka, PySpark", "card-wave"),
    ("dataset-analyser", "Dataset Analyser", ("Quality checks, charts", "and a first model"), "Streamlit, scikit-learn", "card-globe"),
    ("hepziba", "Hepziba", ("Chest clinic platform,", "from booking to bill"), "Node.js, PostgreSQL", "card-crew"),
    ("studio-notebook", "Studio Notebook", ("Sketches and notes for", "people who design spaces"), "FastAPI, SQLAlchemy", "card-island"),
    ("cnn", "Happy or Sad", ("My first CNN. It reads", "faces, sort of"), "TensorFlow, Keras", "card-face"),
    ("normalization", "Same Text?", ("Do LLMs notice text", "stored differently?"), "PyTorch, Transformers", "card-script"),
]


def card(name, lines, stack, pic):
    o = [f'<rect width="412" height="176" fill="{PAPER}"/>', print_(pic, 0, 0, 160, 176), f'<path d="M160 0h252v176H142z" fill="{PAPER}"/><path d="M161 0L143 176" stroke="{INK}" stroke-width="6"/>',
         comic(176, 48, name, 32, RED), t(172, 78, lines[0], 17, INK), t(170, 100, lines[1], 17, INK),
         f'<path d="M165 122H412V176H142z" fill="{INK}"/>', comic(172, 153, stack, 20, GOLD), frame(412, 176, 6)]
    return svg(412, 176, f"{name}: {' '.join(lines)}. {stack}", "".join(o))


# ---------------------------------------------------------------- voyage
STOPS = [
    ("StudAI", "UI/UX, AI intern", "2025"),
    ("Toastmasters", "VP Education", "2025 \u2013 26"),
    ("Scopio", "Co-founder, COO", "2025 \u2013 26"),
    ("Byte-Bash-Blitz", "IT lead", "Now"),
    ("Master\u2019s", "Thesis proposal", "Next"),
]


def voyage():
    xs, ys = [92, 256, 420, 584, 748], [150, 190, 146, 188, 150]
    route = f"M{xs[0]} {ys[0]}" + "".join(f"C{xs[i]+80} {ys[i]} {xs[i+1]-80} {ys[i+1]} {xs[i+1]} {ys[i+1]}" for i in range(4))
    o = [print_("swirl", 0, 0, 840, 398), f'<path d="{route}" fill="none" stroke="{PAPER}" stroke-width="9" stroke-dasharray="16 12"/>'
         f'<path class="r" d="{route}" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="16 12"/>']
    for x, y, (name, role, when) in zip(xs, ys, STOPS):
        if when == "Next":
            o.append("".join(f'<path d="M{x-17} {y-17}l34 34m0 -34l-34 34" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for c, w in ((INK, 17), (RED, 10))))
        else:
            o.append(f'<circle cx="{x}" cy="{y}" r="{17 if when == "Now" else 12}" fill="{GOLD if when == "Now" else RED}" stroke="{INK}" stroke-width="5"/>')
        o += [f'<path d="M{x-76} 246h154l-4 104h-154z" fill="{INK}"/><path d="M{x} {y+20}V246" stroke="{INK}" stroke-width="4"/>',
              comic(x, 278, name, 23 if len(name) < 14 else 21, PAPER, "middle"), t(x, 303, role, 16, "#dccfb2", "middle"), comic(x, 334, when, 22, GOLD, "middle")]
    o.append(frame(840, 398))
    return svg(840, 398, "A chart over Hiroshige's whirlpools: " + "; ".join(", ".join(s) for s in STOPS), "".join(o),
               ".r{animation:r 1.6s linear infinite}@keyframes r{to{stroke-dashoffset:-28}}")


# ---------------------------------------------------------------- skills
SKILLS = [
    ("Data", ("Python, SQL", "PySpark, Kafka", "Pandas, Plotly", "Power BI")),
    ("Machine learning", ("PyTorch", "TensorFlow", "scikit-learn", "Neural networks")),
    ("AI &amp; LLMs", ("RAG", "Fine-tuning", "Evaluation", "n8n automation")),
    ("Backend", ("FastAPI", "Node.js", "PostgreSQL", "Docker")),
]


def skills():
    o = [f'<rect width="840" height="214" fill="{INK}"/>']
    for i, (head, items) in enumerate(SKILLS):  # slanted manga panels
        x, fill = 12 + i * 205, (RED, NAVY)[i % 2]
        o.append(f'<path d="M{x+10} 8h194l-10 198h-194z" fill="{PAPER}"/><path d="M{x+10} 8h194l-2.600 50h-194z" fill="{fill}"/><path d="M{x+10} 8h194l-2.600 50h-194z" fill="url(#dots)" opacity=".3"/>')
        o.append(comic(x + 105, 43, head, 27, PAPER, "middle", 5))
        o += [t(x + 101, 91 + j * 30, s, 18, INK, "middle", True) for j, s in enumerate(items)]
    return svg(840, 214, "Skills. " + ". ".join(f"{h}: {', '.join(i)}" for h, i in SKILLS), "".join(o))


# ----------------------------------------------------------------- quote
def quote():
    o = [print_("sage", 0, 0, 840, 300), f'<linearGradient id="g"><stop offset=".3" stop-color="{INK}" stop-opacity=".82"/><stop offset=".62" stop-color="{INK}" stop-opacity="0"/></linearGradient>'
         f'<rect width="840" height="300" fill="url(#g)"/>', comic(40, 128, "He who has a why to live", 43, PAPER, outline=7),
         comic(40, 178, "can bear almost any how.", 43, PAPER, outline=7), comic(40, 222, "Friedrich Nietzsche", 25, GOLD, outline=5), frame(840, 300)]
    return svg(840, 300, "He who has a why to live can bear almost any how. Friedrich Nietzsche", "".join(o))


def build(out, cal, repos, followers, commits, bounty):
    (out / "projects").mkdir(parents=True, exist_ok=True)
    images = {"hero": hero(), "wanted": wanted(bounty), "stats": stats(cal, repos, followers), "log": captains_log(commits),
              "voyage": voyage(), "skills": skills(), "quote": quote()}
    images |= {f"projects/{slug}": card(*rest) for slug, *rest in PROJECTS}
    for name, image in images.items():
        (out / f"{name}.svg").write_text(image, encoding="utf-8")
