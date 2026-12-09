# Builds docs/brand/shris-brand-board.svg (+ .png): the logo presentation board (concepts, construction,
# lockups, icons, usage). Drag the SVG onto the "Shris AI" page of the Figma file for editable layers.
# Called by generate_brand.py when BOARD_OUT is set.
import math
import textwrap
from xml.sax.saxutils import escape

W = 1600
FONT = "Inter, 'Plus Jakarta Sans', Helvetica, Arial, sans-serif"


def _arc(cx, cy, R, r, a0, a1):
    pt = lambda rad, a: (cx + rad * math.cos(math.radians(a)), cy + rad * math.sin(math.radians(a)))
    big = 1 if (a1 - a0) % 360 > 180 else 0
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pt(R, a0), pt(R, a1), pt(r, a1), pt(r, a0)
    return f"M{x0:.3f} {y0:.3f}A{R} {R} 0 {big} 1 {x1:.3f} {y1:.3f}L{x2:.3f} {y2:.3f}A{r} {r} 0 {big} 0 {x3:.3f} {y3:.3f}Z"


def _cochlea():
    ds, x, w = [], 16 - 13, 1.75
    for i, p in enumerate((13, 9.75, 6.5, 3.25)):
        c = x + p if i % 2 == 0 else x - p
        ds.append(_arc(c, 17.4, p + w, p - w, 180, 360) if i % 2 == 0 else _arc(c, 17.4, p + w, p - w, 0, 180))
        x = c + p if i % 2 == 0 else c - p
    return ds


def _weave(c, bg):
    A, B, R, r, g = (11.75, 16), (20.25, 16), 9.25, 6.0, 1.3
    return (f'<path d="{_arc(*A, R, r, 0, 359.99)}" fill="{c}"/><path d="{_arc(*B, R + g, r - g, 120, 165)}" fill="{bg}"/>'
            f'<path d="{_arc(*B, R, r, 0, 359.99)}" fill="{c}"/><path d="{_arc(*A, R + g, r - g, -60, -15)}" fill="{bg}"/>'
            f'<path d="{_arc(*A, R, r, -75, 0)}" fill="{c}"/>')


SHIROREKHA = ["M2 3H30V7H2Z", "M4 7H8V24H4Z", "M11 7H15V29H11Z", "M18 7H22V18H18Z", "M25 7H29V12H25Z"]


def _p(ds, c):
    return "".join(f'<path d="{d}" fill="{c}"/>' for d in ds)


