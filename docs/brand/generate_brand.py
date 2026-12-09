# Regenerates every file in public/brand/, the root icons in public/, and src/components/brand/logo-paths.ts.
# Shapes match the "Shris AI" page of the Figma file "Thejands Products – Logo & Brand Mark"
# (https://www.figma.com/design/9QkpwJWnm9cPtiezEzcuDb). With BOARD_OUT set (and PYTHONPATH=docs/brand)
# it also rebuilds the presentation board (concepts, construction, lockups, icons, usage) you drag onto that page.
# One-off designer tool, not part of the site build. Needs Python 3.10+ with:
#   pip install fonttools brotli uharfbuzz resvg-py
# Run from the repo root (Plus Jakarta Sans, SIL OFL 1.1, is the site's own self-hosted display font):
#   PYTHONPATH=docs/brand BOARD_OUT=docs/brand/shris-brand-board.svg \
#     python docs/brand/generate_brand.py public/fonts/plus-jakarta-latin.woff2 public/brand src/components/brand/logo-paths.ts
"""Symbol "Kolam": one continuous line looping round four dots, after the South Indian threshold drawing."""
import io, sys, os, struct, shutil, base64, json, math
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import resvg_py

FONT, OUT = sys.argv[1], sys.argv[2]
TS_OUT = sys.argv[3] if len(sys.argv) > 3 else None
PUBLIC = os.path.dirname(os.path.abspath(OUT))
for d in ("svg", "png", "icons", "social"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

# Colours: straight from src/styles/tokens.css
INDIGO = "#6366F1"      # --shris-indigo
INDIGO_LT = "#818CF8"   # --shris-indigo-light
INK = "#0B0E17"         # --shris-navy-950
INK_DK = "#FFFFFF"      # --shris-tx-inverse
TILE = "#111625"        # --shris-navy-900
CANVAS = "#FAFBFF"      # --shris-canvas

def f(v): return f"{v:.3f}".rstrip("0").rstrip(".")
def _pt(cx, cy, R, a): a = math.radians(a); return cx + R * math.cos(a), cy + R * math.sin(a)
def arc_band(cx, cy, R, r, a0, a1):
    """Annular sector from a0 to a1 degrees, clockwise on screen. Circles only."""
    big = 1 if (a1 - a0) % 360 > 180 else 0
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = _pt(cx, cy, R, a0), _pt(cx, cy, R, a1), _pt(cx, cy, r, a1), _pt(cx, cy, r, a0)
    return f"M{f(x0)} {f(y0)}A{f(R)} {f(R)} 0 {big} 1 {f(x1)} {f(y1)}L{f(x2)} {f(y2)}A{f(r)} {f(r)} 0 {big} 0 {f(x3)} {f(y3)}Z"
def disc(cx, cy, r): return f"M{f(cx - r)} {f(cy)}a{f(r)} {f(r)} 0 1 0 {f(2 * r)} 0a{f(r)} {f(r)} 0 1 0 {f(-2 * r)} 0Z"
def kolam(c, reach, w, dot):
    """Four dots (pulli) on the axes N, E, S, W. One line loops 270 degrees round each, its open quarter facing the
    centre, so neighbouring loops meet in a cusp on the diagonals: a single unbroken line, like a sikku kolam.
    reach = outer radius of the whole mark; w = half the line weight; dot = dot radius as a share of the loop radius."""
    k = (reach - w) / (1 + math.sqrt(2)); D = k * math.sqrt(2)
    out = []
    for ang in (270, 0, 90, 180):
        dx, dy = _pt(c, c, D, ang); face = (ang + 180) % 360
        out.append(arc_band(dx, dy, k + w, k - w, face + 45, face + 315))
        out.append(disc(dx, dy, dot * k))
    return out

# 32-unit grid, centred on (16, 16). Outer reach 15 (drawn area x/y 1-31); line 2.8 thick; dots 0.36 of the loop.
MASTER = kolam(16, 15, 1.4, 0.36)
# Optical 16-unit variant (<24 px): heavier line, slightly smaller dots, so the four holes stay open at 16 px.
SMALL = kolam(8, 7.5, 1.15, 0.34)
# Inside the 16 px favicon tile: a dot inside a 3-px loop cannot be drawn, so this one size keeps the line and drops
# the dots (kolam(dot=0) emits zero-radius dots, filtered out). Pixel-checked: four lobes stay crisp.
TILE16 = [d for d in kolam(8, 7.4, 1.0, 0) if "a0 0" not in d]

def paths(ds, fill): return "".join(f'<path d="{d}" fill="{fill}"/>' for d in ds)
def g(ds, fill, s=1, tx=0, ty=0): return f'<g transform="translate({f(tx)} {f(ty)}) scale({f(s)})">{paths(ds, fill)}</g>'

# ---- Wordmark: Plus Jakarta Sans (SIL OFL 1.1) "Shris" SemiBold 600 + " AI" Regular 400, tracking -1% ----
_w = TTFont(FONT); _w.flavor = None; _b = io.BytesIO(); _w.save(_b); RAW = _b.getvalue()  # HarfBuzz can't read WOFF2
face = hb.Face(hb.Blob(RAW))
pieces = []; x = 0; cap = None
for text, wght in (("Shris", 600), (" AI", 400)):
    inst = instantiateVariableFont(TTFont(io.BytesIO(RAW)), {"wght": wght})
    upem = inst["head"].unitsPerEm; cap = cap or inst["OS/2"].sCapHeight
    gs = inst.getGlyphSet(); order = inst.getGlyphOrder()
    font = hb.Font(face); font.set_variations({"wght": wght})
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, {"liga": False, "calt": False})
    for i, p in zip(buf.glyph_infos, buf.glyph_positions):
        pieces.append((gs, order[i.codepoint], x + p.x_offset, p.y_offset))
        x += p.x_advance - 0.01 * upem
