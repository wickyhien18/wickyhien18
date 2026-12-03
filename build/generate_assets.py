#!/usr/bin/env python3
"""
Regenerates every SVG in ../assets from the PROFILE data below.

Usage:   python generate_assets.py
Needs:   pip install Pillow     (only used to measure text so lines wrap correctly)

Edit the DATA section, run the script, commit the changed SVGs.
The README references the files by name, so no README change is needed
unless you add or remove a card.
"""
from pathlib import Path
from xml.sax.saxutils import escape
from PIL import ImageFont

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

# =============================== DATA ===============================
# --- Project cards (the four equal-size cards, in README order) ---
# suit: spade | heart | diamond | club
PROJECTS = [
    dict(slug="wire-search", suit="spade", tag="AI SYSTEM", title="Wire Search",
         desc="A Perplexity-style answer engine: live web search, numbered sources and clickable [n] citations.",
         label="KEY RESULT", key="Relevance cut-off (0.20) set from 82 measured results.",
         chips=["Python", "FastAPI", "Next.js", "Redis", "Groq", "Tavily"]),
    dict(slug="handwriting-ocr", suit="heart", tag="MACHINE LEARNING · TEAM", title="Handwriting OCR + diacritics",
         desc="Team project (Nov 2026). I own the evaluation: data splits, leakage control and metrics.",
         label="KEY RESULT", key="Diacritics are only 11.3% of OCR errors, so the corrector made CER worse (12.27% → 13.72%). Reported as a negative result.",
         chips=["Python", "PyTorch", "CTC", "Colab"]),
    dict(slug="pharmacy-wicky", suit="diamond", tag="FULL-STACK", title="Pharmacy Wicky",
         desc="Full-stack pharmacy platform: 40+ REST endpoints, JWT and RBAC, VNPAY payments.",
         label="KEY RESULT", key="Redis cache-aside cut average API response time by 84%.",
         chips=["Node.js", "Express", "PostgreSQL", "Prisma", "Redis", "React"]),
    dict(slug="ai-agent-secretary", suit="club", tag="AGENT · WORK IN PROGRESS", title="AI Agent Secretary",
         desc="A terminal coding agent (LangGraph) with human approval before any write or code execution.",
         label="HOW IT IS EVALUATED", key="Graded by an evaluation harness on the files it leaves on disk, not on what it says.",
         chips=["Python", "LangGraph", "Chroma", "Docker"]),
]
# --- Wide card under the grid ---
WIDE = dict(slug="ai-invoice-accounting", suit="diamond", tag="TEAM GRADUATION PROJECT", title="AI Invoice Accounting",
            desc="AI-assisted invoice data entry for accountants.",
            label="MY PART", key="I work on the OCR stage that reads invoices.",
            chips=["Python", "FastAPI", "PaddleOCR", "React"])

# --- Three pillars under the About text ---
PILLARS = [("spade", "AI systems", "RAG, agents and citation-grounded answers."),
           ("heart", "Evaluation", "Tests, leakage checks and honest results."),
           ("diamond", "Backend foundation", "APIs, auth, databases and caching.")]

# --- Roadmap map. state: done | current | ahead | boss ---
MAP_NODES = {
    "backend": dict(x=90,  y=150, state="done",    name="Backend foundation", sub="APIs, auth, databases, caching"),
    "llm":     dict(x=270, y=105, state="done",    name="LLM applications",   sub="RAG, agents, citations"),
    "eval":    dict(x=270, y=195, state="done",    name="Evaluation",         sub="Tests, leakage checks"),
    "ml":      dict(x=450, y=150, state="current", name="ML foundations",     sub="Python, linear algebra, probability"),
    "devops":  dict(x=630, y=105, state="ahead",   name="Docker and CI/CD",   sub="Toward DevOps"),
    "depend":  dict(x=630, y=195, state="ahead",   name="Dependable LLM apps", sub="From demo to dependable"),
    "boss":    dict(x=810, y=150, state="boss",    name="AI Engineer",        sub="The goal"),
}
MAP_EDGES = [("backend", "llm"), ("backend", "eval"), ("llm", "ml"), ("eval", "ml"),
             ("ml", "devops"), ("ml", "depend"), ("devops", "boss"), ("depend", "boss")]

