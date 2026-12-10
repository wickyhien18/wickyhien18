#!/usr/bin/env python3
"""
Regenerates every SVG in ../assets from the data below.

Usage:   python build/generate_assets.py        (run from the repository root)
Needs:   pip install Pillow     (measures text so lines wrap correctly, and pixelates the hero name)

Routine updates only touch the DATA section. New skill icons live in build/sprites.py.
The art is original pixel art in the spirit of roguelike deckbuilders (Balatro-style cards,
Slay-the-Spire-style cards and floor map, relic-style item tiles). No game art is copied.
"""
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sprites as SP  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

# =============================== DATA ===============================
# --- Project cards (the four equal-size cards, in README order) ---
# suit: spade | heart | diamond | club      art: a sprite key from sprites.py      accent: card colour
PROJECTS = [
    dict(slug="wire-search", suit="spade", accent="#5aa9ff", art="magnifier", tag="AI SYSTEM", title="Wire Search",
         desc="A Perplexity-style answer engine: live web search, numbered sources and clickable [n] citations.",
         label="KEY RESULT", key="Relevance cut-off (0.20) set from 82 measured results.",
         chips=["Python", "FastAPI", "Next.js", "Redis", "Groq", "Tavily"]),
    dict(slug="handwriting-ocr", suit="heart", accent="#ff6670", art="scan", tag="MACHINE LEARNING · TEAM",
         title="Handwriting OCR + diacritics",
         desc="Team project (Nov 2026). I own the evaluation: data splits, leakage control and metrics.",
         label="KEY RESULT", key="Diacritics are only 11.3% of OCR errors, so the corrector made CER worse (12.27% → 13.72%). Reported as a negative result.",
         chips=["Python", "PyTorch", "CTC", "Colab"]),
    dict(slug="pharmacy-wicky", suit="diamond", accent="#f2b134", art="cross", tag="FULL-STACK", title="Pharmacy Wicky",
         desc="Full-stack pharmacy platform: 40+ REST endpoints, JWT and RBAC, VNPAY payments.",
         label="KEY RESULT", key="Redis cache-aside cut average API response time by 84%.",
         chips=["Node.js", "Express", "PostgreSQL", "Prisma", "Redis", "React"]),
    dict(slug="ai-agent-secretary", suit="club", accent="#5fe0a0", art="terminal", tag="AGENT · WORK IN PROGRESS",
        title="AI Agent Secretary",
        desc="A LangGraph assistant for a small pharmacy: every write needs approval, key rules are enforced in code.",
        label="HOW IT IS EVALUATED", key="34 tasks graded on the final database state, not on how the answer is worded.",
        chips=["Python", "LangGraph", "SQLite", "Gemini"]),
]
# --- Wide card under the grid ---
WIDE = dict(slug="ai-invoice-accounting", suit="diamond", accent="#b784ff", art="receipt", tag="TEAM PROJECT",
            title="AI Invoice Accounting",
            desc="AI-assisted invoice data entry for accountants.",
            label="MY PART", key="I work on the OCR stage that reads invoices.",
            chips=["Python", "FastAPI", "PaddleOCR", "React"])

# --- Three pillars under the About text ---
PILLARS = [("spade", "AI systems", "RAG, agents and citation-grounded answers."),
           ("heart", "Evaluation", "Tests, leakage checks and honest results."),
           ("diamond", "Backend foundation", "APIs, auth, databases and caching.")]

# --- Roadmap (floor map). state: done | current | ahead | boss.  "n" is the stage number shown on ahead nodes.
# Stages are listed in order and carry no dates, so they never go stale as a promise.
MAP_TITLE = "FLOOR MAP"
MAP_LINE = "Goal: AI / ML Engineer · MLOps. Shared ops base first, depth after. No dates."
MAP_NODES = {
    "backend": dict(x=72,  y=174, state="done",    name="Backend foundation", sub="APIs, auth, databases, caching"),
    "llm":     dict(x=192, y=108, state="done",    name="LLM apps",           sub="RAG, agents, citations"),
    "eval":    dict(x=192, y=240, state="done",    name="Evaluation",         sub="Tests, leakage checks"),
    "ml":      dict(x=312, y=174, state="current", name="ML foundations",     sub="Python, linear algebra, probability"),
    "s1":      dict(x=432, y=174, state="ahead", n="1", name="First AI role",   sub="Intern or trainee"),
    "s2":      dict(x=552, y=174, state="ahead", n="2", name="Ship and monitor", sub="Docker, CI/CD, deploy, logs"),
    "mlops":   dict(x=672, y=108, state="ahead", n="3", name="MLOps",           sub="Experiments, data and model versions"),
    "devops":  dict(x=672, y=240, state="option",       name="DevOps (optional)", sub="Infra as code, Kubernetes"),
    "boss":    dict(x=808, y=174, state="boss",    name="AI / ML Engineer · MLOps", sub="Stage 4: specialise in platform, models or product", maxw=150),
}
MAP_EDGES = [("backend", "llm"), ("backend", "eval"), ("llm", "ml"), ("eval", "ml"),
             ("ml", "s1"), ("s1", "s2"), ("s2", "mlops"), ("s2", "devops"), ("mlops", "boss"), ("devops", "boss")]