def build(out, MASTER, SMALL, TILE16, WD_LOCK, LW, COLOURS, render):
    IND, IND_LT, INK, TILE, CANVAS = (COLOURS[k] for k in ("INDIGO", "INDIGO_LT", "INK", "TILE", "CANVAS"))
    MUTED, LINE, PINK, MIST = "#64748B", "#E3E7EF", "#E23DB0", "#F3F5FC"
    parts = []
    y = 0

    def text(x, y0, s, size=14, weight=400, color=INK, width=None, lh=1.45):
        lines = []
        for para in s.split("\n"):
            lines += textwrap.wrap(para, int(width / (size * 0.53))) if width else [para]
        parts.append("".join(f'<text x="{x}" y="{y0 + size + i * size * lh:.1f}" font-family="{FONT}" font-size="{size}" '
                             f'font-weight="{weight}" fill="{color}">{escape(ln)}</text>' for i, ln in enumerate(lines)))
        return len(lines) * size * lh

    def sym(body, x, y0, size, vb=32):
        parts.append(f'<g transform="translate({x} {y0}) scale({size / vb:g})">{body}</g>')

    def rect(x, y0, w, h, fill, r=16, stroke=None):
        st = f' stroke="{stroke}"' if stroke else ""
        parts.append(f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{st}/>')

    def lockup(x, y0, h, sc, wc):
        s = h / 32
        parts.append(f'<g transform="translate({x} {y0}) scale({s:g})">{_p(MASTER, sc)}<path d="{WD_LOCK}" fill="{wc}"/></g>')

    def heading(title, sub):
        nonlocal y
        y += 64
        text(64, y, title, 40, 700)
        y += 64
        if sub:
            y += text(64, y, sub, 18, 400, MUTED, 1400) + 24

    # ---------------- 01 Concepts ----------------
    heading("01 · Concepts", "Shris AI is a sovereign voice workforce for Indian enterprises: AI agents that take and make calls "
            "in Indian languages, accents and code-mixed speech, under TRAI and DPDP rules. Three rounds of sketches; the "
            "four finalists below, on a 32-unit grid, built only from circles and rectangles, at 128 px and at 32, 24 and 16 px.")
    concepts = [
        ("A · Kolam  ★", "A kolam, drawn on South Indian thresholds every morning: one unbroken line looping round a grid of "
         "dots. Four dots are callers, languages and dialects; the single line is the one live conversation that holds them.",
         _p(MASTER, IND), "Chosen. No close match found in logo and stock searches."),
        ("B · Cochlea", "A spiral of half rings, the shape of the inner ear: built to hear every accent.",
         _p(_cochlea(), IND), "Not chosen: a spiral is a common mark, and it says less about India."),
        ("C · Duplex Weave", "Two rings woven over and under: caller and agent heard at the same time.",
         _weave(IND, "#EEF0FF"), "Not chosen: near-identical 'interlocking rings' art is sold on stock sites; reads as wedding rings."),
        ("D · Shirorekha", "Round 1: voice levels hanging from the Devanagari headline stroke.",
         _p(SHIROREKHA, IND), "Not chosen: read as a comb or barcode, not premium enough."),
    ]
    cw, gap = 349, 24
    for i, (name, why, body, verdict) in enumerate(concepts):
        x = 64 + i * (cw + gap)
        star = "★" in name
        rect(x, y, cw, 480, "#EEF0FF" if star else MIST, stroke=IND if star else None)
        if "Weave" in name and not star:
            body = _weave(IND, MIST)
        text(x + 28, y + 24, name, 20, 600)
        sym(body, x + 28, y + 70, 128)
        sx = x + 180
        for px in (32, 24, 16):
            sym(body, sx, y + 166 - px, px)
            sx += px + 18
        h = text(x + 28, y + 220, why, 14, 400, INK, cw - 56)
        text(x + 28, y + 236 + h, verdict, 14, 600, IND if star else MUTED, cw - 56)
    y += 510
    rect(64, y, W - 128, 150, MIST)
    old = ('<rect width="48" height="48" rx="12" fill="#090B10"/><circle cx="24" cy="24" r="18" stroke="#E6A838" stroke-width="2" '
           'stroke-dasharray="2 4" opacity="0.6" fill="none"/><path d="M16 24C16 19.58 19.58 16 24 16C28.42 16 32 19.58 32 24C32 28.42 '
           '28.42 32 24 32" stroke="#E6A838" stroke-width="3.5" stroke-linecap="round" fill="none"/><circle cx="24" cy="24" r="4.5" fill="#38BDF8"/>')
    sym(old, 96, y + 27, 96, 48)
    text(230, y + 24, "Replaced: the current favicon (public/favicon.svg) and header motif", 18, 600)
    text(230, y + 56, "A dark tile with a dotted gold ring, a gold arc and a sky-blue dot. The header used a different version "
         "(an indigo arc and an amber dot), so the brand had no single mark. The arc-and-dot pattern is generic (power, radio "
         "and loading icons), and the gold gradient blurs at 16 px.", 14, 400, INK, 1260)
    y += 180

    # ---------------- 02 Symbol ----------------
    heading("02 · Symbol & construction",
            "A · Kolam. Four dots (pulli) sit on the axes. One line loops 270° round each dot, its open quarter facing the "
            "centre, so each loop meets its neighbours in a cusp on the diagonals: a single closed line with no start or end, "
            "as in a sikku kolam. The mark stands on a point (a diamond), never on a side: upright, it would read as the ⌘ key.")
    G = 16
    gx, gy = 64, y + 32
    rect(gx - 32, gy - 32, 32 * G + 64, 32 * G + 140, MIST)
    grid = "".join(f'<path d="M{i} 0V32M0 {i}H32" stroke="#C9D0E0" stroke-width="{0.06 if i % 4 == 0 else 0.025}"/>' for i in range(33))
    k = (15 - 1.4) / (1 + math.sqrt(2)); D = k * math.sqrt(2)
    guides = (f'<circle cx="16" cy="16" r="15" fill="none" stroke="{PINK}" stroke-width="0.07"/>'
              f'<circle cx="16" cy="16" r="{D:.3f}" fill="none" stroke="{PINK}" stroke-width="0.07" stroke-dasharray="0.4 0.3"/>'
              + "".join(f'<circle cx="{16 + D * math.cos(math.radians(a)):.3f}" cy="{16 + D * math.sin(math.radians(a)):.3f}" r="{k:.3f}" '
                        f'fill="none" stroke="{PINK}" stroke-width="0.07"/>' for a in (0, 90, 180, 270))
              + f'<path d="M1 1L31 31M31 1L1 31" stroke="{PINK}" stroke-width="0.06" stroke-dasharray="0.4 0.3"/>'
              + f'<path d="M16 0V32M0 16H32" stroke="{INK}" stroke-width="0.06" stroke-dasharray="0.4 0.3"/>')
    cons = f'<rect width="32" height="32" fill="#FFFFFF"/>{grid}{_p(MASTER, IND)}{guides}'
    sym(cons, gx, gy, 32 * G)
    text(gx, gy + 32 * G + 16, f"Symbol/Master · 32-unit grid. Outer reach 15 (drawn area 1–31). Loop radius {k:.2f} on the "
         f"centre line, dots {D:.2f} from the centre, line weight 2.8, dot radius {0.36 * k:.2f}. The cusps fall exactly on "
         "the diagonals. Circles only.", 13, 400, INK, 32 * G)
    sx = gx + 32 * G + 96
    rect(sx, gy - 32, 560, 300, "#FFFFFF", stroke=LINE)
    text(sx + 32, gy - 8, "Symbol/Small · optical variant for 16–23 px", 16, 600)
    sgrid = "".join(f'<path d="M{i} 0V16M0 {i}H16" stroke="#C9D0E0" stroke-width="0.04"/>' for i in range(17))
    sym(f'<rect width="16" height="16" fill="#FFFFFF"/>{sgrid}{_p(SMALL, IND)}', sx + 32, gy + 30, 160, 16)
    px_x = sx + 230
    for px, ds, vb in ((32, MASTER, 32), (24, MASTER, 32), (20, SMALL, 16), (16, SMALL, 16)):
        sym(_p(ds, IND), px_x, gy + 190 - px, px, vb)
        text(px_x, gy + 196, f"{px}", 11, 400, MUTED)
        px_x += px + 30
    text(sx + 32, gy + 210, "16-unit grid: line 2.3 px (heavier than the master's 1.4 px at that size) and slightly smaller dots, so "
         "the four holes stay open at 16 px. Without the dots the mark closes into a blob; keep them.", 13, 400, MUTED, 496)
    y = gy + 32 * G + 130

    # ---------------- 03 Wordmark ----------------
    heading("03 · Wordmark, lockup & colour versions",
            "Wordmark: Plus Jakarta Sans by Tokotype (SIL Open Font License 1.1), already the site's display font. "
            "\"Shris\" in SemiBold, \"AI\" in Regular, tracking −1%, outlined. The cap height is 16 of the symbol's 32 units, "
            "centred on the symbol (baseline at y 24) with a 6-unit gap: the round lobe makes 6 look like the 7 of a straight edge.")
    rect(64, y, W - 128, 220, "#FFFFFF", stroke=LINE)
    lockup(112, y + 40, 140, IND, INK)
    y += 250
    ways = [("Colour on light", "#FFFFFF", IND, INK), ("Colour on dark", TILE, IND_LT, "#FFFFFF"), ("Mono black", "#FFFFFF", "#000000", "#000000"),
            ("Mono white", TILE, "#FFFFFF", "#FFFFFF"), ("White on brand", IND, "#FFFFFF", "#FFFFFF")]
    cw = (W - 128 - 4 * 24) / 5
    for i, (name, bg, sc, wc) in enumerate(ways):
        x = 64 + i * (cw + 24)
        rect(x, y, cw, 150, bg, stroke=LINE)
        text(x + 20, y + 16, name, 13, 600, "#FFFFFF" if bg in (TILE, IND) else INK)
        lockup(x + 20, y + 66, 52, sc, wc)
    y += 180

    # ---------------- 04 Icons ----------------
    heading("04 · App icon & favicons", "Navy tile (--shris-navy-900), white mark. 512 rounded (r112, mark 59% of the "
            "tile); in the maskable 512 the whole mark sits well inside the 80% safe circle; the 180 apple-touch icon is full "
            "bleed. Favicon 32 uses the master. At 16 px a dot cannot fit inside its loop, so that one size draws the line only.")
    def tile(x, y0, size, radius, scale):
        off = size / 2 - 16 * scale
        parts.append(f'<g transform="translate({x} {y0})"><rect width="{size}" height="{size}" rx="{radius}" fill="{TILE}"/>'
                     f'<g transform="translate({off:g} {off:g}) scale({scale:g})">{_p(MASTER, "#FFFFFF")}</g></g>')
    tile(64, y, 512, 112, 10)
    tile(620, y, 512, 0, 8.5)
    parts.append(f'<circle cx="876" cy="{y + 256}" r="204.8" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-dasharray="8 6"/>')
    tile(1176, y, 180, 0, 3.6)
    tile(1176, y + 220, 32, 7, 0.75)
    parts.append(f'<g transform="translate(1240 {y + 228})"><rect width="16" height="16" rx="3" fill="{TILE}"/>{_p(TILE16, "#FFFFFF")}</g>')
    parts.append(f'<g transform="translate(1290 {y + 220}) scale(4)"><rect width="16" height="16" rx="3" fill="{TILE}"/>{_p(TILE16, "#FFFFFF")}</g>')
    for x, lab in ((64, "App icon 512 · r112"), (620, "Maskable 512 · dashed = safe zone"), (1176, "Apple touch 180 · full bleed")):
        text(x, y + 524, lab, 13, 600)
    text(1176, y + 300, "Favicon 32 · 16 · 16 at 4×", 13, 600)
    y += 580

    # ---------------- 05 Usage ----------------
    heading("05 · Usage", "Colours come straight from src/styles/tokens.css.")
    sw = [("Indigo", "--shris-indigo", IND, "oklch(0.585 0.204 277.1)", "Symbol on light"),
          ("Indigo light", "--shris-indigo-light", IND_LT, "oklch(0.680 0.158 276.9)", "Symbol on dark"),
          ("Navy 950", "--shris-navy-950", INK, "oklch(0.165 0.020 269.9)", "Wordmark on light"),
          ("Navy 900", "--shris-navy-900", TILE, "oklch(0.203 0.031 269.4)", "App tile, dark backgrounds")]
    for i, (n, tok, hx, ok, use) in enumerate(sw):
        x = 64 + i * 368
        rect(x, y, 344, 96, hx, stroke=LINE)
        text(x, y + 108, f"{n} · {hx}", 15, 600)
        text(x, y + 132, f"{tok} · {ok}", 12, 400, MUTED)
        text(x, y + 152, use, 12, 400, MUTED)
    y += 200
    text(64, y, "WCAG 2.2 contrast", 18, 600)
    rows = [("Wordmark #0B0E17 on white", "19.3 : 1", "AA/AAA text ✓"), ("Wordmark #0B0E17 on #FAFBFF", "18.6 : 1", "AA/AAA text ✓"),
            ("Wordmark white on #111625", "18.0 : 1", "AA/AAA text ✓"), ("Symbol #6366F1 on white", "4.47 : 1", "graphics ≥ 3 ✓"),
            ("Symbol #818CF8 on #111625", "6.04 : 1", "graphics ≥ 3 ✓"), ("White mark on #111625 tile", "18.0 : 1", "graphics ≥ 3 ✓")]
    for i, (a, b, c) in enumerate(rows):
        yy = y + 36 + i * 26
        text(64, yy, a, 13); text(380, yy, b, 13, 600); text(480, yy, c, 13, 400, MUTED)
    text(64, y + 36 + 6 * 26 + 8, "Indigo is 4.47:1 on white, just under AA for small text: never set the wordmark in it.", 13, 400, MUTED, 620)
    cx0 = 800
    text(cx0, y, "Clear space & minimum size", 18, 600)
    X = 28
    lw = LW * 56 / 32
    rect(cx0, y + 36, lw + 4 * X, 56 + 4 * X, "#FFFFFF", r=0, stroke=PINK)
    parts.append(f'<rect x="{cx0 + 2 * X}" y="{y + 36 + 2 * X}" width="{lw:.1f}" height="56" fill="none" stroke="{PINK}" stroke-dasharray="4 3"/>')
    lockup(cx0 + 2 * X, y + 36 + 2 * X, 56, IND, INK)
    text(cx0, y + 36 + 56 + 4 * X + 12, "Keep 2X clear on every side (X = half the symbol's height). Minimum: lockup 24 px tall "
         "(screen) / 8 mm (print); symbol 16 px, using Symbol/Small below 24 px.", 13, 400, INK, 700)
    y += 400
    text(64, y, "Do / don't", 18, 600)
    y += 40
    dd = [("Do: use the supplied colour versions", _p(MASTER, IND), True, ""),
          ("Don't stand it on a side (it becomes the ⌘ key)", _p(MASTER, IND), False, 'transform="rotate(45 16 16)"'),
          ("Don't drop the dots (only the 16 px favicon may)", _p(MASTER[0::2], IND), False, ""),
          ("Don't recolour single loops or dots", f'<path d="{MASTER[0]}" fill="#F59E0B"/>' + _p(MASTER[1:], IND), False, ""),
          ("Don't add effects (glow, gradient, shadow)", _p(MASTER, "url(#g)"), False, "")]
    for i, (lab, body, ok, tr) in enumerate(dd):
        x = 64 + i * 298
        rect(x, y, 274, 200, "#FFFFFF", stroke="#1F9D55" if ok else "#D23F3F")
        parts.append(f'<g transform="translate({x + 97} {y + 30}) scale(2.5)"><g {tr}>{body}</g></g>')
        text(x + 16, y + 150, ("✓ " if ok else "✕ ") + lab, 12, 600, "#1F9D55" if ok else "#D23F3F", 250)
    y += 240
    text(64, y, "Originality check", 18, 600)
    y += 34
    y += text(64, y, "Searched logo, stock and image sources for quatrefoils, four-circle clovers, kolam logos and interlocking "
              "rings (December 2026). No close match for the Kolam mark. The nearest stock art is a negative-space quatrefoil "
              "star (Shutterstock 2853119661) and a four-lobed outline with lines inside (Shutterstock 4227711483), both "
              "different. The quatrefoil itself is a centuries-old public-domain ornament; the four dots in the lobes are the "
              "ownable part. A company called Kolam (kolamglobal.com) uses an unrelated looped wordmark: don't use the word "
              "'Kolam' in Shris's own name or taglines. Also checked against Thejands' Yaazh AI and ConvoSphere marks: no "
              "overlap. Details: docs/brand/shris-originality-check.md. This is not a trademark clearance: run a professional "
              "search (IP India classes 9/38/42, USPTO, WIPO) before registering or launching.", 14, 400, INK, W - 128)
    y += 64
    body = "".join(parts)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{int(y)}" viewBox="0 0 {W} {int(y)}">'
           f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#FCD34D"/><stop offset="1" stop-color="#6366F1"/></linearGradient></defs>'
           f'<rect width="{W}" height="{int(y)}" fill="#FFFFFF"/>{body}</svg>')
    open(out, "w").write(svg)
    open(out.replace(".svg", ".png"), "wb").write(render(svg, W))