# --- Toolkit: (name, monogram[, small note]) ---
TOOLKIT = [
    ("LLM apps",         [("RAG", "RAG"), ("Agents", "AG"), ("LangChain", "LC"), ("LangGraph", "LG"),
                          ("Qdrant", "Qd"), ("Chroma", "Ch"), ("Prompting", "Pmt")]),
    ("ML & evaluation",  [("PyTorch", "Pt"), ("scikit-learn", "sk"), ("CRNN-CTC", "CTC"), ("PaddleOCR", "OCR"),
                          ("Evaluation", "Ev")]),
    ("Backend",          [("FastAPI", "FA"), ("Express", "Ex"), ("REST", "API"), ("JWT / RBAC", "JWT"),
                          ("Layered arch.", "Arc")]),
    ("Data",             [("PostgreSQL", "Pg"), ("Prisma", "Pr"), ("Redis", "Rd"), ("SQLite", "SQL")]),
    ("Frontend",         [("React", "Re"), ("Next.js", "Nx"), ("Tailwind", "Tw")]),
    ("Tooling",          [("Git", "Git"), ("GH Actions", "CI"), ("Docker", "Dk"), ("Postman", "Pm"),
                          ("Supabase", "Sb")]),
    ("Languages",        [("Python", "Py"), ("JavaScript", "JS"), ("TypeScript", "TS", "basic"), ("SQL", "SQL")]),
]

# --- Hero ---
HERO = dict(tag="NEW RUN  ·  AI ENGINEER IN TRAINING",
            name="Giáp Minh Hiển",
            line="I build LLM applications and measure whether they actually work.",
            chips=["LLM applications", "Evaluation", "Backend foundation"],
            cards=[("spade", "LLM"), ("heart", "EVAL"), ("diamond", "API")])

# --- Buttons ---
BUTTONS = [("btn-linkedin", "LinkedIn"), ("btn-email", "Email"), ("btn-repos", "Repositories")]

FOOTER = dict(big="GG. Start another run.", small="Thanks for reading")
# ============================= END DATA =============================

# ------------------------------ theme ------------------------------
BG, PANEL, BORDER = "#0e1f1b", "#143029", "#25483f"
GOLD, RED = "#f2b134", "#e5484d"
CREAM, MUTED = "#f4efe2", "#9db4aa"
CARD_FACE, CARD_EDGE, CARD_INK = "#f7f1e1", "#d9cfb6", "#1b2a26"
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"

SUITS = {
    "spade":   "M12 2C12 2 3 9 3 14c0 3 2.5 5 5 5 1.5 0 2.8-.7 3.5-1.8C11.2 19.5 10.2 21 8.5 22h7c-1.7-1-2.7-2.5-3-4.8.7 1.1 2 1.8 3.5 1.8 2.5 0 5-2 5-5 0-5-9-12-9-12z",
    "heart":   "M12 21C5 15 2 11 2 7.5 2 4.5 4.4 2.5 7 2.5c2 0 4 1.2 5 3 1-1.8 3-3 5-3 2.6 0 5 2 5 5 0 3.5-3 7.5-10 13.5z",
    "diamond": "M12 2l9 10-9 10-9-10z",
    "club":    "M12 2.5a4.5 4.5 0 0 0-3.2 7.7A4.5 4.5 0 1 0 11 17c-.2 2-1 3.5-2.5 5h7c-1.5-1.5-2.3-3-2.5-5a4.5 4.5 0 1 0 2.2-6.8A4.5 4.5 0 0 0 12 2.5z",
}
SUIT_COLOR = {"spade": CREAM, "club": CREAM, "heart": RED, "diamond": RED}
SUIT_COLOR_ON_FACE = {"spade": CARD_INK, "club": CARD_INK, "heart": "#d6333a", "diamond": "#d6333a"}

def symbols():
    return "<defs>" + "".join(f'<symbol id="{k}" viewBox="0 0 24 24"><path d="{v}"/></symbol>' for k, v in SUITS.items()) + "</defs>"

def suit(name, x, y, size, fill, extra=""):
    return f'<use href="#{name}" x="{x}" y="{y}" width="{size}" height="{size}" fill="{fill}" {extra}/>'