# --- Toolkit: (name, sprite key[, small note]). Every skill is a relic with its own icon and colour. ---
TOOLKIT = [
    ("LLM apps",         [("RAG", "book"), ("Agents", "robot"), ("LangChain", "chain"), ("LangGraph", "graph"),
                          ("Qdrant", "gem"), ("Chroma", "drop"), ("Prompting", "bubble")]),
    ("ML & evaluation",  [("PyTorch", "torch"), ("scikit-learn", "scatter"), ("CRNN-CTC", "wave"),
                          ("PaddleOCR", "scan"), ("Evaluation", "target")]),
    ("Backend",          [("FastAPI", "bolt"), ("Express", "rack"), ("REST", "arrows"), ("JWT / RBAC", "key"),
                          ("Layered arch.", "layers")]),
    ("Data",             [("PostgreSQL", "cylinder"), ("Prisma", "prism"), ("Redis", "cube"), ("SQLite", "feather")]),
    ("Frontend",         [("React", "atom"), ("Next.js", "orb_n"), ("Tailwind", "waves")]),
    ("Tooling",          [("Git", "branch"), ("GH Actions", "gear"), ("Docker", "containers"), ("Postman", "envelope"),
                          ("Supabase", "hex_bolt")]),
    ("Languages",        [("Python", "python"), ("JavaScript", "js"), ("TypeScript", "ts", "basic"), ("SQL", "table")]),
]

# --- Games (name, sprite key, hue comes from the sprite, one-line genre cue) ---
GAMES = [("Balatro", "gcard", "poker roguelike"), ("Slay the Spire", "gspire", "deckbuilder"),
         ("Darkest Dungeon", "glantern", "gothic turn-based RPG"), ("Risk of Rain 2", "grain", "co-op roguelike shooter"),
         ("Megabonk", "ghammer", "3D survivors-like"), ("Tiny Rogues", "gdagger", "action roguelike"),
         ("Absolum", "gshield", "beat 'em up roguelite"), ("Clover Pit", "gclover", "slot-machine roguelike")]

# --- Hero ---
HERO = dict(tag="NEW RUN  ·  AI ENGINEER IN TRAINING",
            name="Giáp Minh Hiển",
            line="I build LLM applications and measure whether they actually work.",
            chips=["LLM applications", "Evaluation", "Backend foundation"],
            cards=[("spade", "AI Engineer"), ("heart", "ML Engineer"), ("diamond", "MLOps")])

# --- Buttons ---
BUTTONS = [("btn-linkedin", "LinkedIn"), ("btn-email", "Email"), ("btn-repos", "Repositories")]

FOOTER = dict(big="GG. Start another run.", small="Thanks for reading")
# ============================= END DATA =============================

# ------------------------------ theme ------------------------------
BG, PANEL, BORDER = "#0e1f1b", "#143029", "#2c5247"
INK = "#07100d"
GOLD, RED = "#f2b134", "#e5484d"
CREAM, MUTED = "#f4efe2", "#9db4aa"
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
SUIT_ON_DARK = {"spade": CREAM, "club": CREAM, "heart": "#ff6670", "diamond": "#ff6670"}
SUIT_ON_FACE = {"spade": "#1d2b3a", "club": "#1d2b3a", "heart": "#d93a42", "diamond": "#d93a42"}
RELIC_FALLBACK = ["#5b8def", "#2ed3c6", "#7ddc5a", "#b784ff", "#ff5c8a", "#ffb02e"]


# ------------------------------ colour -----------------------------
def _hex(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def _rgb(t):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(v))) for v in t)


def mix(a, b, t):
    A, B = _hex(a), _hex(b)
    return _rgb(tuple(x + (y - x) * t for x, y in zip(A, B)))


def shade(h, f):
    return _rgb(tuple(v * f for v in _hex(h)))


def luminance(h):
    r, g, b = _hex(h)
    return 0.299 * r + 0.587 * g + 0.114 * b


def sprite_pal(base):
    return {"a": base, "b": shade(base, 0.58), "c": mix(base, "#ffffff", 0.42), "w": CREAM, "k": "#0a1210",
            "y": "#ffd23f", "r": "#ff4d57", "o": "#ff9f1c", "g": "#5ad66f", "u": "#4aa3ff"}


# ------------------------------ pixels ------------------------------
NOBEVEL = {"check", "play", "skull", "table"}


