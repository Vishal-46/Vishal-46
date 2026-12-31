"""Animated and data-driven drawings: hero, character sheet, stats, Unicode, captain's log."""

import datetime as dt
import unicodedata
from collections import Counter
from html import escape

from art import (FOAM, INK, NIGHT, PAPER, RED, SAND, SANS, SEA, SERIF, SKY, STRAW, svg, t)

MONO = "Consolas, Menlo, 'Liberation Mono', monospace"
CJK = "'Noto Sans CJK JP', 'Hiragino Sans', 'Yu Gothic', 'Noto Sans Tamil', 'Tamil Sangam MN', 'Nirmala UI', sans-serif"
CALM = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"


# ------------------------------------------------------------------ hero
LINES = [
    "I stress-test LLMs until they confess.",
    "I turn raw data into dashboards and models.",
    "I co-founded a startup. COO and backend, same guy.",
    "I\u2019m learning Japanese. The kanji are winning.",
]


def swell(y, amp, period, fill, secs, cls):
    d = f"M{-period} {y}" + "".join(f"q{period/4} {-amp} {period/2} 0t{period/2} 0" for _ in range(840 // period + 3))
    return f'<path class="{cls}" style="animation-duration:{secs}s" d="{d}V420H{-period}z" fill="{fill}"/>'


def big_ship():
    hat = (f'<ellipse cx="0" cy="0" rx="40" ry="8" fill="#dba63f"/><path d="M-24 -2q0 -32 24 -32t24 32q-24 7 -48 0z" fill="{STRAW}"/>'
           f'<path d="M-24.500 -2l1 -10q23 6 47 0l1 10q-24 7 -49 0z" fill="{RED}"/>')
    ports = "".join(f'<circle cx="{x}" cy="-34" r="7" fill="{STRAW}" stroke="{INK}" stroke-width="3"/>' for x in (-62, -26, 10, 46))
    return (f'<path d="M-8 -60V-262M74 -60V-196" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-8 -250L-128 -78M74 -186L142 -80" stroke="{INK}" stroke-width="2"/>'
            f'<path class="flag" d="M-4 -262q18 -8 32 0t30 0v24q-16 8 -30 0t-32 0z" fill="{RED}"/>'
            f'<path d="M-82 -222H66q22 56 0 118H-82q24 -60 0 -118z" fill="{PAPER}"/>'
            f'<path d="M-82 -222H66M-82 -104H66" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            f'<g transform="translate(0 -148) scale(1.15)">{hat}</g>'
            f'<path d="M50 -186h58q12 34 0 74h-58q14 -38 0 -74z" fill="{SAND}"/><path d="M48 -186h62M48 -112h62" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M-140 -78h40v18h150v-26h84q-4 70 -42 90h-172q-46 -20 -60 -82z" fill="#7a4b2c"/>'
            f'<path d="M-136 -60q8 12 14 16h242l6 -16" fill="none" stroke="{STRAW}" stroke-width="5"/>{ports}'
            f'<path d="M-140 -78l-34 -20" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><circle cx="-176" cy="-100" r="12" fill="{STRAW}" stroke="{INK}" stroke-width="3"/>')


def hero():
    n = len(LINES)
    css = (f"<style>.w{{animation:w 9s linear infinite}}@keyframes w{{to{{transform:translateX(120px)}}}}"
           f".v{{animation:v 9s linear infinite}}@keyframes v{{to{{transform:translateX(168px)}}}}"
           f".bob{{animation:bob 5s ease-in-out infinite alternate}}@keyframes bob{{from{{transform:rotate(-2.5deg) translateY(3px)}}to{{transform:rotate(2deg) translateY(-6px)}}}}"
           f".flag{{animation:fl 1.6s ease-in-out infinite alternate;transform-origin:-4px -250px}}@keyframes fl{{to{{transform:skewY(7deg)}}}}"
           f".g{{animation:g 26s linear infinite}}@keyframes g{{from{{transform:translateX(-60px)}}to{{transform:translateX(900px)}}}}"
           f".l{{opacity:0;animation:l {n*4}s infinite}}.l0{{opacity:1}}"
           f"@keyframes l{{0%{{opacity:0}}2%,{100/n-2:.0f}%{{opacity:1}}{100/n:.0f}%,100%{{opacity:0}}}}{CALM}</style>")
    gull = 'q8 -10 16 0q8 -10 16 0'
    o = [css, '<defs><clipPath id="c"><rect width="840" height="400" rx="4"/></clipPath></defs><g clip-path="url(#c)">',
         '<rect width="840" height="400" fill="#f3c98b"/><rect y="150" width="840" height="250" fill="#eeb077"/>',
         f'<circle cx="610" cy="214" r="118" fill="#f8e3b0"/>',
         f'<path d="M250 40h90M282 54h100M420 58h90M452 72h110M742 120h80" stroke="{PAPER}" stroke-width="9" stroke-linecap="round" opacity=".7"/>',
         f'<g class="g"><path d="M0 30{gull}M54 46{gull}M96 22{gull}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/></g>',
         swell(296, 10, 168, "#4d8d95", 14, "v"),
         f'<g transform="translate(622 338)"><g class="bob">{big_ship()}</g></g>',
         swell(326, 13, 120, SEA, 9, "w"), swell(362, 11, 168, NIGHT, 8, "v"),
         t(44, 128, "Vishal N", 74, INK, True),
         t(46, 168, "B.Tech AI &amp; Data Science", 24, INK, True, SANS),
         t(46, 200, "From Kanyakumari, where three seas meet", 18, INK, font=SANS)]
    for i, line in enumerate(LINES):
        o.append(f'<g class="l l{i}" style="animation-delay:{i*4-1}s">{t(420, 389, line, 21, PAPER, True, SANS, "middle")}</g>')
    o.append("</g>")
    return svg(840, 400, "Vishal N, B.Tech AI and Data Science, from Kanyakumari. " + " ".join(LINES), "".join(o))


# ------------------------------------------------- poster + character sheet
SHEET = [
    ("Devil Fruit", "Data-Data Fruit", "Raw data in, dashboards out. Fears nulls."),
    ("Observation Haki", "LLM evaluation", "Senses when a model is bluffing."),
    ("Armament Haki", "Data pipelines", "Bad numbers stop the whole run."),
    ("Conqueror\u2019s Haki", "Public speaking", "1.5+ years of Toastmasters. No one fainted."),
    ("Weakness", "Kanji and books", "\u201cOne more chapter\u201d ruins my bedtime."),
]


def wanted(bounty):
    o = [f'<rect width="840" height="440" rx="4" fill="{INK}"/>',
         '<defs><clipPath id="p"><rect x="50" y="98" width="222" height="178"/></clipPath></defs>',
         '<g transform="rotate(-1.5 160 220)">', f'<rect x="26" y="22" width="270" height="396" fill="{PAPER}"/>',
         f'<text x="161" y="82" font-size="54" font-weight="700" text-anchor="middle" fill="{INK}" font-family="{SERIF}" textLength="222" lengthAdjust="spacingAndGlyphs">WANTED</text>',
         f'<g clip-path="url(#p)"><rect x="50" y="98" width="222" height="178" fill="{SKY}"/><circle cx="238" cy="130" r="15" fill="{PAPER}"/>'
         f'<rect x="50" y="218" width="222" height="60" fill="{SEA}"/><g transform="translate(29 -12) scale(.725)">'
         '<path d="M88 420c2-74 34-88 94-88s92 14 94 88z" fill="#33291f"/><path d="M166 306h32v32q-16 10-32 0z" fill="#c98f66"/>'
         f'<path d="M142 256h80v32q-4 32-40 34q-36-2-40-34z" fill="#1f1914"/><ellipse cx="182" cy="260" rx="86" ry="17" fill="#dba63f"/>'
         f'<path d="M132 258c0-46 18-66 50-66s50 20 50 66q-50 14-100 0z" fill="{STRAW}"/><path d="M131 260q1-14 3-22q48 12 96 0q2 8 3 22q-51 14-102 0z" fill="{RED}"/></g></g>',
         f'<rect x="50" y="98" width="222" height="178" fill="none" stroke="{INK}" stroke-width="3"/>',
         t(161, 304, "DEAD OR DEBUGGING", 17, INK, True, anchor="middle"), t(161, 346, "VISHAL N", 38, INK, True, anchor="middle"),
         t(161, 378, f"{bounty:,}", 27, RED, True, anchor="middle"), t(161, 401, "berries", 17, INK, anchor="middle"),
         f'<circle cx="161" cy="32" r="6" fill="{RED}"/></g>']
    for i, (kind, name, note) in enumerate(SHEET):
        y = 54 + i * 80
        o += [t(334, y, kind, 16, STRAW, True, SANS), t(494, y, name, 22, PAPER, True), t(494, y + 25, note, 16, SAND, font=SANS)]
        if i:
            o.append(f'<path d="M334 {y-36}h470" stroke="{SAND}" opacity=".3"/>')
    return svg(840, 440, f"Wanted: Vishal N, dead or debugging, {bounty:,} berries. "
               + " ".join(f"{k}: {n}. {d}" for k, n, d in SHEET), "".join(o))


# ----------------------------------------------------------------- stats
HEAT = ["#29444f", "#6d6440", "#a08447", "#cfa44f", "#f7d27a"]  # one hue, dark to light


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
    tiles = [(total, "contributions"), (cur, "day streak now"), (best, "best streak"),
             (top, f"on {top_day:%b} {top_day.day}, my best day"), (len(repos), "own public repos"),
             (sum(r["stargazers_count"] for r in repos), "stars"), (followers, "followers")]
    o = [f'<rect width="840" height="500" rx="4" fill="{NIGHT}"/>', t(28, 82, f"{total:,}", 64, STRAW, True),
         t(28, 110, "contributions in the last 12 months", 16, PAPER, font=SANS)]
    for i, (v, label) in enumerate(tiles[1:]):
        x, y = 330 + (i % 3) * 164, 50 + (i // 3) * 58
        o += [t(x, y, v, 28, PAPER, True), t(x, y + 21, label, 14, FOAM, font=SANS)]
    # one square per day
    nonzero = sorted(c for _, c in cal if c)
    cuts = [nonzero[int(len(nonzero) * q)] for q in (.25, .5, .8)] if nonzero else [1, 1, 1]
    offset, seen = (cal[0][0].weekday() + 1) % 7, None
    for i, (d, c) in enumerate(cal):
        col, row = divmod(i + offset, 7)
        level = 0 if not c else 1 + sum(c > q for q in cuts)
        o.append(f'<rect x="{28+col*14.8:.1f}" y="{178+row*14.8:.1f}" width="12" height="12" rx="2" fill="{HEAT[level]}"/>')
        if row == 0 and d.month != seen and d.day <= 7 and col < 51:
            o.append(t(f"{28+col*14.8:.1f}", 168, d.strftime("%b"), 14, FOAM, font=SANS))
            seen = d.month
    o += [t(28, 305, "Quiet seas", 14, FOAM, font=SANS), t(196, 305, "Storm", 14, FOAM, font=SANS)]
    o += [f'<rect x="{108+i*16}" y="294" width="12" height="12" rx="2" fill="{c}"/>' for i, c in enumerate(HEAT)]
    # weekday and language bars, single colour each
    week = Counter()
    for d, c in cal:
        week[d.weekday()] += c
    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    full = ["Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays", "Saturdays", "Sundays"]
    langs = Counter(r["language"] for r in repos if r["language"]).most_common(7)

    def bars(x, head, rows, gutter, width):
        peak = max((v for _, v in rows), default=1) or 1
        o.append(t(x, 346, head, 18, PAPER, True))
        for i, (n, v) in enumerate(rows):
            y = 370 + i * 18
            w = max(3, width * v / peak)
            o.extend([t(x, y, n, 14, FOAM, font=SANS), f'<rect x="{x+gutter}" y="{y-10}" width="{w:.0f}" height="10" rx="3" fill="{STRAW if v == peak else "#6fa3a8"}"/>',
                      t(f"{x+gutter+w+8:.0f}", y, v, 14, PAPER, font=SANS)])
    bars(28, f"I sail hardest on {full[week.most_common(1)[0][0]]}", [(names[i], week[i]) for i in range(7)], 44, 270)
    bars(436, "Main language, by repo", [(n.replace("Jupyter Notebook", "Jupyter"), v) for n, v in langs], 84, 240)
    alt = "; ".join(f"{v} {l}" for v, l in tiles) + ". Languages by repo: " + ", ".join(f"{n} {v}" for n, v in langs)
    return svg(840, 500, "GitHub stats: " + alt, "".join(o))


# --------------------------------------------------------------- unicode
def unicode_lab():
    o = [f'<style>.k{{animation:k 4s ease-in-out infinite}}@keyframes k{{0%,55%,100%{{opacity:1}}75%{{opacity:.35}}}}{CALM}</style>',
         f'<rect width="840" height="372" rx="4" fill="{PAPER}"/><path d="M28 186h784" stroke="{INK}" opacity=".3"/>']
    for r, (ch, lang) in enumerate((("\u304c", "Japanese"), ("\u0b95\u0bca", "Tamil"))):
        top = 20 + r * 170
        o += [t(84, top + 86, ch, 78 if r == 0 else 46, INK, True, CJK, "middle"), t(84, top + 132, lang, 16, INK, font=SANS, anchor="middle")]
        for j, form in enumerate(("NFC", "NFD")):
            s, y = unicodedata.normalize(form, ch), top + 40 + j * 72
            data = s.encode()
            o += [t(172, y + 6, form, 22, RED if j else SEA, True), t(172, y + 28, "in parts" if j else "whole", 15, INK, font=SANS),
                  t(256, y - 14, "  ".join(f"U+{ord(c):04X}" for c in s), 15, INK, font=MONO)]
            whole = len(unicodedata.normalize("NFC", ch).encode())
            for b, byte in enumerate(data):
                x, extra = 256 + b * 48, b >= whole
                o.append(f'<g{" class=%sk%s style=%sanimation-delay:%.2fs%s" % (chr(34), chr(34), chr(34), b*.12, chr(34)) if extra else ""}><rect x="{x}" y="{y-4}" width="43" height="32" rx="3" fill="{RED if extra else SEA}"/>'
                         + t(x + 21.5, y + 18, f"{byte:02X}", 18, PAPER, True, MONO, "middle") + "</g>")
            o.append(t(812, y + 19, f"{len(data)} bytes", 19, INK, True, anchor="end"))
    return svg(840, 372, "The same letter stored two ways. Japanese ga is 3 bytes in NFC and 6 in NFD. Tamil ko is 6 bytes in NFC and 9 in NFD.", "".join(o))


# --------------------------------------------------------- captain's log
def captains_log(commits):
    rows = commits[:5]
    h = 88 + 42 * max(len(rows), 1)
    o = [f'<rect width="840" height="{h}" rx="4" fill="{SAND}"/><path d="M44 0V{h}" stroke="{RED}" stroke-width="2" opacity=".6"/>',
         t(64, 46, "Latest from the ship", 26, INK, True)]
    for i, (when, repo, msg) in enumerate(rows):
        y = 88 + i * 42
        msg = msg if len(msg) <= 48 else msg[:46].rstrip() + "\u2026"
        o += [f'<path d="M64 {y+13}h748" stroke="{INK}" opacity=".18"/>', t(64, y, f"{dt.date.fromisoformat(when[:10]):%b %d}", 16, RED, True, SANS),
              t(130, y, escape(repo), 18, INK, True), t(352, y, escape(msg), 17, INK, font=SANS)]
    return svg(840, h, "Latest commits: " + "; ".join(escape(f"{r}: {m}") for _, r, m in rows), "".join(o))