# --------------------------- text measuring ---------------------------
_FONT_PATHS = {
    False: ["/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", "C:/Windows/Fonts/arial.ttf",
            "/Library/Fonts/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
    True:  ["/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
            "/Library/Fonts/Arial Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
}
_cache = {}
SAFE = 1.06   # safety margin: viewers may substitute a slightly wider font

def _font(bold):
    if bold not in _cache:
        for p in _FONT_PATHS[bold]:
            try:
                _cache[bold] = ImageFont.truetype(p, 40); break
            except OSError:
                continue
        else:
            _cache[bold] = None
    return _cache[bold]

def width(text, size, bold=False):
    f = _font(bold)
    if f is None:
        return len(text) * size * (0.60 if bold else 0.56) * SAFE
    return f.getlength(text) / 40 * size * SAFE

def wrap(text, size, maxw, bold=False):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if width(t, size, bold) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines

def T(x, y, s, size, fill, bold=False, anchor="start", spacing=None, extra=""):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}"'
            f'{" font-weight=\"700\"" if bold else ""}{sp} fill="{fill}" {extra}>{escape(s)}</text>')

def svg(w, h, body, title, desc, style=""):
    st = f"<style>{style}</style>" if style else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>{st}'
            f'{symbols()}{body}</svg>')

def save(name, content):
    (OUT / name).write_text(content, encoding="utf-8")

REDUCE = "@media (prefers-reduced-motion: reduce){.bob,.pulse{animation:none!important}}"

# ------------------------------- cards -------------------------------
def card(p, W=440, DL=2, KL=3, rows=2, pad=24):
    inner = W - 2 * pad
    chips_h, gap = 26, 8
    dl = wrap(p["desc"], 14, inner)
    assert len(dl) <= DL, (p["title"], "description too long", dl)
    kl = wrap(p["key"], 15, inner - 40, True)
    assert len(kl) <= KL, (p["title"], "key text too long", kl)
    assert len(wrap(p["title"], 22, inner - 30, True)) == 1, (p["title"], "title too long")
    by = 98 + (DL - 1) * 20 + 26
    bh = 48 + (KL - 1) * 20 + 16
    cy = by + bh + 18
    H = cy + rows * chips_h + (rows - 1) * 8 + 22
    o = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>',
         suit(p["suit"], W - pad - 20, 18, 20, SUIT_COLOR[p["suit"]]),
         f'<rect x="{pad}" y="26" width="7" height="7" fill="{RED}" transform="rotate(45 {pad+3.5} 29.5)"/>',
         T(pad + 16, 34, p["tag"], 12, GOLD, spacing=1.6),
         T(pad, 68, p["title"], 22, CREAM, True)]
    for i, l in enumerate(dl):
        o.append(T(pad, 98 + i * 20, l, 14, MUTED))
    o += [f'<rect x="{pad}" y="{by}" width="{inner}" height="{bh}" rx="8" fill="{PANEL}"/>',
          f'<rect x="{pad}" y="{by}" width="4" height="{bh}" rx="2" fill="{GOLD}"/>',
          T(pad + 20, by + 24, p["label"], 11, GOLD, spacing=1.6)]
    for i, l in enumerate(kl):
        o.append(T(pad + 20, by + 48 + i * 20, l, 15, CREAM, True))
    x, y, used = pad, cy, 1
    for c in p["chips"]:
        cw = width(c, 12.5, True) + 22
        if x + cw > W - pad:
            x, y, used = pad, y + chips_h + 8, used + 1
        o.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{chips_h}" rx="7" fill="{PANEL}" stroke="{GOLD}" stroke-opacity="0.8"/>')
        o.append(T(f"{x+cw/2:.1f}", y + 17.5, c, 12.5, CREAM, True, "middle"))
        x += cw + gap
    assert used <= rows, (p["title"], "chips need more rows", used)
    desc = f'{p["desc"]} {p["label"].capitalize()}: {p["key"]} Stack: {", ".join(p["chips"])}.'
    save(f'card-{p["slug"]}.svg', svg(W, H, "".join(o), p["title"], desc))