def pix(rows, pal, x, y, s, center=False, bevel=False, extra=""):
    """Draw a pixel grid as merged horizontal runs of rectangles."""
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, ".") for r in rows]
    if center:
        x += ((12 - w) // 2) * s
        y += ((12 - len(rows)) // 2) * s
    if bevel:
        g = [list(r) for r in rows]
        for r in range(len(rows)):
            for c in range(w):
                if rows[r][c] != "a":
                    continue
                up = rows[r - 1][c] if r > 0 else "."
                dn = rows[r + 1][c] if r + 1 < len(rows) else "."
                if up == ".":
                    g[r][c] = "c"
                elif dn == ".":
                    g[r][c] = "b"
        rows = ["".join(r) for r in g]
    out = []
    for r, row in enumerate(rows):
        c = 0
        while c < w:
            ch = row[c]
            if ch != "." and pal.get(ch):
                e = c
                while e + 1 < w and row[e + 1] == ch:
                    e += 1
                out.append(f'<rect x="{x + c * s}" y="{y + r * s}" width="{(e - c + 1) * s + 0.5}" height="{s + 0.5}" fill="{pal[ch]}"/>')
                c = e + 1
            else:
                c += 1
    return f'<g shape-rendering="crispEdges" {extra}>' + "".join(out) + "</g>"


def sprite(key, x, y, s, hue=None):
    base, rows = SP.SPRITES[key]
    return pix(rows, sprite_pal(hue or base), x, y, s, center=True, bevel=key not in NOBEVEL)


def pip(suit, x, y, s, color, big=False):
    rows = (SP.PIP_BIG if big else SP.PIP_SMALL)[suit]
    return pix(rows, {"a": color}, x, y, s)


def glyph(ch, x, y, s, color):
    rows = ["".join("a" if v == "#" else "." for v in line) for line in SP.glyph(ch)]
    return pix(rows, {"a": color}, x, y, s)


def notch_path(x, y, w, h, n):
    return (f"M{x + n} {y}H{x + w - n}V{y + n}H{x + w}V{y + h - n}H{x + w - n}V{y + h}"
            f"H{x + n}V{y + h - n}H{x}V{y + n}H{x + n}Z")


def pbox(x, y, w, h, fill, border=None, bw=3, n=4, shadow=None, sh=4, extra=""):
    """A panel with pixel-stepped corners, a thick border and an optional hard drop shadow."""
    o = []
    if shadow:
        o.append(f'<path d="{notch_path(x, y + sh, w, h, n)}" fill="{shadow}"/>')
    if border:
        o.append(f'<path d="{notch_path(x, y, w, h, n)}" fill="{border}" {extra}/>')
        o.append(f'<path d="{notch_path(x + bw, y + bw, w - 2 * bw, h - 2 * bw, n)}" fill="{fill}"/>')
    else:
        o.append(f'<path d="{notch_path(x, y, w, h, n)}" fill="{fill}" {extra}/>')
    return f'<g shape-rendering="crispEdges">{"".join(o)}</g>'


# --------------------------- text measuring ---------------------------
_FONT_PATHS = {
    False: ["/usr/share/fonts/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", "C:/Windows/Fonts/arial.ttf",
            "/Library/Fonts/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
    True:  ["/usr/share/fonts/liberation/LiberationSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
            "/Library/Fonts/Arial Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
}
_cache = {}
SAFE = 1.06   # safety margin: viewers may substitute a slightly wider font


def _font_path(bold):
    for p in _FONT_PATHS[bold]:
        if Path(p).exists():
            return p
    return None


def _font(bold):
    if bold not in _cache:
        p = _font_path(bold)
        _cache[bold] = ImageFont.truetype(p, 40) if p else None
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
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def T(x, y, s, size, fill, bold=False, anchor="start", spacing=None, extra=""):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}"'
            f'{" font-weight=\"700\"" if bold else ""}{sp} fill="{fill}" {extra}>{escape(s)}</text>')


def pixel_text(text, px, scale, x, ybase, fill, shadow=None, off=3):
    """Render text as chunky pixels (threshold a small bitmap, scale it up). Falls back to normal text."""
    path = _font_path(True)
    if not path:
        o = (T(x + off, ybase + off, text, px * scale * 0.8, shadow, True) if shadow else "")
        return o + T(x, ybase, text, px * scale * 0.8, fill, True), width(text, px * scale * 0.8, True)
    f = ImageFont.truetype(path, px)
    wpx, hpx = int(f.getlength(text)) + 8, int(px * 1.7)
    img = Image.new("L", (wpx, hpx), 0)
    base = int(px * 1.25)
    ImageDraw.Draw(img).text((3, base), text, font=f, fill=255, anchor="ls")
    bw_ = img.point(lambda v: 255 if v > 118 else 0)
    px_ = bw_.load()
    rows = ["".join("a" if px_[c, r] else "." for c in range(wpx)) for r in range(hpx)]
    cols = [c for c in range(wpx) if any(row[c] == "a" for row in rows)]
    c0, c1 = min(cols), max(cols)
    rows = [row[c0:c1 + 1] for row in rows]
    out = ""
    ytop = ybase - base * scale
    if shadow:
        out += pix(rows, {"a": shadow}, x + off, ytop + off, scale)
    out += pix(rows, {"a": fill}, x, ytop, scale)
    return out, (c1 - c0 + 1) * scale


def svg(w, h, body, title, desc, style="", defs=""):
    st = f"<style>{style}</style>" if style else ""
    df = f"<defs>{defs}</defs>" if defs else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>{st}'
            f'{df}{body}</svg>')


def save(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


REDUCE = "@media (prefers-reduced-motion: reduce){.bob,.pulse{animation:none!important}}"
SCAN_DEFS = ('<pattern id="sc" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity="0.14"/></pattern>'
             '<radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
             '<stop offset="1" stop-color="#000" stop-opacity="0.42"/></radialGradient>'
             '<pattern id="hat" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             '<rect width="2" height="8" fill="#fff" opacity="0.07"/></pattern>')


def crt(W, H, n=8, felt=True, seed=3):
    """Felt dither + scanlines + vignette, clipped to the panel shape."""
    o = [f'<g clip-path="url(#cl)">']
    if felt:
        rng = random.Random(seed)
        for _ in range(int(W * H / 2600)):
            o.append(f'<rect x="{rng.randrange(4, W - 8, 4)}" y="{rng.randrange(4, H - 8, 4)}" width="4" height="4" fill="{PANEL}" opacity="0.55"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#sc)"/><rect width="{W}" height="{H}" fill="url(#vg)"/></g>')
    return "".join(o)


def clip(W, H, n=8, inset=2):
    return f'<clipPath id="cl"><path d="{notch_path(inset, inset, W - 2 * inset, H - 2 * inset, n)}"/></clipPath>'


# ------------------------------ projects ------------------------------
def _card_common(p, W, H, o, acc):
    ink_on = INK if luminance(acc) > 120 else CREAM
    return ink_on


def card(p, W=440, DL=2, KL=3, rows=2, pad=18):
    acc = p["accent"]
    ink_on = INK if luminance(acc) > 120 else CREAM
    inner = W - 2 * pad
    chips_h, gap = 26, 8
    dl = wrap(p["desc"], 14, inner - 4)
    assert len(dl) <= DL, (p["title"], "description too long", dl)
    kl = wrap(p["key"], 15, inner - 44, True)
    assert len(kl) <= KL, (p["title"], "key text too long", kl)
    ban_w = W - 76 - pad
    assert width(p["title"], 21, True) <= ban_w - 28, (p["title"], "title too long")
    d0 = 188
    by = d0 + (DL - 1) * 20 + 22
    bh = 48 + (KL - 1) * 20 + 16
    cy = by + bh + 16
    H = cy + rows * chips_h + (rows - 1) * 8 + 20
    o = [pbox(2, 2, W - 4, H - 4, BG, acc, bw=4, n=6, shadow=INK, sh=5),
         # title banner
         pbox(76, 18, ban_w, 44, PANEL, acc, bw=3, n=4),
         T(76 + ban_w / 2, 47, p["title"], 21, CREAM, True, "middle"),
         # art window
         pbox(pad, 76, inner, 72, mix(BG, acc, 0.20), INK, bw=3, n=4),
         f'<rect x="{pad + 3}" y="79" width="{inner - 6}" height="66" fill="url(#hat)"/>',
         sprite(p["art"], W // 2 - 30, 82, 5),
         pix(SP.SPARKLE, {"a": acc}, pad + 40, 94, 4), pix(SP.SPARKLE, {"a": acc}, W - pad - 60, 112, 3),
         pix(SP.SPARKLE, {"a": CREAM}, pad + 90, 122, 2), pix(SP.SPARKLE, {"a": CREAM}, W - pad - 100, 90, 2),
         # type ribbon
         ]
    rw = width(p["tag"], 11, True) + 40
    o += [pbox(W / 2 - rw / 2, 136, rw, 24, acc, INK, bw=3, n=3, shadow=INK, sh=3),
          T(W / 2, 152, p["tag"], 11, ink_on, True, "middle", spacing=1.4)]
    # cost orb (suit)
    o += [pbox(16, 14, 52, 52, acc, INK, bw=3, n=10, shadow=INK, sh=4),
          pip(p["suit"], 16 + 26 - 17, 14 + 26 - 17, 3, ink_on, big=True)]
    for i, l in enumerate(dl):
        o.append(T(pad + 2, d0 + i * 20, l, 14, MUTED))
    o += [pbox(pad, by, inner, bh, PANEL, BORDER, bw=2, n=3),
          f'<rect x="{pad}" y="{by}" width="6" height="{bh}" fill="{acc}"/>',
          T(pad + 24, by + 24, p["label"], 11, acc, True, spacing=1.6)]
    for i, l in enumerate(kl):
        o.append(T(pad + 24, by + 48 + i * 20, l, 15, CREAM, True))
    x, y, used = pad, cy, 1
    for c in p["chips"]:
        cw = width(c, 12.5, True) + 22
        if x + cw > W - pad:
            x, y, used = pad, y + chips_h + 8, used + 1
        o.append(pbox(x, y, cw, chips_h, PANEL, acc, bw=2, n=3, shadow=INK, sh=2))
        o.append(T(f"{x + cw / 2:.1f}", y + 17.5, c, 12.5, CREAM, True, "middle"))
        x += cw + gap
    assert used <= rows, (p["title"], "chips need more rows", used)
    desc = f'{p["desc"]} {p["label"].capitalize()}: {p["key"]} Stack: {", ".join(p["chips"])}.'
    save(f'card-{p["slug"]}.svg', svg(W, H + 5, "".join(o), p["title"], desc, defs=SCAN_DEFS))
    return H


def wide_card(p, W=900, pad=18):
    acc = p["accent"]
    ink_on = INK if luminance(acc) > 120 else CREAM
    x0 = 214
    inner = W - x0 - pad
    dl = wrap(p["desc"], 14, inner - 4)
    assert len(dl) == 1, (p["title"], "description too long")
    kl = wrap(p["key"], 15, inner - 44, True)
    assert len(kl) == 1, (p["title"], "key text too long")
    H = 238
    o = [pbox(2, 2, W - 4, H - 4, BG, acc, bw=4, n=6, shadow=INK, sh=5),
         pbox(pad, 18, 176, H - 36, mix(BG, acc, 0.20), INK, bw=3, n=4),
         f'<rect x="{pad + 3}" y="21" width="170" height="{H - 42}" fill="url(#hat)"/>',
         sprite(p["art"], pad + 96 - 48, H // 2 - 44, 8),
         pix(SP.SPARKLE, {"a": acc}, pad + 20, 44, 4), pix(SP.SPARKLE, {"a": CREAM}, pad + 138, 150, 3),
         pbox(28, 28, 52, 52, acc, INK, bw=3, n=10, shadow=INK, sh=4),
         pip(p["suit"], 28 + 26 - 17, 28 + 26 - 17, 3, ink_on, big=True),
         pbox(x0, 18, inner, 44, PANEL, acc, bw=3, n=4),
         T(x0 + 20, 47, p["title"], 21, CREAM, True)]
    rw = width(p["tag"], 11, True) + 40
    o += [pbox(x0 + inner - rw - 14, 28, rw, 24, acc, INK, bw=3, n=3),
          T(x0 + inner - rw / 2 - 14, 44, p["tag"], 11, ink_on, True, "middle", spacing=1.4),
          T(x0 + 2, 94, dl[0], 14, MUTED)]
    by, bh = 112, 64
    o += [pbox(x0, by, inner, bh, PANEL, BORDER, bw=2, n=3), f'<rect x="{x0}" y="{by}" width="6" height="{bh}" fill="{acc}"/>',
          T(x0 + 24, by + 24, p["label"], 11, acc, True, spacing=1.6), T(x0 + 24, by + 48, kl[0], 15, CREAM, True)]
    x, y = x0, by + bh + 16
    for c in p["chips"]:
        cw = width(c, 12.5, True) + 22
        o.append(pbox(x, y, cw, 26, PANEL, acc, bw=2, n=3, shadow=INK, sh=2))
        o.append(T(f"{x + cw / 2:.1f}", y + 17.5, c, 12.5, CREAM, True, "middle"))
        x += cw + 8
    assert x - 8 <= W - pad, "wide card chips overflow"
    desc = f'{p["desc"]} {p["label"].capitalize()}: {p["key"]} Stack: {", ".join(p["chips"])}.'
    save(f'card-{p["slug"]}.svg', svg(W, H + 5, "".join(o), p["title"], desc, defs=SCAN_DEFS))


# ------------------------------- hero --------------------------------
def playing_card(suit, label):
    """A pixel playing card (ace), drawn in a 96x132 box with its own origin at the top-left."""
    col = SUIT_ON_FACE[suit]
    face = "#f6f1e3"
    assert width(label, 11, True) <= 70, ("card label too long", label)
    return "".join([
        f'<path d="{notch_path(0, 7, 96, 132, 8)}" fill="#000" opacity="0.38" shape-rendering="crispEdges"/>',
        pbox(0, 0, 96, 132, face, INK, bw=4, n=8),
        f'<rect x="4" y="122" width="88" height="6" fill="#e6dcc3" shape-rendering="crispEdges"/>',
        glyph("A", 10, 10, 3, col),
        pip(suit, 10, 29, 3, col),
        pip(suit, 26, 40, 4, col, big=True),
        pbox(8, 94, 80, 28, col, INK, bw=3, n=3),
        T(48, 112.5, label, 11, "#f6f1e3", True, "middle"),
    ])


def hero():
    W, H = 900, 280
    h = HERO
    o = [pbox(2, 2, W - 4, H - 4, BG, BORDER, bw=4, n=8, shadow=None), crt(W, H)]
    o.append(pix(SP.SPARKLE, {"a": RED}, 48, 50, 2))
    o.append(T(66, 61, h["tag"], 14, GOLD, True, spacing=1.8))
    px_ = 28
    name_svg, nw = pixel_text(h["name"], px_, 2, 48, 128, CREAM, shadow=INK, off=3)
    while nw > 500 and px_ > 20:
        px_ -= 2
        name_svg, nw = pixel_text(h["name"], px_, 2, 48, 128, CREAM, shadow=INK, off=3)
    o.append(name_svg)
    for i, l in enumerate(wrap(h["line"], 19, 440)):
        o.append(T(48, 168 + i * 25, l, 19, MUTED))
    x = 48
    for c in h["chips"]:
        cw = width(c, 13, True) + 28
        o.append(pbox(x, 206, cw, 32, PANEL, GOLD, bw=2, n=3, shadow=INK, sh=3))
        o.append(T(f"{x + cw / 2:.1f}", 227, c, 13, CREAM, True, "middle"))
        x += cw + 12
    fan = [(646, 268, -10, h["cards"][0], "b1"), (810, 270, 10, h["cards"][2], "b3"), (728, 262, 0, h["cards"][1], "b2")]
    for (px, py, ang, (sname, word), cls) in fan:
        o.append(f'<g transform="translate({px} {py}) rotate({ang})"><g class="bob {cls}"><g transform="translate(-48 -132)">'
                 + playing_card(sname, word) + '</g></g></g>')
    style = (".bob{animation:bob 3.4s ease-in-out infinite}.b2{animation-delay:-1.1s}.b3{animation-delay:-2.2s}"
             "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}" + REDUCE)
    desc = f'{h["tag"].title()}. {h["name"]}. {h["line"]} Focus: {", ".join(h["chips"])}. Cards: {", ".join(c[1] for c in h["cards"])}.'
    save("hero.svg", svg(W, H, "".join(o), f'{h["name"]}: AI engineer in training', desc, style,
                         defs=clip(W, H) + SCAN_DEFS))


# ------------------------------ pillars ------------------------------
def pillars():
    W, H, gap = 900, 132, 20
    pw = (W - 2 * gap) / 3
    o = []
    for i, (s, title, text) in enumerate(PILLARS):
        x = round(i * (pw + gap))
        w = round(pw)
        acc = "#5aa9ff" if s == "spade" else ("#ff6670" if s == "heart" else GOLD)
        o.append(pbox(x, 2, w, H - 8, BG, acc, bw=3, n=5, shadow=INK, sh=5))
        o.append(pbox(x + 14, 16, 44, 44, mix(BG, acc, 0.25), INK, bw=3, n=6))
        o.append(pip(s, x + 14 + 22 - 11, 16 + 22 - 11, 2, SUIT_ON_DARK[s], big=True))
        o.append(T(x + 72, 45, title, 18, CREAM, True))
        for j, l in enumerate(wrap(text, 14, w - 40)[:2]):
            o.append(T(x + 20, 86 + j * 20, l, 14, MUTED))
    desc = " ".join(f"{t}: {x}" for _, t, x in PILLARS)
    save("pillars.svg", svg(W, H, "".join(o), "Focus areas", desc))


# -------------------------------- map --------------------------------
def _bezier(a, b):
    ax, ay, bx, by = a["x"], a["y"], b["x"], b["y"]
    xm = (ax + bx) / 2
    pts = []
    for i in range(0, 101):
        t = i / 100
        u = 1 - t
        x = u ** 3 * ax + 3 * u * u * t * xm + 3 * u * t * t * xm + t ** 3 * bx
        y = u ** 3 * ay + 3 * u * u * t * ay + 3 * u * t * t * by + t ** 3 * by
        pts.append((x, y))
    return pts


def roadmap():
    W, H = 900, 352
    N = MAP_NODES
    o = [pbox(2, 2, W - 4, H - 4, BG, BORDER, bw=4, n=8), crt(W, H, felt=True, seed=5),
         pix(SP.SPARKLE, {"a": RED}, 40, 30, 2), T(58, 40, MAP_TITLE, 13, GOLD, True, spacing=1.8),
         T(40, 66, MAP_LINE, 14, MUTED)]
    # legend
    lx = W - 40
    for label, kind in reversed([("cleared", "done"), ("in progress", "current"), ("ahead, in order", "ahead")]):
        tw = width(label, 12)
        lx -= tw
        o.append(T(f"{lx:.1f}", 40, label, 12, MUTED))
        lx -= 8
        col = {"done": GOLD, "current": RED, "ahead": None}[kind]
        if col:
            o.append(f'<rect x="{lx - 12:.1f}" y="30" width="12" height="12" fill="{col}" shape-rendering="crispEdges"/>')
        else:
            o.append(f'<rect x="{lx - 11:.1f}" y="31" width="10" height="10" fill="none" stroke="{MUTED}" stroke-width="2" shape-rendering="crispEdges"/>')
        lx -= 34
    # pixel trails
    for a, b in MAP_EDGES:
        A, B = N[a], N[b]
        travelled = A["state"] == "done" and B["state"] in ("done", "current")
        col = GOLD if travelled else MUTED
        op = 1 if travelled else 0.6
        pts = _bezier(A, B)
        acc, last = 0.0, pts[0]
        for (x, y) in pts[1:]:
            acc += ((x - last[0]) ** 2 + (y - last[1]) ** 2) ** 0.5
            last = (x, y)
            if acc >= 12:
                acc = 0
                o.append(f'<rect x="{round(x) - 2}" y="{round(y) - 2}" width="4" height="4" fill="{col}" opacity="{op}" shape-rendering="crispEdges"/>')
    # nodes
    for k, n in N.items():
        x, y, st = n["x"], n["y"], n["state"]
        if st == "done":
            o.append(pbox(x - 28, y - 28, 56, 56, GOLD, INK, bw=3, n=10, shadow=INK, sh=4))
            o.append(sprite("check", x - 18, y - 18, 3))
            r = 28
        elif st == "current":
            o.append(f'<g class="pulse" style="transform-box:fill-box;transform-origin:center"><g opacity="0.5">{pbox(x - 28, y - 28, 56, 56, RED, None, n=10)}</g></g>')
            o.append(pbox(x - 28, y - 28, 56, 56, RED, INK, bw=3, n=10, shadow=INK, sh=4))
            o.append(sprite("play", x - 18, y - 18, 3, hue=CREAM))
            r = 28
        elif st == "ahead":
            o.append(pbox(x - 28, y - 28, 56, 56, PANEL, MUTED, bw=3, n=10, shadow=INK, sh=4))
            o.append(glyph(n["n"], x - 8, y - 12, 5, CREAM))
            r = 28
        elif st == "option":
            o.append(pbox(x - 28, y - 28, 56, 56, BG, BORDER, bw=3, n=10, shadow=INK, sh=4))
            o.append(glyph("+", x - 8, y - 12, 5, MUTED))
            r = 28
        else:
            o.append(pbox(x - 40, y - 40, 80, 80, RED, INK, bw=4, n=12, shadow=INK, sh=5))
            o.append(sprite("skull", x - 24, y - 24, 4, hue=CREAM))
            r = 40
        mw = n.get("maxw", 112)
        nl = wrap(n["name"], 13.5, mw, True)
        for j, l in enumerate(nl):
            o.append(T(x, y + r + 22 + j * 16, l, 13.5, CREAM, True, "middle"))
        sy = y + r + 22 + (len(nl) - 1) * 16 + 17
        for j, l in enumerate(wrap(n["sub"], 11.5, mw)):
            o.append(T(x, sy + j * 14, l, 11.5, MUTED, False, "middle"))
    style = (".pulse{animation:pulse 2.2s ease-out infinite}"
             "@keyframes pulse{0%{transform:scale(1);opacity:.7}100%{transform:scale(1.55);opacity:0}}" + REDUCE)
    names = lambda sts: ", ".join(n["name"] for n in N.values() if n["state"] in sts)
    desc = ("Roadmap, " + MAP_LINE + " Cleared: " + names(("done",)) + ". In progress: " + names(("current",)) +
            ". Ahead, in order: " + ", ".join(f'{n["name"]}' for n in N.values() if n["state"] in ("ahead", "boss")) +
            ". Optional: " + names(("option",)) + ".")
    save("map.svg", svg(W, H, "".join(o), "Floor map: roadmap", desc, style, defs=clip(W, H) + SCAN_DEFS))


# ------------------------------ toolkit ------------------------------
def toolkit():
    W = 900
    LBL, PITCH, TILE, ROWH, TOP = 40, 94, 60, 108, 30
    first_x = 228
    H = TOP * 2 + len(TOOLKIT) * ROWH - 30
    o = [pbox(2, 2, W - 4, H - 4, BG, BORDER, bw=4, n=8), crt(W, H, felt=True, seed=9)]
    fb = 0
    keys = []
    for ri, (cat, items) in enumerate(TOOLKIT):
        y = TOP + ri * ROWH
        o.append(pix(SP.SPARKLE, {"a": RED}, LBL, y + TILE // 2 - 5, 2))
        cl = wrap(cat, 16, 150, True)
        for j, l in enumerate(cl):
            o.append(T(LBL + 18, y + TILE / 2 + 5 + j * 19 - (9 if len(cl) > 1 else 0), l, 16, GOLD, True))
        if ri < len(TOOLKIT) - 1:
            for dx in range(LBL, W - LBL, 16):
                o.append(f'<rect x="{dx}" y="{y + ROWH - 20}" width="4" height="4" fill="{BORDER}" shape-rendering="crispEdges"/>')
        assert len(items) <= 7, cat
        for i, it in enumerate(items):
            name, key = it[0], it[1]
            note = it[2] if len(it) > 2 else None
            cx = first_x + i * PITCH + TILE / 2
            tx = round(cx - TILE / 2)
            if key in SP.SPRITES:
                hue = SP.SPRITES[key][0]
            else:
                hue = RELIC_FALLBACK[fb % len(RELIC_FALLBACK)]
                fb += 1
            o.append(pbox(tx, y, TILE, TILE, mix(BG, hue, 0.20), hue, bw=3, n=8, shadow=INK, sh=5))
            o.append(f'<rect x="{tx + 6}" y="{y + 6}" width="6" height="3" fill="{mix(hue, "#ffffff", 0.5)}" opacity="0.55" shape-rendering="crispEdges"/>')
            if key in SP.SPRITES:
                o.append(sprite(key, tx + 12, y + 12, 3))
            else:
                mono = "".join(w[0] for w in name.split())[:3].upper()
                o.append(T(f"{cx:.1f}", y + TILE / 2 + 7, mono, 20, hue, True, "middle"))
            nf = 13
            while width(name, nf, True) > PITCH - 8:
                nf -= 0.5
            o.append(T(f"{cx:.1f}", y + TILE + 22, name, nf, CREAM, True, "middle"))
            if note:
                o.append(T(f"{cx:.1f}", y + TILE + 36, note, 11, MUTED, False, "middle"))
    desc = "Toolkit. " + "; ".join(f"{c}: " + ", ".join(i[0] + (f' ({i[2]})' if len(i) > 2 else "") for i in items) for c, items in TOOLKIT) + "."
    save("toolkit.svg", svg(W, H, "".join(o), "Toolkit", desc, defs=clip(W, H) + SCAN_DEFS))


# ------------------------------- games -------------------------------
def games():
    W, cols, gap, TH = 900, 4, 24, 108
    TW = (W - gap * (cols - 1)) / cols
    rows = (len(GAMES) + cols - 1) // cols
    H = rows * TH + (rows - 1) * 22 + 12
    o = []
    for i, (name, key, cue) in enumerate(GAMES):
        r, c = divmod(i, cols)
        tx, ty = round(c * (TW + gap)), r * (TH + 22) + 2
        hue = SP.SPRITES[key][0]
        o.append(pbox(tx, ty, round(TW), TH, mix(BG, hue, 0.14), hue, bw=3, n=6, shadow=INK, sh=5))
        o.append(pbox(tx + 14, ty + 22, 60, 60, mix(BG, hue, 0.32), INK, bw=3, n=6))
        o.append(sprite(key, tx + 20, ty + 28, 4))
        nl = wrap(name, 15, 108, True)
        assert len(nl) <= 2, name
        by = ty + 46 - (9 if len(nl) == 2 else 0)
        for j, l in enumerate(nl):
            o.append(T(tx + 88, by + j * 18, l, 15, mix(hue, "#ffffff", 0.3), True))
        cl = wrap(cue, 11.5, 108)
        assert len(cl) <= 2, cue
        for j, l in enumerate(cl):
            o.append(T(tx + 88, by + len(nl) * 18 + 2 + j * 14, l, 11.5, MUTED))
    desc = "Games I play: " + "; ".join(f"{n} ({c})" for n, _, c in GAMES) + "."
    save("games.svg", svg(W, H, "".join(o), "Games I play", desc))


# ------------------- divider, footer, buttons -------------------
def divider():
    o = []
    cx = 450
    for i in range(0, 24):
        a = 1 - i / 24
        for side in (-1, 1):
            x = cx + side * (28 + i * 16) - 2
            o.append(f'<rect x="{x}" y="10" width="4" height="4" fill="{GOLD}" opacity="{a:.2f}"/>')
    for i, s in enumerate(["spade", "heart", "diamond", "club"]):
        pass
    o.append(pip("diamond", cx - 8, 6, 3, RED))
    save("divider.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 24" width="900" height="24" role="presentation" aria-hidden="true"><g shape-rendering="crispEdges">{"".join(o)}</g></svg>')


def footer():
    W, H = 900, 132
    o = [pbox(2, 2, W - 4, H - 4, BG, BORDER, bw=4, n=8), crt(W, H, felt=True, seed=13)]
    for i, s in enumerate(["spade", "heart", "diamond", "club"]):
        o.append(pip(s, 48 + i * 38, 48, 2, SUIT_ON_DARK[s], big=True))
        o.append(pip(s, W - 48 - 22 - i * 38, 48, 2, SUIT_ON_DARK[s], big=True))
    o.append(T(W / 2 + 2, 66, FOOTER["big"], 30, INK, True, "middle"))
    o.append(T(W / 2, 64, FOOTER["big"], 30, CREAM, True, "middle"))
    o.append(T(W / 2, 94, FOOTER["small"], 14, MUTED, False, "middle"))
    save("footer.svg", svg(W, H, "".join(o), FOOTER["big"], f'{FOOTER["big"]} {FOOTER["small"]}.', defs=clip(W, H) + SCAN_DEFS))


def buttons():
    for slug, label in BUTTONS:
        w = round(width(label, 15, True) + 64)
        body = (pbox(1, 1, w - 2, 34, PANEL, GOLD, bw=3, n=5, shadow=INK, sh=4)
                + pix(SP.PIP_SMALL["diamond"], {"a": RED}, 16, 13, 2)
                + T(f"{(w + 14) / 2:.1f}", 24, label, 15, CREAM, True, "middle"))
        save(f"{slug}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 40" width="{w}" height="40" role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>{body}</svg>')


if __name__ == "__main__":
    for p in PROJECTS:
        card(p)
    wide_card(WIDE)
    hero(); pillars(); roadmap(); toolkit(); games(); divider(); footer(); buttons()
    print("Generated:", ", ".join(sorted(f.name for f in OUT.glob("*.svg"))))
