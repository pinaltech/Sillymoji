"""Generates lane A smileys into src/01-smileys-emotion/.

Usage:  python3 scripts/smileys/gen_lane_A.py            # all stems in lane_A.txt
        python3 scripts/smileys/gen_lane_A.py 1f603 1f604 # selected stems
        python3 scripts/smileys/gen_lane_A.py --out /tmp/smileys_A/svg   # scratch output
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_lane_A import *

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = {}
for line in open(os.path.join(HERE, "lane_A.txt")):
    if line.strip():
        stem, name, sub, ver = line.rstrip("\n").split("\t")
        LANE[stem] = name

SMALL = {"with", "of", "and", "in", "over", "the", "a", "under"}


def titlecase(name):
    out = []
    for i, w in enumerate(name.split()):
        if i and w in SMALL:
            out.append(w)
        else:
            out.append("-".join(p.capitalize() for p in w.split("-")))
    return " ".join(out)


def title_for(stem):
    cps = " U+200D ".join("U+" + p.upper() for p in stem.split("-200d-"))
    cps = stem.replace("-200d-", " U+200D U+").upper()
    return f"{titlecase(LANE[stem])} (U+{cps})"


REG = {}


def reg(stem):
    def deco(fn):
        REG[stem] = fn
        return fn
    return deco


def make(stem, desc, ramp="yellow"):
    return Doc(stem, title_for(stem), desc, ramp)


def eyes_row(d, specs):
    """specs: list of rendered eye strings -> layer"""
    return layer("layer-eyes", *specs)


def eyepair(d, y=52, rx=8.6, ry=11.6, xl=44, xr=84, **kw):
    a = d.eye(xl, y, rx, ry, side=-1, **kw).replace("<g>", '<g id="eye-left">', 1)
    b = d.eye(xr, y, rx, ry, side=1, **kw).replace("<g>", '<g id="eye-right">', 1)
    return [a, b]


def smile_arc_eye(d, cx, cy=54.75, w=22, h=15.5, r=3.6):
    return d.ink((cx - w / 2, cy + h / 2), (cx, cy - h / 2), (cx + w / 2, cy + h / 2), r=r, kind="brow")


def wink_eye(d, cx, eye_cy, rx=8.6, ry=11.6):
    # spec 14.2 wink rule: a full-size arc beside an open lens looked dropped and heavy (brand icon review)
    return f'<g id="eye-right">\n    {smile_arc_eye(d, cx, eye_cy - 0.35 * ry, w=2 * rx + 1, h=ry, r=2.8)}\n    </g>'


# spec 14.2: closed-eye pairs are drawn at the wink scale; the full 22px arcs read heavier than the open Tier-2 lens
CLOSED_W, CLOSED_H, CLOSED_R = 0.83, 0.8, 0.8


def arc_eyes(d, y=54.75, xl=42, xr=86, w=22, h=15.5, r=3.6):
    # the apex sits at y; drop it by a quarter of the lost rise so the arc's visual centre stays put
    w2, h2, r2 = w * CLOSED_W, h * CLOSED_H, r * CLOSED_R
    y2 = y + (h - h2) / 4
    return [f'<g id="eye-{side}">\n    {smile_arc_eye(d, cx, y2, w=w2, h=h2, r=r2)}\n    </g>' for side, cx in (("left", xl), ("right", xr))]


def sphere_layer(d, **kw):
    d.add(d.sphere(**kw))


def smile(d, x0=44.5, x1=83.5, y=80.5, depth=19.0, r=3.6):
    xm = (x0 + x1) / 2
    return d.ink((x0, y), (xm, y + depth), (x1, y), r=r, kind="mouth")


def chevrons(d, y=52, r=3.5, dx=0):
    L = [(33 + dx, y - 11), (50 + dx, y), (33 + dx, y + 11)]
    R = [(95 - dx, y - 11), (78 - dx, y), (95 - dx, y + 11)]
    return [f'<g id="eye-left">\n    {d.ink_poly(L, r=r)}\n    </g>', f'<g id="eye-right">\n    {d.ink_poly(R, r=r)}\n    </g>']


# ============================================================ face-smiling
@reg("1f603")
def g_1f603():
    d = make("1f603", "Sillymoji grinning face with big eyes on a lineless circular sunset-shaded sphere with tall glossy warm-plum eyes with dual catchlights and a wide open grin with a tucked tooth bar, plum lip seam and rosy tongue.")
    d.add(d.sphere())
    # "big eyes": visibly taller and wider than 1f600's Tier-2 eyes so the two grins are told apart at 16px
    d.add(layer("layer-eyes", *eyepair(d, y=48, rx=10.6, ry=15.2, xl=43, xr=85)))
    d.add(layer("layer-mouth", grin(d, sx=0.96, sy=0.98, ty=1.0)))
    return d


@reg("1f604")
def g_1f604():
    d = make("1f604", "Sillymoji grinning face with smiling eyes on a lineless circular sunset-shaded sphere with open-ended upward closed-eye arcs and a wide open grin showing a tucked tooth bar and a smooth rosy tongue.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *arc_eyes(d, y=52)))
    d.add(layer("layer-mouth", grin(d, ty=1.0)))
    return d


def _quad_y(p0, p1, p2, x):
    best = None
    for k in range(401):
        t = k / 400
        a, b, c = (1 - t) ** 2, 2 * t * (1 - t), t * t
        px = a * p0[0] + b * p1[0] + c * p2[0]
        if best is None or abs(px - x) < best[0]:
            best = (abs(px - x), a * p0[1] + b * p1[1] + c * p2[1])
    return best[1]


def _cubic_y(p0, p1, p2, p3, x):
    best = None
    for k in range(401):
        t = k / 400
        a, b, c, e = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
        px = a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0]
        if best is None or abs(px - x) < best[0]:
            best = (abs(px - x), a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1])
    return best[1]


def clenched_teeth(d, mouth, gap_d, gap_w=3.2, rim_w=5.0, ticks=(), tick_color="#C9B6D6"):
    """Two tooth rows for a clenched grin/grimace, built so nothing overlaps: the whole cavity is one tooth plate, a dark bite
    line separates the rows, a wide plum rim frames them, and tiny inset ticks (kept clear of the rim and the bite line) suggest teeth.
    ticks: list of (x, y0, y1). Returns (teeth_path_list, extra_svg) for open_mouth(teeth=..., extra=...)."""
    tick_svg = ('<g fill="none" stroke="%s" stroke-opacity="0.6" stroke-width="1.1" stroke-linecap="round">' % tick_color
                + "".join(f'<path d="M {f(x)} {f(y0)} L {f(x)} {f(y1)}" />' for x, y0, y1 in ticks) + '</g>')
    extra = (tick_svg + f'<path d="{gap_d}" fill="none" stroke="#451732" stroke-width="{gap_w}" stroke-linecap="round" />'
             + f'<path d="{mouth}" fill="none" stroke="#331528" stroke-width="{rim_w}" />')
    return [mouth], extra


@reg("1f601")
def g_1f601():
    d = make("1f601", "Sillymoji beaming face with smiling eyes on a lineless circular sunset-shaded sphere with happy upward closed-eye arcs and a broad clenched grin showing an upper and lower row of white teeth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *arc_eyes(d, y=50)))
    mouth = "M 31.5 71 C 31.3 68.4 33.4 67.2 36 67.8 Q 64.0 74.6 92 67.8 C 94.6 67.2 96.7 68.4 96.5 71 C 95.2 85 82 94.5 64 94.5 C 46 94.5 32.8 85 31.5 71 Z"
    # tooth rows with a bite line between them; ticks are computed from the real lip curves so they never touch the rim or the bite line
    GAP = ((31.5, 73.0), (64.0, 90.0), (96.5, 73.0))
    gap_d = f"M {f(GAP[0][0])} {f(GAP[0][1])} Q {f(GAP[1][0])} {f(GAP[1][1])} {f(GAP[2][0])} {f(GAP[2][1])}"
    ticks = []
    for x in (45, 54.5, 64, 73.5, 83):
        yu = _quad_y((36, 67.8), (64, 74.6), (92, 67.8), x)
        yg = _quad_y(*GAP, x)
        yb = _cubic_y((96.5, 71), (95.2, 85), (82, 94.5), (64, 94.5), x) if x >= 64 else _cubic_y((64, 94.5), (46, 94.5), (32.8, 85), (31.5, 71), x)
        for y0, y1 in ((yu + 2.5 + 1.4, yg - 1.6 - 1.4), (yg + 1.6 + 1.4, yb - 2.5 - 1.4)):
            if y1 - y0 > 2.0:
                ticks.append((x, y0, y1))
    teeth, extra = clenched_teeth(d, mouth, gap_d, ticks=ticks)
    d.add(layer("layer-mouth", d.open_mouth(mouth, teeth=teeth, extra=extra)))
    return d


@reg("1f606")
def g_1f606():
    d = make("1f606", "Sillymoji grinning squinting face on a lineless circular sunset-shaded sphere with squeezed plum chevron eyes and a wide open laughing grin with tucked teeth and a rosy tongue.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *chevrons(d, y=48)))
    d.add(layer("layer-mouth", grin(d, sy=0.94, ty=2.6)))
    return d


@reg("1f605")
def g_1f605():
    d = make("1f605", "Sillymoji grinning face with sweat on a lineless circular sunset-shaded sphere with glossy eyes under gentle worried brows, a relieved open grin with teeth and tongue, and a glossy blue sweat stream running down the right temple into a bead.")
    d.add(d.sphere())
    # sweat sits ON the skin (spec 5.4b): shifted up-right onto upper temple with crisp yellow gap from right brow
    st, c = cheek_stream((106.5, 31), (117, 42), (113.5, 57), 1.3, 4.9)
    d.add(layer("layer-sweat", liquid(d, [st], [(c[0] - 1.5, c[1] - 1.6, 1.7, 1.0, -40)])))
    d.add(layer("layer-eyes", *eyepair(d, y=55)))
    d.add(layer("layer-eyebrows",
                d.ink((29, 40), (40, 37.4), (47.5, 28.5), r=3.5),
                d.ink((99, 40), (88, 37.4), (80.5, 28.5), r=3.5)))
    d.add(layer("layer-mouth", grin(d, sx=0.9, sy=0.92, ty=3.0)))
    return d


def cheek_stream(p0, p1, p2, w0, r, n=28):
    """Closed outline of a tear running along a quadratic centerline p0->p2, widening from w0 to a
    round bead of radius r at p2. Sampled so the whole stream shares one liquid gradient."""
    def q(t):
        a, b, c = (1 - t) ** 2, 2 * t * (1 - t), t * t
        return (a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1])
    def tan(t):
        dx = 2 * (1 - t) * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0])
        dy = 2 * (1 - t) * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1])
        l = math.hypot(dx, dy)
        return dx / l, dy / l
    def w(t):
        u = min(1.0, max(0.0, (t - 0.45) / 0.5))
        return w0 + (r - w0) * (u * u * (3 - 2 * u))
    left, right = [], []
    for k in range(n + 1):
        t = k / n
        c = q(t)
        tx, ty = tan(t)
        nx, ny = -ty, tx
        left.append((c[0] + nx * w(t), c[1] + ny * w(t)))
        right.append((c[0] - nx * w(t), c[1] - ny * w(t)))
    tx, ty = tan(1.0)
    nx, ny = -ty, tx
    cap = []
    for k in range(1, 12):
        a = math.pi * k / 12
        cap.append((p2[0] + nx * r * math.cos(a) + tx * r * math.sin(a), p2[1] + ny * r * math.cos(a) + ty * r * math.sin(a)))
    pts = left + cap + right[::-1]
    return "M " + " L ".join(pt(p) for p in pts) + " Z", p2



@reg("1f602")
def g_1f602():
    d = make("1f602", "Sillymoji face with tears of joy on a lineless circular sunset-shaded sphere with squeezed upward closed-eye arcs, a wide open laughing grin with teeth and tongue, and glossy blue tears flying from both eyes.")
    d.add(d.sphere())
    # tears run out from under the lid and trail down the cheek as one wet stream ending in a bead
    sa, ca = cheek_stream((34, 55), (23.5, 59.5), (20.5, 76), 1.5, 5.4)
    sb, cb = cheek_stream((94, 55), (104.5, 59.5), (107.5, 76), 1.5, 5.4)
    d.add(layer("layer-tears", liquid(d, [sa, sb], [
        (ca[0] + 1.6, ca[1] - 1.8, 1.9, 1.15, 40), (cb[0] - 1.6, cb[1] - 1.8, 1.9, 1.15, -40)])))
    d.add(layer("layer-eyes", *arc_eyes(d, y=51, xl=43, xr=85)))
    d.add(layer("layer-mouth", grin(d, sy=0.96, ty=2.0)))
    return d


@reg("1f642")
def g_1f642():
    d = make("1f642", "Sillymoji slightly smiling face on a lineless circular sunset-shaded sphere with glossy plum eyes and a calm sculpted closed smile.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=58.5, rx=8.8, ry=11.5, xl=43.5, xr=84.5)))
    d.add(layer("layer-mouth", d.ink((47, 84.5), (64, 95.5), (81, 84.5), r=3.4, kind="mouth")))
    return d


@reg("1f643")
def g_1f643():
    d = make("1f643", "Sillymoji upside-down face on a lineless circular sunset-shaded sphere with every feature rotated half a turn: glossy plum eyes sit low and a calm closed smile arches across the forehead, while the studio lighting stays locked to the upper-left key.")
    d.T = lambda p: rot(p, 180)
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=58.5, rx=8.8, ry=11.5, xl=43.5, xr=84.5)))
    d.add(layer("layer-mouth", d.ink((44.5, 84.5), (64, 98.5), (83.5, 84.5), r=3.5, kind="mouth")))
    return d


MELT = [(64, 9), (86, 13), (102, 27), (110, 47), (112, 66), (110, 82), (113, 93), (120, 101), (122, 110), (115, 117.5),
        (100, 120), (82, 118.5), (64, 120.5), (46, 118.5), (28, 120), (13, 117.5), (6.5, 110), (8, 101), (15, 93),
        (18, 82), (16, 66), (18, 47), (26, 27), (42, 13)]


@reg("1fae0")
def g_1fae0():
    d = make("1fae0", "Sillymoji melting face: a lineless sunset-shaded head whose lower half liquefies downward, sagging and widening into a glossy puddle at the bottom, with full glossy eyes sliding down at mismatched heights and a slightly distorted, sagging smile.")
    melt_d = cr_path(MELT, closed=True)
    d.add(d.sphere(clip_d=melt_d))
    # where the head slumps into the puddle: soft contact shadow + a thin sunlit puddle surface, both clipped to the silhouette
    sh = d.filt("blur-shadow")
    clip = d.ref("clip-face")
    d.add(layer("layer-puddle",
                f'<g clip-path="{clip}">'
                f'<ellipse cx="64" cy="99" rx="40" ry="5.5" fill="#C9483B" fill-opacity="0.2" filter="{sh}" />'
                f'<ellipse cx="64" cy="112" rx="46" ry="6.6" fill="#FFFCE0" fill-opacity="0.26" filter="{sh}" />'
                f'</g>',
                '<ellipse cx="38" cy="112.5" rx="9" ry="1.7" fill="#FFFCE0" fill-opacity="0.55" />',
                '<ellipse cx="94" cy="111" rx="6.5" ry="1.4" fill="#FFFCE0" fill-opacity="0.5" />'))
    # full open eyes (no lids) slid down at mismatched heights and sizes
    l = d.eye(42, 52, 9.0, 12.8, side=-1)
    r = d.eye(86, 59, 8.6, 11.4, side=1)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    # slightly distorted smile: wide, sagging at the left, lifted and stretched on the right
    d.add(layer("layer-mouth", d.ink((37, 82), (60, 96), (94, 80), r=3.5, kind="mouth")))
    return d


@reg("1f609")
def g_1f609():
    d = make("1f609", "Sillymoji winking face on a lineless circular sunset-shaded sphere with one glossy open plum eye, one upward closed winking arc, and a cheeky sculpted smile.")
    d.add(d.sphere())
    l = d.eye(44, 53, 8.6, 11.6, side=-1).replace("<g>", '<g id="eye-left">', 1)
    r = wink_eye(d, 86, 53)
    d.add(layer("layer-eyes", l, r))
    d.add(layer("layer-mouth", d.ink((43, 81.5), (65, 100), (88, 80.5), r=3.5, kind="mouth")))
    return d


@reg("1f607")
def g_1f607():
    d = make("1f607", "Sillymoji smiling face with halo on a lineless circular sunset-shaded sphere with gentle upward closed-eye arcs, soft rosy cheek blush, a serene smile, and a glossy golden halo floating above the head.")
    tf = "translate(64 71.5) scale(0.92) translate(-64 -64)"
    d.add(f'  <g id="layer-head" transform="{tf}">')
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(29, 76), d.blush(99, 76)))
    # the 0.92 head scale would take the arcs under the R1 21% floor
    d.add(layer("layer-eyes", *arc_eyes(d, y=54.75, w=23.5)))
    d.add(layer("layer-mouth", d.ink((46, 80.5), (64, 98), (82, 80.5), r=3.5, kind="mouth")))
    d.add("  </g>")
    gold = d.lin("halo-gold", 'gradientUnits="userSpaceOnUse" x1="40" y1="5" x2="88" y2="20"',
                 [(0, "#FFFAD1"), (38, "#FFCF38"), (74, "#E38D1E"), (100, "#FF8C6B")])
    sh = d.filt("blur-shadow")
    d.add(layer("layer-halo",
                f'<ellipse cx="64" cy="16.8" rx="25" ry="5.8" fill="none" stroke="{d.ramp["brow_shadow"]}" stroke-opacity="0.22" stroke-width="5.6" filter="{sh}" />',
                f'<ellipse cx="64" cy="15" rx="25" ry="5.8" fill="none" stroke="{gold}" stroke-width="6" />',
                '<path d="M 43.5 12.8 Q 52 8.8 64 9.1" fill="none" stroke="#FFFCE0" stroke-opacity="0.8" stroke-width="1.6" stroke-linecap="round" />'))
    return d


# ============================================================ face-affection
def pucker(d, cx, cy, s=1.18):
    """Small pursed kiss: plum cavity ringed by plump rosy lips with a lip highlight."""
    sh = d.filt("blur-shadow")
    lips = d.rad("lips", 'cx="38%" cy="30%" r="80%"', [(0, "#FF9DB4"), (46, "#F0507C"), (100, "#B8325E")])
    cav = d.lin("mouth-cavity", 'x1="50%" y1="0%" x2="50%" y2="100%"', STOPS["cavity"])
    rx, ry = 7.8 * s, 6.8 * s
    return (f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" transform="translate(0.4 1.6)" fill="{d.ramp["mouth_shadow"]}" fill-opacity="0.24" filter="{sh}" />'
            f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{lips}" />'
            f'<ellipse cx="{f(cx)}" cy="{f(cy + 0.3)}" rx="{f(3.3 * s)}" ry="{f(2.9 * s)}" fill="{cav}" />'
            f'<ellipse cx="{f(cx - 2.9 * s)}" cy="{f(cy - 3.6 * s)}" rx="{f(2.7 * s)}" ry="{f(1.1 * s)}" transform="rotate(-14 {f(cx - 2.9 * s)} {f(cy - 3.6 * s)})" fill="#FFFFFF" fill-opacity="0.78" />'
            f'<circle cx="{f(cx + 4.4 * s)}" cy="{f(cy + 3 * s)}" r="{f(0.9 * s)}" fill="#FFE3EA" fill-opacity="0.7" />')


@reg("1f970")
def g_1f970():
    d = make("1f970", "Sillymoji smiling face with hearts on a lineless circular sunset-shaded sphere with upward closed-eye arcs, soft rosy cheek blush and a warm smile, surrounded by three floating glossy red hearts.")
    d.add('  <g id="layer-head" transform="translate(64 68) scale(0.9) translate(-64 -64)">')
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(29, 76), d.blush(99, 76)))
    d.add(layer("layer-eyes", *arc_eyes(d, y=54.75)))
    d.add(layer("layer-mouth", d.ink((45, 80.5), (64, 99.5), (83, 80.5), r=3.6, kind="mouth")))
    d.add("  </g>")
    on = d.clip("clip-face-hearts", '<circle cx="64" cy="68" r="50.4" />')
    d.add(layer("layer-hearts", heart_group(d, 25.5, 28.5, 37, -16, shadow_clip=on), heart_group(d, 104, 23, 31, 14, shadow_clip=on), heart_group(d, 110, 60, 24, 18, shadow_clip=on)))
    return d


@reg("1f60d")
def g_1f60d():
    d = make("1f60d", "Sillymoji smiling face with heart-eyes on a lineless circular sunset-shaded sphere with two plump glossy red hearts for eyes and a wide open grin with tucked teeth and a rosy tongue.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{heart_group(d, 40.5, 49, 35, -6)}</g>', f'<g id="eye-right">{heart_group(d, 87.5, 49, 35, 6)}</g>'))
    d.add(layer("layer-mouth", grin(d, sx=0.94, sy=0.9, ty=6)))
    return d


@reg("1f929")
def g_1f929():
    d = make("1f929", "Sillymoji star-struck face on a lineless circular sunset-shaded sphere with two glossy golden stars for eyes and a wide open amazed grin with tucked teeth and a rosy tongue.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{gold_star(d, 41, 49, 19, 9, -8)}</g>', f'<g id="eye-right">{gold_star(d, 87, 49, 19, 9, 8)}</g>'))
    d.add(layer("layer-mouth", grin(d, sx=0.94, sy=0.9, ty=6)))
    return d


@reg("1f618")
def g_1f618():
    d = make("1f618", "Sillymoji face blowing a kiss on a lineless circular sunset-shaded sphere with one glossy open eye, one winking upward arc, a small puckered kiss mouth, soft cheek blush and a glossy red heart floating away.")
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 74, 14, 10.5), d.blush(100, 74, 14, 10.5)))
    l = d.eye(42, 53, 8.6, 11.6, side=-1).replace("<g>", '<g id="eye-left">', 1)
    r = wink_eye(d, 82, 53)
    d.add(layer("layer-eyes", l, r))
    d.add(layer("layer-mouth", pucker(d, 59, 86)))
    d.add(layer("layer-heart", heart_group(d, 97, 85, 33, 12)))
    return d


@reg("1f617")
def g_1f617():
    d = make("1f617", "Sillymoji kissing face on a lineless circular sunset-shaded sphere with glossy plum eyes and a small plump puckered kiss mouth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=52)))
    d.add(layer("layer-mouth", pucker(d, 64, 88)))
    return d


@reg("263a")
def g_263a():
    d = make("263a", "Sillymoji smiling face on a lineless circular sunset-shaded sphere with softly closed downward eye arcs, warm rosy cheek blush blooms and a broad gentle smile.")
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 75), d.blush(101, 75)))
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42, 54)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86, 54)}</g>'))
    d.add(layer("layer-mouth", d.ink((40.5, 79), (64, 101), (87.5, 79), r=3.6, kind="mouth")))
    return d


def closed_down_eye(d, cx, cy=53, w=22, h=13, r=3.4):
    h2 = h * CLOSED_H
    cy, w, h, r = cy - (h - h2) / 4, w * CLOSED_W + 1, h2, r * CLOSED_R
    return d.ink((cx - w / 2, cy - h / 2), (cx, cy + h / 2 + 2), (cx + w / 2, cy - h / 2), r=r, kind="brow")


@reg("1f61a")
def g_1f61a():
    d = make("1f61a", "Sillymoji kissing face with closed eyes on a lineless circular sunset-shaded sphere with relaxed downward closed-eye arcs, rosy cheek blush and a small puckered kiss mouth.")
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 76, 15, 11), d.blush(101, 76, 15, 11)))
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86)}</g>'))
    d.add(layer("layer-mouth", pucker(d, 64, 88)))
    return d


@reg("1f619")
def g_1f619():
    d = make("1f619", "Sillymoji kissing face with smiling eyes on a lineless circular sunset-shaded sphere with upward smiling eye arcs and a small puckered kiss mouth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *arc_eyes(d, y=54.75)))
    d.add(layer("layer-mouth", pucker(d, 64, 88)))
    return d


@reg("1f972")
def g_1f972():
    d = make("1f972", "Sillymoji smiling face with tear on a lineless circular sunset-shaded sphere with glossy plum eyes under gently raised brows, a soft smile and a single glossy blue tear rolling down one cheek.")
    d.add(d.sphere())
    sa, ca = cheek_stream((39, 64), (32, 70), (30, 90), 1.5, 5.4)
    d.add(layer("layer-tears", liquid(d, [sa], [(ca[0] + 1.6, ca[1] - 1.8, 1.9, 1.15, 40)])))
    d.add(layer("layer-eyes", *eyepair(d, y=57, rx=8.8, ry=11.5, xl=43.5, xr=84.5)))
    d.add(layer("layer-eyebrows",
                d.ink((28.5, 40), (39.5, 37.4), (47, 28.5), r=3.5),
                d.ink((99.5, 40), (88.5, 37.4), (81, 28.5), r=3.5)))
    d.add(layer("layer-mouth", d.ink((46, 86), (64, 97.5), (82, 86), r=3.5, kind="mouth")))
    return d


# ============================================================ face-tongue
def throat_shade(d, key, shape, tf, unrot, mouth_d, top, lip):
    """Darkens the part of a shape still inside the mouth. The fade reaches zero before the lip at y=lip:
    ending on the lip leaves a hard line that makes the shape look transparent."""
    shade = d.lin(f"throat-{key}", f'gradientUnits="userSpaceOnUse" x1="0" y1="{f(top)}" x2="0" y2="{f(top + (lip - top) * 0.86)}"',
                  [(0, "#451732", .92), (45, "#5A1233", .5), (100, "#5A1233", 0)], True)
    mcl = d.clip(d.uid("clip-mouth-tongue-"), f'<path d="{mouth_d}" />')
    return f'<g clip-path="{mcl}" transform="{unrot}"><g transform="{tf}"><path d="{shape}" fill="{shade}" /></g></g>'


def _flatten(d, n=24):
    out, cur = [], None
    for cmd, v in parse_path(d):
        if cmd == "Z":
            continue
        pts = [(v[i], v[i + 1]) for i in range(0, len(v), 2)]
        if cmd in "ML":
            out += pts
        else:
            c = [cur] + pts
            for k in range(1, n + 1):
                q, t = c, k / n
                while len(q) > 1:
                    q = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t) for (x0, y0), (x1, y1) in zip(q, q[1:])]
                out.append(q[0])
        cur = pts[-1]
    return out


def _inside(p, poly):
    hit = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < x0 + (p[1] - y0) * (x1 - x0) / (y1 - y0):
            hit = not hit
    return hit


def tongue_out(d, mouth_d, root, bend, tip, w, flare=1.2, cast=None):
    """One tongue swept along the curve root-bend-tip (spec 14.2). Returns (inner, outer): `inner` is the broad base for
    open_mouth(extra=...), so it sits under the lip seam; `outer` is the part past the lip, painted over the seam with
    the same gradient. Only the outer part gets an edge line: an outline that closes inside the mouth reads as a sticker.
    `cast` is a closed lip line that drops its shadow on the tongue."""
    N, r = 60, w / 2
    ax = [((1 - t) ** 2 * root[0] + 2 * t * (1 - t) * bend[0] + t * t * tip[0],
           (1 - t) ** 2 * root[1] + 2 * t * (1 - t) * bend[1] + t * t * tip[1]) for t in (k / N for k in range(N + 1))]
    arc = [0.0]
    for p, q in zip(ax, ax[1:]):
        arc.append(arc[-1] + math.dist(p, q))
    total, lips = arc[-1], _flatten(mouth_d)
    lip = max(k for k in range(N + 1) if _inside(ax[k], lips))
    # the side edges leave a curved lip before the axis does, so the base has to finish narrowing there
    neck = min(max([k for k in range(lip + 1) if _inside((ax[k][0] + r * s * (ax[k + 1][1] - ax[k][1]) / math.dist(ax[k], ax[k + 1]),
                                                          ax[k][1] - r * s * (ax[k + 1][0] - ax[k][0]) / math.dist(ax[k], ax[k + 1])), lips)] or [0])
               for s in (1, -1))
    narrow = arc[neck] + 1.0
    cap, dome = r * 0.95, min(r * 0.8, arc[lip] * 0.75)

    def half(u):
        k = min(1.0, max(0.0, (narrow - u) / narrow))
        h = r * (1 + (flare - 1) * k * k * (3 - 2 * k))
        if u > narrow:
            h *= 1 + 0.07 * math.sin(math.pi * (u - narrow) / (total - narrow))
        if u < dome:
            h *= math.sqrt(max(0.0, 1 - (1 - u / dome) ** 2))
        if u > total - cap:
            h *= math.sqrt(max(0.0, 1 - ((u - total + cap) / cap) ** 2))
        return h

    # denser samples at both ends keep the round caps smooth
    us = [total * (1 - math.cos(math.pi * k / 44)) / 2 for k in range(45)]

    def at(u):
        k = min(N - 1, max(i for i in range(N + 1) if arc[i] <= u + 1e-9))
        t = (u - arc[k]) / (arc[k + 1] - arc[k])
        (x0, y0), (x1, y1) = ax[k], ax[k + 1]
        n = math.dist(ax[k], ax[k + 1])
        return (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t), ((x1 - x0) / n, (y1 - y0) / n)

    def side(u, s):
        (x, y), (tx, ty) = at(u)
        return (x - ty * half(u) * s, y + tx * half(u) * s)

    def exit_u(s):
        return max(u for u in (total * k / 300 for k in range(301)) if _inside(side(u, s), lips))

    def outline(back):
        ua, ub = max(0, exit_u(1) - back), max(0, exit_u(-1) - back)
        a = [side(ua, 1)] + [side(u, 1) for u in us if u > ua + 0.4]
        b = [side(ub, -1)] + [side(u, -1) for u in us if ub + 0.4 < u < total - 1e-6]
        return a + b[::-1]

    full = [side(u, 1) for u in us] + [side(u, -1) for u in us[1:-1]][::-1]
    (lx, ly), (dx, dy) = at(arc[lip])
    out_len = total - arc[lip]
    n = d.uid("tongue-")
    gx, gy = lx + dx * out_len * 0.22 - 2, ly + dy * out_len * 0.22 - 1
    skin = d.rad(n, f'gradientUnits="userSpaceOnUse" cx="{f(gx)}" cy="{f(gy)}" r="{f(out_len * 0.95 + 2)}"',
                 [(0, "#FF8DA8"), (52, "#FF5480"), (100, "#D1285C")])
    # the shade must reach zero before the outer part starts, or its cut line shows
    end = max(2.0, min(exit_u(1), exit_u(-1), arc[lip]) - 2.4)
    (sx, sy), _ = at(end)
    throat = d.lin(f"throat-{n}", f'gradientUnits="userSpaceOnUse" x1="{f(root[0])}" y1="{f(root[1])}" x2="{f(sx)}" y2="{f(sy)}"',
                   [(0, "#3B1230", .95), (50, "#5A1233", .55), (100, "#5A1233", 0)], True)
    body = cr_path(full)
    inner = f'<path d="{body}" fill="{skin}" /><path d="{body}" fill="{throat}" />'

    # each side's edge line fades in where that side crosses the lip, so it has no visible start; the two strokes are
    # opaque because they overlap at the tip
    rims = ""
    for i, sd in enumerate((1, -1)):
        u0 = max(0, exit_u(sd) - 1.4)
        (ex0, ey0), (ex1, ey1) = side(u0, sd), side(u0 + 3.6, sd)
        rim = d.lin(f"rim{i}-{n}", f'gradientUnits="userSpaceOnUse" x1="{f(ex0)}" y1="{f(ey0)}" x2="{f(ex1)}" y2="{f(ey1)}"',
                    [(0, "#B32458", 0), (100, "#B32458", 1)], True)
        line = [side(u0, sd)] + [side(u, sd) for u in us if u > u0 + 0.4] + [side(us[-2], -sd)]
        rims += f'<path d="{cr_path(line, closed=False)}" fill="none" stroke="{rim}" stroke-width="1.7" stroke-linejoin="round" />'
    edge = cr_path(outline(2.2), closed=False)
    hang = cr_path(outline(2.2), closed=False) + " Z"
    groove = [at(arc[lip] + out_len * k)[0] for k in (-0.12, 0.12, 0.34, 0.56)]
    lit = 1 if dy > dx * 0.6 else -1
    sheen = [tuple(c + (e - c) * 0.55 for c, e in zip(at(u)[0], side(u, lit))) for u in (arc[lip] + out_len * k for k in (0.14, 0.32, 0.5))]
    fine = d.filt("blur-fine")
    outer = (f'<path d="{edge}" transform="translate(0.8 2)" fill="#9E2F1A" fill-opacity="0.3" filter="{d.filt("blur-shadow")}" />'
             f'<path d="{hang}" fill="{skin}" />'
             f'{rims}'
             f'<path d="{cr_path(sheen, closed=False)}" fill="none" stroke="#FFD0DC" stroke-opacity="0.42" stroke-width="3" stroke-linecap="round" filter="{fine}" />'
             f'<path d="{cr_path(groove, closed=False)}" fill="none" stroke="{TONGUE_EDGE}" stroke-opacity="0.6" stroke-width="2" stroke-linecap="round" filter="{fine}" />')
    if cast:
        cl = d.clip(d.uid("clip-tongue-"), f'<path d="{hang}" />')
        outer += (f'<g clip-path="{cl}"><path d="{cast}" fill="none" stroke="#5A1233" stroke-opacity="0.8" stroke-width="5" '
                  f'filter="{d.filt("blur-soft")}" /></g>')
    return inner, outer


def grin_tongue(d, sx, sy, ty, root, bend, tip, w, flare=1.2, teeth=True):
    mouth_d = map_path(MOUTH_D, affine(sx, sy, 0, ty, 64, 71.9))
    inner, outer = tongue_out(d, mouth_d, root, bend, tip, w, flare)
    d.add(layer("layer-mouth", grin(d, sx=sx, sy=sy, ty=ty, tongue=False, teeth=teeth, extra=inner)))
    d.add(layer("layer-tongue", outer))


def tongue_smile(d, y=82, w=22):
    return d.ink((64 - w, y), (64, y + 8), (64 + w, y), r=3.5, kind="mouth")


@reg("1f60b")
def g_1f60b():
    d = make("1f60b", "Sillymoji face savoring food on a lineless circular sunset-shaded sphere with happy upward closed-eye arcs, a contented closed smile and a glossy rosy tongue poking out between the lips to one side.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *arc_eyes(d, y=52)))
    # closed smile: the lips part along the middle of the ink line, so the tongue starts there and laps over the lower half
    seam = "M 42 77 Q 64 97 86 77"
    _, outer = tongue_out(d, "M 42 70 Q 64 90 86 70 L 86 77 Q 64 97 42 77 Z", root=(71.4, 80.6), bend=(76, 93), tip=(80.5, 106),
                          w=18, flare=1.0, cast=seam)
    below = d.clip("clip-below-seam", f'<path d="{seam} L 128 77 L 128 128 L 0 128 L 0 77 Z" />')
    d.add(layer("layer-mouth", d.ink((42, 78), (64, 98), (86, 78), r=3.6, kind="mouth")))
    d.add(layer("layer-tongue", f'<g clip-path="{below}">{outer}</g>'))
    return d


@reg("1f61b")
def g_1f61b():
    d = make("1f61b", "Sillymoji face with tongue on a lineless circular sunset-shaded sphere with glossy plum eyes, a playful open smile and a smooth rosy tongue sticking out over the lower lip.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=50)))
    grin_tongue(d, 0.76, 0.68, 1.5, root=(64, 82.5), bend=(64, 96), tip=(64, 113), w=23)
    return d


@reg("1f61c")
def g_1f61c():
    d = make("1f61c", "Sillymoji winking face with tongue on a lineless circular sunset-shaded sphere with one glossy open eye, one winking closed arc, a mischievous smile and a smooth rosy tongue sticking out.")
    d.add(d.sphere())
    l = d.eye(43, 51, 8.6, 11.6, side=-1).replace("<g>", '<g id="eye-left">', 1)
    r = wink_eye(d, 85, 51)
    d.add(layer("layer-eyes", l, r))
    grin_tongue(d, 0.76, 0.68, 1.5, root=(66, 82.5), bend=(68.5, 96), tip=(73, 112), w=22)
    return d


@reg("1f92a")
def g_1f92a():
    d = make("1f92a", "Sillymoji zany face on a lineless circular sunset-shaded sphere with mismatched googly white eyes, one huge with its pupil rolled up and left and one small with its pupil dropped down and right, cocked brows, and a crooked open grin sliding up one cheek with a long rosy tongue flopping out.")
    d.add(d.sphere())
    big = d.eye_sclera(39, 56, 17, 18, -5.4, -6.2, 9.2, side=-1).replace("<g>", '<g id="eye-left">', 1)
    small = d.eye_sclera(86, 41, 11.5, 12, 3.4, 4.0, 6.4, side=1).replace("<g>", '<g id="eye-right">', 1)
    d.add(layer("layer-eyes", big, small))
    d.add(layer("layer-eyebrows",
                d.ink((22, 33), (31, 20), (48, 28), r=3.5),
                d.ink((75, 24), (85, 18), (96, 22), r=3.4)))
    d.add('  <g id="layer-grin" transform="translate(2 -1) rotate(-27 64 64)">')
    grin_tongue(d, 0.92, 0.78, 4.5, root=(65, 85), bend=(66, 99), tip=(67, 116), w=25)
    d.add("  </g>")
    return d


@reg("1f61d")
def g_1f61d():
    d = make("1f61d", "Sillymoji squinting face with tongue on a lineless circular sunset-shaded sphere with squeezed plum chevron eyes, a goofy smile and a big rosy tongue sticking out.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *chevrons(d, y=48)))
    grin_tongue(d, 0.88, 0.74, 0.0, root=(64, 82), bend=(64, 96), tip=(64, 113.5), w=27)
    return d


@reg("1f911")
def g_1f911():
    d = make("1f911", "Sillymoji money-mouth face on a lineless circular sunset-shaded sphere with glossy green dollar signs for eyes and a wide open grin with a green banknote hanging out of the mouth like a tongue.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{dollar_sign(d, 42, 50, 0.95)}</g>', f'<g id="eye-right">{dollar_sign(d, 86, 50, 0.95)}</g>'))
    bill = d.lin("bill-body", 'x1="10%" y1="0%" x2="80%" y2="100%"', [(0, "#C8FA75"), (36, "#3BD466"), (78, "#12A67C"), (100, "#0D696B")])
    sh = d.filt("blur-shadow")
    # the note starts right under the teeth so it reads as bitten, then hangs over the lower lip
    top, bot = 84.5, 117.0
    bd = f"M 48 {f(top)} L 80 {f(top)} L 80 {f(bot - 4)} Q 80 {f(bot)} 76 {f(bot)} L 52 {f(bot)} Q 48 {f(bot)} 48 {f(bot - 4)} Z"
    mouth_d = map_path(MOUTH_D, affine(0.96, 0.86, 0, 3.0, 64, 71.9))
    tf = f"rotate(-5 64 {f(top)})"
    d.add(layer("layer-mouth", grin(d, sx=0.96, sy=0.86, ty=3.0, tongue=False)))
    d.add(layer("layer-banknote",
                f'<path d="{bd}" transform="translate(1 2) {tf}" fill="#0D696B" fill-opacity="0.3" filter="{sh}" />',
                f'<g transform="{tf}"><path d="{bd}" fill="{bill}" />'
                f'<path d="M 51.6 {f(top)} L 51.6 {f(bot - 3.6)} L 76.4 {f(bot - 3.6)} L 76.4 {f(top)}" fill="none" stroke="#E4FFC8" stroke-opacity="0.7" stroke-width="1.6" stroke-linejoin="round" />'
                f'<ellipse cx="64" cy="102" rx="7" ry="7.8" fill="#E4FFC8" fill-opacity="0.85" />'
                f'<ellipse cx="64" cy="102" rx="3.7" ry="4.3" fill="#12A67C" fill-opacity="0.8" />'
                f'{throat_shade(d, "bill", bd, tf, f"rotate(5 64 {f(top)})", mouth_d, top, 102)}</g>'))
    return d


# ============================================================ face-hand
@reg("1f917")
def g_1f917():
    d = make("1f917", "Sillymoji smiling face with open hands on a lineless circular sunset-shaded sphere with happy upward closed-eye arcs and a warm open grin, with two plump yellow hands raised open at the lower cheeks as if offering a hug.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *arc_eyes(d, y=50)))
    d.add(layer("layer-mouth", grin(d, sx=0.64, sy=0.66, ty=-2.0)))
    d.add(layer("layer-hands",
                f'<g id="hand-left">{face_flat_hand(d, Place(29, 95, -14, True, 0.86), tips=(22, 26, 25, 19), thumb=0.8, split=2.5)}</g>',
                f'<g id="hand-right">{face_flat_hand(d, Place(99, 95, 14, False, 0.86), tips=(22, 26, 25, 19), thumb=0.8, split=2.5)}</g>'))
    return d


def face_flat_hand(d, pl, tips=(24, 28, 26, 20), thumb=1.0, split=0.0, splay=1.5):
    """Flat hand seen from the back, four fingers held together side by side (never stacked horizontal bars, spec 15.5
    C.12): fingers and thumb are drawn first and the palm last over their roots (ext rule, 15.5 A.1).  Local frame:
    fingers point up (-y), index on the -x side, thumb on the -x side below it.  thumb: length factor (0 = hidden).
    split: spreads the fingertips into a V between middle and ring (peeking / open hug hands); roots stay put inside the palm.
    splay: how much further than their neighbours the index and pinky spread."""
    xs, rs = (-11.4, -3.8, 3.8, 11.4), (4.6, 4.8, 4.6, 4.0)
    parts = []
    if thumb:
        parts.append(finger_part(pl(-12, 16), pl(-12 - 8 * thumb, 16 - 16 * thumb), 5.6 * pl.sc, 4.6 * pl.sc, bend=0.6, warm=0.5, cast=False))
    for i in (3, 2, 1, 0):          # pinky first so the index side overlaps toward the light
        spread = split * (1.0 if i >= 2 else -1.0) * (1.0 if i in (1, 2) else splay)
        parts.append(finger_part(pl(xs[i], 2), pl(xs[i] * 1.04 + spread, -tips[i]), rs[i] * pl.sc, rs[i] * 0.9 * pl.sc,
                                 warm=0.2 + 0.18 * i, sdir=(1.0, 1.2), sop=0.24))
    palm = [pl(x, y) for x, y in ((-16.5, -1), (-11, -4.5), (0, -5.5), (11, -4.5), (16, -1), (16.5, 10), (13, 20), (9, 30), (-5, 31),
                                  (-12, 22), (-16.5, 12))]
    parts.append(blob_part(palm, warm=0.42, cast=False))
    return hand_v2(d, parts, face_clip=True, shadow_dx=1.2, shadow_dy=2.2, shadow_op=0.30)


def face_point_fist(d, pl, index_len=30):
    """Palm-view fist with the index raised (thinking / shushing): index grows from under the palm, the curled fingers are
    knuckle-topped stubs side by side on the palm (staggered, not stacked bars), the thumb folds across them."""
    parts = [finger_part(pl(-9, 2), pl(-9, -index_len), 4.8 * pl.sc, 4.3 * pl.sc, warm=0.1, cast=False)]
    palm = [pl(x, y) for x, y in ((-15, -3), (-6, -6.5), (6, -6.5), (15, -3), (17, 8), (15, 19), (6, 24), (-6, 24), (-15, 19), (-17, 8))]
    parts.append(blob_part(palm, warm=0.4, cast=False))
    for x, top, ln, r, w in ((-0.5, -6.5, 11, 4.5, 0.35), (7.5, -5.5, 10, 4.3, 0.6), (14, -2, 8, 3.7, 0.85)):
        parts.append(finger_part(pl(x, top), pl(x + 0.6, top + ln), r * pl.sc, r * 0.95 * pl.sc, warm=w, sdir=(0.6, 1.6), sop=0.24, sheen=False))
    # folded thumb (melt, spec 15.5 A.2): the tip half lies on the curled fingers with a contact shadow; the root half is
    # drawn after it in the palm's warmth with no shadow and no sheen, rooted well inside the palm edge, so it dissolves
    # into the thenar instead of ending in a round knob past the palm edge
    parts.append(finger_part(pl(-6, 13.6), pl(4, 10.5), 5.0 * pl.sc, 4.4 * pl.sc, warm=0.4, sdir=(0.5, 1.8), sop=0.28))
    parts.append(finger_part(pl(-11, 16.5), pl(-3.5, 13.8), 5.4 * pl.sc, 5.0 * pl.sc, warm=0.4, cast=False, sheen=False))
    return hand_v2(d, parts, face_clip=True, shadow_dx=1.2, shadow_dy=2.2, shadow_op=0.30)


def hand_over_mouth(d, cx=66, cy=93):
    """§14.2/§15.3 cupped hand over mouth: unified palm+thumb + 4 staggered curved fingers."""
    pl = Place(cx, cy, -9)
    palm_pts = [pl(x, y) for x, y in [(-2, -10), (7, -14), (16, -11), (21, -2), (21, 8), (15, 16), (6, 17), (-2, 14)]]
    parts = [
        blob_part(palm_pts, warm=0.50, cast=False),
        finger_part(pl(11, 12.2), pl(-12.0, 12.8), 4.6, 4.0, bend=-0.8, warm=0.95, sdir=(0.4, 1.6), sop=0.26),
        finger_part(pl(11, 5.0), pl(-18.5, 5.2), 4.9, 4.3, bend=-1.1, warm=0.66, sdir=(0.4, 1.7), sop=0.28),
        finger_part(pl(11, -2.5), pl(-22.0, -3.2), 5.1, 4.5, bend=-1.4, warm=0.34, sdir=(0.4, 1.8), sop=0.28),
        finger_part(pl(9, -10.0), pl(-16.8, -11.2), 4.9, 4.3, bend=-1.5, warm=0.08, sdir=(0.4, 1.8), sop=0.28),
        finger_part(pl(15.5, 7.0), pl(7.5, -13.0), 6.2, 4.6, bend=2.6, warm=0.24, sdir=(-1.0, 1.3), sop=0.22),
    ]
    return hand_v2(d, parts, face_clip=True, shadow_dx=1.2, shadow_dy=2.2, shadow_op=0.30)


@reg("1f92d")
def g_1f92d():
    d = make("1f92d", "Sillymoji face with hand over mouth on a lineless circular sunset-shaded sphere with giggling upward closed-eye arcs, soft cheek blush and a plump yellow flat hand, fingers together, held over the mouth.")
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(29, 74), d.blush(99, 74)))
    d.add(layer("layer-eyes", *arc_eyes(d, y=52)))
    d.add(layer("layer-mouth", d.ink((48, 84), (60, 92), (70, 86), r=3.4, kind="mouth")))
    d.add(layer("layer-hand", face_flat_hand(d, Place(84, 96, -54, False, 0.9), thumb=0.8)))
    return d


@reg("1fae2")
def g_1fae2():
    d = make("1fae2", "Sillymoji face with open eyes and hand over mouth on a lineless circular sunset-shaded sphere with oversized wide glossy eyes under high raised brows and a plump yellow flat hand, fingers together, pressed over a gasping mouth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=54, rx=13.4, ry=15.0, xl=42, xr=86)))
    d.add(layer("layer-eyebrows", d.ink((26, 32), (39, 20), (55, 28), r=3.5), d.ink((73, 28), (89, 20), (102, 32), r=3.5)))
    d.add(layer("layer-hand", face_flat_hand(d, Place(71, 95, -24, False, 0.86), thumb=0.8)))
    return d


@reg("1fae3")
def g_1fae3():
    d = make("1fae3", "Sillymoji face with peeking eye on a lineless circular sunset-shaded sphere with one glossy eye and a raised brow on each side (the left riding just above the fingertips) and a plump yellow hand held over the left side of the face, its fingertips parted in a V so a single eye peeks through the gap.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-peek">{d.eye(42.5, 53.5, 8.4, 11.2, side=-1)}</g>', f'<g id="eye-right">{d.eye(89, 54, 9.0, 12.0, side=1)}</g>'))
    d.add(layer("layer-eyebrows", d.ink((30, 25.5), (43, 18), (56, 24), r=3.5), d.ink((74, 33), (89, 22), (103, 33), r=3.5)))
    d.add(layer("layer-mouth", d.ink((70, 90), (81, 97), (93, 90), r=3.5, kind="mouth")))
    # same flat-hand construction as the other face hands (spec 14.2): fingers grow from under the palm, no creases,
    # tips parted between middle and ring finger over the peeking eye
    d.add(layer("layer-hand", face_flat_hand(d, Place(38.5, 85.5, 6, False, 1.14), tips=(28, 33, 32, 25), thumb=0.7, split=11.0, splay=0.95)))
    return d


@reg("1f92b")
def g_1f92b():
    d = make("1f92b", "Sillymoji shushing face on a lineless circular sunset-shaded sphere with wide glossy eyes under raised brows and a plump yellow hand with a single index finger pressed to the lips.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=49, rx=9.2, ry=12.2)))
    d.add(layer("layer-eyebrows", d.ink((28, 32), (42, 21), (56, 29), r=3.5), d.ink((72, 29), (86, 21), (100, 32), r=3.5)))
    d.add(layer("layer-mouth", d.ink((49, 85), (64, 82.5), (79, 85), r=3.3, kind="mouth")))
    d.add(layer("layer-hand", face_point_fist(d, Place(72.5, 100, 0, False, 0.9), index_len=31)))
    return d


@reg("1f914")
def g_1f914():
    d = make("1f914", "Sillymoji thinking face on a lineless circular sunset-shaded sphere with glossy plum eyes under one raised and one lowered brow, a small skeptical mouth and a plump yellow hand with the index finger resting against the chin.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=52)))
    d.add(layer("layer-eyebrows", d.ink((27, 36), (40, 23), (55, 31), r=3.5), d.ink((73, 37), (86, 33), (99, 37.5), r=3.4)))
    d.add(layer("layer-mouth", d.ink((46, 84.5), (60, 81), (76, 84.5), r=3.4, kind="mouth")))
    # palm-view fist below-left, index raised along the jaw to the chin (mouth left clear)
    d.add(layer("layer-hand", face_point_fist(d, Place(45, 99, 20, False, 0.88), index_len=25)))
    return d


@reg("1fae1")
def g_1fae1():
    d = make("1fae1", "Sillymoji saluting face on a lineless circular sunset-shaded sphere with glossy plum eyes, a respectful small smile and a plump yellow flat hand raised in a salute at the brow.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=58, rx=8.5, ry=11.4)))
    d.add(layer("layer-mouth", d.ink((50, 87), (64, 94.5), (78, 87), r=3.5, kind="mouth")))
    # flat hand, fingers together, raised to the brow above the right eye (back of the hand to the viewer)
    d.add(layer("layer-hand", face_flat_hand(d, Place(96, 43, -64, False, 0.8), tips=(24, 27, 25, 19), thumb=0.5)))
    return d


@reg("1f971")
def g_1f971():
    d = make("1f971", "Sillymoji yawning face on a lineless circular sunset-shaded sphere with relaxed downward-arched closed eyes, a big tall open yawning mouth with a rosy tongue, and a plump yellow hand raised in front of the mouth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 43, 47)}</g>', f'<g id="eye-right">{closed_down_eye(d, 85, 47)}</g>'))
    mouth = "M 62 64 C 49 64 43 74 43 86 C 43 99 51 107 62 107 C 73 107 81 99 81 86 C 81 74 75 64 62 64 Z"
    d.add(layer("layer-mouth", d.open_mouth(mouth, tongue=(60, 105, 15, 9.5))))
    d.add(layer("layer-hand", face_flat_hand(d, Place(83, 95, -46, False, 0.94), tips=(24, 28, 26, 20), thumb=0.8)))
    return d


# ============================================================ face-neutral-skeptical
def flat_mouth(d, x0=50, x1=78, y=88, r=3.5, tilt=0.0):
    return d.line((x0, y), (x1, y + tilt), r=r, kind="mouth")


@reg("1f910")
def g_1f910():
    d = make("1f910", "Sillymoji zipper-mouth face on a lineless circular sunset-shaded sphere with glossy plum eyes and a brushed silver zipper sealing a dark plum mouth line, with interlocking teeth, a metallic slider riding on the track, and a hinged rounded pull tab.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=50)))
    sh = d.filt("blur-shadow")
    tooth_g = d.lin("zip-tooth", 'gradientUnits="userSpaceOnUse" x1="36" y1="80" x2="88" y2="96"',
                    [(0, "#FFFFFF"), (32, "#D4DDF2"), (74, "#92A0C4"), (100, "#5C678F")])
    slider_g = d.lin("zip-slider", 'gradientUnits="userSpaceOnUse" x1="76" y1="79" x2="94" y2="96"',
                     [(0, "#FFFFFF"), (28, "#D4DDF2"), (68, "#92A0C4"), (100, "#5C678F")])
    pull_g = d.lin("zip-pull", 'gradientUnits="userSpaceOnUse" x1="81" y1="88" x2="96" y2="112"',
                   [(0, "#FFFFFF"), (34, "#D4DDF2"), (72, "#92A0C4"), (100, "#5C678F")])

    # Dark plum mouth seam sealed by the zipper
    seam_d = "M 36.5 84.3 L 86.5 84.3 A 3.2 3.2 0 0 1 86.5 90.7 L 36.5 90.7 A 3.2 3.2 0 0 1 36.5 84.3 Z"

    # Interlocking alternating metallic teeth straddling y=87.5 from left end up into the slider body
    teeth_sh, teeth_els = [], []
    for i, x in enumerate((37.5, 43.0, 48.5, 54.0, 59.5, 65.0, 70.5, 76.0)):
        y0 = 79.8 if i % 2 == 0 else 87.2
        teeth_sh.append(f'<rect x="{f(x)}" y="{f(y0)}" width="5.6" height="8.0" rx="2.2" />')
        teeth_els.append(f'<rect x="{f(x)}" y="{f(y0)}" width="5.6" height="8.0" rx="2.2" fill="{tooth_g}" />')
        teeth_els.append(f'<rect x="{f(x + 1.0)}" y="{f(y0 + 1.0)}" width="2.2" height="1.5" rx="0.75" fill="#FFFFFF" fill-opacity="0.78" />')

    # Metallic slider housing sitting directly astride the zipper line (y=87.5)
    slider_d = "M 77.5 81.2 Q 77.5 79.2 80.5 79.2 L 88.0 80.0 Q 92.8 80.5 92.8 87.5 Q 92.8 94.5 88.0 95.0 L 80.5 95.8 Q 77.5 95.8 77.5 93.8 Z"
    bridge_d = "M 81.5 84.8 L 87.6 84.8 A 2.7 2.7 0 0 1 87.6 90.2 L 81.5 90.2 A 2.7 2.7 0 0 1 81.5 84.8 Z"

    # Pull tab hinged directly inside the slider bridge (84.6, 88.2) angling smoothly down-right
    pull_d = ("M 82.6 88.4 Q 84.6 86.2 87.2 87.6 L 96.4 103.6 "
              "Q 98.8 108.0 94.4 111.0 L 91.2 112.4 "
              "Q 86.6 113.8 84.6 109.0 L 81.4 91.2 Q 81.2 89.4 82.6 88.4 Z")

    d.add(layer("layer-mouth",
                f'<path d="{seam_d}" transform="translate(0 1.6)" fill="{d.ramp["mouth_shadow"]}" fill-opacity="0.22" filter="{sh}" />',
                f'<path d="{seam_d}" fill="{INK}" />',
                f'<g transform="translate(0.5 1.8)" fill="{d.ramp["mouth_shadow"]}" fill-opacity="0.22" filter="{sh}">{"".join(teeth_sh)}</g>',
                "".join(teeth_els)))
    d.add(layer("layer-zip-pull",
                f'<path d="{slider_d}" transform="translate(0.8 1.8)" fill="{d.ramp["mouth_shadow"]}" fill-opacity="0.24" filter="{sh}" />',
                f'<path d="{slider_d}" fill="{slider_g}" />',
                '<path d="M 80.2 81.4 L 87.4 82.0" fill="none" stroke="#FFFFFF" stroke-opacity="0.82" stroke-width="1.6" stroke-linecap="round" />',
                f'<path d="{bridge_d}" fill="#5C678F" fill-opacity="0.72" />',
                f'<path d="{pull_d}" transform="translate(0.9 1.8)" fill="{d.ramp["mouth_shadow"]}" fill-opacity="0.24" filter="{sh}" />',
                f'<path d="{pull_d}" fill="{pull_g}" />',
                '<circle cx="84.6" cy="88.6" r="2.0" fill="#FFFFFF" fill-opacity="0.85" />',
                '<ellipse cx="90.6" cy="105.6" rx="2.3" ry="3.4" transform="rotate(-24 90.6 105.6)" fill="#5C678F" fill-opacity="0.8" />',
                '<path d="M 85.4 92.2 L 90.8 101.0" fill="none" stroke="#FFFFFF" stroke-opacity="0.65" stroke-width="1.3" stroke-linecap="round" />'))
    return d


@reg("1f928")
def g_1f928():
    d = make("1f928", "Sillymoji face with raised eyebrow on a lineless circular sunset-shaded sphere with glossy plum eyes, one brow arched high in suspicion, one brow held low, and a flat skeptical mouth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=57)))
    d.add(layer("layer-eyebrows", d.ink((28, 40), (42, 34), (57, 40), r=3.5), d.ink((70, 33), (86, 14), (101, 31), r=3.5)))
    d.add(layer("layer-mouth", flat_mouth(d, 50, 78, 91, tilt=-3)))
    return d


@reg("1f610")
def g_1f610():
    d = make("1f610", "Sillymoji neutral face on a lineless circular sunset-shaded sphere with glossy plum eyes and a calm flat sculpted mouth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=53)))
    d.add(layer("layer-mouth", flat_mouth(d, 46, 82, 88)))
    return d


@reg("1f611")
def g_1f611():
    d = make("1f611", "Sillymoji expressionless face on a lineless circular sunset-shaded sphere with flat closed plum eyelid bars and a flat unimpressed mouth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{d.line((32.5, 56), (55.5, 56), r=3.5)}</g>', f'<g id="eye-right">{d.line((72.5, 56), (95.5, 56), r=3.5)}</g>'))
    d.add(layer("layer-mouth", flat_mouth(d, 46, 82, 89)))
    return d


@reg("1f636")
def g_1f636():
    d = make("1f636", "Sillymoji face without mouth on a lineless circular sunset-shaded sphere with two wide glossy plum eyes and a smooth blank lower face.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=62, rx=9.2, ry=12.4)))
    return d


@reg("1fae5")
def g_1fae5():
    d = make("1fae5", "Sillymoji dotted line face built from a ring of sunset-shaded dots over a faint pearl ghost disc, with dotted plum oval eyes and a dotted mouth on pearl-periwinkle underlays so it reads on light and dark backgrounds.")
    base = d.rad("face-base", 'gradientUnits="userSpaceOnUse" cx="58" cy="46" r="76" fx="46" fy="24"', d.ramp["base"])
    pearl = d.rad("pearl-disc", 'cx="40%" cy="32%" r="80%"', [(0, "#FFFFFF", .82), (60, "#FAF9FF", .7), (100, "#D3D9EE", .6)], True)
    ring = 2 * math.pi * 52.6
    n = 28
    pr = 3.5
    ringdots = "".join(f'<circle cx="{f(64 + 52.6 * math.cos(2 * math.pi * i / n))}" cy="{f(64 + 52.6 * math.sin(2 * math.pi * i / n))}" r="{pr + 1.6}" />' for i in range(n))
    d.add(layer("layer-face-dots",
                f'<circle cx="64" cy="64" r="52" fill="{pearl}" />',
                f'<circle cx="64" cy="64" r="52" fill="{base}" fill-opacity="0.26" />',
                f'<g fill="#FAF9FF" fill-opacity="0.9" stroke="#C5CCE6" stroke-width="0.9">{ringdots}</g>',
                f'<circle cx="64" cy="64" r="52.6" fill="none" stroke="{base}" stroke-width="{pr * 2}" stroke-linecap="round" stroke-dasharray="0 {f(ring / n)}" />'))
    def pts_ellipse(cx, cy, rx, ry, k=7):
        return [(cx + rx * math.cos(2 * math.pi * i / k - math.pi / 2), cy + ry * math.sin(2 * math.pi * i / k - math.pi / 2)) for i in range(k)]
    pts = pts_ellipse(44, 52, 10, 13.4) + pts_ellipse(84, 52, 10, 13.4) + [(x, 90) for x in (48, 59, 70, 81)]
    sh = d.filt("blur-shadow")
    under = "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="5.6" />' for x, y in pts)
    dots = "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.6" />' for x, y in pts)
    d.add(layer("layer-features",
                f'<g fill="#FAF9FF" stroke="#C5CCE6" stroke-width="0.9">{under}</g>',
                f'<g fill="{INK}">{dots}</g>'))
    return d


@reg("1f636-200d-1f32b")
def g_cloud_face():
    d = make("1f636-200d-1f32b", "Sillymoji face in clouds on a lineless circular sunset-shaded sphere with dazed half-lidded plum eyes peeking through lush, billowing pearl-white periwinkle-tinted cloud banks that completely cover the mouth and lower face and drift asymmetrically across part of the forehead.")
    d.P = "s1f636-200d-1f32b"
    d.add(d.sphere())
    l = d.eye_lidded(44, 52, 8.6, 11.4, 49.5, 49.5, side=-1, lid_r=2.9)
    r = d.eye_lidded(84, 52, 8.6, 11.4, 49.5, 49.5, side=1, lid_r=2.9)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))

    face_clip = d.clip("clip-face-sh", '<circle cx="64" cy="64" r="56" />')
    safe_clip = d.clip("clip-safe-cl", '<rect x="5" y="5" width="118" height="118" />')
    sh = d.filt("blur-shadow")
    soft_b = d.define("blur-mist", f'    <filter id="{d.id("blur-mist")}" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n      <feGaussianBlur stdDeviation="2.0" />\n    </filter>')

    def mk_mask(name, inner):
        return d.define(name, f'    <mask id="{d.id(name)}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n      {inner}\n    </mask>')

    def cloud_bank(tag, puffs, x0, y0, x1, y1, op=1.0, shadow_clip=None, hem_op=0.22, front_tint=True):
        w, h = x1 - x0, y1 - y0
        m = max(w, h)
        stops = [(0, "#FFFFFF"), (32, "#FAF9FF"), (62, "#EAEBF7"), (86, "#CBD2EB"), (100, "#B0BCE3")] if front_tint else [
            (0, "#FAF9FF"), (36, "#EEF0FA"), (68, "#D8DFF3"), (90, "#BCC6E6"), (100, "#A7B2DB")]
        grad = d.rad(f"cl-{tag}", f'gradientUnits="userSpaceOnUse" cx="{f(x0 + w * 0.44)}" cy="{f(y0 + h * 0.34)}" r="{f(m * 0.88)}" fx="{f(x0 + w * 0.28)}" fy="{f(y0 + h * 0.10)}"', stops)
        bnc = d.rad(f"clb-{tag}", f'gradientUnits="userSpaceOnUse" cx="{f(x0 + w * 0.5)}" cy="{f(y1 + h * 0.08)}" r="{f(w * 0.60)}"',
                    [(0, "#9CA8FF", 0.38), (55, "#B8C4F2", 0.14), (100, "#E9EBF6", 0)], opacity=True)
        circles = "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" />' for x, y, r in puffs)
        msk = mk_mask(f"msk-{tag}", f'<g fill="#FFFFFF">{circles}</g>')
        out = []
        if shadow_clip:
            out.append(f'<g clip-path="{shadow_clip}"><g fill="#CC5229" fill-opacity="0.18" filter="{sh}" transform="translate(0.8 2.2)">{circles}</g></g>')
        p_hi = d.rad(f"clh-{tag}", 'cx="38%" cy="28%" r="72%"', [(0, "#FFFFFF", 0.58), (62, "#FAF9FF", 0.14), (100, "#E9EBF6", 0)], opacity=True)
        hi_els = "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r * 0.94)}" fill="{p_hi}" />' for x, y, r in puffs)
        bank = (f'<g mask="{msk}" opacity="{f(op)}">'
                f'<rect x="{f(x0 - 4)}" y="{f(y0 - 4)}" width="{f(w + 8)}" height="{f(h + 8)}" fill="{grad}" />'
                f'{hi_els}'
                f'<rect x="{f(x0 - 4)}" y="{f(y0 - 4)}" width="{f(w + 8)}" height="{f(h + 8)}" fill="{bnc}" />'
                f'</g>')
        if hem_op > 0:
            hem_msk = mk_mask(f"hms-{tag}", f'<g fill="#FFFFFF">{circles}</g><g fill="#0A0006">' +
                              "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(max(1.0, r - 1.1))}" />' for x, y, r in puffs) + "</g>")
            bank += (f'<g mask="{hem_msk}" opacity="{f(op)}">'
                     f'<rect x="{f(x0 - 4)}" y="{f(y0 - 4)}" width="{f(w + 8)}" height="{f(h + 8)}" fill="#A7B2DB" fill-opacity="{f(hem_op)}" />'
                     f'</g>')
        out.append(bank)
        return "\n    ".join(out)

    # 1. Asymmetric forehead cloud drifting across the upper-left brow/forehead (leaves upper-right crown clearly yellow!)
    forehead_l = [
        (19, 28, 12.0), (31, 19, 12.5), (46, 20, 12.0), (60, 21, 10.0),
        (15, 40, 9.5), (27, 34, 10.5), (40, 31, 9.5), (53, 30, 8.2),
    ]
    # Soft smaller wispy cloud puff drifting off the right temple (asymmetric, avoids wig look)
    temple_r = [(105, 36, 10.5), (113, 47, 8.5), (96, 31, 8.0)]

    # 2. Lush unified lower cloud bank completely covering the mouth and lower cheeks (asymmetric billowing top edge)
    lower_main = [
        (16, 70, 10.5), (23, 83, 15.0), (38, 79, 14.5), (54, 84, 14.8),
        (71, 81, 15.8), (88, 76, 15.2), (104, 79, 14.5), (112, 66, 10.5), (110.5, 77, 11.5),
        (21, 99, 14.8), (39, 103, 16.5), (49, 105.5, 16.0), (59, 105.5, 17.0), (68, 106, 17.0), (78, 104.5, 17.0),
        (95, 102, 16.0), (108, 97, 13.5),
    ]

    # 3. Softly feathered foreground cloud swell inside the lower bank (adds fluffy 3D volume with ZERO hard seam line)
    lower_swell = [
        (26, 98, 13.0), (45, 95, 15.0), (65, 97, 16.0), (85, 94, 15.2), (101, 98, 13.0),
        (55, 107, 13.0), (75, 107, 13.0),
    ]
    lm_msk = mk_mask("msk-lm-recv", '<g fill="#FFFFFF">' + "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" />' for x, y, r in lower_main) + "</g>")
    sw_circles = "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" />' for x, y, r in lower_swell)
    sw_grad = d.rad("cl-swell", 'gradientUnits="userSpaceOnUse" cx="62" cy="96" r="56" fx="48" fy="84"',
                    [(0, "#FFFFFF", 0.92), (55, "#FAF9FF", 0.78), (100, "#DDE3F5", 0.45)], opacity=True)
    sw_layer = (f'<g clip-path="{safe_clip}"><g mask="{lm_msk}">'
                f'<g fill="#7E88B5" fill-opacity="0.16" filter="{sh}" transform="translate(0.6 2.0)">{sw_circles}</g>'
                f'<g fill="{sw_grad}" filter="{soft_b}">{sw_circles}</g>'
                f'</g></g>')

    # Soft misty veil wisps drifting gently across the inner edges of the forehead & lower clouds
    mist_l = f'<g clip-path="{safe_clip}"><ellipse cx="66" cy="24" rx="14" ry="7" fill="#FAF9FF" fill-opacity="0.52" filter="{soft_b}" /><ellipse cx="64" cy="76" rx="28" ry="8" fill="#FAF9FF" fill-opacity="0.45" filter="{soft_b}" /></g>'

    d.add(layer("layer-clouds",
                cloud_bank("fh-l", forehead_l, 5, 6, 72, 52, op=0.95, shadow_clip=face_clip, hem_op=0.24, front_tint=True),
                cloud_bank("tm-r", temple_r, 86, 22, 122, 58, op=0.92, shadow_clip=face_clip, hem_op=0.22, front_tint=True),
                cloud_bank("lo-m", lower_main, 5, 54, 123, 123, op=0.97, shadow_clip=face_clip, hem_op=0.24, front_tint=True),
                sw_layer,
                mist_l))
    return d


@reg("1f60f")
def g_1f60f():
    d = make("1f60f", "Sillymoji smirking face on a lineless circular sunset-shaded sphere with heavy-lidded glossy plum eyes and a lopsided sculpted smirk.")
    d.add(d.sphere())
    l = d.eye_lidded(44, 55, 8.8, 11.8, 52, 50.5, side=-1, lid=False)
    r = d.eye_lidded(84, 55, 8.8, 11.8, 50.5, 52, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.ink((27, 35), (41, 32), (57, 37.5), r=3.4), d.ink((72, 35), (86, 25.5), (100, 33), r=3.4)))
    d.add(layer("layer-mouth", d.ink((45, 91), (68, 97), (89, 80), r=3.5, kind="mouth")))
    return d


@reg("1f612")
def g_1f612():
    d = make("1f612", "Sillymoji unamused face on a lineless circular sunset-shaded sphere with flat-lidded sideways-glancing glossy plum eyes, flat brows pressed low and a small downturned mouth.")
    d.add(d.sphere())
    l = d.eye_lidded(44, 58, 8.8, 11.8, 54.5, 54.5, side=-1, lid=False)
    r = d.eye_lidded(84, 58, 8.8, 11.8, 54.5, 54.5, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.ink((27, 38), (40, 35.5), (56, 41), r=3.4), d.ink((72, 41), (88, 35.5), (101, 38), r=3.4)))
    d.add(layer("layer-mouth", d.ink((48, 96), (62, 86), (80, 94), r=3.5, kind="mouth")))
    return d


@reg("1f644")
def g_1f644():
    d = make("1f644", "Sillymoji face with rolling eyes on a lineless circular sunset-shaded sphere with white eyes whose glossy plum pupils roll upward, raised brows and a flat mouth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", d.eye_sclera(43, 52, 11.6, 14, 1.0, -6.6, 6.9, side=-1).replace("<g>", '<g id="eye-left">', 1),
                d.eye_sclera(85, 52, 11.6, 14, 1.0, -6.6, 6.9, side=1).replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.ink((26, 30), (41, 18.5), (57, 28), r=3.5), d.ink((71, 28), (87, 18.5), (102, 30), r=3.5)))
    d.add(layer("layer-mouth", flat_mouth(d, 48, 80, 92)))
    return d


@reg("1f631")
def g_1f631():
    d = make("1f631", "Sillymoji face screaming in fear on a lineless circular sunset-shaded sphere with bulging white eyes with small glossy irises, very high arched brows, a tall open screaming mouth, and two plump yellow hands pressed flat against the cheeks.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", d.eye_sclera(42, 50, 12.6, 14.2, 0, 0, 5.6, side=-1).replace("<g>", '<g id="eye-left">', 1),
                d.eye_sclera(86, 50, 12.6, 14.2, 0, 0, 5.6, side=1).replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.ink((25, 30), (39, 15), (55, 24), r=3.5), d.ink((73, 24), (89, 15), (103, 30), r=3.5)))
    mouth = "M 64 72 C 73 72 78.5 81 78.5 92 C 78.5 104 72 111 64 111 C 56 111 49.5 104 49.5 92 C 49.5 81 55 72 64 72 Z"
    d.add(layer("layer-mouth", d.open_mouth(mouth, tongue=(64, 108, 11, 7.5))))
    # hands pressed flat on the cheeks, backs to the viewer, fingers up along the sides of the face (no floating drops)
    d.add(layer("layer-hands",
                f'<g id="hand-left">{face_flat_hand(d, Place(29, 91.5, -17, True, 0.9), tips=(23, 28, 28, 23), thumb=0.7)}</g>',
                f'<g id="hand-right">{face_flat_hand(d, Place(99, 91.5, 17, False, 0.9), tips=(23, 28, 28, 23), thumb=0.7)}</g>'))
    return d


@reg("1f62c")
def g_1f62c():
    d = make("1f62c", "Sillymoji grimacing face on a lineless circular sunset-shaded sphere with wide glossy plum eyes under tense worried brows and a rectangular clenched grimace of upper and lower teeth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=51, rx=9.2, ry=12.4)))
    d.add(layer("layer-eyebrows", d.ink((27, 35), (39, 29), (53, 29), r=3.5), d.ink((75, 29), (89, 29), (101, 35), r=3.5)))
    mouth = "M 41 74 L 87 74 Q 99 74 99 85 Q 99 96 87 96 L 41 96 Q 29 96 29 85 Q 29 74 41 74 Z"
    ticks = [(x, y0, y1) for x in (44, 53.5, 64, 74.5, 84) for y0, y1 in ((78.0, 82.0), (88.0, 92.0))]
    teeth, extra = clenched_teeth(d, mouth, "M 30 85 L 98 85", ticks=ticks)
    d.add(layer("layer-mouth", d.open_mouth(mouth, teeth=teeth, extra=extra)))
    return d


@reg("1f62e-200d-1f4a8")
def g_exhale():
    d = make("1f62e-200d-1f4a8", "Sillymoji face exhaling on a lineless circular sunset-shaded sphere with relieved closed eyes, a small rounded blowing mouth and puffs of white wind drifting out to the side.")
    d.P = "s1f62e-200d-1f4a8"
    d.add(d.sphere())
    # no brows: closed down-arcs under brows read as two stacked bars per eye (spec 5.2 "one dark bar per eye")
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 41, 53)}</g>', f'<g id="eye-right">{closed_down_eye(d, 85, 53)}</g>'))
    d.add(layer("layer-mouth", d.ink((58, 90), (62, 90), (66, 90), r=5.6, kind="mouth")))
    d.add(layer("layer-wind", cloud_puffs(d, [(78, 91, 4), (85, 90, 6), (94, 86.5, 7.5), (93.5, 96, 7.5), (103.5, 86, 8.5), (103, 98, 8.5), (111.5, 92, 7.6)])))
    return d


@reg("1f925")
def g_1f925():
    d = make("1f925", "Sillymoji lying face on a lineless circular sunset-shaded sphere with sly sideways-glancing glossy plum eyes, one cocked brow, a sheepish smirk and a long nose tapering out to the side.")
    d.add(d.sphere())
    l = d.eye_lidded(40, 50, 8.8, 11.8, 47, 45.5, side=-1, lid=False)
    r = d.eye_lidded(80, 50, 8.8, 11.8, 45.5, 47, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.ink((24, 34), (36, 30), (50, 33), r=3.4), d.ink((68, 25), (82, 17), (96, 25), r=3.4)))
    d.add(layer("layer-mouth", d.ink((38, 92), (54, 98), (70, 90), r=3.5, kind="mouth")))
    # one straight cone, wide at the face and narrow at the tip (R17: no bulb at either end)
    cone = finger_d((61, 73), (113, 80), 9.5, 3.2)
    nose = skin_solid(d, [f'<path d="{cone}" fill="{{F}}" />'], (51.5, 63, 117, 84))
    d.add(layer("layer-nose", nose, f'<path d="M 64 68.2 L 104 76.2" fill="none" stroke="#FFFCE0" stroke-opacity="0.6" stroke-width="2.4" stroke-linecap="round" filter="{d.filt("blur-fine")}" />'))
    return d


@reg("1fae8")
def g_1fae8():
    d = make("1fae8", "Sillymoji shaking face on a lineless circular sunset-shaded sphere vibrating sideways, with two faded echo spheres to each side, wide glossy plum eyes and a trembling wavy mouth.")
    for off, op in ((-12, 0.16), (12, 0.16), (-6.5, 0.34), (6.5, 0.34)):
        pass
    d.add('  <g id="layer-shake-echo" transform="translate(64 64) scale(0.84) translate(-64 -64)">')
    base = d.rad("face-base", 'gradientUnits="userSpaceOnUse" cx="58" cy="46" r="76" fx="46" fy="24"', d.ramp["base"])
    for off, op in ((-15, 0.24), (15, 0.24), (-7.5, 0.48), (7.5, 0.48)):
        d.add(f'    <circle cx="{64 + off}" cy="64" r="56" fill="{base}" fill-opacity="{op}" />')
    d.add("  </g>")
    d.add('  <g id="layer-head" transform="translate(64 64) scale(0.84) translate(-64 -64)">')
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=52, rx=9.2, ry=12.4)))
    d.add(layer("layer-mouth", d.smooth_ink([(40, 88), (49, 82.5), (58, 91.5), (68, 82.5), (78, 91.5), (88, 85)], r=4.0, kind="mouth")))
    d.add("  </g>")
    return d


def head_motion(d, mode, face_fn):
    sc = 0.76
    d.add(f'  <g id="layer-head" transform="translate(64 64) scale({sc}) translate(-64 -64)">')
    face_fn()
    d.add("  </g>")
    # both arcs run concentric with the head (r 42.6) with clear air between arc, arc and head
    near = [(38, 14.5, 1.7), (52, 16.6, 13.6)]
    marks = near + [(x, 128 - y, 128 - c) for x, y, c in near]
    if mode == "h":
        arcs = [((y, x), (c, 64), (y, 128 - x)) for x, y, c in marks]
    else:
        arcs = [((x, y), (64, c), (128 - x, y)) for x, y, c in marks]
    # motion marks sit on the UI background, not on the face: mid-value rose so they read on light AND dark (spec 14.2)
    return layer("layer-motion-arcs", *[d.ink(a, c, b, r=2.4, kind="brow", shadow=False, fill="#F25782", ridge_col="#FFC2D3") for a, c, b in arcs])


def _shake_face(d):
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=58.5, rx=9.4, ry=12.2, xl=43.5, xr=84.5)))
    d.add(layer("layer-mouth", d.ink((47, 84.5), (64, 95.5), (81, 84.5), r=4.4, kind="mouth")))


@reg("1f642-200d-2194")
def g_shake_h():
    d = make("1f642-200d-2194", "Sillymoji head shaking horizontally: a slightly smiling lineless sunset-shaded face with glossy plum eyes and a calm smile, flanked by pairs of curved rose motion arcs on the left and right.")
    d.P = "s1f642-200d-2194"
    arcs = head_motion(d, "h", lambda: _shake_face(d))
    d.add(arcs)
    return d


@reg("1f642-200d-2195")
def g_shake_v():
    d = make("1f642-200d-2195", "Sillymoji head shaking vertically: a slightly smiling lineless sunset-shaded face with glossy plum eyes and a calm smile, with pairs of curved rose motion arcs above and below.")
    d.P = "s1f642-200d-2195"
    arcs = head_motion(d, "v", lambda: _shake_face(d))
    d.add(arcs)
    return d


# ============================================================ face-sleepy
def bubble(d, cx, cy, r, root):
    """Snot bubble blown from the nose point `root`: bulb and neck are one outline."""
    sh = d.filt("blur-shadow")
    g = d.rad("snot-bubble", f'gradientUnits="userSpaceOnUse" cx="{f(cx - r * 0.2)}" cy="{f(cy - r * 0.28)}" r="{f(r * 1.36)}"', [(0, "#E8FDFF", .82), (55, "#8CE6FF", .92), (100, "#2EA6FF", .96)], True)
    v = (cx - root[0], cy - root[1])
    o, _ = drop_path(root, v, math.hypot(*v) + r, r)
    return (f'<path d="{o}" transform="translate(1.2 1.8)" fill="#C94563" fill-opacity="0.22" filter="{sh}" />'
            f'<path d="{o}" fill="{g}" />'
            f'<ellipse cx="{f(cx - r * 0.38)}" cy="{f(cy - r * 0.42)}" rx="{f(r * 0.3)}" ry="{f(r * 0.17)}" transform="rotate(-38 {f(cx - r * 0.38)} {f(cy - r * 0.42)})" fill="#FFFFFF" fill-opacity="0.92" />'
            f'<circle cx="{f(cx + r * 0.42)}" cy="{f(cy + r * 0.46)}" r="{f(r * 0.13)}" fill="#FFFDF8" fill-opacity="0.85" />')


@reg("1f60c")
def g_1f60c():
    d = make("1f60c", "Sillymoji relieved face on a lineless circular sunset-shaded sphere with calm downward closed-eye arcs, soft rosy cheek blush and a gentle content smile.")
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 77, 15, 11), d.blush(101, 77, 15, 11)))
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42, 54)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86, 54)}</g>'))
    d.add(layer("layer-mouth", d.ink((48, 85), (64, 95), (80, 85), r=3.5, kind="mouth")))
    return d


@reg("1f614")
def g_1f614():
    d = make("1f614", "Sillymoji pensive face on a lineless circular sunset-shaded sphere with downcast half-lidded glossy plum eyes, sad slanted brows and a small downturned mouth.")
    d.add(d.sphere())
    l = d.eye_lidded(44, 60, 8.8, 11.6, 55, 52.5, side=-1, lid=False)
    r = d.eye_lidded(84, 60, 8.8, 11.6, 52.5, 55, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.ink((28, 44), (39, 41), (53, 31), r=3.5), d.ink((75, 31), (89, 41), (100, 44), r=3.5)))
    d.add(layer("layer-mouth", d.ink((50, 96), (64, 88), (78, 96), r=3.5, kind="mouth")))
    return d


@reg("1f62a")
def g_1f62a():
    d = make("1f62a", "Sillymoji sleepy face on a lineless circular sunset-shaded sphere with drooping downward closed-eye arcs, a small down-turned mouth and a glossy blue snot bubble swelling from the nose.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42, 51)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86, 51)}</g>'))
    d.add(layer("layer-mouth", d.ink((44, 96), (55, 88), (66, 95), r=3.5, kind="mouth")))
    d.add(layer("layer-bubble", bubble(d, 82, 79, 10.5, root=(64, 69))))
    return d


@reg("1f924")
def g_1f924():
    d = make("1f924", "Sillymoji drooling face on a lineless circular sunset-shaded sphere with dreamy half-closed glossy plum eyes under soft relaxed brows, a happy open smile, and a glossy pool of drool along the lower lip that spills over and strings down the chin.")
    d.add(d.sphere())
    # dreamy half-closed eyes (no lid stroke: the brows sit above, see spec 5.2 lid-vs-brow rule)
    l = d.eye_lidded(44, 51, 8.6, 11.6, 46, 46, side=-1, lid=False).replace("<g>", '<g id="eye-left">', 1)
    r = d.eye_lidded(84, 51, 8.6, 11.6, 46, 46, side=1, lid=False).replace("<g>", '<g id="eye-right">', 1)
    d.add(layer("layer-eyes", l, r))
    d.add(layer("layer-eyebrows", d.ink((28, 37), (41, 31.5), (54, 36), r=3.4), d.ink((100, 37), (87, 31.5), (74, 36), r=3.4)))
    # drool wells up along the lower lip inside the mouth, spills over it and strings down the chin; pool and stream share one gradient
    mouth_d = map_path(MOUTH_D, affine(0.74, 0.64, 0, 1.5, 64, 71.9))
    pool = "M 38 86 Q 52 83.6 64 86.2 Q 75 88.4 90 81 L 90 98 L 38 98 Z"
    stream, bead = cheek_stream((69.5, 89), (73, 98), (72, 109), 3.7, 5.6)
    water = d.lin("drool", 'gradientUnits="userSpaceOnUse" x1="64" y1="82" x2="74" y2="116"', [(0, "#B0F3FF"), (34, "#5CC8FF"), (78, "#2B6AF0"), (100, "#3C46C9")])
    d.add(layer("layer-mouth", grin(d, sx=0.74, sy=0.64, ty=1.5)))
    d.add(layer("layer-drool",
                f'<path d="{stream}" transform="translate(1.2 1.8)" fill="#C94563" fill-opacity="0.22" filter="{d.filt("blur-shadow")}" />',
                f'<g clip-path="{d.clip("clip-drool-mouth", f"""<path d="{mouth_d}" />""")}"><path d="{pool}" fill="{water}" />'
                '<path d="M 52 87.4 Q 58 86.4 64 88.2" fill="none" stroke="#FFFFFF" stroke-opacity="0.85" stroke-width="1.6" stroke-linecap="round" />'
                f'<path d="{mouth_d}" fill="none" stroke="#331528" stroke-width="2.6" /></g>',
                f'<path d="{stream}" fill="{water}" />',
                f'<ellipse cx="{f(bead[0] - 1.9)}" cy="{f(bead[1] - 1.9)}" rx="1.3" ry="2.1" transform="rotate(20 {f(bead[0] - 1.9)} {f(bead[1] - 1.9)})" fill="#FFFFFF" fill-opacity="0.9" />'))
    return d


def zed(d, cx, cy, s, rot=0.0):
    g = d.lin(d.uid("zed-"), f'gradientUnits="userSpaceOnUse" x1="{f(cx - s)}" y1="{f(cy - s)}" x2="{f(cx + s)}" y2="{f(cy + s)}"',
              [(0, "#8CE6FF"), (45, "#2EA6FF"), (100, "#2B62F0")])
    sh = d.filt("blur-shadow")
    pts = [(cx - s * 0.5, cy - s * 0.46), (cx + s * 0.5, cy - s * 0.46), (cx - s * 0.5, cy + s * 0.46), (cx + s * 0.5, cy + s * 0.46)]
    dd = poly_d(pts)
    w = max(3.2, s * 0.3)
    return (f'<path d="{dd}" transform="translate(0.8 1.6)" fill="none" stroke="#1E4B9E" stroke-opacity="0.24" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" filter="{sh}" />'
            f'<path d="{dd}" fill="none" stroke="{g}" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" />'
            f'<path d="M {pt((pts[0][0] + 1.4, pts[0][1] - 0.5))} L {pt((pts[1][0] - 2.5, pts[1][1] - 0.5))}" stroke="#E0FBFF" stroke-opacity="0.7" stroke-width="1.4" stroke-linecap="round" />')


@reg("1f634")
def g_1f634():
    d = make("1f634", "Sillymoji sleeping face on a lineless circular sunset-shaded sphere with peaceful downward closed-eye arcs, a tiny open mouth and glossy blue letter Zs drifting up from the head.")
    d.add('  <g id="layer-head" transform="translate(61 68) scale(0.94) translate(-64 -64)">')
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42, 56, r=3.8)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86, 56, r=3.8)}</g>'))
    d.add(layer("layer-mouth", d.ink((61, 91), (64, 91), (67, 91), r=5.8, kind="mouth")))
    d.add("  </g>")
    d.add(layer("layer-zzz", zed(d, 77.5, 41.5, 7.6), zed(d, 90, 29, 10.4), zed(d, 109.5, 15.5, 15.5)))
    return d


@reg("1fae9")
def g_1fae9():
    d = make("1fae9", "Sillymoji face with bags under eyes on a lineless circular sunset-shaded sphere with heavy-lidded glossy plum eyes under low, slightly drooping brows, soft mauve puffy bags beneath them and a flat tired mouth.")
    d.add(d.sphere())
    fine = d.filt("blur-fine")
    bag = lambda cx: (f'<path d="M {f(cx - 11.5)} 69.5 Q {f(cx)} 82 {f(cx + 11.5)} 69.5 Q {f(cx)} 75.4 {f(cx - 11.5)} 69.5 Z" fill="#B8467F" fill-opacity="0.46" filter="{fine}" />'
                      f'<path d="M {f(cx - 8)} 77.2 Q {f(cx)} 82.8 {f(cx + 8)} 77.2" fill="none" stroke="#FFF2EE" stroke-opacity="0.42" stroke-width="1.8" stroke-linecap="round" filter="{fine}" />')
    d.add(layer("layer-bags", bag(44), bag(84)))
    l = d.eye_lidded(44, 56, 8.8, 11.6, 54, 54, side=-1, lid=False)
    r = d.eye_lidded(84, 56, 8.8, 11.6, 54, 54, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.ink((28, 43), (40, 41), (51, 36.5), r=3.4), d.ink((100, 43), (88, 41), (77, 36.5), r=3.4)))
    d.add(layer("layer-mouth", d.ink((49, 95), (64, 90), (79, 95), r=3.5, kind="mouth")))
    return d


# ============================================================ face-unwell
@reg("1f637")
def g_1f637():
    d = make("1f637", "Sillymoji face with medical mask on a lineless circular sunset-shaded sphere with worried glossy plum eyes and a pleated sky-blue surgical mask that wraps around the lower face to the head edge, with elastic ear straps that hook around behind the head, off the face.")
    fine = d.filt("blur-fine")
    sh = d.filt("blur-shadow")
    loop = d.lin("mask-loop", 'x1="0%" y1="0%" x2="100%" y2="100%"', [(0, "#BFEFFF"), (100, "#4FB8FF")])
    d.add('  <g id="layer-head" transform="translate(64 64) scale(0.92) translate(-64 -64)">')
    # elastic straps: drawn BEHIND the head so only the part outside the silhouette shows; they hook out and around, never over the face
    def strap(sx):
        m = (lambda x: x) if sx < 0 else (lambda x: 128 - x)
        pth = f"M {f(m(26))} 85 C {f(m(-6))} 90 {f(m(-8))} 54 {f(m(24))} 55"
        return (f'<path d="{pth}" fill="none" stroke="#2B62F0" stroke-opacity="0.2" stroke-width="4.6" stroke-linecap="round" filter="{sh}" transform="translate({1.0 * -sx} 1.6)" />'
                f'<path d="{pth}" fill="none" stroke="{loop}" stroke-width="4" stroke-linecap="round" />')
    d.add(layer("layer-mask-straps", strap(-1), strap(1)))
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=50)))
    d.add(layer("layer-eyebrows", d.ink((29, 37), (40, 34), (54, 25), r=3.4), d.ink((74, 25), (88, 34), (99, 37), r=3.4)))
    # the mask wraps the lower face: clipped to the head circle so both sides run around the cheeks to the silhouette; the
    # top edge arches over the nose, the bottom edge cups the chin, pleats curve strongly between those arcs and bend away at the sides
    TOPY, TOPC, BOTY, BOTC = 74.0, 52.0, 98.0, 134.0

    def edge(k, bend=0.0):  # k=0 top edge .. 1 bottom edge; bend pulls the ends down so lines roll around the cheeks
        y0, yc = TOPY + (BOTY - TOPY) * k + bend, TOPC + (BOTC - TOPC) * k
        return f"M 4 {f(y0)} Q 64 {f(yc)} 124 {f(y0)}"
    mask = f"M 4 {f(TOPY)} Q 64 {f(TOPC)} 124 {f(TOPY)} L 124 {f(BOTY)} Q 64 {f(BOTC)} 4 {f(BOTY)} Z"
    face_c = d.clip("clip-mask-head", '<circle cx="64" cy="64" r="56" />')
    body = d.lin("mask-body", 'x1="25%" y1="0%" x2="75%" y2="100%"', [(0, "#E4FBFF"), (40, "#8CE6FF"), (100, "#2EA6FF")])
    wrap = d.lin("mask-wrap", 'gradientUnits="userSpaceOnUse" x1="6" y1="0" x2="122" y2="0"',
                 [(0, "#1E4FC4", .62), (14, "#2B62F0", .3), (32, "#2B62F0", .04), (50, "#2B62F0", 0), (68, "#2B62F0", .04), (86, "#2B62F0", .3), (100, "#1E4FC4", .62)], True)
    pleats = "".join(
        f'<path d="{edge(k, b)}" stroke="#2B62F0" stroke-opacity="0.3" stroke-width="2.2" filter="{fine}" transform="translate(0 1.6)" />'
        f'<path d="{edge(k, b)}" stroke="#FFFFFF" stroke-opacity="{op}" stroke-width="1.6" />' for k, b, op in ((0.3, 0, 0.75), (0.58, 0, 0.7), (0.84, 0, 0.55)))
    rim = f'<circle cx="64" cy="64" r="56" fill="none" stroke="#1E4FC4" stroke-opacity="0.45" stroke-width="7" filter="{sh}" />'
    mshape = d.clip("clip-mask-shape", f'<path d="{mask}" />')
    d.add(layer("layer-mask",
                f'<g clip-path="{face_c}"><path d="{mask}" transform="translate(0.6 2)" fill="{d.ramp["mouth_shadow"]}" fill-opacity="0.24" filter="{sh}" />'
                f'<path d="{mask}" fill="{body}" />'
                f'<g fill="none" stroke-linecap="round">{pleats}</g>'
                f'<path d="{edge(0.0)}" fill="none" stroke="#FFFFFF" stroke-opacity="0.85" stroke-width="2.4" stroke-linecap="round" />'
                f'<path d="{mask}" fill="{wrap}" />'
                f'<g clip-path="{mshape}">{rim}</g>'
                f'</g>'))
    d.add("  </g>")
    return d


@reg("1f912")
def g_1f912():
    d = make("1f912", "Sillymoji face with thermometer on a lineless circular sunset-shaded sphere with sick half-lidded glossy plum eyes, feverish rosy cheeks, sad brows and a glass thermometer with a red mercury line that sticks out from the corner of the pressed-shut mouth.")
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(25, 74, 15, 11), d.blush(103, 74, 15, 11)))
    l = d.eye_lidded(44, 56, 8.8, 11.6, 53, 50, side=-1, lid=False)
    r = d.eye_lidded(84, 56, 8.8, 11.6, 50, 53, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.ink((28, 42), (39, 39), (52, 29), r=3.4), d.ink((76, 29), (89, 39), (100, 42), r=3.4)))
    # the thermometer is cut along the mouth line and the lips are drawn over the cut, so it comes out from between them
    sh = d.filt("blur-shadow")
    glass = d.lin("thermo-glass", 'x1="0%" y1="0%" x2="0%" y2="100%"', [(0, "#FFFFFF"), (45, "#F1F3FB"), (100, "#C5CCE6")])
    merc = d.lin("thermo-merc", 'x1="0%" y1="0%" x2="0%" y2="100%"', [(0, "#FF8C7A"), (100, "#E8402F")])
    x, y, TL = 62, 90, 52
    below = d.clip("clip-below-lips", f'<rect x="0" y="{y}" width="128" height="{128 - y}" />')
    d.add(layer("layer-thermometer",
                f'<g clip-path="{below}"><g transform="rotate(24 {x} {y})">'
                f'<rect x="{x}" y="{y - 5}" width="{TL}" height="10" rx="5" transform="translate(1.2 2)" fill="{d.ramp["mouth_shadow"]}" fill-opacity="0.3" filter="{sh}" />'
                f'<rect x="{x}" y="{y - 5}" width="{TL}" height="10" rx="5" fill="{glass}" />'
                f'<rect x="{x + 4}" y="{y - 1.9}" width="28" height="3.8" rx="1.9" fill="{merc}" />'
                f'<rect x="{x + 14}" y="{y - 3.8}" width="{TL - 19}" height="1.3" rx="0.6" fill="#FFFFFF" fill-opacity="0.95" />'
                + "".join(f'<rect x="{x + k}" y="{y - 0.2}" width="1.4" height="3.6" rx="0.7" fill="#7E88B5" fill-opacity="0.8" />' for k in (36, 40, 44))
                + "</g></g>"))
    d.add(layer("layer-mouth", d.ink((44, 92), (62, 88.5), (82, 92), r=3.5, kind="mouth")))
    return d


@reg("1f915")
def g_1f915():
    d = make("1f915", "Sillymoji face with head bandage on a lineless circular sunset-shaded sphere with sad glossy plum eyes, a small downturned mouth, and a white periwinkle-hemmed bandage that wraps around the top of the head, curving with the sphere, with a cream gauze patch.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=66, rx=8.6, ry=11.4)))
    d.add(layer("layer-mouth", d.ink((50, 98), (64, 91), (78, 98), r=3.5, kind="mouth")))
    sh = d.filt("blur-shadow")
    fine = d.filt("blur-fine")
    face = d.clip("clip-face-bandage", '<circle cx="64" cy="64" r="56" />')
    band = d.lin("bandage-body", 'gradientUnits="userSpaceOnUse" x1="0" y1="14" x2="0" y2="56"', [(0, "#FFFFFF"), (34, "#FAF9FF"), (70, "#E9EBF6"), (100, "#B8C2E0")])
    gauze = d.lin("gauze-body", 'x1="0%" y1="0%" x2="100%" y2="100%"', [(0, "#FFF1D6"), (55, "#FFD9A0"), (100, "#EDB58E")])
    # the bandage is a true latitude band on the head sphere (R=56) seen from slightly above: its ends run
    # around the limb to the silhouette, the front dips lower than the sides, and it is foreshortened toward the edges
    R, TAU, ROLL = 56.0, math.radians(14), -8.0

    def sph(phi_deg, lam_deg):
        ph, la = math.radians(phi_deg), math.radians(lam_deg)
        return (64 + R * math.cos(ph) * math.sin(la), 64 - R * (math.sin(ph) * math.cos(TAU) - math.cos(ph) * math.cos(la) * math.sin(TAU)))

    def limb(phi_deg):
        # seen from above, latitudes over the equator stay visible past +-90 deg; stopping there leaves spikes at the ends
        return math.degrees(math.acos(-math.tan(math.radians(phi_deg)) * math.tan(TAU)))

    def lat(phi_deg, n=48):
        m = limb(phi_deg)
        return [sph(phi_deg, -m + 2 * m * k / n) for k in range(n + 1)]
    PH_TOP, PH_BOT = 54.0, 29.0
    top, bot = lat(PH_TOP), lat(PH_BOT)
    pl_ = lambda pts: " L ".join(pt(p_) for p_ in pts)
    rim = [PH_TOP + (PH_BOT - PH_TOP) * k / 10 for k in range(1, 10)]
    bd = f"M {pl_(top + [sph(p_, limb(p_)) for p_ in rim] + bot[::-1] + [sph(p_, -limb(p_)) for p_ in rim[::-1]])} Z"
    on_band = d.clip("clip-band", f'<path d="{bd}" />')
    seam = lambda phi: f"M {pl_(lat(phi))}"
    side_shade = d.lin("bandage-wrapshade", 'gradientUnits="userSpaceOnUse" x1="6" y1="0" x2="122" y2="0"',
                       [(0, "#8F9CCB", .62), (18, "#A7B2DB", .26), (38, "#A7B2DB", 0), (62, "#A7B2DB", 0), (82, "#A7B2DB", .26), (100, "#8F9CCB", .62)], True)
    # gauze patch on the band, right of centre, rotated to the band tangent and squeezed by the viewing angle
    LAM, PHM = 22.0, (PH_TOP + PH_BOT) / 2
    (mx, my), (nx, ny) = sph(PHM, LAM), sph(PHM, LAM + 3)
    ang = math.degrees(math.atan2(ny - my, nx - mx))
    sq = math.cos(math.radians(LAM)) * 0.5 + 0.5
    d.add(layer("layer-bandage",
                f'<g transform="rotate({ROLL} 64 64)">'
                f'<g clip-path="{face}"><path d="{bd}" transform="translate(0.8 3)" fill="#CC5229" fill-opacity="0.26" filter="{sh}" />'
                f'<path d="{bd}" fill="{band}" />'
                f'<g clip-path="{on_band}"><path d="{seam(PH_BOT + (PH_TOP - PH_BOT) * 0.3)}" fill="none" stroke="#C5CCE6" stroke-opacity="0.6" stroke-width="1.5" />'
                f'<path d="{seam(PH_BOT + (PH_TOP - PH_BOT) * 0.7)}" fill="none" stroke="#C5CCE6" stroke-opacity="0.6" stroke-width="1.5" />'
                f'<path d="{seam(PH_TOP - 2.2)}" fill="none" stroke="#FFFFFF" stroke-opacity="0.9" stroke-width="2" /></g>'
                f'<path d="{bd}" fill="{side_shade}" /></g></g>',
                f'<g transform="rotate({ROLL} 64 64)"><g transform="rotate({f(ang)} {f(mx)} {f(my)}) translate({f(mx)} {f(my)}) scale({f((sq + 0.35) * 0.84)} 0.84) translate({f(-mx)} {f(-my)})">'
                f'<rect x="{f(mx - 16)}" y="{f(my - 13)}" width="32" height="26" rx="6" transform="translate(0.6 1.8)" fill="#CC5229" fill-opacity="0.22" filter="{sh}" />'
                f'<rect x="{f(mx - 16)}" y="{f(my - 13)}" width="32" height="26" rx="6" fill="{gauze}" />'
                f'<path d="M {f(mx - 11)} {f(my)} L {f(mx + 11)} {f(my)} M {f(mx)} {f(my - 8.5)} L {f(mx)} {f(my + 8.5)}" stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="3.4" stroke-linecap="round" />'
                f'<rect x="{f(mx - 16)}" y="{f(my - 13)}" width="32" height="26" rx="6" fill="none" stroke="#FFFFFF" stroke-opacity="0.4" stroke-width="1.4" /></g></g>'))
    return d


@reg("1f922")
def g_1f922():
    d = make("1f922", "Sillymoji nauseated face on a lineless circular green sunset-shaded sphere with queasy half-lidded glossy plum eyes, sick slanted brows and a wavy sickly mouth.", ramp="green")
    d.add(d.sphere())
    l = d.eye_lidded(44, 55, 8.8, 11.6, 52, 50, side=-1, lid=False)
    r = d.eye_lidded(84, 55, 8.8, 11.6, 50, 52, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.ink((28, 40), (40, 36), (54, 27), r=3.5), d.ink((74, 27), (88, 36), (100, 40), r=3.5)))
    d.add(layer("layer-mouth", d.smooth_ink([(41, 93), (50, 87), (59, 95), (69, 87), (78, 95), (88, 89)], r=3.6, kind="mouth")))
    return d


@reg("1f92e")
def g_1f92e():
    d = make("1f92e", "Sillymoji face vomiting on a lineless circular green sunset-shaded sphere with squeezed chevron eyes, a wide open gagging mouth and a glossy chartreuse stream of sick pouring down into a puddle at the bottom.", ramp="green")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *chevrons(d, y=44, r=3.4)))
    mouth = "M 47 77 C 47 66 54 62 64 62 C 74 62 81 66 81 77 C 81 89 74 97 64 97 C 54 97 47 89 47 77 Z"
    d.add(layer("layer-mouth", d.open_mouth(mouth)))
    sh = d.filt("blur-shadow")
    # stream and puddle are one outline, like the tears of 1f62d, so there is no seam where they meet
    sick = ("M 52.5 84 C 52.5 77 57 74 64 74 C 71 74 75.5 77 75.5 84 L 76.5 102 C 76.8 107 80 109 86 109.6 C 97 110.6 106 112.8 106 116.6 "
            "C 106 121.2 90 123.4 64 123.4 C 38 123.4 22 121.2 22 116.6 C 22 112.8 31 110.6 42 109.6 C 48 109 51.2 107 51.5 102 Z")
    body = d.lin("vomit-body", 'gradientUnits="userSpaceOnUse" x1="52" y1="74" x2="76" y2="124"', [(0, "#F1FBA0"), (40, "#CBE94F"), (78, "#8DC03A"), (100, "#5E9A34")])
    throat = d.lin("vomit-throat", 'gradientUnits="userSpaceOnUse" x1="0" y1="74" x2="0" y2="92"', [(0, "#26101E", .9), (40, "#3D4A1E", .5), (100, "#5E9A34", 0)], True)
    glint = 'fill="none" stroke="#FFFFFF" stroke-linecap="round"'
    d.add(layer("layer-vomit",
                f'<g clip-path="{d.ref("clip-face")}"><path d="{sick}" transform="translate(1.2 1.8)" fill="#0D696B" fill-opacity="0.3" filter="{sh}" /></g>',
                f'<path d="{sick}" fill="{body}" />',
                f'<path d="{sick}" fill="{throat}" />',
                '<g fill="none" stroke="#5E9A34" stroke-opacity="0.45" stroke-width="2.2" stroke-linecap="round"><path d="M 70 92 L 70.6 104" /><path d="M 63.6 95 L 63.6 101" /></g>',
                f'<path d="M 57.4 90 L 57 104" {glint} stroke-opacity="0.8" stroke-width="2.6" />',
                f'<path d="M 30 116 Q 40 118.6 53 118.6" {glint} stroke-opacity="0.8" stroke-width="2.2" />',
                '<ellipse cx="64" cy="112.6" rx="14" ry="2.4" fill="none" stroke="#F6FFC4" stroke-opacity="0.75" stroke-width="1.4" />',
                '<circle cx="84" cy="116.4" r="2.6" fill="#EEF9A0" fill-opacity="0.9" /><circle cx="93" cy="117" r="1.7" fill="#5E9A34" fill-opacity="0.6" /><circle cx="73" cy="119.2" r="1.7" fill="#5E9A34" fill-opacity="0.6" />'))
    return d


@reg("1f635")
def g_1f635():
    d = make("1f635", "Sillymoji face with crossed-out eyes on a lineless circular sunset-shaded sphere with two plump plum X eyes and a slack open mouth with a rosy tongue.")
    d.add(d.sphere())
    cross = lambda cx: d.line((cx - 11.5, 40.5), (cx + 11.5, 63.5)) + "\n    " + d.line((cx - 11.5, 63.5), (cx + 11.5, 40.5))
    d.add(layer("layer-eyes", f'<g id="eye-left">{cross(42)}</g>', f'<g id="eye-right">{cross(86)}</g>'))
    mouth = "M 48 88 C 48 80 55 76.5 64 76.5 C 73 76.5 80 80 80 88 C 80 97.5 73 103 64 103 C 55 103 48 97.5 48 88 Z"
    d.add(layer("layer-mouth", d.open_mouth(mouth, shadow="M 47 85 Q 64 80 81 85 L 81 88 Q 64 83 47 88 Z", tongue=(64, 102, 12, 8.4))))
    return d


@reg("1f635-200d-1f4ab")
def g_spiral_eyes():
    d = make("1f635-200d-1f4ab", "Sillymoji face with spiral eyes on a lineless circular sunset-shaded sphere with two plum hypnotic spiral eyes and a wobbly wavy mouth.")
    d.add(d.sphere())

    def spiral(cx, cy=52.0, r0=2.2, r1=12.6, turns=1.3, n=60):
        pts = []
        for k in range(n + 1):
            a, r = math.radians(-90 + 360 * turns * k / n), r0 + (r1 - r0) * k / n
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        return d.ink_poly(pts, r=2.9)
    d.add(layer("layer-eyes", f'<g id="eye-left">{spiral(43)}</g>', f'<g id="eye-right">{spiral(85)}</g>'))
    d.add(layer("layer-mouth", d.smooth_ink([(42, 90), (51, 83.5), (60, 92.5), (70, 84), (79, 93), (88, 86)], r=3.7, kind="mouth")))
    return d


@reg("1f92f")
def g_1f92f():
    d = make("1f92f", "Sillymoji exploding head on a lineless circular sunset-shaded sphere with wide glossy plum eyes, raised brows and a gaping amazed mouth. The whole top of the head is blown off along a jagged edge, and a glowing white-yellow-orange-red blast bursts out of the opening with flying shards.")
    head = 'transform="translate(64 71) scale(0.92) translate(-64 -64)"'
    rim = [(14.5, 38), (22, 45), (30, 37), (39, 46.5), (49, 39), (58, 47.5), (67, 40), (76, 47.5), (86, 38.5), (95, 46), (103, 37.5), (108, 44), (113.5, 38)]
    skull = "M " + " L ".join(pt(p) for p in rim) + " A 56 56 0 1 1 14.5 38 Z"
    inside = d.lin("skull-inside", 'gradientUnits="userSpaceOnUse" x1="64" y1="29" x2="64" y2="47"', [(0, "#8A2430"), (60, "#D9472E"), (100, "#FF9A3D")])
    d.add(f'  <g id="layer-skull-inside" {head}>\n    <path d="M 14.5 38 A 49.5 9 0 0 1 113.5 38 L 107 48 L 21 48 Z" fill="{inside}" />\n  </g>')
    fire = d.rad("blast-fire", 'gradientUnits="userSpaceOnUse" cx="64" cy="34" r="42" fx="62" fy="36"', [(0, "#FFFCE0"), (26, "#FFE03D"), (54, "#FF832B"), (84, "#FF4545"), (100, "#E8342F")])
    puffs = [(64, 23, 15), (46, 25, 11.5), (82, 25, 11.5), (35, 32, 7.5), (93, 32, 7.5), (54, 14, 8.5), (74, 14, 8.5), (39, 18, 6), (89, 18, 6)]
    stem = "M 47 28 L 81 28 C 80 38 84 46 94 54 L 34 54 C 44 46 48 38 47 28 Z"
    blobs = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" />' for x, y, r in puffs)
    d.add(layer("layer-blast", f'<g fill="{fire}"><path d="{stem}" />{blobs}</g>',
                '<ellipse cx="57" cy="17" rx="8" ry="4.2" transform="rotate(-20 57 17)" fill="#FFFCE0" fill-opacity="0.75" />'))
    d.add(f'  <g id="layer-head" {head}>')
    d.add(d.sphere(clip_d=skull))
    edge = "M " + " L ".join(pt(p) for p in rim)
    d.add(f'  <g id="layer-broken-edge" clip-path="{d.ref("clip-face")}"><path d="{edge}" fill="none" stroke="#FFF6B8" stroke-width="4" stroke-linejoin="round" /></g>')
    d.add(layer("layer-eyes", *eyepair(d, y=71, rx=9.2, ry=12)))
    d.add(layer("layer-eyebrows", d.ink((29, 58), (41, 50), (55, 55.5), r=3.1), d.ink((73, 55.5), (87, 50), (99, 58), r=3.1)))
    d.add(layer("layer-mouth", d.open_mouth("M 50 98 C 50 91 56 87.5 64 87.5 C 72 87.5 78 91 78 98 C 78 107 72 112.5 64 112.5 C 56 112.5 50 107 50 98 Z", tongue=(64, 111, 11, 7.4))))
    d.add("  </g>")
    shard = d.lin("shard", 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFF06A"), (55, "#FFB326"), (100, "#FF7A2E")])
    shards = ("M 17 26 L 26 22 L 25 33 Z", "M 102 21 L 112 26 L 103 32 Z", "M 24 9 L 32 7 L 29 15 Z", "M 98 6 L 106 10 L 99 14 Z", "M 10 41 L 16 39 L 15 46 Z", "M 112 40 L 118 42 L 113 47 Z")
    d.add(layer("layer-shards", f'<g fill="{shard}" stroke="{shard}" stroke-width="2.4" stroke-linejoin="round">' + "".join(f'<path d="{x}" />' for x in shards) + "</g>"))
    return d


@reg("1f927")
def g_1f927():
    d = make("1f927", "Sillymoji sneezing face on a lineless circular sunset-shaded sphere with squeezed chevron eyes, a soft white tissue pinched over the nose and mouth with folds fanning down to a loose wavy hem, and three blue sneeze droplets spraying out.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *chevrons(d, y=44, r=3.4)))
    sh = d.filt("blur-shadow")
    soft = d.filt("blur-soft")
    fine = d.filt("blur-fine")
    body = ("M 46 70 Q 55 75 63 72.5 Q 72 75 80 70 Q 83.5 68.5 84.5 72 Q 87 84 95 95 Q 97.5 99 93 99.8 Q 86 100.5 81.5 105.5 Q 78.5 108.5 75 105.8 "
            "Q 69.5 101.5 65.5 107.5 Q 63 111 59.8 107.8 Q 54.5 102 48.5 106 Q 45 108.2 42.5 104.5 Q 38.5 99.8 32.5 99.8 Q 28 99 30.5 95 Q 38.5 84 41.5 72 Q 42.5 68.5 46 70 Z")
    tg = d.lin("tissue-body", 'x1="15%" y1="0%" x2="85%" y2="100%"', [(0, "#FFFFFF"), (38, "#FAF9FF"), (72, "#E9EBF6"), (100, "#C5CCE6")])
    cl = d.clip("clip-tissue", f'<path d="{body}" />')
    # folds fan out from the pinch at the nose into the hem's valleys; each is a dark valley with a lit crest to its right
    folds = ["M 53 76 Q 49 90 41 103", "M 60 76 Q 58 92 54 106", "M 67.5 76 Q 69 92 70.5 105", "M 74.5 75 Q 79 90 87 102"]
    d.add(layer("layer-tissue",
                f'<path d="{body}" transform="translate(1 2.4)" fill="#C9483B" fill-opacity="0.34" filter="{sh}" />',
                f'<path d="{body}" fill="{tg}" />',
                f'<g clip-path="{cl}">'
                f'<path d="{body}" fill="none" stroke="#C5CCE6" stroke-opacity="0.9" stroke-width="3" filter="{fine}" />'
                + "".join(f'<path d="{p}" fill="none" stroke="#7E88B5" stroke-opacity="0.5" stroke-width="3" stroke-linecap="round" filter="{soft}" />'
                          f'<path d="{p}" transform="translate(2.6 0)" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" filter="{fine}" />' for p in folds)
                + "</g>"))
    t1, c1 = drop_path((92, 74), (0.86, -0.51), 14.0, 3.6)
    t2, c2 = drop_path((95, 84), (0.99, 0.02), 15.0, 3.9)
    t3, c3 = drop_path((100, 94), (0.88, 0.47), 12.0, 3.4)
    glints = [(c[0] - 0.9, c[1] - 1.0, 1.3, 0.8, -36) for c in (c1, c2, c3)]
    d.add(layer("layer-sneeze", liquid(d, [t1, t2, t3], glints)))
    return d


@reg("1f975")
def g_1f975():
    d = make("1f975", "Sillymoji hot face on a lineless circular red-tangerine sunset-shaded sphere with sagging half-lidded glossy plum eyes, a panting open mouth with a long rosy tongue, and five glossy blue sweat drops: three beads on the forehead and two streams running down the temples.", ramp="hot")
    d.add(d.sphere())
    # sweat sits on the skin: three beads on the forehead + one stream down each temple (drawn under the features)
    st1, c1 = cheek_stream((25, 33), (16.5, 45), (17, 66), 1.4, 4.8)
    st2, c2 = cheek_stream((103, 31), (111.5, 44), (110.5, 63), 1.4, 4.4)
    beads = [drop_path((52, 17), (0.12, 1), 9.5, 3.4), drop_path((68, 22.5), (-0.08, 1), 10.5, 3.7), drop_path((83, 15.5), (0.15, 1), 8.5, 3.1)]
    paths = [st1, st2] + [bp for bp, _ in beads]
    glints = [(c1[0] + 1.4, c1[1] - 1.6, 1.7, 1.0, 40), (c2[0] - 1.4, c2[1] - 1.5, 1.6, 0.95, -40)] + \
             [(bc[0] - 0.9, bc[1] - 1.0, 1.0, 0.6, -34) for _, bc in beads]
    d.add(layer("layer-sweat", liquid(d, paths, glints)))
    l = d.eye_lidded(44, 52, 8.8, 11.6, 50, 47.5, side=-1, lid_r=2.9)
    r = d.eye_lidded(84, 52, 8.8, 11.6, 47.5, 50, side=1, lid_r=2.9)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    mouth = "M 40 78 C 40 74 44 72.5 48 73.4 Q 64 77.5 80 73.4 C 84 72.5 88 74 88 78 C 87.5 86 78 92 64 92 C 50 92 40.5 86 40 78 Z"
    inner, outer = tongue_out(d, mouth, root=(64, 79.5), bend=(64, 94), tip=(64, 113.5), w=28)
    d.add(layer("layer-mouth", d.open_mouth(mouth, shadow="M 39 80 Q 64 84 89 80 L 89 83 Q 64 87 39 83 Z", extra=inner)))
    d.add(layer("layer-tongue", outer))
    return d


@reg("1f976")
def g_1f976():
    d = make("1f976", "Sillymoji cold face on a lineless circular blue sunset-shaded sphere with wide shivering glossy plum eyes, worried brows, a chattering grimace of white teeth and white frost with hanging icicles across the top of the head.", ramp="cold")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=59, rx=9.2, ry=12.4)))
    d.add(layer("layer-eyebrows", d.ink((28, 46), (40, 41), (54, 42), r=3.4), d.ink((74, 42), (88, 41), (100, 46), r=3.4)))
    mouth = "M 40 80 L 88 80 Q 98 80 98 88 Q 98 98 88 98 L 40 98 Q 30 98 30 88 Q 30 80 40 80 Z"
    d.add(layer("layer-mouth", d.open_mouth(mouth, teeth=["M 31 81 L 97 81 L 97 87.6 L 31 87.6 Z", "M 31 90 L 97 90 L 97 99 L 31 99 Z"],
                                            shadow="M 31 86.8 L 97 86.8 L 97 89.6 L 31 89.6 Z")))
    sh = d.filt("blur-shadow")
    face = d.clip("clip-face-frost", '<circle cx="64" cy="64" r="56" />')
    ice = d.lin("ice-body", 'gradientUnits="userSpaceOnUse" x1="56" y1="8" x2="68" y2="46"', [(0, "#FFFFFF"), (52, "#E6FCFF"), (100, "#9BD8FF")])
    # cap and icicles are one outline, so no icicle can show a cut top; the head clip trims the outer edge
    tips = [(108, 46), (93, 37.5), (78.5, 36), (64, 45), (49.5, 36), (35, 37.5), (20, 46)]
    vy = 28.5
    vx = [120] + [(a[0] + b[0]) / 2 for a, b in zip(tips, tips[1:])] + [8]
    frost = f"M 4 4 L 124 4 L 124 {vy} L {f(vx[0])} {vy}"
    for k, (x, y) in enumerate(tips):
        a, b = vx[k], vx[k + 1]
        frost += (f" C {f(a - 3.4)} {vy} {f(x + 2.8)} {f(y - 7)} {f(x + 1.3)} {f(y - 1)} Q {f(x)} {f(y + 1)} {f(x - 1.3)} {f(y - 1)}"
                  f" C {f(x - 2.8)} {f(y - 7)} {f(b + 3.4)} {vy} {f(b)} {vy}")
    frost += f" L 4 {vy} Z"
    d.add(layer("layer-frost",
                f'<g clip-path="{face}"><path d="{frost}" transform="translate(0.8 2.4)" fill="#2D32A6" fill-opacity="0.3" filter="{sh}" />',
                f'<path d="{frost}" fill="{ice}" />',
                # cool rim: a white crown would dissolve into a white page
                f'<path d="M 16 35.2 A 56 56 0 0 1 112 35.2" fill="none" stroke="#6CC4FF" stroke-opacity="0.75" stroke-width="5" filter="{d.filt("blur-shadow")}" />',
                '<path d="M 24 31 Q 34 19 56 14" fill="none" stroke="#FFFFFF" stroke-opacity="0.9" stroke-width="2" stroke-linecap="round" /></g>'))
    return d


@reg("1f974")
def g_1f974():
    d = make("1f974", "Sillymoji woozy face on a lineless circular sunset-shaded sphere, head lolling to one side, with one big wide glossy plum eye and one smaller full round eye set lower, a high arched brow over a low sagging brow, rosy tipsy cheek blush, and a deep wobbly wavy mouth.")
    d.T = lambda p: rot(p, -12)
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 76, 15, 11), d.blush(101, 70, 15, 11)))
    big = d.eye(41, 57, 10.4, 13.4, side=-1).replace("<g>", '<g id="eye-left">', 1)
    small = d.eye(87, 52, 7.4, 9.2, side=1).replace("<g>", '<g id="eye-right">', 1)
    d.add(layer("layer-eyes", big, small))
    d.add(layer("layer-eyebrows", d.ink((25, 33), (39, 20), (55, 29), r=3.4), d.ink((74, 31), (87, 28), (100, 35), r=3.4)))
    d.add(layer("layer-mouth", d.smooth_ink([(38, 92), (47, 82.5), (57, 94.5), (68, 82.5), (79, 95), (90, 85)], r=3.8, kind="mouth")))
    return d


# ============================================================ face-hat / face-glasses
def head_tf(d, cy, sc):
    d.add(f'  <g id="layer-head" transform="translate(64 {cy}) scale({sc}) translate(-64 -64)">')


def brown_grad(d, name, attrs):
    return d.rad(name, attrs, [(0, "#F8D29C"), (30, "#DDA05C"), (62, "#BA7342"), (86, "#854434"), (100, "#6B3030")])


@reg("1f920")
def g_1f920():
    d = make("1f920", "Sillymoji cowboy hat face on a lineless circular sunset-shaded sphere with glossy plum eyes and a wide confident smile, wearing a honey-tan creased cowboy hat with a deep cinnamon band and upturned brim.")
    head_tf(d, 73, 0.88)
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=56)))
    d.add(layer("layer-mouth", d.ink((39, 80), (64, 103), (89, 80), r=3.8, kind="mouth")))
    d.add("  </g>")
    sh = d.filt("blur-shadow")
    fine = d.filt("blur-fine")
    face = d.clip("clip-face-hat", '<circle cx="64" cy="73" r="49.3" />')
    hat = brown_grad(d, "hat-body", 'gradientUnits="userSpaceOnUse" cx="52" cy="14" r="78" fx="40" fy="4"')
    band = d.lin("hat-band", 'gradientUnits="userSpaceOnUse" x1="0" y1="26" x2="0" y2="40"', [(0, "#A85A3A"), (50, "#854434"), (100, "#54222D")])
    crown = "M 30 41 C 27 25 33 9 49 7.5 Q 57 7 64 14 Q 71 7 79 7.5 C 95 9 101 25 98 41 Z"
    brim = "M 10 30 C 17 44 38 50 64 50 C 90 50 111 44 118 30 C 112 34 92 38 64 38 C 36 38 16 34 10 30 Z"
    cc = d.clip("clip-hat-crown", f'<path d="{crown}" />')
    d.add(layer("layer-hat",
                f'<g clip-path="{face}"><path d="{brim}" transform="translate(1.2 5)" fill="#A64E29" fill-opacity="0.34" filter="{sh}" /></g>',
                f'<path d="{crown}" fill="{hat}" />',
                f'<g clip-path="{cc}"><rect x="26" y="27.5" width="76" height="14" fill="{band}" />'
                '<path d="M 26 27.8 L 102 27.8" stroke="#FFD9A0" stroke-opacity="0.7" stroke-width="1.4" />'
                f'<path d="M 64 14 Q 60 24 62 31" fill="none" stroke="#854434" stroke-opacity="0.55" stroke-width="3" stroke-linecap="round" filter="{fine}" />'
                f'<ellipse cx="42" cy="20" rx="9" ry="4.4" transform="rotate(-24 42 20)" fill="#FFF1D6" fill-opacity="0.42" filter="{sh}" /></g>',
                f'<path d="{brim}" fill="{hat}" stroke="{hat}" stroke-width="3.6" stroke-linejoin="round" />',
                f'<path d="M 17 34 C 28 41 44 43 64 43" fill="none" stroke="#FFE9C2" stroke-opacity="0.5" stroke-width="2.2" stroke-linecap="round" filter="{fine}" />',
                f'<path d="M 66 49 C 88 49 108 44 114 32" fill="none" stroke="#B85E6B" stroke-opacity="0.5" stroke-width="2.6" stroke-linecap="round" filter="{fine}" />'))
    return d


def confetti(d, items):
    out = []
    for x, y, w, h, rot_, col, hi in items:
        out.append(f'<g transform="rotate({rot_} {x} {y})"><rect x="{f(x - w / 2)}" y="{f(y - h / 2)}" width="{w}" height="{h}" rx="{f(h / 2)}" fill="{col}" />'
                   f'<rect x="{f(x - w / 2 + 1)}" y="{f(y - h / 2 + 0.5)}" width="{f(w * 0.5)}" height="{f(h * 0.32)}" rx="{f(h * 0.16)}" fill="{hi}" fill-opacity="0.7" /></g>')
    return "\n    ".join(out)


@reg("1f973")
def g_1f973():
    d = make("1f973", "Sillymoji partying face on a lineless circular sunset-shaded sphere with joyful upward closed-eye arcs and a wide open grin, wearing a tilted magenta party hat with polka dots and a golden pom-pom, with colorful confetti around and in front of the face.")
    head_tf(d, 73, 0.88)
    d.add(d.sphere())
    d.add(layer("layer-eyes", *arc_eyes(d, y=56)))
    d.add(layer("layer-mouth", grin(d, sx=0.88, sy=0.86, ty=3.0)))
    d.add("  </g>")
    sh = d.filt("blur-shadow")
    fine = d.filt("blur-fine")
    # hat sits ON the top of the head: its base centre rests on the head contour at the tilt angle (slightly sunk in), hat scaled so the pom stays inside the guard
    import math as _m
    HS, ANG, HC, HR = 0.62, -26.0, (64, 73), 0.88 * 56
    a = _m.radians(ANG)
    bx, by = HC[0] + (HR - 5.0) * _m.sin(a), HC[1] - (HR - 5.0) * _m.cos(a)  # base centre, 3px sunk into the head
    ox, oy = bx - (-6 * HS * _m.sin(a)), by - (6 * HS * _m.cos(a))             # undo local base offset (0, 6)
    pl = Place(ox, oy, ANG, sc=HS)
    tip, bl, br_ = pl(0, -33), pl(-22, 6), pl(22, 6)
    cone = f"M {pt(tip)} L {pt(br_)} L {pt(bl)} Z"
    hatg = d.lin("party-hat", 'gradientUnits="userSpaceOnUse" x1="%s" y1="%s" x2="%s" y2="%s"' % (f(bl[0]), f(tip[1]), f(br_[0]), f(bl[1] + 6)), [(0, "#FF9BC8"), (36, "#FF6EA6"), (74, "#DE3885"), (100, "#9C1E63")])
    pom = d.rad("party-pom", 'gradientUnits="userSpaceOnUse" cx="%s" cy="%s" r="7" fx="%s" fy="%s"' % (f(tip[0]), f(tip[1]), f(tip[0] - 3), f(tip[1] - 3)),
                [(0, "#FFFCE0"), (45, "#FFE03D"), (100, "#E38D1E")])
    cl = d.clip("clip-party-hat", f'<path d="{cone}" />')
    dots = "".join(f'<circle cx="{f(pl(x, y)[0])}" cy="{f(pl(x, y)[1])}" r="{r}" fill="{c}" />' for x, y, r, c in
                   ((-7, 0, 3.2, "#FFE03D"), (8, -4, 2.8, "#FFFCE0"), (0, -16, 2.6, "#FFE03D"), (-12, 8, 2.6, "#FFFCE0"), (14, 4, 3, "#FFE03D")))
    rim = f"M {pt(pl(-22.5, 5))} Q {pt(pl(0, 10))} {pt(pl(22.5, 5))}"
    on = d.clip("clip-face-hat", f'<circle cx="{HC[0]}" cy="{HC[1]}" r="{f(HR)}" />')
    d.add(layer("layer-party-hat",
                f'<g clip-path="{on}"><path d="{cone}" transform="translate(1.4 2.6)" fill="#A64E29" fill-opacity="0.3" stroke="#A64E29" stroke-opacity="0.3" stroke-width="3" stroke-linejoin="round" filter="{sh}" /></g>',
                f'<path d="{cone}" fill="{hatg}" stroke="{hatg}" stroke-width="3" stroke-linejoin="round" />',
                f'<g clip-path="{cl}">{dots}<path d="M {pt(pl(-9, -26))} L {pt(pl(-17, 4))}" stroke="#FFFFFF" stroke-opacity="0.38" stroke-width="3.4" stroke-linecap="round" filter="{fine}" /></g>',
                f'<path d="{rim}" fill="none" stroke="#FFD4E6" stroke-opacity="0.75" stroke-width="3.2" stroke-linecap="round" />',
                f'<g clip-path="{cl}"><circle cx="{f(tip[0])}" cy="{f(tip[1])}" r="5" transform="translate(0.8 1.4)" fill="#A64E29" fill-opacity="0.3" filter="{sh}" /></g>',
                f'<circle cx="{f(tip[0])}" cy="{f(tip[1])}" r="5" fill="{pom}" />'))
    d.add(layer("layer-confetti", confetti(d, [
        (101, 16, 11, 5, 28, "#3DBBFF", "#E0FBFF"), (116, 38, 10, 5, -42, "#9E5CFF", "#E6BAFF"), (22, 22, 10, 5, -30, "#3BD466", "#C8FA75"),
        (113, 66, 11, 5, 64, "#FF6EA6", "#FFD4E6"), (10, 62, 10, 5, 38, "#FFCF38", "#FFFAD1"), (13, 92, 10, 5, -52, "#3DBBFF", "#E0FBFF"),
        (114, 96, 10, 5, 24, "#3BD466", "#C8FA75"), (96, 114, 11, 5, -20, "#FFCF38", "#FFFAD1"), (30, 112, 10, 5, 50, "#9E5CFF", "#E6BAFF"),
        (82, 20, 9, 4.6, 70, "#FF6EA6", "#FFD4E6")])))
    # a few pieces fall in front of the face, clear of the eyes and the grin, each with a small shadow on the skin
    front = [(70, 42, 10, 5, -24, "#3DBBFF", "#E0FBFF"), (94, 50, 10, 5, 42, "#3BD466", "#C8FA75"), (28, 80, 10, 5, 30, "#FF6EA6", "#FFD4E6"),
             (40, 50, 9, 4.6, 62, "#9E5CFF", "#E6BAFF"), (100, 84, 10, 5, -36, "#3DBBFF", "#E0FBFF"), (48, 111, 10, 5, -14, "#3BD466", "#C8FA75"), (78, 113, 9, 4.6, 36, "#9E5CFF", "#E6BAFF")]
    casts = "".join(f'<rect x="{f(x - w / 2)}" y="{f(y - h / 2)}" width="{w}" height="{h}" rx="{f(h / 2)}" transform="translate(1 2) rotate({r} {x} {y})" />' for x, y, w, h, r, _, _ in front)
    d.add(layer("layer-confetti-front", f'<g fill="#A64E29" fill-opacity="0.38" filter="{fine}">{casts}</g>', confetti(d, front)))
    return d


@reg("1f978")
def g_1f978():
    d = make("1f978", "Sillymoji disguised face on a lineless circular sunset-shaded sphere wearing round dark-framed glasses over glossy plum eyes, bold disguise eyebrows cleanly above the rims, a big rosy bulbous fake nose and a bushy brown mustache.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=52, rx=8.6, ry=11.2, xl=43, xr=85)))
    sh = d.filt("blur-shadow")
    frame = d.lin("frame-slate", 'gradientUnits="userSpaceOnUse" x1="22" y1="28" x2="106" y2="74"', [(0, "#82759E"), (32, "#4A3B61"), (72, "#2E1E3D"), (100, "#1E1129")])
    lens = d.lin("lens-glass", 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFFFFF", .34), (60, "#FFF2EE", .12), (100, "#FFF2EE", .06)], True)
    nose = d.rad("fake-nose", 'gradientUnits="userSpaceOnUse" cx="64" cy="81" r="17" fx="58" fy="73"', [(0, "#FFD2B4"), (38, "#FF9F78"), (80, "#E8603F"), (100, "#C9483B")])
    mus = d.lin("mustache-body", 'gradientUnits="userSpaceOnUse" x1="40" y1="82" x2="88" y2="102"', [(0, "#DDA05C"), (36, "#BA7342"), (72, "#854434"), (100, "#54222D")])
    mus_d = "M 64 88 Q 52 80 40 86 Q 29 91 33 99 Q 38 105 49 100 Q 58 97 64 93 Q 70 97 79 100 Q 90 105 95 99 Q 99 91 88 86 Q 76 80 64 88 Z"
    ring = lambda cx: (f'<circle cx="{cx}" cy="52" r="16.5" transform="translate(1 2)" fill="none" stroke="#2E1E3D" stroke-opacity="0.26" stroke-width="5.2" filter="{sh}" />'
                       f'<circle cx="{cx}" cy="52" r="16.5" fill="{lens}" />'
                       f'<circle cx="{cx}" cy="52" r="16.5" fill="none" stroke="{frame}" stroke-width="5.0" />'
                       f'<path d="M {cx - 12.5} 43.5 Q {cx - 8} 37.5 {cx - 1} 36" fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="1.6" stroke-linecap="round" />')
    d.add(layer("layer-glasses", f'<path d="M 59 51 Q 64 46.5 69 51" fill="none" stroke="{frame}" stroke-width="4.6" stroke-linecap="round" />', ring(43), ring(85)))
    d.add(layer("layer-eyebrows", d.ink((29.5, 27.5), (43, 19), (58, 25.5), r=3.5), d.ink((70, 25.5), (85, 19), (98.5, 27.5), r=3.5)))
    d.add(layer("layer-nose",
                f'<ellipse cx="64" cy="80" rx="16.5" ry="13" transform="translate(0.8 2.4)" fill="#A64E29" fill-opacity="0.3" filter="{sh}" />',
                f'<ellipse cx="64" cy="80" rx="16.5" ry="13" fill="{nose}" />',
                '<ellipse cx="58.5" cy="75" rx="4.4" ry="2.4" transform="rotate(-30 58.5 75)" fill="#FFFFFF" fill-opacity="0.7" />'))
    d.add(layer("layer-mustache",
                f'<path d="{mus_d}" transform="translate(0.8 2.4)" fill="#54222D" fill-opacity="0.34" filter="{sh}" />',
                f'<path d="{mus_d}" fill="{mus}" />',
                '<path d="M 38 91 Q 46 86.5 56 90" fill="none" stroke="#F8D29C" stroke-opacity="0.6" stroke-width="2.2" stroke-linecap="round" />'))
    d.add(layer("layer-mouth", d.ink((52, 108), (64, 112), (76, 108), r=3.2, kind="mouth")))
    return d


@reg("1f60e")
def g_1f60e():
    d = make("1f60e", "Sillymoji smiling face with sunglasses on a lineless circular sunset-shaded sphere with glossy dark plum-navy sunglass lenses carrying sunset glints and a cool confident sculpted smile.")
    d.add(d.sphere())
    sh = d.filt("blur-shadow")
    fine = d.filt("blur-fine")
    lens = d.lin("lens-dark", 'gradientUnits="userSpaceOnUse" x1="26" y1="40" x2="100" y2="72"', [(0, "#6A5A86"), (30, "#4A3B61"), (66, "#2E1E3D"), (100, "#1E1129")])
    glow = d.lin("lens-sunset", 'x1="0%" y1="30%" x2="0%" y2="100%"', [(0, "#FF8C6B", 0), (100, "#FF6BA6", .5)], True)
    L = "M 22 46 Q 22 40.5 28 40.5 L 58 40.5 Q 63.5 40.5 63.5 46 Q 63.5 70.5 43 70.5 Q 22 70.5 22 46 Z"
    R = "M 64.5 46 Q 64.5 40.5 70 40.5 L 100 40.5 Q 106 40.5 106 46 Q 106 70.5 85 70.5 Q 64.5 70.5 64.5 46 Z"
    cl = d.clip("clip-lens-l", f'<path d="{L}" />')
    cr_ = d.clip("clip-lens-r", f'<path d="{R}" />')
    def lens_el(path, clip, ox):
        return (f'<path d="{path}" transform="translate(1.2 2.4)" fill="#1E1129" fill-opacity="0.28" filter="{sh}" />'
                f'<path d="{path}" fill="{lens}" stroke="{lens}" stroke-width="3" stroke-linejoin="round" />'
                f'<g clip-path="{clip}"><path d="{path}" fill="{glow}" />'
                f'<path d="M {ox + 4} 49 Q {ox + 10} 43.5 {ox + 22} 43" fill="none" stroke="#FFFFFF" stroke-opacity="0.62" stroke-width="2.2" stroke-linecap="round" />'
                f'<path d="M {ox + 4} 55 L {ox + 12} 47" stroke="#FFFFFF" stroke-opacity="0.2" stroke-width="3.2" stroke-linecap="round" /></g>')
    d.add(layer("layer-sunglasses",
                f'<path d="M 22 43 L 11 40.5 M 106 43 L 117 40.5" fill="none" stroke="{lens}" stroke-width="4.6" stroke-linecap="round" />',
                f'<path d="M 61 44.5 Q 64.5 41.5 68 44.5" fill="none" stroke="{lens}" stroke-width="4.4" stroke-linecap="round" />',
                lens_el(L, cl, 22), lens_el(R, cr_, 64.5),
                f'<path d="M 24 41.8 L 61 41.8" stroke="#8C7AA8" stroke-opacity="0.6" stroke-width="1.5" stroke-linecap="round" /><path d="M 67 41.8 L 103 41.8" stroke="#8C7AA8" stroke-opacity="0.6" stroke-width="1.5" stroke-linecap="round" />'))
    d.add(layer("layer-mouth", d.ink((40, 83), (66, 103), (92, 78), r=3.7, kind="mouth")))
    return d


@reg("1f913")
def g_1f913():
    d = make("1f913", "Sillymoji nerd face on a lineless circular sunset-shaded sphere with oversized round dark-framed glasses over glossy plum eyes, raised studious brows and a wide smile with two prominent white buck teeth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=56, rx=7.8, ry=10.4, xl=43, xr=85)))
    sh = d.filt("blur-shadow")
    frame = d.lin("frame-slate", 'gradientUnits="userSpaceOnUse" x1="20" y1="32" x2="108" y2="82"', [(0, "#82759E"), (32, "#4A3B61"), (72, "#2E1E3D"), (100, "#1E1129")])
    lens = d.lin("lens-glass", 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFFFFF", .34), (60, "#FFF2EE", .12), (100, "#FFF2EE", .06)], True)
    ring = lambda cx: (f'<circle cx="{cx}" cy="56" r="18" transform="translate(1 2)" fill="none" stroke="#2E1E3D" stroke-opacity="0.26" stroke-width="5.4" filter="{sh}" />'
                       f'<circle cx="{cx}" cy="56" r="18" fill="{lens}" />'
                       f'<circle cx="{cx}" cy="56" r="18" fill="none" stroke="{frame}" stroke-width="5.2" />'
                       f'<path d="M {cx - 13.5} 46.5 Q {cx - 8.5} 40.5 {cx - 1} 39" fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="1.7" stroke-linecap="round" />')
    d.add(layer("layer-glasses", f'<path d="M 60.5 54 Q 64 49.5 67.5 54" fill="none" stroke="{frame}" stroke-width="4.8" stroke-linecap="round" />', ring(43), ring(85)))
    d.add(layer("layer-eyebrows", d.ink((28.5, 28.5), (43, 19.5), (58, 27), r=3.2), d.ink((70, 27), (85, 19.5), (99.5, 28.5), r=3.2)))
    tg = d.lin("tooth-body", 'x1="50%" y1="0%" x2="50%" y2="100%"', [(0, "#FFFFFF"), (70, "#F6F7FC"), (100, "#DDE3F3")])
    tooth = "M 56.5 91 L 71.5 91 L 71.5 100.5 Q 71.5 104 68 104 L 60 104 Q 56.5 104 56.5 100.5 Z"
    d.add(layer("layer-mouth",
                f'<path d="{tooth}" transform="translate(0 1.4)" fill="#C9483B" fill-opacity="0.22" filter="{sh}" />',
                f'<path d="{tooth}" fill="{tg}" />',
                '<path d="M 64 92 L 64 103" stroke="#C5CCE6" stroke-width="1.5" stroke-linecap="round" />',
                d.ink((40, 83), (64, 100), (88, 83), r=3.6, kind="mouth")))
    return d


@reg("1f9d0")
def g_1f9d0():
    d = make("1f9d0", "Sillymoji face with monocle on a lineless circular sunset-shaded sphere with one glossy plum eye behind a shiny golden monocle with a dark plum outline on a chain, one brow arched high in scrutiny and a flat inquisitive mouth.")
    d.add(d.sphere())
    l = d.eye(42, 56, 8.6, 11.6, side=-1).replace("<g>", '<g id="eye-left">', 1)
    r = d.eye(85, 55, 9.4, 12.4, side=1).replace("<g>", '<g id="eye-right">', 1)
    d.add(layer("layer-eyes", l, r))
    d.add(layer("layer-eyebrows", d.ink((27, 36), (41, 29.5), (56, 35), r=3.5), d.ink((70, 25), (86, 11), (102, 24), r=3.5)))
    d.add(layer("layer-mouth", d.ink((52, 92), (66, 93), (80, 89), r=3.5, kind="mouth")))
    sh = d.filt("blur-shadow")
    gold = d.lin("monocle-gold", 'gradientUnits="userSpaceOnUse" x1="68" y1="36" x2="102" y2="74"', [(0, "#FFFCE0"), (34, "#FFE788"), (72, "#FFCF38"), (100, "#E9A02A")])
    glass = d.lin("monocle-glass", 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFFFFF", .36), (60, "#FFF2EE", .1), (100, "#FFF2EE", .05)], True)
    chain = "M 100 69 Q 114 84 102 100 Q 96 108 100 117"
    curve = [tuple((1 - t) ** 2 * p[i] + 2 * t * (1 - t) * q[i] + t * t * e[i] for i in (0, 1))
             for p, q, e in (((100, 69), (114, 84), (102, 100)), ((102, 100), (96, 108), (100, 117))) for t in (k / 60 for k in range(60))] + [(100, 117)]
    beads, run = [curve[0]], 0.0
    for p, q in zip(curve, curve[1:]):
        run += math.dist(p, q)
        if run >= 4.1:
            beads.append(q)
            run = 0.0
    cgold = d.lin("chain-gold", 'gradientUnits="userSpaceOnUse" x1="96" y1="66" x2="112" y2="116"', [(0, "#FFE9A0"), (40, "#FFCF38"), (100, "#E38D1E")])
    d.add(layer("layer-monocle",
                f'<g clip-path="{d.ref("clip-face")}"><path d="{chain}" transform="translate(1 1.8)" fill="none" stroke="#A64E29" stroke-opacity="0.3" stroke-width="3.2" stroke-linecap="round" filter="{sh}" /></g>',
                f'<path d="{chain}" fill="none" stroke="#C9781C" stroke-width="1.6" stroke-linecap="round" />',
                f'<g fill="{cgold}">' + "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.9" />' for x, y in beads) + "</g>",
                '<circle cx="85" cy="55" r="19.5" transform="translate(1.2 2.2)" fill="none" stroke="#A64E29" stroke-opacity="0.28" stroke-width="5.4" filter="%s" />' % sh,
                f'<circle cx="85" cy="55" r="19.5" fill="{glass}" />',
                f'<circle cx="85" cy="55" r="19.5" fill="none" stroke="{INK}" stroke-width="7.6" />',
                f'<circle cx="85" cy="55" r="19.5" fill="none" stroke="{gold}" stroke-width="4.6" />',
                '<path d="M 71 46 Q 76 38 86 36.2" fill="none" stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="1.7" stroke-linecap="round" />',
                '<path d="M 70.6 56 Q 71 64 76 69.5" fill="none" stroke="#FFFAD1" stroke-opacity="0.55" stroke-width="1.5" stroke-linecap="round" />'))
    return d


# ============================================================ main
def main():
    args = sys.argv[1:]
    out = OUT_DIR
    if "--out" in args:
        i = args.index("--out")
        out = args[i + 1]
        args = args[:i] + args[i + 2:]
        os.makedirs(out, exist_ok=True)
    stems = args or [s for s in LANE if s in REG]
    for s in stems:
        REG[s]().write(out)
        print("wrote", s)
    missing = [s for s in LANE if s not in REG]
    if not args and missing:
        print("not yet implemented:", len(missing), " ".join(missing))


if __name__ == "__main__":
    main()