# ------------------------------- hero --------------------------------
def hero():
    W, H = 900, 280
    h = HERO
    o = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>']
    for (x, y, sx, sy) in [(14, 14, 1, 1), (886, 14, -1, 1), (14, 266, 1, -1), (886, 266, -1, -1)]:
        o.append(f'<path d="M{x} {y+20*sy} V{y} H{x+20*sx}" stroke="{RED}" stroke-width="1.5" fill="none" stroke-linecap="square"/>')
    o.append(f'<rect x="48" y="52" width="8" height="8" fill="{RED}" transform="rotate(45 52 56)"/>')
    o.append(T(66, 61, h["tag"], 14, GOLD, spacing=1.8))
    o.append(T(48, 128, h["name"], 54, CREAM, True))
    for i, l in enumerate(wrap(h["line"], 19, 420)):
        o.append(T(48, 166 + i * 25, l, 19, MUTED))
    x = 48
    for c in h["chips"]:
        cw = width(c, 13, True) + 26
        o.append(f'<rect x="{x:.1f}" y="206" width="{cw:.1f}" height="30" rx="8" fill="{PANEL}" stroke="{GOLD}" stroke-opacity="0.85"/>')
        o.append(T(f"{x+cw/2:.1f}", 226, c, 13, CREAM, True, "middle"))
        x += cw + 10
    # card fan
    fan = [(650, 256, -9, h["cards"][0], "b1"), (814, 256, 9, h["cards"][2], "b3"), (732, 248, 0, h["cards"][1], "b2")]
    for (px, py, ang, (sname, word), cls) in fan:
        col = SUIT_COLOR_ON_FACE[sname]
        o.append(f'<g transform="translate({px} {py}) rotate({ang})"><g class="bob {cls}">'
                 f'<rect x="-46" y="-130" width="92" height="130" rx="10" fill="{CARD_FACE}" stroke="{CARD_EDGE}"/>'
                 + suit(sname, -38, -122, 15, col)
                 + suit(sname, 23, -23, 15, col, 'transform="rotate(180 30.5 -15.5)"')
                 + suit(sname, -18, -106, 36, col)
                 + T(0, -38, word, 16, CARD_INK, True, "middle", spacing=0.5)
                 + '</g></g>')
    style = (".bob{animation:bob 3.4s ease-in-out infinite}.b2{animation-delay:-1.1s}.b3{animation-delay:-2.2s}"
             "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}" + REDUCE)
    desc = f'{h["tag"].title()}. {h["name"]}. {h["line"]} Focus: {", ".join(h["chips"])}.'
    save("hero.svg", svg(W, H, "".join(o), f'{h["name"]}: AI engineer in training', desc, style))

# ------------------------------ pillars ------------------------------
def pillars():
    W, H, gap = 900, 128, 20
    pw = (W - 2 * gap) / 3
    o = []
    for i, (s, title, text) in enumerate(PILLARS):
        x = i * (pw + gap)
        o.append(f'<rect x="{x+0.5:.1f}" y="0.5" width="{pw-1:.1f}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>')
        o.append(f'<rect x="{x+16:.1f}" y="0" width="{pw-32:.1f}" height="3" rx="1.5" fill="{RED if s in ("heart","diamond") else GOLD}"/>')
        o.append(suit(s, f"{x+20:.1f}", 24, 22, SUIT_COLOR[s]))
        o.append(T(f"{x+54:.1f}", 42, title, 18, CREAM, True))
        for j, l in enumerate(wrap(text, 14, pw - 40)[:2]):
            o.append(T(f"{x+20:.1f}", 76 + j * 20, l, 14, MUTED))
    desc = " ".join(f"{t}: {x}" for _, t, x in PILLARS)
    save("pillars.svg", svg(W, H, "".join(o), "Focus areas", desc))

