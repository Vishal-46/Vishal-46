"""Static drawings for the profile README: sea chart, project cards, skills, quote."""

PAPER, INK, SEA, FOAM = "#efe1c3", "#4a3322", "#2f6b78", "#8fbcc0"
SKY, RED, STRAW, SAND, LEAF, NIGHT = "#bcd9dc", "#b5382c", "#ebbd58", "#e6cf9c", "#5b8a5a", "#1c3440"
SERIF = "Georgia, 'Times New Roman', 'Liberation Serif', serif"
SANS = "'Segoe UI', Helvetica, Arial, 'Liberation Sans', sans-serif"


def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
            f'aria-labelledby="t"><title id="t">{title}</title>{body}</svg>\n')


def t(x, y, s, size, fill=INK, bold=False, font=SERIF, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-family="{font}" '
            f'font-weight="{700 if bold else 400}" text-anchor="{anchor}">{s}</text>')


def ship(x, y, k=1, sail=PAPER, hull=INK):
    """Small ship; (x, y) is the middle of the waterline."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M0 -14V-78" stroke="{hull}" stroke-width="4"/>'
            f'<path d="M0 -78l20 6l-20 6z" fill="{RED}"/>'
            f'<path d="M-25 -62h50q7 18 0 38h-50q7 -20 0 -38z" fill="{sail}"/>'
            f'<ellipse cx="3" cy="-37" rx="15" ry="3.5" fill="#dba63f"/>'
            f'<path d="M-6 -38q0 -13 9 -13t9 13z" fill="{STRAW}"/>'
            f'<path d="M-6 -38v-4h18v4z" fill="{RED}"/>'
            f'<path d="M-42 -20h12v6h54v-10h18q-2 24 -16 28h-50q-14 -4 -18 -24z" fill="{hull}"/></g>')


def waves(points, colour=FOAM, opacity=.55):
    d = "".join(f"M{x} {y}q7 -7 14 0t14 0" for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="2.5" stroke-linecap="round" opacity="{opacity}"/>'


# ------------------------------------------------------------- sea chart
STOPS = [
    ("StudAI", "UI/UX, AI intern", "Jun \u2013 Sep 2025"),
    ("Toastmasters", "VP Education", "2025 \u2013 2026"),
    ("Scopio", "Co-founder, COO", "2025 \u2013 2026"),
    ("LLM research", "NFC vs NFD study", "Now"),
    ("Master\u2019s", "Research proposal", "Next"),
]
SPOTS = [(92, 150), (256, 112), (420, 158), (584, 116), (748, 150)]


def island(x, y):
    return (f'<ellipse cx="{x}" cy="{y}" rx="60" ry="17" fill="{FOAM}" opacity=".35"/>'
            f'<path d="M{x-48} {y}q12 -24 48 -24t48 24q-48 14 -96 0z" fill="{SAND}"/>')


def chart():
    o = [f'<rect width="840" height="300" rx="4" fill="{SEA}"/>',
         f'<rect x="14" y="14" width="812" height="272" fill="none" stroke="{FOAM}" stroke-width="1.5" opacity=".6"/>',
         waves([(150, 52), (322, 200), (330, 48), (492, 62), (660, 50), (660, 192), (164, 214), (494, 226), (30, 60)])]
    route = "M92 142C150 140 170 98 256 98C345 96 350 150 420 150C490 150 500 104 584 104C672 102 680 142 748 142"
    o.append(f'<path d="{route}" fill="none" stroke="{PAPER}" stroke-width="3" stroke-dasharray="3 11" stroke-linecap="round"/>')
    for i, (x, y) in enumerate(SPOTS):
        if i != 3:
            o.append(island(x, y))
    x, y = SPOTS[0]  # palm
    o.append(f'<path d="M{x} {y-20}q-3 -24 6 -44" fill="none" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M{x+6} {y-64}q-18 -16 -36 2q20 -4 36 -2zq-16 0 -22 20q14 -12 22 -20zq18 -16 36 2q-20 -4 -36 -2zq16 0 22 20q-14 -12 -22 -20zq-6 -16 6 -26q2 14 -6 26z" fill="{LEAF}" stroke="{LEAF}" stroke-width="3" stroke-linejoin="round"/>')
    x, y = SPOTS[1]  # microphone
    o.append(f'<path d="M{x} {y-18}v-34" stroke="{INK}" stroke-width="5"/><rect x="{x-9}" y="{y-74}" width="18" height="28" rx="9" fill="{RED}"/>'
             f'<path d="M{x-15} {y-60}q0 18 15 18t15 -18" fill="none" stroke="{INK}" stroke-width="3"/>')
    x, y = SPOTS[2]  # flag
    o.append(f'<path d="M{x-12} {y-18}v-58" stroke="{INK}" stroke-width="5"/><path d="M{x-10} {y-76}h44l-10 14l10 14h-44z" fill="{STRAW}"/>')
    o.append(ship(584, 122, 1.0))
    x, y = SPOTS[4]  # X marks the spot
    o.append(f'<path d="M{x-15} {y-46}l30 26m0 -26l-30 26" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>')
    for (x, y), (name, role, when) in zip(SPOTS, STOPS):
        o.append(t(x, y + 44, name, 21, PAPER, True, anchor="middle"))
        o.append(t(x, y + 67, role, 16, PAPER, font=SANS, anchor="middle"))
        o.append(t(x, y + 89, when, 15, STRAW, True, SANS, "middle"))
    return svg(840, 300, "Sea chart of my experience: " + "; ".join(", ".join(s) for s in STOPS), "".join(o))


# ---------------------------------------------------------- project cards
def pic_pulse():
    bars = [(24, 62, 26, RED), (44, 50, 30, STRAW), (64, 56, 22, RED), (84, 34, 32, STRAW), (104, 22, 30, STRAW)]
    return (f'<rect width="128" height="128" fill="{SKY}"/><rect y="98" width="128" height="30" fill="{SEA}"/>'
            + "".join(f'<path d="M{x} {y-9}v{h+18}" stroke="{INK}" stroke-width="2.5"/><rect x="{x-6}" y="{y}" width="12" height="{h}" fill="{c}"/>'
                      for x, y, h, c in bars) + waves([(16, 114), (58, 112), (94, 116)]))


def pic_tutor():
    return (f'<rect width="128" height="128" fill="{STRAW}"/><rect x="16" y="28" width="96" height="62" rx="8" fill="{RED}"/>'
            f'<path d="M54 44l26 15l-26 15z" fill="{PAPER}"/><path d="M24 104h80M24 115h52" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')


def pic_dataset():
    grid = "".join(f'<rect x="{18+c*24}" y="{22+r*18}" width="20" height="14" fill="{INK if r == 0 else (RED if (r, c) == (2, 2) else PAPER)}"/>'
                   for r in range(5) for c in range(4))
    return (f'<rect width="128" height="128" fill="{SEA}"/>{grid}<path d="M94 88l20 24" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="77" cy="66" r="27" fill="{SKY}" fill-opacity=".35" stroke="{STRAW}" stroke-width="7"/>')


def pic_clinic():
    return (f'<rect width="128" height="128" fill="{SKY}"/><path d="M46 44v-12q0 -6 6 -6h24q6 0 6 6v12" fill="none" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="18" y="44" width="92" height="62" rx="8" fill="{INK}"/><circle cx="64" cy="75" r="23" fill="{PAPER}"/>'
            f'<path d="M64 61v28M50 75h28" stroke="{RED}" stroke-width="9"/>')


def pic_cnn():
    def face(x, y, fill, mouth):
        return (f'<circle cx="{x}" cy="{y}" r="27" fill="{fill}"/><circle cx="{x-9}" cy="{y-6}" r="3.5" fill="{INK}"/>'
                f'<circle cx="{x+9}" cy="{y-6}" r="3.5" fill="{INK}"/><path d="{mouth}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>')
    return (f'<rect width="128" height="128" fill="{RED}"/>' + face(42, 44, STRAW, "M31 50q11 13 22 0")
            + face(86, 86, FOAM, "M76 99q10 -11 20 0"))


def pic_notebook():
    return (f'<rect width="128" height="128" fill="{LEAF}"/><path d="M64 38q-24 -14 -48 -6v64q24 -8 48 6q24 -14 48 -6v-64q-24 -8 -48 6z" fill="{PAPER}"/>'
            f'<path d="M64 38v64M26 48q14 -3 28 3M26 62q14 -3 28 3M26 76q14 -3 28 3" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M76 84l12 -26l14 22z" fill="{STRAW}"/><path d="M92 28v24l6 -6l6 6v-23z" fill="{RED}"/>')


PROJECTS = [
    ("pulse", "Pulse", ("Streaming pipeline for", "NSE stock market data"), "Kafka, PySpark", pic_pulse),
    ("youtube-tutor", "YouTube Tutor", ("RAG app that answers", "questions about a video"), "LangChain, FAISS", pic_tutor),
    ("dataset-analyser", "Dataset Analyser", ("Quality checks, charts", "and a first model"), "Streamlit, scikit-learn", pic_dataset),
    ("hepziba", "Hepziba", ("Chest clinic platform,", "from booking to bill"), "Node.js, PostgreSQL", pic_clinic),
    ("cnn", "Happy or Sad", ("My first CNN, an", "image classifier"), "TensorFlow, Keras", pic_cnn),
    ("studio-notebook", "Studio Notebook", ("Sketches and notes for", "people who design spaces"), "FastAPI, SQLAlchemy", pic_notebook),
]


def card(name, lines, stack, pic):
    body = (f'<rect width="412" height="172" rx="4" fill="{PAPER}"/>'
            f'<rect x="8" y="8" width="396" height="156" fill="none" stroke="{INK}" stroke-width="1.5"/>'
            f'<svg x="22" y="22" width="128" height="128" viewBox="0 0 128 128">{pic()}</svg>'
            f'<rect x="22" y="22" width="128" height="128" fill="none" stroke="{INK}" stroke-width="3"/>'
            + t(168, 50, name, 26, INK, True)
            + t(168, 80, lines[0], 17, INK, font=SANS) + t(168, 102, lines[1], 17, INK, font=SANS)
            + f'<path d="M168 118h220" stroke="{INK}" stroke-width="1.5" opacity=".5"/>'
            + t(168, 143, stack, 16, RED, True, SANS))
    return svg(412, 172, f"{name}: {' '.join(lines)}. {stack}", body)


# ---------------------------------------------------------------- skills
SKILLS = [
    ("LLMs", ("Evaluation", "RAG", "Fine-tuning", "LangChain")),
    ("Machine learning", ("PyTorch", "TensorFlow", "scikit-learn", "Neural networks")),
    ("Data", ("Python, SQL", "PySpark, Kafka", "Pandas, Plotly", "Power BI")),
    ("Backend", ("FastAPI", "Node.js", "PostgreSQL", "Docker")),
]


def skills():
    o = [f'<rect width="840" height="216" rx="4" fill="{INK}"/>']
    for i, (head, items) in enumerate(SKILLS):  # four crates in the hold
        x = 16 + i * 204
        o.append(f'<rect x="{x}" y="16" width="196" height="184" fill="{SAND}"/>'
                 f'<rect x="{x}" y="16" width="196" height="44" fill="{STRAW}"/>'
                 f'<path d="M{x} 60h196" stroke="{INK}" stroke-width="3"/>')
        o += [f'<circle cx="{x+cx}" cy="{cy}" r="2.5" fill="{INK}"/>' for cx in (9, 187) for cy in (26, 50, 191)]
        o.append(t(x + 98, 45, head, 18, INK, True, anchor="middle"))
        o += [t(x + 98, 91 + j * 29, s, 18, INK, font=SANS, anchor="middle") for j, s in enumerate(items)]
    return svg(840, 216, "Skills. " + ". ".join(f"{h}: {', '.join(i)}" for h, i in SKILLS), "".join(o))


# ----------------------------------------------------------------- quote
def quote():
    stars = [(60, 40), (160, 28), (268, 44), (390, 58), (500, 30), (640, 40), (800, 120), (780, 36)]
    o = [f'<rect width="840" height="240" rx="4" fill="{NIGHT}"/>',
         "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="{PAPER}"/>' for x, y in stars),
         f'<circle cx="560" cy="84" r="28" fill="{PAPER}"/>',
         f'<path d="M0 190h840v46q0 4 -4 4h-832q-4 0 -4 -4z" fill="{SEA}"/>',
         waves([(40, 214), (180, 222), (330, 210), (480, 224), (780, 214)]),
         f'<style>.s{{animation:s 5s ease-in-out infinite alternate;transform-origin:690px 200px}}@keyframes s{{from{{transform:rotate(-3deg)}}to{{transform:rotate(3deg)}}}}@media(prefers-reduced-motion:reduce){{.s{{animation:none}}}}</style><g class="s">{ship(690, 200, 1.25, hull="#0f1d24")}</g>',
         t(48, 100, "He who has a why to live", 32, PAPER, True),
         t(48, 140, "can bear almost any how.", 32, PAPER, True),
         t(48, 172, "Friedrich Nietzsche", 18, STRAW, font=SANS)]
    return svg(840, 240, "He who has a why to live can bear almost any how. Friedrich Nietzsche", "".join(o))


def build(out):
    (out / "projects").mkdir(parents=True, exist_ok=True)
    for name, draw in (("voyage", chart), ("skills", skills), ("quote", quote)):
        (out / f"{name}.svg").write_text(draw(), encoding="utf-8")
    for slug, name, lines, stack, pic in PROJECTS:
        (out / "projects" / f"{slug}.svg").write_text(card(name, lines, stack, pic), encoding="utf-8")