bp = BoundsPen(None)
for gs_, n, gx, gy in pieces: gs_[n].draw(TransformPen(bp, (1, 0, 0, 1, gx, gy)))
xmin, ymin, xmax, ymax = bp.bounds
CAP = 16.0                      # cap height in symbol units
k = CAP / cap
WM_W = (xmax - xmin) * k
def wordmark_d(ox, base):
    sp = SVGPathPen(None, ntos=f)
    for gs_, n, gx, gy in pieces:
        gs_[n].draw(TransformPen(sp, (k, 0, 0, -k, ox + (gx - xmin) * k, base - gy * k)))
    return sp.getCommands()

# Lockup: caps centred on the symbol (cap height 16 of 32, baseline y 24); 6-unit gap from the drawn edge (x 31),
# optically equal to the ConvoSphere/Yaazh gaps because the lobe is round.
WM_X, BASE = 37, 16 + CAP / 2
LW = round(WM_X + WM_W + 2, 2)
WD_LOCK = wordmark_d(WM_X, BASE)
WD_ALONE = wordmark_d(0, CAP)
WH = CAP + max(0, -ymin * k)

def svg(w, h, body, title="Shris AI"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{f(w)}" height="{f(h)}" viewBox="0 0 {f(w)} {f(h)}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')
def write(rel, text): open(os.path.join(OUT, rel), "w").write(text)
def render(s, width):
    d = resvg_py.svg_to_bytes(svg_string=s, width=width)
    return bytes(d) if not isinstance(d, str) else base64.b64decode(d)
def png(rel, s, width): open(os.path.join(OUT, rel), "wb").write(render(s, width))

COLOURWAYS = [("", INDIGO, INK), ("-dark", INDIGO_LT, INK_DK), ("-black", "#000000", "#000000"), ("-white", "#FFFFFF", "#FFFFFF")]
for suf, sfill, wfill in COLOURWAYS:
    sym = svg(32, 32, paths(MASTER, sfill)); small = svg(16, 16, paths(SMALL, sfill))
    lock = svg(LW, 32, paths(MASTER, sfill) + f'<path d="{WD_LOCK}" fill="{wfill}"/>')
    word = svg(round(WM_W, 2), round(WH, 2), f'<path d="{WD_ALONE}" fill="{wfill}"/>')
    write(f"svg/shris-symbol{suf}.svg", sym); write(f"svg/shris-symbol-small{suf}.svg", small)
    write(f"svg/shris-lockup{suf}.svg", lock); write(f"svg/shris-wordmark{suf}.svg", word)
    for px in (64, 128, 256, 512, 1024): png(f"png/shris-symbol{suf}-{px}.png", sym, px)
    for sc, tag in ((2, "@1x"), (4, "@2x"), (8, "@4x")): png(f"png/shris-lockup{suf}{tag}.png", lock, int(LW * sc))
    png(f"png/shris-wordmark{suf}@2x.png", word, int(WM_W * 4))

def tile(size, radius, scale, bg=TILE, fg="#FFFFFF"):
    off = size / 2 - 16 * scale
    return f'<rect width="{size}" height="{size}" rx="{radius}" fill="{bg}"/>' + g(MASTER, fg, scale, off, off)
ICON512 = svg(512, 512, tile(512, 112, 10))   # mark 300 px = 59% of the tile
MASK512 = svg(512, 512, tile(512, 0, 8.5))    # mark radius 127.5 px, well inside the 80% maskable circle (r 204.8)
fav16 = svg(16, 16, f'<rect width="16" height="16" rx="3" fill="{TILE}"/>' + paths(TILE16, "#FFFFFF"))
fav32 = svg(32, 32, tile(32, 7, 0.75))
write("icons/favicon.svg", fav32); write("icons/favicon-16.svg", fav16)
write("icons/icon-512.svg", ICON512); write("icons/icon-maskable-512.svg", MASK512)
png("icons/favicon-16.png", fav16, 16); png("icons/favicon-32.png", fav32, 32); png("icons/favicon-48.png", fav32, 48)
png("icons/apple-touch-icon.png", svg(180, 180, tile(180, 0, 3.6)), 180)
png("icons/icon-192.png", ICON512, 192); png("icons/icon-512.png", ICON512, 512)
png("icons/icon-maskable-192.png", MASK512, 192); png("icons/icon-maskable-512.png", MASK512, 512)
imgs = [(16, render(fav16, 16)), (32, render(fav32, 32)), (48, render(fav32, 48))]
head = struct.pack("<HHH", 0, 1, len(imgs)); off = 6 + 16 * len(imgs); dirs = b""; body = b""
for sz, data in imgs:
    dirs += struct.pack("<BBBBHHII", sz, sz, 0, 0, 1, 32, len(data), off); off += len(data); body += data
open(os.path.join(OUT, "icons/favicon.ico"), "wb").write(head + dirs + body)

def card(w, h, bg, sfill, wfill, lock_w):
    s = lock_w / LW; x = (w - lock_w) / 2; y = (h - 32 * s) / 2
    return svg(w, h, f'<rect width="{w}" height="{h}" fill="{bg}"/><g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
               f'{paths(MASTER, sfill)}<path d="{WD_LOCK}" fill="{wfill}"/></g>')
og = card(1200, 630, CANVAS, INDIGO, INK, 560); write("social/og-image.svg", og); png("social/og-image.png", og, 1200)
ogd = card(1200, 630, TILE, INDIGO_LT, INK_DK, 560); write("social/og-image-dark.svg", ogd); png("social/og-image-dark.png", ogd, 1200)
av = svg(400, 400, tile(400, 0, 7.5)); write("social/avatar.svg", av); png("social/avatar-400.png", av, 400)

# Root-level copies browsers and crawlers request by convention
for src, dst in (("icons/favicon.ico", "favicon.ico"), ("icons/favicon.svg", "favicon.svg"),
                 ("icons/apple-touch-icon.png", "apple-touch-icon.png"), ("social/og-image.png", "og-image.png")):
    shutil.copy(os.path.join(OUT, src), os.path.join(PUBLIC, dst))

if TS_OUT:
    open(TS_OUT, "w").write(
        "// Generated by docs/brand/generate_brand.py from the Shris brand geometry\n"
        "// (Figma 'Thejands Products – Logo & Brand Mark', page Shris AI). Do not edit by hand.\n"
        f"export const SYMBOL_PATHS = {json.dumps(MASTER)} as const;\n"
        f"export const SYMBOL_SMALL_PATHS = {json.dumps(SMALL)} as const;\n"
        f"export const WORDMARK_PATH = {json.dumps(WD_LOCK)};\n"
        f"export const LOCKUP_WIDTH = {LW};\n")
if os.environ.get("BOARD_OUT"):
    import brand_board
    brand_board.build(os.environ["BOARD_OUT"], MASTER=MASTER, SMALL=SMALL, TILE16=TILE16, WD_LOCK=WD_LOCK, LW=LW,
                      COLOURS=dict(INDIGO=INDIGO, INDIGO_LT=INDIGO_LT, INK=INK, TILE=TILE, CANVAS=CANVAS), render=render)
print(f"lockup width {LW} units, wordmark {WM_W:.2f} wide")