# -------------------------------- map --------------------------------
def roadmap():
    W, H = 900, 292
    N = MAP_NODES
    o = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>',
         f'<rect x="40" y="31" width="8" height="8" fill="{RED}" transform="rotate(45 44 35)"/>',
         T(58, 40, "CURRENT RUN", 13, GOLD, spacing=1.8),
         T(58, 62, "Floor map: what I have cleared and what I am working toward", 14, MUTED)]
    # legend
    lx = W - 40
    for label, kind in reversed([("cleared", "done"), ("in progress", "current"), ("ahead", "ahead")]):
        tw = width(label, 12)
        lx -= tw
        o.append(T(f"{lx:.1f}", 40, label, 12, MUTED))
        lx -= 16
        if kind == "done":
            o.append(f'<circle cx="{lx:.1f}" cy="36" r="6" fill="{GOLD}"/>')
        elif kind == "current":
            o.append(f'<circle cx="{lx:.1f}" cy="36" r="6" fill="{RED}"/>')
        else:
            o.append(f'<circle cx="{lx:.1f}" cy="36" r="5.5" fill="none" stroke="{MUTED}" stroke-dasharray="3 2"/>')
        lx -= 22
    # edges
    for a, b in MAP_EDGES:
        A, B = N[a], N[b]
        xm = (A["x"] + B["x"]) / 2
        travelled = A["state"] == "done" and B["state"] in ("done", "current")
        style = f'stroke="{GOLD}" stroke-width="2.5"' if travelled else f'stroke="{MUTED}" stroke-opacity="0.55" stroke-width="2" stroke-dasharray="6 6"'
        o.append(f'<path d="M{A["x"]} {A["y"]} C{xm} {A["y"]} {xm} {B["y"]} {B["x"]} {B["y"]}" fill="none" {style}/>')
    # nodes
    for k, n in N.items():
        x, y, st = n["x"], n["y"], n["state"]
        if st == "done":
            o.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{GOLD}"/>')
            o.append(f'<path d="M{x-8} {y} L{x-2} {y+6} L{x+9} {y-7}" stroke="{BG}" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
            r = 22
        elif st == "current":
            o.append(f'<circle class="pulse" cx="{x}" cy="{y}" r="22" fill="{RED}" fill-opacity="0.35" style="transform-box:fill-box;transform-origin:center"/>')
            o.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{RED}"/>')
            o.append(f'<path d="M{x-5} {y-9} L{x+9} {y} L{x-5} {y+9}Z" fill="{CREAM}"/>')
            r = 22
        elif st == "ahead":
            o.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{PANEL}" stroke="{MUTED}" stroke-width="2" stroke-dasharray="5 4"/>')
            o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{MUTED}"/>')
            r = 22
        else:  # boss
            o.append(f'<circle cx="{x}" cy="{y}" r="32" fill="{PANEL}" stroke="{RED}" stroke-width="3"/>')
            o.append(f'<circle cx="{x}" cy="{y}" r="26" fill="none" stroke="{GOLD}" stroke-width="1.5" stroke-dasharray="2 4"/>')
            o.append(T(x, y + 7, "AI", 20, CREAM, True, "middle"))
            r = 32
        o.append(T(x, y + r + 21, n["name"], 13.5, CREAM, True, "middle"))
        for j, l in enumerate(wrap(n["sub"], 11.5, 150)):
            o.append(T(x, y + r + 38 + j * 15, l, 11.5, MUTED, False, "middle"))
    style = (".pulse{animation:pulse 2.2s ease-out infinite}"
             "@keyframes pulse{0%{transform:scale(1);opacity:.7}100%{transform:scale(1.7);opacity:0}}" + REDUCE)
    desc = "Roadmap. Cleared: " + ", ".join(n["name"] for n in N.values() if n["state"] == "done") + \
           ". In progress: " + ", ".join(n["name"] for n in N.values() if n["state"] == "current") + \
           ". Ahead: " + ", ".join(n["name"] for n in N.values() if n["state"] in ("ahead", "boss")) + "."
    save("map.svg", svg(W, H, "".join(o), "Current run: roadmap", desc, style))

# ------------------------------ toolkit ------------------------------
def toolkit():
    W = 900
    LBL, PITCH, TILE, ROWH, TOP = 40, 94, 56, 104, 30
    first_x = 230
    H = TOP * 2 + len(TOOLKIT) * ROWH - 28
    o = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>']
    for ri, (cat, items) in enumerate(TOOLKIT):
        y = TOP + ri * ROWH
        o.append(f'<rect x="{LBL}" y="{y+TILE/2-4}" width="8" height="8" fill="{RED}" transform="rotate(45 {LBL+4} {y+TILE/2})"/>')
        for j, l in enumerate(wrap(cat, 16, 150, True)):
            o.append(T(LBL + 20, y + TILE / 2 + 5 + j * 19 - (9 if len(wrap(cat, 16, 150, True)) > 1 else 0), l, 16, GOLD, True))
        if ri < len(TOOLKIT) - 1:
            o.append(f'<rect x="{LBL}" y="{y+ROWH-18}" width="{W-2*LBL}" height="1" fill="{BORDER}"/>')
        assert len(items) <= 7, cat
        for i, it in enumerate(items):
            name, mono = it[0], it[1]
            note = it[2] if len(it) > 2 else None
            cx = first_x + i * PITCH + TILE / 2
            o.append(f'<rect x="{cx-TILE/2:.1f}" y="{y}" width="{TILE}" height="{TILE}" rx="12" fill="{PANEL}" stroke="{GOLD}" stroke-width="1.5"/>')
            fs = 22 if len(mono) <= 2 else 17
            o.append(T(f"{cx:.1f}", f"{y+TILE/2+fs*0.35:.1f}", mono, fs, GOLD, True, "middle"))
            nf = 13
            while width(name, nf, True) > PITCH - 8:
                nf -= 0.5
            o.append(T(f"{cx:.1f}", y + TILE + 19, name, nf, CREAM, True, "middle"))
            if note:
                o.append(T(f"{cx:.1f}", y + TILE + 33, note, 11, MUTED, False, "middle"))
    desc = "Toolkit. " + "; ".join(f"{c}: " + ", ".join(i[0] + (f' ({i[2]})' if len(i) > 2 else "") for i in items) for c, items in TOOLKIT) + "."
    save("toolkit.svg", svg(W, H, "".join(o), "Toolkit", desc))

# ------------------- divider, footer, buttons -------------------
def divider():
    body = (f'<defs><linearGradient id="a" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="1" stop-color="{GOLD}" stop-opacity="1"/></linearGradient>'
            f'<linearGradient id="b" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="1"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient></defs>'
            f'<rect x="60" y="11" width="370" height="2" fill="url(#a)"/><rect x="470" y="11" width="370" height="2" fill="url(#b)"/>'
            f'<rect x="446" y="8" width="8" height="8" fill="{RED}" transform="rotate(45 450 12)"/>'
            f'<rect x="431" y="10" width="4" height="4" fill="{GOLD}" opacity="0.7" transform="rotate(45 433 12)"/>'
            f'<rect x="465" y="10" width="4" height="4" fill="{GOLD}" opacity="0.7" transform="rotate(45 467 12)"/>')
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 24" width="900" height="24" role="presentation" aria-hidden="true">{body}</svg>')
    save("divider.svg", s)

def footer():
    W, H = 900, 128
    o = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>']
    for i, s in enumerate(["spade", "heart", "diamond", "club"]):
        o.append(suit(s, 48 + i * 34, 52, 22, SUIT_COLOR[s]))
        o.append(suit(s, W - 48 - 22 - i * 34, 52, 22, SUIT_COLOR[s]))
    o.append(T(W / 2, 62, FOOTER["big"], 30, CREAM, True, "middle"))
    o.append(T(W / 2, 90, FOOTER["small"], 14, MUTED, False, "middle"))
    save("footer.svg", svg(W, H, "".join(o), FOOTER["big"], f'{FOOTER["big"]} {FOOTER["small"]}.'))

def buttons():
    for slug, label in BUTTONS:
        w = round(width(label, 15) + 60)
        body = (f'<rect x="0.5" y="0.5" width="{w-1}" height="39" rx="8" fill="{PANEL}" stroke="{GOLD}"/>'
                f'<rect x="16" y="16" width="8" height="8" fill="{RED}" transform="rotate(45 20 20)"/>'
                + T(f"{(w+14)/2:.1f}", 25.5, label, 15, CREAM, True, "middle"))
        save(f"{slug}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 40" width="{w}" height="40" role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>{body}</svg>')

if __name__ == "__main__":
    for p in PROJECTS:
        card(p)
    card(WIDE, W=900, DL=1, KL=1, rows=1, pad=28)
    hero(); pillars(); roadmap(); toolkit(); divider(); footer(); buttons()
    print("Generated:", ", ".join(sorted(f.name for f in OUT.glob("*.svg"))))
