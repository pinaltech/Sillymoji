"""Generates lane A smileys into src/01-smileys-emotion/.

Usage:  python3 scripts/smileys/gen_lane_A.py            # all stems in lane_A.txt
        python3 scripts/smileys/gen_lane_A.py 1f603 1f604 # selected stems
        python3 scripts/smileys/gen_lane_A.py --out /tmp/smileys_A/svg   # scratch output
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_lane_A import *
from lib_lane_A import _mix_hex
from mouths import kiss_d
import hands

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


def make(stem, desc, ramp="yellow", layout=None):
    return Doc(stem, title_for(stem), desc, ramp, layout)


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
    d = make("1f603", "Sillymoji grinning face with big eyes on a lineless circular honey-gold sphere with tall glossy warm-plum eyes with dual catchlights and a wide open grin with a tucked tooth bar, plum lip seam and coral tongue.")
    d.add(d.sphere())
    # "big eyes": visibly taller and wider than 1f600's Tier-2 eyes so the two grins are told apart at 16px
    d.add(layer("layer-eyes", *eyepair(d, y=48, rx=10.6, ry=15.2, xl=43, xr=85)))
    d.add(layer("layer-mouth", grin(d, sx=0.96, sy=0.98, ty=1.0)))
    return d


@reg("1f604")
def g_1f604():
    d = make("1f604", "Sillymoji grinning face with smiling eyes on a lineless circular honey-gold sphere with open-ended upward closed-eye arcs and a wide open grin showing a tucked tooth bar and a smooth coral tongue.")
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
    extra = (tick_svg + f'<path d="{gap_d}" fill="none" stroke="#5C1D2C" stroke-width="{gap_w}" stroke-linecap="round" />'
             + f'<path d="{mouth}" fill="none" stroke="#3F1824" stroke-width="{rim_w}" />')
    return [mouth], extra


@reg("1f601")
def g_1f601():
    d = make("1f601", "Sillymoji beaming face with smiling eyes on a lineless circular honey-gold sphere with happy upward closed-eye arcs and a broad clenched grin showing an upper and lower row of white teeth.")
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
    d = make("1f606", "Sillymoji grinning squinting face on a lineless circular honey-gold sphere with squeezed plum chevron eyes and a wide open laughing grin with tucked teeth and a coral tongue.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *chevrons(d, y=48)))
    d.add(layer("layer-mouth", grin(d, sy=0.94, ty=2.6)))
    return d


@reg("1f605")
def g_1f605():
    d = make("1f605", "Sillymoji grinning face with sweat on a lineless circular honey-gold sphere with glossy eyes under gentle worried brows, a relieved open grin with teeth and tongue, and a glossy blue sweat stream running down the right temple into a bead.", layout=worried(2))
    d.add(d.sphere())
    # sweat starts just outside the face and is cut at the outline, so the stream has no open end on the skin (spec 5.4b, R22)
    st, c = cheek_stream((106.5, 25.5), (114, 41), (111, 57), 1.3, 4.9)
    d.add(layer("layer-sweat", liquid(d, [st], [(c[0] - 1.5, c[1] - 1.6, 1.7, 1.0, -40)], temple=1)))
    d.add(layer("layer-eyes", *eyepair(d, y=55)))
    d.add(layer("layer-eyebrows",
                d.brow((29, 40), (40, 37.4), (47.5, 28.5)),
                d.brow((99, 40), (88, 37.4), (80.5, 28.5))))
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
    d = make("1f602", "Sillymoji face with tears of joy on a lineless circular honey-gold sphere with squeezed upward closed-eye arcs, a wide open laughing grin with teeth and tongue, and a glossy blue tear stream running from under each eye down the cheek into a bead.")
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
    d = make("1f642", "Sillymoji slightly smiling face on a lineless circular honey-gold sphere with glossy plum eyes and a calm sculpted closed smile.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=58.5, rx=8.8, ry=11.5, xl=43.5, xr=84.5)))
    d.add(layer("layer-mouth", d.ink((47, 84.5), (64, 95.5), (81, 84.5), r=3.4, kind="mouth")))
    return d


@reg("1f643")
def g_1f643():
    d = make("1f643", "Sillymoji upside-down face on a lineless circular honey-gold sphere with every feature rotated half a turn: glossy plum eyes sit low and a calm closed smile arches across the forehead, while the studio lighting stays locked to the upper-left key.")
    d.T = lambda p: rot(p, 180)
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=58.5, rx=8.8, ry=11.5, xl=43.5, xr=84.5)))
    d.add(layer("layer-mouth", d.ink((44.5, 84.5), (64, 98.5), (83.5, 84.5), r=3.5, kind="mouth")))
    return d


# a round crown, a left side that tucks in like the plain face, and a right side that slumps into the puddle
MELT = ([(60 + 53 * math.cos(math.radians(a)), 62 + 53 * math.sin(math.radians(a))) for a in range(150, 340, 21)]
        + [(113.6, 61), (115.8, 78), (116, 92), (119, 101.5), (124, 109), (121, 117), (109, 120), (92, 118.5), (74, 120.5), (54, 119), (34, 120.5), (14, 119.5),
           (4.5, 115), (8, 109.5), (19, 107), (25.5, 101)])


@reg("1fae0")
def g_1fae0():
    d = make("1fae0", "Sillymoji melting face: a lineless honey-gold face, still round at the top, that slumps to one side and runs into a flat, uneven puddle, with full glossy eyes, the right one sliding down, and a smile that sags after it at the right end.")
    melt_d = cr_path(MELT, closed=True)
    d.add(d.sphere(clip_d=melt_d))
    # the puddle catches the light along its whole hem; single folds read as a scratch, as dirt or as legs (R17, R22)
    hem = d.lin("hem", 'gradientUnits="userSpaceOnUse" x1="64" y1="100" x2="64" y2="121"', [(0, "#FFE15A", .75), (45, "#FFC93A", .35), (100, "#FFB12F", 0)], True)
    d.add(layer("layer-hem", f'<g clip-path="{d.ref("clip-face")}"><path d="M 0 99 C 26 111 44 113 64 113 C 84 113 102 111 128 99 L 128 128 L 0 128 Z" fill="{hem}" filter="{d.filt("blur-shadow")}" /></g>'))
    l = d.eye(42, 49, 9.0, 12.6, side=-1)
    r = d.eye(85, 59, 8.8, 11.8, side=1)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-mouth", d.ink((40, 79), (60, 96), (93, 90), r=3.5, kind="mouth")))
    return d


@reg("1f609")
def g_1f609():
    d = make("1f609", "Sillymoji winking face on a lineless circular honey-gold sphere with one glossy open plum eye, one upward closed winking arc, and a cheeky sculpted smile.")
    d.add(d.sphere())
    l = d.eye(44, 53, 8.6, 11.6, side=-1).replace("<g>", '<g id="eye-left">', 1)
    r = wink_eye(d, 86, 53)
    d.add(layer("layer-eyes", l, r))
    d.add(layer("layer-mouth", d.ink((43, 81.5), (65, 100), (88, 80.5), r=3.5, kind="mouth")))
    return d


@reg("1f607")
def g_1f607():
    d = make("1f607", "Sillymoji smiling face with halo on a lineless circular honey-gold sphere with gentle upward closed-eye arcs, soft rosy cheek blush, a serene smile, and a glossy golden halo floating above the head.")
    tf = "translate(64 73.2) scale(0.9) translate(-64 -64)"
    d.add(f'  <g id="layer-head" transform="{tf}">')
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(29, 76), d.blush(99, 76)))
    # the 0.9 head scale would take the arcs under the R1 21% floor
    d.add(layer("layer-eyes", *arc_eyes(d, y=54.75, w=24)))
    d.add(layer("layer-mouth", d.ink((46, 80.5), (64, 98), (82, 80.5), r=3.5, kind="mouth")))
    d.add("  </g>")
    gold = d.lin("halo-gold", 'gradientUnits="userSpaceOnUse" x1="40" y1="3" x2="88" y2="22"',
                 [(0, "#FFE98F"), (38, "#FFCF38"), (82, "#F0A52A"), (100, "#E38D1E")])
    # two ellipses, not one stroked ellipse: a 6px stroke on a 5.8px radius pinches the hole into sharp corners
    ring = "M 36 12.4 A 28 8 0 0 1 92 12.4 A 28 8 0 0 1 36 12.4 Z M 42 12.4 A 22 3 0 0 0 86 12.4 A 22 3 0 0 0 42 12.4 Z"
    d.add(layer("layer-halo",
                f'<path d="{ring}" fill="{gold}" />',
                '<path d="M 42.5 9.6 Q 52 6.5 64 6.9" fill="none" stroke="#FFFCE0" stroke-opacity="0.8" stroke-width="1.6" stroke-linecap="round" />'))
    return d


# ============================================================ face-affection
def pucker(d, cx, cy, s=1.0):
    return d.ink_path(kiss_d(cx, cy, s), r=2.9 * s)


@reg("1f970")
def g_1f970():
    d = make("1f970", "Sillymoji smiling face with hearts on a lineless circular honey-gold sphere with upward closed-eye arcs, soft rosy cheek blush and a warm smile, surrounded by three floating red hearts.")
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
    d = make("1f60d", "Sillymoji smiling face with heart-eyes on a lineless circular honey-gold sphere with two plump red hearts for eyes and a wide open grin with tucked teeth and a coral tongue.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{heart_group(d, 40.5, 49, 35, -6)}</g>', f'<g id="eye-right">{heart_group(d, 87.5, 49, 35, 6)}</g>'))
    d.add(layer("layer-mouth", grin(d, sx=0.94, sy=0.9, ty=6)))
    return d


def eye_star(d, cx, cy, ro, ri):
    """Star eye. Orange to red, because gold on the gold face vanished at 16px; matte like 2b50."""
    g = d.rad(d.uid("star-"), f'gradientUnits="userSpaceOnUse" cx="{f(cx - 2)}" cy="{f(cy - 2)}" r="{f(ro * 1.05)}" fx="{f(cx - 5)}" fy="{f(cy - 6)}"',
              [(0, "#FF8C24"), (72, "#E8502A"), (100, "#C9483B")])
    p, stroke = star_path(cx, cy, ro - 2, ri - 0.2), 'stroke-width="4" stroke-linejoin="round"'
    return (f'<path d="{p}" transform="translate(0.8 1.8)" fill="#B84434" fill-opacity="0.3" stroke="#B84434" stroke-opacity="0.3" {stroke} filter="{d.filt("blur-shadow")}" />'
            f'<path d="{p}" fill="{g}" stroke="{g}" {stroke} />')


@reg("1f929")
def g_1f929():
    d = make("1f929", "Sillymoji star-struck face on a lineless circular honey-gold sphere with two big orange-red stars for eyes and a wide open amazed grin with tucked teeth and a coral tongue.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *(f'<g id="eye-{side}">{eye_star(d, x, 49, 21, 9.4)}</g>' for side, x in (("left", 40), ("right", 88)))))
    d.add(layer("layer-mouth", grin(d, sx=0.94, sy=0.9, ty=6)))
    return d


@reg("1f618")
def g_1f618():
    d = make("1f618", "Sillymoji face blowing a kiss on a lineless circular honey-gold sphere with one glossy open eye, one winking upward arc, a small plum kiss mouth puckered into two lobes, a soft blush on one cheek and a red heart floating away in front of the other.")
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 74, 14, 10.5)))
    l = d.eye(42, 53, 8.6, 11.6, side=-1).replace("<g>", '<g id="eye-left">', 1)
    r = wink_eye(d, 82, 53)
    d.add(layer("layer-eyes", l, r))
    d.add(layer("layer-mouth", pucker(d, 59, 86)))
    d.add(layer("layer-heart", heart_group(d, 97, 85, 33, 12)))
    return d


@reg("1f617")
def g_1f617():
    d = make("1f617", "Sillymoji kissing face on a lineless circular honey-gold sphere with glossy plum eyes and a small plum kiss mouth puckered into two lobes.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=52)))
    d.add(layer("layer-mouth", pucker(d, 64, 88)))
    return d


@reg("263a")
def g_263a():
    d = make("263a", "Sillymoji smiling face on a lineless circular honey-gold sphere with softly closed downward eye arcs, warm rosy cheek blush blooms and a broad gentle smile.", layout=Layout(eye=(0, 3), blush=3))
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 75), d.blush(101, 75)))
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42, 54)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86, 54)}</g>'))
    d.add(layer("layer-mouth", d.ink((40.5, 79), (64, 101), (87.5, 79), r=3.6, kind="mouth")))
    return d


def closed_down_eye(d, cx, cy=53, w=22, h=13, r=3.4):
    cx, cy = d.layout.eye_at(cx, cy)
    h2 = h * CLOSED_H
    cy, w, h, r = cy - (h - h2) / 4, w * CLOSED_W + 1, h2, r * CLOSED_R
    return d.ink((cx - w / 2, cy - h / 2), (cx, cy + h / 2 + 2), (cx + w / 2, cy - h / 2), r=r, kind="brow")


@reg("1f61a")
def g_1f61a():
    d = make("1f61a", "Sillymoji kissing face with closed eyes on a lineless circular honey-gold sphere with relaxed downward closed-eye arcs, rosy cheek blush and a small plum kiss mouth puckered into two lobes.", layout=Layout(eye=(0, 5), blush=4))
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 76, 15, 11), d.blush(101, 76, 15, 11)))
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86)}</g>'))
    d.add(layer("layer-mouth", pucker(d, 64, 88)))
    return d


@reg("1f619")
def g_1f619():
    d = make("1f619", "Sillymoji kissing face with smiling eyes on a lineless circular honey-gold sphere with upward smiling eye arcs and a small plum kiss mouth puckered into two lobes.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *arc_eyes(d, y=54.75)))
    d.add(layer("layer-mouth", pucker(d, 64, 88)))
    return d


@reg("1f972")
def g_1f972():
    d = make("1f972", "Sillymoji smiling face with tear on a lineless circular honey-gold sphere with glossy plum eyes under gently raised brows, a soft smile and a single glossy blue tear rolling down one cheek.", layout=worried())
    d.add(d.sphere())
    sa, ca = cheek_stream((39, 64), (32, 70), (30, 90), 1.5, 5.4)
    d.add(layer("layer-tears", liquid(d, [sa], [(ca[0] + 1.6, ca[1] - 1.8, 1.9, 1.15, 40)])))
    d.add(layer("layer-eyes", *eyepair(d, y=57, rx=8.8, ry=11.5, xl=43.5, xr=84.5)))
    d.add(layer("layer-eyebrows",
                d.brow((28.5, 40), (39.5, 37.4), (47, 28.5)),
                d.brow((99.5, 40), (88.5, 37.4), (81, 28.5))))
    d.add(layer("layer-mouth", d.ink((46, 86), (64, 97.5), (82, 86), r=3.5, kind="mouth")))
    return d


# ============================================================ face-tongue
def throat_shade(d, key, shape, tf, unrot, mouth_d, top, lip):
    """Darkens the part of a shape still inside the mouth. The fade reaches zero before the lip at y=lip:
    ending on the lip leaves a hard line that makes the shape look transparent."""
    shade = d.lin(f"throat-{key}", f'gradientUnits="userSpaceOnUse" x1="0" y1="{f(top)}" x2="0" y2="{f(top + (lip - top) * 0.86)}"',
                  [(0, "#5C1D2C", .92), (45, T.THROAT, .5), (100, T.THROAT, 0)], True)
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


def tongue_out(d, mouth_d, root, bend, tip, w, cast=None):
    """One tongue swept along the curve root-bend-tip (spec 14.2), with near-parallel sides, widest where it crosses the lip.
    Everything lies over the lip seam as one shape. Inside the mouth fill, edge line and crease fade in together, so the
    root has no contour and no line starts or ends on the skin.
    `cast` is a closed lip line that drops its shadow on the tongue; that tongue starts at the line and does not fade."""
    N, r = 60, w / 2
    ax = [((1 - t) ** 2 * root[0] + 2 * t * (1 - t) * bend[0] + t * t * tip[0],
           (1 - t) ** 2 * root[1] + 2 * t * (1 - t) * bend[1] + t * t * tip[1]) for t in (k / N for k in range(N + 1))]
    arc = [0.0]
    for p, q in zip(ax, ax[1:]):
        arc.append(arc[-1] + math.dist(p, q))
    total, lips = arc[-1], _flatten(mouth_d)
    lip = arc[max(k for k in range(N + 1) if _inside(ax[k], lips))]
    cap = r * 0.98

    def half(u):
        h = r * (1 - 0.1 * max(0.0, (u - lip) / (total - lip)))
        if u < r * 0.8:
            h *= math.sqrt(max(0.0, 1 - (1 - u / (r * 0.8)) ** 2))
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

    full = [side(u, 1) for u in us] + [side(u, -1) for u in us[1:-1]][::-1]
    body = cr_path(full)
    n = d.uid("tongue-")
    # opaque before the first side reaches the lip seam, or the seam would show through
    solid = 0.0 if cast else max(2.0, min(exit_u(1), exit_u(-1)) - 1.6)
    (rx, ry), (ex, ey) = at(0)[0], at(total)[0]
    along = f'gradientUnits="userSpaceOnUse" x1="{f(rx)}" y1="{f(ry)}" x2="{f(ex)}" y2="{f(ey)}"'
    pc = lambda u: round(100 * u / total, 1)
    light, mid, deep = T.TONGUE
    fade = [] if cast else [(pc(solid * 0.25), "#5C1D2C", 0), (pc(solid * 0.62), "#A83A4A", .62)]
    skin = d.lin(n, along, fade + [(pc(solid), "#E05B62", 1), (pc(lip + (total - lip) * 0.3), mid, 1), (pc(lip + (total - lip) * 0.58), _mix_hex(light, mid, .35), 1),
                                   (100, mid, 1)], True)
    line = d.lin(f"edge-{n}", along, ([(pc(solid * 0.45), TONGUE_EDGE, 0)] if fade else []) + [(pc(solid), TONGUE_EDGE, 1), (100, TONGUE_EDGE, 1)], True)
    mark = d.lin(f"crease-{n}", along, [(pc(solid * 0.6), TONGUE_EDGE, 0), (pc(lip), TONGUE_EDGE, .75), (100, TONGUE_EDGE, .5)], True)
    a, b = lip * 0.6, lip + (total - lip) * 0.56
    crease = taper_line([at(a + (b - a) * k / 10)[0] for k in range(11)], 2.3, 0.4)
    cl = d.clip(d.uid("clip-tongue-"), f'<path d="{body}" />')
    # the shadow leaves out the root, which is not on the skin
    hang = [side(u, 1) for u in us if u > solid] + [side(u, -1) for u in us[:-1] if u > solid][::-1]
    outer = (f'<path d="{cr_path(hang)}" transform="translate(0.8 2)" fill="#9E2F1A" fill-opacity="0.3" filter="{d.filt("blur-shadow")}" />'
             f'<path d="{body}" fill="{skin}" />'
             f'<g clip-path="{cl}"><path d="{body}" fill="none" stroke="{line}" stroke-opacity="0.5" stroke-width="5" filter="{d.filt("blur-ridge")}" />'
             f'<path d="{body}" fill="none" stroke="{line}" stroke-width="2" /></g>'
             f'<path d="{cr_path(crease)}" fill="{mark}" />')
    if cast:
        outer += (f'<g clip-path="{cl}"><path d="{cast}" fill="none" stroke="#6B1A2C" stroke-opacity="0.8" stroke-width="5" '
                  f'filter="{d.filt("blur-soft")}" /></g>')
    return outer


def grin_tongue(d, sx, sy, ty, root, bend, tip, w, teeth=True):
    mouth_d = map_path(MOUTH_D, affine(sx, sy, 0, ty, 64, 71.9))
    outer = tongue_out(d, mouth_d, root, bend, tip, w)
    d.add(layer("layer-mouth", grin(d, sx=sx, sy=sy, ty=ty, tongue=False, teeth=teeth)))
    d.add(layer("layer-tongue", outer))


@reg("1f60b")
def g_1f60b():
    d = make("1f60b", "Sillymoji face savoring food on a lineless circular honey-gold sphere with happy upward closed-eye arcs, a contented closed smile and a coral tongue poking out from under the lip to one side.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *arc_eyes(d, y=52)))
    # closed smile: the tongue starts behind the ink line, and the line is drawn over it and shades it like a lip
    seam = "M 42 78 Q 64 98 86 78"
    outer = tongue_out(d, "M 42 71 Q 64 91 86 71 L 86 78 Q 64 98 42 78 Z", root=(71, 80), bend=(75.6, 93), tip=(79.5, 109),
                       w=19, cast=seam.replace("78", "80"))
    below = d.clip("clip-below-seam", f'<path d="{seam} L 128 78 L 128 128 L 0 128 L 0 78 Z" />')
    d.add(layer("layer-tongue", f'<g clip-path="{below}">{outer}</g>'))
    d.add(layer("layer-mouth", d.ink((42, 78), (64, 98), (86, 78), r=3.6, kind="mouth")))
    return d


@reg("1f61b")
def g_1f61b():
    d = make("1f61b", "Sillymoji face with tongue on a lineless circular honey-gold sphere with glossy plum eyes, a playful open smile and a smooth coral tongue sticking out over the lower lip.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=50)))
    grin_tongue(d, 0.76, 0.68, 1.5, root=(64, 82.5), bend=(64, 96), tip=(64, 113), w=23)
    return d


@reg("1f61c")
def g_1f61c():
    d = make("1f61c", "Sillymoji winking face with tongue on a lineless circular honey-gold sphere with one glossy open eye, one winking closed arc, a mischievous smile and a smooth coral tongue sticking out.")
    d.add(d.sphere())
    l = d.eye(43, 51, 8.6, 11.6, side=-1).replace("<g>", '<g id="eye-left">', 1)
    r = wink_eye(d, 85, 51)
    d.add(layer("layer-eyes", l, r))
    grin_tongue(d, 0.76, 0.68, 1.5, root=(66, 82.5), bend=(68.5, 96), tip=(73, 112), w=22)
    return d


@reg("1f92a")
def g_1f92a():
    d = make("1f92a", "Sillymoji zany face on a lineless circular honey-gold sphere with mismatched clean white eyes with glossy plum irises, one huge looking up and left and one small looking down and right, one brow raised in a high arch and one low and flat, and a crooked open grin with a long coral tongue flopping out.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", d.eye_white("left", 41.5, 56, 17, 18.4, 8.4, look=(-3.6, -4.2)), d.eye_white("right", 86, 45, 11.6, 12.6, 6.4, look=(2, 2.4))))
    d.add(layer("layer-eyebrows", d.brow((33, 33.6), (40, 20.8), (53, 25.6), r=2.35), d.brow((74.5, 30.5), (83.6, 27.6), (92.8, 29.2), r=2.35)))
    # the clip sits outside the tilt, so it stays on the face and only cuts the shadow under the tongue
    d.add(f'  <g id="layer-on-face" clip-path="{d.ref("clip-face")}"><g id="layer-grin" transform="translate(-6.5 2) rotate(-20 64 64)">')
    grin_tongue(d, 0.92, 0.78, 4.5, root=(66, 84), bend=(70, 100), tip=(64.4, 116.4), w=24)
    d.add("  </g></g>")
    return d


@reg("1f61d")
def g_1f61d():
    d = make("1f61d", "Sillymoji squinting face with tongue on a lineless circular honey-gold sphere with squeezed plum chevron eyes, a goofy smile and a big coral tongue sticking out.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *chevrons(d, y=48)))
    grin_tongue(d, 0.88, 0.74, 0.0, root=(64, 82), bend=(64, 96), tip=(64, 113.5), w=27)
    return d


@reg("1f911")
def g_1f911():
    d = make("1f911", "Sillymoji money-mouth face on a lineless circular honey-gold sphere with green dollar signs for eyes and a wide open grin with a green banknote hanging out of the mouth like a tongue, its pale medallion printed with a small dollar sign.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{dollar_sign(d, 42, 50, 0.95)}</g>', f'<g id="eye-right">{dollar_sign(d, 86, 50, 0.95)}</g>'))
    bill = d.lin("bill-body", 'x1="10%" y1="0%" x2="80%" y2="100%"', [(0, "#C8FA75"), (36, "#3BD466"), (78, "#12A67C"), (100, "#0D696B")])
    sh = d.filt("blur-shadow")
    # the note runs up behind the teeth, which are drawn over it, and hangs over the lower lip
    top, bot = 79.0, 117.0
    bd = f"M 48 {f(top)} L 80 {f(top)} L 80 {f(bot - 4)} Q 80 {f(bot)} 76 {f(bot)} L 52 {f(bot)} Q 48 {f(bot)} 48 {f(bot - 4)} Z"
    mouth_d = map_path(MOUTH_D, affine(0.96, 0.86, 0, 3.0, 64, 71.9))
    tf = f"rotate(-5 64 {f(top)})"
    bite = d.clip("clip-bite", '<path d="M 0 81.8 L 38 81.8 Q 64 84.1 90 81.8 L 128 81.8 L 128 128 L 0 128 Z" />')
    d.add(layer("layer-mouth", grin(d, sx=0.96, sy=0.86, ty=3.0, tongue=False)))
    d.add(layer("layer-banknote",
                f'<g clip-path="{bite}"><g clip-path="{d.ref("clip-face")}"><path d="{bd}" transform="translate(1 2) {tf}" fill="#0D696B" fill-opacity="0.3" filter="{sh}" /></g></g>',
                f'<g clip-path="{bite}"><g transform="{tf}"><path d="{bd}" fill="{bill}" />'
                f'<path d="M 51.6 {f(top)} L 51.6 {f(bot - 3.6)} L 76.4 {f(bot - 3.6)} L 76.4 {f(top)}" fill="none" stroke="#E4FFC8" stroke-opacity="0.7" stroke-width="1.6" stroke-linejoin="round" />'
                f'<ellipse cx="64" cy="102" rx="7" ry="7.8" fill="#E4FFC8" fill-opacity="0.85" />'
                f'<path d="M 67 99.7 C 66.4 97.3 61 97.4 61 99.9 C 61 102.4 67 101.6 67 104.1 C 67 106.6 61.6 106.7 61 104.3 M 64 96.5 L 64 107.5" fill="none" stroke="#0D696B" stroke-width="1.5" stroke-linecap="round" />'
                f'{throat_shade(d, "bill", bd, tf, f"rotate(5 64 {f(top)})", mouth_d, top, 102)}</g></g>'))
    return d


# ============================================================ face-hand
def hand_shadow(d, *hs):
    return layer("layer-hand-shadow", *(h.shadow(d.ref("clip-face"), d.filt("blur-shadow")) for h in hs))


def draw_hand(d, h):
    return h.paint(d.rad(d.uid("hand-"), h.light(), hands.SKIN))


@reg("1f917")
def g_1f917():
    d = make("1f917", "Sillymoji smiling face with open hands on a lineless circular honey-gold sphere with happy upward closed-eye arcs and a warm open grin, with two plump pale yellow hands raised open at the lower cheeks as if offering a hug.")
    d.add(d.sphere())
    pair = [(side, hands.flat(Place(64 + s * 37.8, 90.4, s * 14, s < 0, 0.91), 0.91, tips=(22, 26, 25, 19), thumb=(-19, 1), split=3.2)) for side, s in (("left", -1), ("right", 1))]
    d.add(hand_shadow(d, *(h for _, h in pair)))
    d.add(layer("layer-eyes", *arc_eyes(d, y=50)))
    d.add(layer("layer-mouth", grin(d, sx=0.64, sy=0.66, ty=-2.0)))
    d.add(layer("layer-hands", *(f'<g id="hand-{side}">{draw_hand(d, h)}</g>' for side, h in pair)))
    return d


@reg("1f92d")
def g_1f92d():
    d = make("1f92d", "Sillymoji face with hand over mouth on a lineless circular honey-gold sphere with giggling upward closed-eye arcs, soft cheek blush and a plump pale yellow flat hand, fingers together, held over the mouth.")
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(29, 74), d.blush(99, 74)))
    hand = hands.flat(Place(70, 95, -58, True, 1.1), 1.1, thumb=(-16.5, -4))
    d.add(hand_shadow(d, hand))
    d.add(layer("layer-eyes", *arc_eyes(d, y=52)))
    d.add(layer("layer-mouth", d.ink((53, 87.5), (62, 92), (74, 85), r=3.4, kind="mouth")))
    d.add(layer("layer-hand", draw_hand(d, hand)))
    return d


@reg("1fae2")
def g_1fae2():
    d = make("1fae2", "Sillymoji face with open eyes and hand over mouth on a lineless circular honey-gold sphere with oversized wide glossy eyes under high raised brows and a plump pale yellow flat hand, fingers together, pressed over the mouth.", layout=raised(4))
    d.add(d.sphere())
    hand = hands.flat(Place(70, 96, -58, True, 1.06), 1.06, thumb=(-16.5, -4))
    d.add(hand_shadow(d, hand))
    d.add(layer("layer-eyes", *eyepair(d, y=54, rx=13.4, ry=15.0, xl=42, xr=86)))
    d.add(layer("layer-eyebrows", d.brow((26, 32), (39, 20), (55, 28)), d.brow((73, 28), (89, 20), (102, 32))))
    d.add(layer("layer-hand", draw_hand(d, hand)))
    return d


@reg("1fae3")
def g_1fae3():
    d = make("1fae3", "Sillymoji face with peeking eye on a lineless circular honey-gold sphere with raised brows, one free glossy eye and a small smile, half hidden by a plump pale yellow hand over the left side of the face; the other eye peeks through the narrow gap between its fingers.", layout=raised(8, brow_right=(1.5, 4)))
    d.add(d.sphere())
    hand = hands.flat(Place(37, 82, 6, False, 1.14), 1.14, tips=(29, 35, 34, 26), thumb=(-18, 3), split=6.2, splay=0.75)
    d.add(hand_shadow(d, hand))
    d.add(layer("layer-eyes", f'<g id="eye-peek">{d.eye(42.5, 53.5, 8.6, 11.6, side=-1)}</g>', f'<g id="eye-right">{d.eye(86, 54, 8.8, 11.8, side=1)}</g>'))
    d.add(layer("layer-eyebrows", d.brow((30, 25.5), (43, 18), (56, 24)), d.brow((72, 33), (87, 22), (101, 33))))
    # centred on the face; the hand covers its left end
    d.add(layer("layer-mouth", d.ink((50, 89), (64, 96.5), (78, 89), r=3.5, kind="mouth")))
    d.add(layer("layer-hand", draw_hand(d, hand)))
    return d


@reg("1f92b")
def g_1f92b():
    d = make("1f92b", "Sillymoji shushing face on a lineless circular honey-gold sphere with wide glossy eyes under raised brows and a plump pale yellow hand with a single index finger pressed to the lips.", layout=raised(1.5))
    d.add(d.sphere())
    # the finger fills one column of pixels at 16px, between the two halves of the mouth
    hand = hands.point_fist(Place(75.4, 95.4, 0, False, 1.0), 1.0)
    d.add(hand_shadow(d, hand))
    d.add(layer("layer-eyes", *eyepair(d, y=49, rx=9.2, ry=12.2)))
    d.add(layer("layer-eyebrows", d.brow((28, 32), (42, 21), (56, 29)), d.brow((72, 29), (86, 21), (100, 32))))
    d.add(layer("layer-mouth", d.ink((49, 85), (64, 82.5), (79, 85), r=3.3, kind="mouth")))
    d.add(layer("layer-hand", draw_hand(d, hand)))
    return d


@reg("1f914")
def g_1f914():
    d = make("1f914", "Sillymoji thinking face on a lineless circular honey-gold sphere with glossy plum eyes under one raised and one lowered brow, a small skeptical mouth and a plump pale yellow hand holding the chin, thumb up the cheek and straight index finger along the chin.",
             layout=Layout(brow_w=5.6, brow_len=0.88, brow=(1.5, 0.5)))
    d.add(d.sphere())
    hand = hands.chin_hand(Place(44.8, 103.2, 0, False, 0.94), 0.94)
    d.add(hand_shadow(d, hand))
    d.add(layer("layer-eyes", *eyepair(d, y=52)))
    d.add(layer("layer-eyebrows", d.brow((27, 36), (40, 23), (55, 31)), d.brow((73, 37), (86, 33), (99, 37.5))))
    d.add(layer("layer-mouth", d.ink((46, 84), (60, 80.5), (76, 84), r=3.4, kind="mouth")))
    d.add(layer("layer-hand", draw_hand(d, hand)))
    return d


@reg("1fae1")
def g_1fae1():
    d = make("1fae1", "Sillymoji saluting face on a lineless circular honey-gold sphere with glossy plum eyes, a respectful small smile and a plump pale yellow flat right hand raised in a salute, its fingertips at the brow.")
    d.add(d.sphere())
    hand = hands.flat(Place(33.6, 31, 61, True, 0.85), 0.85, thumb=(-14, 8.5))
    d.add(hand_shadow(d, hand))
    d.add(layer("layer-eyes", *eyepair(d, y=58, rx=8.5, ry=11.4)))
    d.add(layer("layer-mouth", d.ink((50, 87), (64, 94.5), (78, 87), r=3.5, kind="mouth")))
    # a salute is given with the right hand, so it comes in from the left of the picture
    d.add(layer("layer-hand", draw_hand(d, hand)))
    return d


@reg("1f971")
def g_1f971():
    d = make("1f971", "Sillymoji yawning face on a lineless circular honey-gold sphere with relaxed downward-arched closed eyes, a wide open yawning mouth and a plump pale yellow hand laid over its lower half, the fingertips on the far cheek.")
    d.add(d.sphere())
    hand = hands.flat(Place(69.5, 96, -68, True, 1.08), 1.08, thumb=(-16.5, -4))
    d.add(hand_shadow(d, hand))
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 43, 44)}</g>', f'<g id="eye-right">{closed_down_eye(d, 85, 44)}</g>'))
    mouth = "M 62 60 C 49 60 44 70.5 44 81 C 44 94 51.6 102 62 102 C 72.4 102 80 94 80 81 C 80 70.5 75 60 62 60 Z"
    d.add(layer("layer-mouth", d.open_mouth(mouth)))
    # the fingers reach past the mouth on to the cheek: fingertips that stop inside the opening look eaten
    d.add(layer("layer-hand", draw_hand(d, hand)))
    return d


# ============================================================ face-neutral-skeptical
def flat_mouth(d, x0=50, x1=78, y=88, r=3.5, tilt=0.0):
    return d.line((x0, y), (x1, y + tilt), r=r, kind="mouth")


@reg("1f910")
def g_1f910():
    d = make("1f910", "Sillymoji zipper-mouth face on a lineless circular honey-gold sphere with glossy plum eyes and a brushed silver zipper sealing a dark plum mouth line, with interlocking teeth, a metallic slider riding on the track, and a hinged rounded pull tab.")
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
                f'<g clip-path="{d.ref("clip-face")}"><path d="{pull_d}" transform="translate(0.9 1.8)" fill="{d.ramp["mouth_shadow"]}" fill-opacity="0.24" filter="{sh}" /></g>',
                f'<path d="{pull_d}" fill="{pull_g}" />',
                '<circle cx="84.6" cy="88.6" r="2.0" fill="#FFFFFF" fill-opacity="0.85" />',
                '<ellipse cx="90.6" cy="105.6" rx="2.3" ry="3.4" transform="rotate(-24 90.6 105.6)" fill="#5C678F" fill-opacity="0.8" />',
                '<path d="M 85.4 92.2 L 90.8 101.0" fill="none" stroke="#FFFFFF" stroke-opacity="0.65" stroke-width="1.3" stroke-linecap="round" />'))
    return d


@reg("1f928")
def g_1f928():
    d = make("1f928", "Sillymoji face with raised eyebrow on a lineless circular honey-gold sphere with glossy plum eyes, one brow arched high in suspicion, one brow held low, and a flat skeptical mouth.", layout=raised(0, brow_right=(1.5, 3.5)))
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=57)))
    d.add(layer("layer-eyebrows", d.brow((28, 40), (42, 34), (57, 40)), d.brow((70, 33), (86, 14), (101, 31))))
    d.add(layer("layer-mouth", flat_mouth(d, 50, 78, 91, tilt=-3)))
    return d


@reg("1f610")
def g_1f610():
    d = make("1f610", "Sillymoji neutral face on a lineless circular honey-gold sphere with glossy plum eyes and a calm flat sculpted mouth.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=53)))
    d.add(layer("layer-mouth", flat_mouth(d, 46, 82, 84)))
    return d


@reg("1f611")
def g_1f611():
    d = make("1f611", "Sillymoji expressionless face on a lineless circular honey-gold sphere with flat closed plum eyelid bars and a flat unimpressed mouth.")
    d.add(d.sphere())
    # lids and mouth each fill whole pixel rows at 16px (48-56 and 80-88); anywhere else they smear over two
    d.add(layer("layer-eyes", f'<g id="eye-left">{d.line((32.5, 52), (55.5, 52), r=3.5)}</g>', f'<g id="eye-right">{d.line((72.5, 52), (95.5, 52), r=3.5)}</g>'))
    d.add(layer("layer-mouth", flat_mouth(d, 46, 82, 84)))
    return d


@reg("1f636")
def g_1f636():
    d = make("1f636", "Sillymoji face without mouth on a lineless circular honey-gold sphere with two wide glossy plum eyes and a smooth blank lower face.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=62, rx=9.2, ry=12.4)))
    return d


@reg("1fae5")
def g_1fae5():
    d = make("1fae5", "Sillymoji dotted line face: a face that is barely there, with nothing inside an outline of fifteen short amber dashes but two russet eyes and a short flat mouth.")
    dash = d.lin("dash-gold", 'gradientUnits="userSpaceOnUse" x1="24" y1="14" x2="104" y2="114"', [(0, "#FFC02E"), (55, "#FFA02C"), (100, "#EE742C")])
    n, ring = 15, 52
    on = lambda a: pt((64 + ring * math.cos(a), 64 + ring * math.sin(a)))
    mids = [2 * math.pi * i / n - math.pi / 2 for i in range(n)]
    dashes = " ".join(f"M {on(a - 0.084)} A {ring} {ring} 0 0 1 {on(a + 0.084)}" for a in mids)
    d.add(layer("layer-outline", f'<path d="{dashes}" fill="none" stroke="{dash}" stroke-width="7.4" stroke-linecap="round" />'))
    # there is no skin behind the features, so they need a colour that reads on white and on dark; plum vanishes on dark
    ink = "#CC681E"
    d.add(layer("layer-features",
                *(f'<g id="eye-{side}"><ellipse cx="{x}" cy="52" rx="8.6" ry="11.6" fill="{ink}" /><ellipse cx="{f(x - 2.9)}" cy="47" rx="2.9" ry="3.7" transform="rotate(-20 {f(x - 2.9)} 47)" fill="#FFF4EA" /></g>' for side, x in (("left", 44), ("right", 84))),
                f'<path d="M 53 84 L 75 84" stroke="{ink}" stroke-width="6.4" stroke-linecap="round" />'))
    return d


def neutral_billow_fold(a, b, side, sweep, w):
    (ax, ay, ar), (bx, by, br) = a, b
    D = math.hypot(bx - ax, by - ay)
    base = math.atan2(by - ay, bx - ax)
    half = math.acos((ar * ar + D * D - br * br) / (2 * ar * D))
    # y grows downward, so the upper notch is the one with the smaller sine
    t0, k = min(((base + s * half, -s) for s in (-1, 1)), key=lambda t: side * math.sin(t[0]))
    # the 1.1 root matches the cloud hem, so the hem runs on into the fold
    outer, inner = [], []
    for i in range(13):
        u = i / 12
        t = t0 + k * math.radians(sweep) * u
        h = 1.1 * (1 - u) + w * math.sin(math.pi * u ** 0.7)
        outer.append((ax + (ar + h) * math.cos(t), ay + (ar + h) * math.sin(t)))
        inner.append((ax + ar * math.cos(t), ay + ar * math.sin(t)))
    return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in outer + inner[::-1]) + " Z"


@reg("1f636-200d-1f32b")
def g_cloud_face():
    d = make("1f636-200d-1f32b", "Sillymoji face in clouds on a lineless circular honey-gold sphere with glossy plum eyes above an opaque pearl-white fog bank that hides the mouth and drifts across the face from high on the left to low on the right, past the outline on both sides, with soft billow folds, and one flat wisp of cloud crossing the forehead from the right.")
    d.P = "s1f636-200d-1f32b"
    d.add(d.sphere())
    # no lid strokes: under white cloud they read as an old man's eyebrows
    l = d.eye(44, 48, 8.8, 11.8, side=-1)
    r = d.eye(84, 54, 8.8, 11.8, side=1)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    face = d.ref("clip-face")
    sh = d.filt("blur-shadow")

    def cloud_bank(tag, puffs, folds):
        x0, x1 = min(x - r for x, y, r in puffs), max(x + r for x, y, r in puffs)
        y0, y1 = min(y - r for x, y, r in puffs), max(y + r for x, y, r in puffs)
        circles = "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" />' for x, y, r in puffs)
        hem = "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r + 1.1)}" />' for x, y, r in puffs)
        body = d.lin(f"cl-{tag}", f'gradientUnits="userSpaceOnUse" x1="60" y1="{f(y0)}" x2="66" y2="{f(y1)}"',
                     [(0, "#FFFFFF"), (42, "#F4F5FD"), (74, "#DCE1F4"), (100, "#B3BDE0")])
        # one hem circle set under one body set gives a single outer contour with no inner outlines
        return (f'<g clip-path="{face}"><g fill="#C46A1E" fill-opacity="0.3" filter="{sh}" transform="translate(0.8 2.6)">{circles}</g></g>'
                f'<g fill="#B5BEE1">{hem}</g><g fill="{body}">{circles}</g>'
                f'<path d="{" ".join(neutral_billow_fold(puffs[i], puffs[j], *a) for i, j, *a in folds)}" fill="#B5BEE1" />')

    d.add(layer("layer-clouds",
                # one slanting bank and one wisp: a cloud on each temple and a level bank below read as white hair and a full beard
                cloud_bank("low", [(16, 74, 11), (31, 69, 13), (49, 77, 13.5), (66, 85, 13), (84, 91, 13), (101, 96, 11.5), (112, 101, 9.5),
                                   (18, 90, 12), (36, 92, 15), (56, 99, 14), (76, 105, 12.5), (95, 108, 10.5), (27, 103, 9)],
                           [(0, 1, 1, 46, 1.1), (2, 1, 1, 50, 1.1), (5, 4, 1, 46, 1.1)]),
                cloud_bank("wisp", [(76, 25, 8.5), (89, 21, 10), (103, 25, 10), (114, 30, 8), (66, 29, 6), (91, 29, 8), (106, 32, 7)], [(1, 2, 1, 50, 0.8)])))
    return d


@reg("1f60f")
def g_1f60f():
    d = make("1f60f", "Sillymoji smirking face on a lineless circular honey-gold sphere with heavy-lidded glossy plum eyes and a lopsided sculpted smirk.", layout=raised(0.5))
    d.add(d.sphere())
    l = d.eye_lidded(44, 55, 8.8, 11.8, 52, 50.5, side=-1, lid=False)
    r = d.eye_lidded(84, 55, 8.8, 11.8, 50.5, 52, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.brow((27, 35), (41, 32), (57, 37.5)), d.brow((72, 35), (86, 25.5), (100, 33))))
    d.add(layer("layer-mouth", d.ink((45, 91), (68, 97), (89, 80), r=3.5, kind="mouth")))
    return d


@reg("1f612")
def g_1f612():
    d = make("1f612", "Sillymoji unamused face on a lineless circular honey-gold sphere with flat-lidded glossy plum eyes, flat brows pressed low and a small downturned mouth.", layout=raised(2))
    d.add(d.sphere())
    l = d.eye_lidded(44, 58, 8.8, 11.8, 54.5, 54.5, side=-1, lid=False)
    r = d.eye_lidded(84, 58, 8.8, 11.8, 54.5, 54.5, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.brow((27, 38), (40, 35.5), (56, 41)), d.brow((72, 41), (88, 35.5), (101, 38))))
    d.add(layer("layer-mouth", d.ink((48, 96), (62, 86), (80, 94), r=3.5, kind="mouth")))
    return d


@reg("1f644")
def g_1f644():
    d = make("1f644", "Sillymoji face with rolling eyes on a lineless circular honey-gold sphere with round white eyes whose small glossy plum irises roll up under the rim and a little to one side, level raised brows, and a short crooked mouth with one corner pressed down.")
    d.add(d.sphere())
    # 40px apart, so both irises fall on the pixels of a 16px render in the same way
    d.add(layer("layer-eyes", *(d.eye_white(side, x, 55, 14, 15.5, 6.2, look=(2.2, -7.1)) for side, x in (("left", 44), ("right", 84)))))
    d.add(layer("layer-eyebrows", d.ink((32.6, 31.2), (43.5, 26.6), (55.5, 29.8), r=2.35), d.ink((72.5, 29.8), (84.5, 26.6), (95.4, 31.2), r=2.35)))
    d.add(layer("layer-mouth", d.ink((51.5, 94), (61, 88.5), (77.5, 90), r=3.2, kind="mouth")))
    return d


@reg("1f631")
def g_1f631():
    d = make("1f631", "Sillymoji face screaming in fear on a lineless circular honey-gold sphere with wide-open white eyes with tiny plum irises, high brows with raised inner ends, a long open screaming mouth, and two pale yellow hands that cup the cheeks and wrap round the sides of the face, fingertips at the temples.")
    d.add(d.sphere())
    pair = [(side, hands.cheek_hand(Place(64, 0, 0, side == "left"), 1.0)) for side in ("left", "right")]
    d.add(hand_shadow(d, *(h for _, h in pair)))
    d.add(layer("layer-eyes", d.eye_white("left", 45, 48.6, 12.8, 15.2, 5.2), d.eye_white("right", 83, 48.6, 12.8, 15.2, 5.2)))
    d.add(layer("layer-eyebrows", d.ink((32, 32.5), (43.5, 30), (52, 22), r=2.35), d.ink((76, 22), (84.5, 30), (96, 32.5), r=2.35)))
    mouth = "M 64 70 C 71.5 70 76 78 76 90 C 76 101.5 71 109 64 109 C 57 109 52 101.5 52 90 C 52 78 56.5 70 64 70 Z"
    d.add(layer("layer-mouth", d.open_mouth(mouth, tongue=(64, 106.5, 9.5, 7.5))))
    d.add(layer("layer-hands", *(f'<g id="hand-{side}">{draw_hand(d, h)}</g>' for side, h in pair)))
    return d


@reg("1f62c")
def g_1f62c():
    d = make("1f62c", "Sillymoji grimacing face on a lineless circular honey-gold sphere with wide glossy plum eyes under tense worried brows and a rectangular clenched grimace of upper and lower teeth.", layout=raised(0.5))
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=51, rx=9.2, ry=12.4)))
    d.add(layer("layer-eyebrows", d.brow((27, 35), (39, 29), (53, 29)), d.brow((75, 29), (89, 29), (101, 35))))
    mouth = "M 41 74 L 87 74 Q 99 74 99 85 Q 99 96 87 96 L 41 96 Q 29 96 29 85 Q 29 74 41 74 Z"
    ticks = [(x, y0, y1) for x in (44, 53.5, 64, 74.5, 84) for y0, y1 in ((78.0, 82.0), (88.0, 92.0))]
    teeth, extra = clenched_teeth(d, mouth, "M 30 85 L 98 85", ticks=ticks)
    d.add(layer("layer-mouth", d.open_mouth(mouth, teeth=teeth, extra=extra)))
    return d


@reg("1f62e-200d-1f4a8")
def g_exhale():
    d = make("1f62e-200d-1f4a8", "Sillymoji face exhaling on a lineless circular honey-gold sphere with relieved closed eyes, a small rounded blowing mouth and a billowing puff of white breath that leaves the lips and drifts out to the side.")
    d.P = "s1f62e-200d-1f4a8"
    d.add(d.sphere())
    # no brows: closed down-arcs under brows read as two stacked bars per eye (spec 5.2 "one dark bar per eye")
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 41, 57)}</g>', f'<g id="eye-right">{closed_down_eye(d, 85, 57)}</g>'))
    d.add(layer("layer-mouth", d.ink((59, 89.6), (61, 89.6), (63, 89.6), r=5.8, kind="mouth")))
    puffs = [(93, 85.5, 7.5), (92.5, 95.5, 7.5), (103.5, 85, 8.5), (103, 97.5, 8.5), (111.5, 91.5, 7.6)]
    folds = " ".join(neutral_billow_fold(puffs[i], puffs[j], side, sweep, 0.7) for i, j, side, sweep in ((0, 2, 1, 60), (3, 4, -1, 60)))
    # the breath leaves the lips as one thin stream that widens into the cloud
    jet = "M 68.6 87.8 C 76 86.4 83 83 92 78.4 L 92 102.6 C 83 98 76 93.4 68.6 91.6 A 1.9 1.9 0 0 1 68.6 87.8 Z"
    d.add(layer("layer-wind", cloud_puffs(d, puffs, d.ref("clip-face"), jet),
                f'<path d="{folds}" fill="#C5CCE6" />'))
    return d


def long_nose(d, p0, p1, r0, r1):
    """Straight nose from the round root p0 to the round tip p1. One edge line runs round it and thins to nothing on the
    root, which stays open towards the face: the root is skin, so its fill and shadow fade in there."""
    L, base = math.dist(p0, p1), math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    a = math.acos((r0 - r1) / L)  # the sides are the common tangents of both circles
    on = lambda c, r, t: (c[0] + r * math.cos(t), c[1] + r * math.sin(t))
    root = [on(p0, r0, base + math.pi + (math.pi - a) * (k / 14)) for k in range(-14, 15)]
    tip = [on(p1, r1, base - a + 2 * a * k / 14) for k in range(15)]
    line = root[17:] + tip + root[:12]
    arc = [0.0]
    for p, q in zip(line, line[1:]):
        arc.append(arc[-1] + math.dist(p, q))
    outer, inner = [], []
    for i, p in enumerate(line):
        u, v = line[max(0, i - 1)], line[min(len(line) - 1, i + 1)]
        t = unit((v[0] - u[0], v[1] - u[1]))
        h = 1.1 * min(1.0, arc[i] / 12, (arc[-1] - arc[i]) / 12)
        outer.append((p[0] + t[1] * h, p[1] - t[0] * h))
        inner.append((p[0] - t[1] * h * 0.3, p[1] + t[0] * h * 0.3))  # laps the fill, or skin shows through as a hairline
    nose = poly_d(root + tip, close=True)
    m, n, w = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), (-math.sin(base), math.cos(base)), (r0 + r1) / 2 + 1
    # skin at the root, orange to the tip: yellow all along, the nose was invisible on the face at 16px
    body = d.lin("nose-body", f'gradientUnits="userSpaceOnUse" x1="{f(p0[0] - r0)}" y1="{f(p0[1])}" x2="{f(p1[0] + r1)}" y2="{f(p1[1])}"',
                 [(0, "#FFC433"), (18, "#FF9F2E"), (40, "#FF8C24"), (74, "#F9792A"), (100, "#EE6A2C")])
    under = d.lin("nose-under", f'gradientUnits="userSpaceOnUse" x1="{f(m[0] - n[0] * w)}" y1="{f(m[1] - n[1] * w)}" x2="{f(m[0] + n[0] * w)}" y2="{f(m[1] + n[1] * w)}"',
                  [(0, "#FFB02F", .34), (40, "#FFB02F", 0), (60, "#9C1143", 0), (100, "#9C1143", .3)], True)
    edge = d.lin("nose-edge", f'gradientUnits="userSpaceOnUse" x1="{f(p0[0])}" y1="0" x2="{f(p1[0])}" y2="0"', [(0, hands.EDGE), (40, "#A64E29"), (100, "#7A2E26")])
    masks = []
    for name, x0, x1 in (("nose-fade", p0[0] - r0, p0[0] + 3), ("shadow-fade", p0[0] - 3, p0[0] + 12)):
        g = d.lin(name, f'gradientUnits="userSpaceOnUse" x1="{f(x0)}" y1="0" x2="{f(x1)}" y2="0"', [(0, "#FFFFFF", 0), (100, "#FFFFFF", 1)], True)
        # wider than the canvas: the head around the nose is scaled down
        masks.append(d.define(f"mask-{name}", f'    <mask id="{d.id(f"mask-{name}")}" maskUnits="userSpaceOnUse" x="0" y="0" width="140" height="128"><rect width="140" height="128" fill="{g}" /></mask>'))
    return layer("layer-nose",
                 f'<g clip-path="{d.ref("clip-face")}"><g mask="{masks[1]}"><path d="{nose}" transform="translate(1 2.6)" fill="#B8561C" fill-opacity="0.44" filter="{d.filt("blur-shadow")}" /></g></g>',
                 f'<g mask="{masks[0]}"><path d="{nose}" fill="{body}" /><path d="{nose}" fill="{under}" /></g>',
                 f'<path d="{poly_d(outer + inner[::-1], close=True)}" fill="{edge}" />')


@reg("1f925")
def g_1f925():
    d = make("1f925", "Sillymoji lying face on a lineless circular honey-gold sphere with sly half-lidded glossy plum eyes, one cocked brow, a sheepish smirk and a long nose that grows from the middle of the face, turns deep orange towards its round tip and reaches far past the edge.",
             layout=Layout(brow_w=5.6, brow_len=0.88))
    # a little smaller and to the left: the nose has to leave the face clearly, or it looks like a near miss
    d.add('  <g id="layer-head" transform="translate(-3 6.4) scale(0.9)">')
    d.add(d.sphere())
    l = d.eye_lidded(41, 49, 8.8, 11.8, 46, 44.5, side=-1, lid=False)
    r = d.eye_lidded(84, 49, 8.8, 11.8, 44.5, 46, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.brow((27.5, 35.5), (40, 31.5), (54, 34.5)), d.brow((69, 28.5), (83, 20), (97, 28.5))))
    d.add(layer("layer-mouth", d.ink((40, 95), (55, 101), (70, 94), r=3.5, kind="mouth")))
    d.add(long_nose(d, (59, 74.2), (134.6, 76), 9.2, 4.4))
    d.add("  </g>")
    return d


@reg("1fae8")
def g_1fae8():
    d = make("1fae8", "Sillymoji shaking face on a lineless circular honey-gold sphere vibrating sideways, with two faded echo spheres to each side, wide glossy plum eyes and a trembling wavy mouth.")
    for off, op in ((-12, 0.16), (12, 0.16), (-6.5, 0.34), (6.5, 0.34)):
        pass
    d.add('  <g id="layer-shake-echo" transform="translate(64 64) scale(0.84) translate(-64 -64)">')
    base = d.rad("face-base", 'gradientUnits="userSpaceOnUse" cx="58" cy="46" r="76" fx="46" fy="24"', matte(d.ramp["base"]))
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
    d = make("1f642-200d-2194", "Sillymoji head shaking horizontally: a slightly smiling lineless honey-gold face with glossy plum eyes and a calm smile, flanked by pairs of curved rose motion arcs on the left and right.")
    d.P = "s1f642-200d-2194"
    arcs = head_motion(d, "h", lambda: _shake_face(d))
    d.add(arcs)
    return d


@reg("1f642-200d-2195")
def g_shake_v():
    d = make("1f642-200d-2195", "Sillymoji head shaking vertically: a slightly smiling lineless honey-gold face with glossy plum eyes and a calm smile, with pairs of curved rose motion arcs above and below.")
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
    d = make("1f60c", "Sillymoji relieved face on a lineless circular honey-gold sphere with calm downward closed-eye arcs, soft rosy cheek blush and a gentle content smile.", layout=Layout(eye=(0, 5), blush=4))
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 77, 15, 11), d.blush(101, 77, 15, 11)))
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42, 54)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86, 54)}</g>'))
    d.add(layer("layer-mouth", d.ink((48, 85), (64, 95), (80, 85), r=3.5, kind="mouth")))
    return d


@reg("1f614")
def g_1f614():
    d = make("1f614", "Sillymoji pensive face on a lineless circular honey-gold sphere with lowered glossy plum eyes under heavy lids that sag in the middle, soft, slightly sad brows and a small, nearly flat mouth.", layout=Layout(brow_w=5.6))
    d.add(d.sphere())
    eyes = []
    # the lid hangs into the eye and the light sits low: open lenses with two lights look at the viewer and seem worried (1f613)
    for name, x, ya, yb in (("left", 44, 58.5, 57.5), ("right", 84, 57.5, 58.5)):
        _, (xl, xr) = d.lid_lens(x, 61, 8.8, 11.6, ya, yb)
        lens = f"M {pt((xl, ya))} Q {pt(((xl + xr) / 2, 62.8))} {pt((xr, yb))} A 8.8 11.6 0 1 1 {pt((xl, ya))} Z"
        light = f'<ellipse cx="{x - 3}" cy="64.3" rx="2.1" ry="2.4" transform="rotate(-20 {x - 3} 64.3)" fill="{d.catchlight()}" />'
        eyes.append(f'<g id="eye-{name}">{d.eye(x, 61, 8.8, 11.6, lens_d=lens, catch=False)}{light}</g>')
    d.add(layer("layer-eyes", *eyes))
    d.add(layer("layer-eyebrows", d.brow((31, 43.5), (41, 42), (51.5, 38)), d.brow((76.5, 38), (87, 42), (97, 43.5))))
    d.add(layer("layer-mouth", d.ink((54, 93.2), (64, 90.6), (74, 93.2), r=3.4, kind="mouth")))
    return d


@reg("1f62a")
def g_1f62a():
    d = make("1f62a", "Sillymoji sleepy face on a lineless circular honey-gold sphere with drooping downward closed-eye arcs, a small down-turned mouth and a glossy blue snot bubble swelling out of one of two small nostrils.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42, 55)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86, 55)}</g>'))
    d.add(layer("layer-mouth", d.ink((49.5, 98.5), (60.5, 90.5), (71.5, 98), r=3.5, kind="mouth")))
    d.add(layer("layer-bubble", bubble(d, 82.5, 80, 10.5, root=(68.6, 70))))
    d.add('  <g id="layer-nostrils" fill="#8A3A24"><ellipse cx="59.6" cy="70.6" rx="2.6" ry="2" transform="rotate(-18 59.6 70.6)" /><ellipse cx="68.4" cy="70.6" rx="2.6" ry="2" transform="rotate(18 68.4 70.6)" /></g>')
    return d


@reg("1f924")
def g_1f924():
    d = make("1f924", "Sillymoji drooling face on a lineless circular honey-gold sphere with blissful downward closed-eye arcs, a happy open smile, and a pool of drool along the lower lip that spills over and strings down the chin.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 43, 56)}</g>', f'<g id="eye-right">{closed_down_eye(d, 85, 56)}</g>'))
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
                f'<path d="{mouth_d}" fill="none" stroke="#3F1824" stroke-width="2.6" /></g>',
                f'<path d="{stream}" fill="{water}" />',
                f'<ellipse cx="{f(bead[0] - 1.9)}" cy="{f(bead[1] - 1.9)}" rx="1.3" ry="2.1" transform="rotate(20 {f(bead[0] - 1.9)} {f(bead[1] - 1.9)})" fill="#FFFFFF" fill-opacity="0.9" />'))
    return d


def zed(d, cx, cy, s, shadow_clip):
    g = d.lin(d.uid("zed-"), f'gradientUnits="userSpaceOnUse" x1="{f(cx - s)}" y1="{f(cy - s)}" x2="{f(cx + s)}" y2="{f(cy + s)}"',
              [(0, "#8CE6FF"), (45, "#2EA6FF"), (100, "#2B62F0")])
    sh = d.filt("blur-shadow")
    pts = [(cx - s * 0.5, cy - s * 0.46), (cx + s * 0.5, cy - s * 0.46), (cx - s * 0.5, cy + s * 0.46), (cx + s * 0.5, cy + s * 0.46)]
    dd = poly_d(pts)
    w = max(3.2, s * 0.3)
    return (f'<g clip-path="{shadow_clip}"><path d="{dd}" transform="translate(0.8 1.6)" fill="none" stroke="#1E4B9E" stroke-opacity="0.24" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" filter="{sh}" /></g>'
            f'<path d="{dd}" fill="none" stroke="{g}" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" />')


@reg("1f634")
def g_1f634():
    d = make("1f634", "Sillymoji sleeping face on a lineless circular honey-gold sphere with peaceful downward closed-eye arcs, a tiny open mouth and blue letter Zs drifting up from the head.")
    d.add('  <g id="layer-head" transform="translate(61 68) scale(0.94) translate(-64 -64)">')
    d.add(d.sphere())
    d.add(layer("layer-eyes", f'<g id="eye-left">{closed_down_eye(d, 42, 56, r=3.8)}</g>', f'<g id="eye-right">{closed_down_eye(d, 86, 56, r=3.8)}</g>'))
    d.add(layer("layer-mouth", d.ink((61, 91), (64, 91), (67, 91), r=5.8, kind="mouth")))
    d.add("  </g>")
    on = d.clip("clip-face-zzz", '<circle cx="61" cy="68" r="52.6" />')
    d.add(layer("layer-zzz", zed(d, 77.5, 41.5, 7.6, on), zed(d, 90, 29, 10.4, on), zed(d, 109.5, 15.5, 15.5, on)))
    return d


@reg("1fae9")
def g_1fae9():
    d = make("1fae9", "Sillymoji face with bags under eyes on a lineless circular honey-gold sphere with heavy-lidded glossy plum eyes under low, slightly drooping brows, soft mauve puffy bags beneath them and a flat tired mouth.", layout=worried())
    d.add(d.sphere())
    fine = d.filt("blur-fine")
    bag = lambda cx: (f'<path d="M {f(cx - 11.5)} 69.5 Q {f(cx)} 82 {f(cx + 11.5)} 69.5 Q {f(cx)} 75.4 {f(cx - 11.5)} 69.5 Z" fill="#B8467F" fill-opacity="0.46" filter="{fine}" />')
    d.add(layer("layer-bags", bag(44), bag(84)))
    l = d.eye_lidded(44, 56, 8.8, 11.6, 54, 54, side=-1, lid=False)
    r = d.eye_lidded(84, 56, 8.8, 11.6, 54, 54, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.brow((28, 43), (40, 41), (51, 36.5)), d.brow((100, 43), (88, 41), (77, 36.5))))
    d.add(layer("layer-mouth", d.ink((49, 95), (64, 90), (79, 95), r=3.5, kind="mouth")))
    return d


# ============================================================ face-unwell
@reg("1f637")
def g_1f637():
    d = make("1f637", "Sillymoji face with medical mask on a lineless circular honey-gold sphere with worried glossy plum eyes and a pleated sky-blue surgical mask that wraps around the lower face to the head edge, with elastic ear straps that hook around behind the head, off the face.", layout=worried(3, eye=(0, -1.5)))
    fine = d.filt("blur-fine")
    sh = d.filt("blur-shadow")
    loop = d.lin("mask-loop", 'x1="0%" y1="0%" x2="100%" y2="100%"', [(0, "#BFEFFF"), (100, "#4FB8FF")])
    d.add('  <g id="layer-head" transform="translate(64 64) scale(0.92) translate(-64 -64)">')
    # elastic straps: drawn BEHIND the head so only the part outside the silhouette shows; they hook out and around, never over the face
    def strap(sx):
        m = (lambda x: x) if sx < 0 else (lambda x: 128 - x)
        pth = f"M {f(m(26))} 85 C {f(m(-6))} 90 {f(m(-8))} 54 {f(m(24))} 55"
        return f'<path d="{pth}" fill="none" stroke="{loop}" stroke-width="4" stroke-linecap="round" />'
    d.add(layer("layer-mask-straps", strap(-1), strap(1)))
    # the head steps in under the mask, so no yellow shows along the outline they share (spec 12.10)
    head = ("M 8.9 74 A 56 56 0 1 1 119.1 74 L 117.58 74 A 54.5 54.5 0 0 1 94.51 109.16 L 95.35 110.4 "
            "A 56 56 0 0 1 32.65 110.4 L 33.49 109.16 A 54.5 54.5 0 0 1 10.42 74 Z")
    d.add(d.sphere(clip_d=head))
    d.add(layer("layer-eyes", *eyepair(d, y=50)))
    d.add(layer("layer-eyebrows", d.brow((29, 37), (40, 34), (54, 25)), d.brow((74, 25), (88, 34), (99, 37))))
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
    d = make("1f912", "Sillymoji face with thermometer on a lineless circular honey-gold sphere with sick half-lidded glossy plum eyes, feverish rosy cheeks, sad brows and a glass thermometer with a red mercury line that sticks out from between the pressed-shut lips.",
             layout=Layout(brow_w=5.6, brow_len=0.9, brow=(1, 0), blush=4))
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(25, 74, 15, 11), d.blush(103, 74, 15, 11)))
    l = d.eye_lidded(44, 56, 8.8, 11.6, 53, 50, side=-1, lid=False)
    r = d.eye_lidded(84, 56, 8.8, 11.6, 50, 53, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.brow((28, 42), (39, 39), (52, 29)), d.brow((76, 29), (89, 39), (100, 42))))
    # the rod runs on behind the mouth line, is cut along it and the lips are drawn over the cut, so no end shows
    sh = d.filt("blur-shadow")
    glass = d.lin("thermo-glass", 'x1="0%" y1="0%" x2="0%" y2="100%"', [(0, "#FFFFFF"), (45, "#F1F3FB"), (100, "#C5CCE6")])
    merc = d.lin("thermo-merc", 'x1="0%" y1="0%" x2="0%" y2="100%"', [(0, "#FF8C7A"), (100, "#E8402F")])
    x, y, TL = 62, 90, 52
    below = d.clip("clip-below-lips", f'<rect x="0" y="{y}" width="128" height="{128 - y}" />')
    d.add(layer("layer-thermometer",
                f'<g clip-path="{below}"><g clip-path="{d.ref("clip-face")}"><g transform="rotate(24 {x} {y})">'
                f'<rect x="{x - 24}" y="{y - 5}" width="{TL + 24}" height="10" rx="5" transform="translate(1.2 2)" fill="{d.ramp["mouth_shadow"]}" fill-opacity="0.3" filter="{sh}" /></g></g>'
                f'<g transform="rotate(24 {x} {y})">'
                f'<rect x="{x - 24}" y="{y - 5}" width="{TL + 24}" height="10" rx="5" fill="{glass}" />'
                f'<rect x="{x - 20}" y="{y - 1.9}" width="52" height="3.8" rx="1.9" fill="{merc}" />'
                f'<rect x="{x - 20}" y="{y - 3.8}" width="{TL + 15}" height="1.3" rx="0.6" fill="#FFFFFF" fill-opacity="0.95" />'
                + "".join(f'<rect x="{x + k}" y="{y - 0.2}" width="1.4" height="3.6" rx="0.7" fill="#7E88B5" fill-opacity="0.8" />' for k in (36, 40, 44))
                + "</g></g>"))
    d.add(layer("layer-mouth", d.ink((44, 92), (62, 88.5), (82, 92), r=3.5, kind="mouth")))
    return d


@reg("1f915")
def g_1f915():
    d = make("1f915", "Sillymoji face with head bandage on a lineless circular honey-gold sphere with sad glossy plum eyes, a small downturned mouth, and a white periwinkle-hemmed bandage that wraps around the top of the head, curving with the sphere, with one overlapping turn of cloth and a cream gauze patch with small vent holes.")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=66, rx=8.6, ry=11.4)))
    d.add(layer("layer-mouth", d.ink((50, 98), (64, 91), (78, 98), r=3.5, kind="mouth")))
    sh = d.filt("blur-shadow")
    face = d.clip("clip-face-bandage", '<circle cx="64" cy="64" r="56" />')
    # the band ends in the outline of the head; the extra 0.2px hides the yellow rim that antialiasing would leave
    wrap = d.clip("clip-wrap-bandage", '<circle cx="64" cy="64" r="56.2" />')
    band = d.lin("bandage-body", 'gradientUnits="userSpaceOnUse" x1="0" y1="16" x2="0" y2="58"', [(0, "#FFFFFF"), (34, "#FAF9FF"), (70, "#E9EBF6"), (100, "#C5CCE6")])
    gauze = d.lin("gauze-body", 'x1="0%" y1="0%" x2="100%" y2="100%"', [(0, "#FFF1D6"), (55, "#FFD9A0"), (100, "#EDB58E")])
    side_shade = d.lin("bandage-wrapshade", 'gradientUnits="userSpaceOnUse" x1="6" y1="0" x2="122" y2="0"',
                       [(0, "#8F9CCB", .62), (18, "#A7B2DB", .26), (38, "#A7B2DB", 0), (62, "#A7B2DB", 0), (82, "#A7B2DB", .26), (100, "#8F9CCB", .62)], True)
    # both edges arch over the dome; the left side sits a little higher than the right
    bd = "M 0 51 C 30 14 97 11 128 45 L 128 64 C 96 34.5 34 34.5 0 69.5 Z"
    on_band = d.clip("clip-band", f'<path d="{bd}" />')
    px, py = 85, 34.4
    vents = "".join(f'<circle cx="{f(px + sx * 7.6)}" cy="{f(py + sy * 4.6)}" r="1" />' for sx in (-1, 1) for sy in (-1, 1))
    lap = "M 40 14 Q 30 34 31 60"
    pleats = ('<path d="M 0 57.5 C 31 20.5 97 18 128 51.5" fill="none" stroke="#C5CCE6" stroke-opacity="0.8" stroke-width="1.6" />'
              '<path d="M 0 64 C 32 27.5 96 26 128 58" fill="none" stroke="#C5CCE6" stroke-opacity="0.8" stroke-width="1.6" />')
    over = d.clip("clip-lap-over", f'<path d="{lap} L 31 80 L 128 80 L 128 14 Z" />')
    under = d.clip("clip-lap-under", f'<path d="{lap} L 31 80 L 9.5 80 L 9.5 14 Z" />')
    d.add(layer("layer-bandage",
                f'<g clip-path="{face}"><path d="{bd}" transform="translate(0.8 3)" fill="#C46A1E" fill-opacity="0.28" filter="{sh}" /></g>',
                f'<g clip-path="{wrap}"><path d="{bd}" fill="{band}" />'
                f'<g clip-path="{on_band}"><g clip-path="{over}">{pleats}</g><g clip-path="{under}"><g transform="translate(0 -3.6)">{pleats}</g></g>'
                f'<path d="{lap}" transform="translate(-1.4 0)" fill="none" stroke="#7E88B5" stroke-opacity="0.4" stroke-width="3" filter="{d.filt("blur-fine")}" />'
                f'<path d="{lap}" fill="none" stroke="#A7B2DB" stroke-width="1.4" />'
                f'<path d="{bd}" fill="{side_shade}" />'
                f'<path d="M 0 51 C 30 14 97 11 128 45" fill="none" stroke="#A7B2DB" stroke-width="3" /></g></g>',
                f'<g transform="rotate(16 {px} {py})">'
                f'<rect x="{px - 11.6}" y="{py - 8.2}" width="23.2" height="16.4" rx="4.6" transform="translate(0.6 1.8)" fill="#7E88B5" fill-opacity="0.34" filter="{sh}" />'
                f'<rect x="{px - 11.6}" y="{py - 8.2}" width="23.2" height="16.4" rx="4.6" fill="{gauze}" />'
                f'<path d="M {px - 5.6} {py} L {px + 5.6} {py} M {px} {py - 4.8} L {px} {py + 4.8}" stroke="#C98B63" stroke-opacity="0.75" stroke-width="3" stroke-linecap="round" />'
                f'<g fill="#C98B63" fill-opacity="0.6">{vents}</g></g>'))
    return d


@reg("1f922")
def g_1f922():
    d = make("1f922", "Sillymoji nauseated face on a lineless circular green sphere with queasy half-lidded glossy plum eyes, sick slanted brows and a wavy sickly mouth.", ramp="green", layout=worried())
    d.add(d.sphere())
    l = d.eye_lidded(44, 55, 8.8, 11.6, 52, 50, side=-1, lid=False)
    r = d.eye_lidded(84, 55, 8.8, 11.6, 50, 52, side=1, lid=False)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    d.add(layer("layer-eyebrows", d.brow((28, 40), (40, 36), (54, 27)), d.brow((74, 27), (88, 36), (100, 40))))
    d.add(layer("layer-mouth", d.smooth_ink([(41, 93), (50, 87), (59, 95), (69, 87), (78, 95), (88, 89)], r=3.6, kind="mouth", samples=150)))
    return d


@reg("1f92e")
def g_1f92e():
    d = make("1f92e", "Sillymoji face vomiting on a lineless circular green sphere with squeezed chevron eyes, a wide open gagging mouth and a chartreuse stream of sick pouring down into a puddle at the bottom.", ramp="green")
    d.add(d.sphere())
    d.add(layer("layer-eyes", *chevrons(d, y=44, r=3.4)))
    mouth = "M 47 77 C 47 66 54 62 64 62 C 74 62 81 66 81 77 C 81 89 74 97 64 97 C 54 97 47 89 47 77 Z"
    d.add(layer("layer-mouth", d.open_mouth(mouth)))
    sh = d.filt("blur-shadow")
    # stream and puddle are one outline, like the tears of 1f62d, so there is no seam where they meet
    sick = ("M 52.5 84 C 52.5 77 57 74 64 74 C 71 74 75.5 77 75.5 84 L 76.5 102 C 76.8 107 80 109 86 109.6 C 97 110.6 106 112.8 106 116.6 "
            "C 106 121.2 90 123.4 64 123.4 C 38 123.4 22 121.2 22 116.6 C 22 112.8 31 110.6 42 109.6 C 48 109 51.2 107 51.5 102 Z")
    body = d.lin("vomit-body", 'gradientUnits="userSpaceOnUse" x1="52" y1="74" x2="76" y2="124"', [(0, "#F1FBA0"), (40, "#CBE94F"), (78, "#8DC03A"), (100, "#5E9A34")])
    throat = d.lin("vomit-throat", 'gradientUnits="userSpaceOnUse" x1="0" y1="74" x2="0" y2="92"', [(0, "#35131F", .9), (40, "#3D4A1E", .5), (100, "#5E9A34", 0)], True)
    glint = 'fill="none" stroke="#FFFFFF" stroke-linecap="round"'
    d.add(layer("layer-vomit",
                f'<g clip-path="{d.ref("clip-face")}"><path d="{sick}" transform="translate(1.2 1.8)" fill="#0D696B" fill-opacity="0.3" filter="{sh}" /></g>',
                f'<path d="{sick}" fill="{body}" />',
                f'<path d="{sick}" fill="{throat}" />',
                f'<path d="M 57.4 90 L 57 104" {glint} stroke-opacity="0.8" stroke-width="2.6" />',
                f'<path d="M 30 116 Q 40 118.6 53 118.6" {glint} stroke-opacity="0.8" stroke-width="2.2" />',
                '<ellipse cx="64" cy="112.6" rx="14" ry="2.4" fill="none" stroke="#F6FFC4" stroke-opacity="0.75" stroke-width="1.4" />',
                '<circle cx="84" cy="116.4" r="2.6" fill="#EEF9A0" fill-opacity="0.9" /><circle cx="93" cy="117" r="1.7" fill="#5E9A34" fill-opacity="0.6" /><circle cx="73" cy="119.2" r="1.7" fill="#5E9A34" fill-opacity="0.6" />'))
    return d


@reg("1f635")
def g_1f635():
    d = make("1f635", "Sillymoji face with crossed-out eyes on a lineless circular honey-gold sphere with two plump plum X eyes and a slack open mouth with a coral tongue.")
    d.add(d.sphere())
    cross = lambda cx: d.line((cx - 11.5, 40.5), (cx + 11.5, 63.5)) + "\n    " + d.line((cx - 11.5, 63.5), (cx + 11.5, 40.5))
    d.add(layer("layer-eyes", f'<g id="eye-left">{cross(42)}</g>', f'<g id="eye-right">{cross(86)}</g>'))
    mouth = "M 48 88 C 48 80 55 76.5 64 76.5 C 73 76.5 80 80 80 88 C 80 97.5 73 103 64 103 C 55 103 48 97.5 48 88 Z"
    d.add(layer("layer-mouth", d.open_mouth(mouth, shadow="M 47 85 Q 64 80 81 85 L 81 88 Q 64 83 47 88 Z", tongue=(64, 102, 12, 8.4))))
    return d


@reg("1f635-200d-1f4ab")
def g_spiral_eyes():
    d = make("1f635-200d-1f4ab", "Sillymoji face with spiral eyes on a lineless circular honey-gold sphere with two plum hypnotic spiral eyes and a wobbly wavy mouth.")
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
    d = make("1f92f", "Sillymoji exploding head on a lineless circular honey-gold sphere with wide glossy plum eyes, raised brows and a gaping amazed mouth. The whole top of the head is blown off along a jagged edge, and a glowing white-yellow-orange-red blast with a hotter inner billow bursts out of the opening with flying shards.")
    head = 'transform="translate(64 71) scale(0.92) translate(-64 -64)"'
    rim = [(14.5, 38), (22, 45), (30, 37), (39, 46.5), (49, 39), (58, 47.5), (67, 40), (76, 47.5), (86, 38.5), (95, 46), (103, 37.5), (108, 44), (113.5, 38)]
    skull = "M " + " L ".join(pt(p) for p in rim) + " A 56 56 0 1 1 14.5 38 Z"
    inside = d.lin("skull-inside", 'gradientUnits="userSpaceOnUse" x1="64" y1="29" x2="64" y2="47"', [(0, "#8A2430"), (60, "#D9472E"), (100, "#FF9A3D")])
    d.add(f'  <g id="layer-skull-inside" {head}>\n    <path d="M 14.5 38 A 49.5 9 0 0 1 113.5 38 L 107 48 L 21 48 Z" fill="{inside}" />\n  </g>')
    fire = d.rad("blast-fire", 'gradientUnits="userSpaceOnUse" cx="64" cy="34" r="42" fx="62" fy="36"', [(0, "#FFFCE0"), (26, "#FFE03D"), (54, "#FF832B"), (84, "#FF4545"), (100, "#E8342F")])
    puffs = [(64, 23, 15), (46, 25, 11.5), (82, 25, 11.5), (35, 32, 7.5), (93, 32, 7.5), (54, 14, 8.5), (74, 14, 8.5), (39, 18, 6), (89, 18, 6)]
    stem = "M 47 28 L 81 28 C 80 38 84 46 94 54 L 94 57 L 34 57 L 34 54 C 44 46 48 38 47 28 Z"
    blobs = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" />' for x, y, r in puffs)
    billow = "M 46 42 A 8.5 8.5 0 0 1 41 31 A 8 8 0 0 1 48.5 19 A 8.8 8.8 0 0 1 64 13.5 A 8.8 8.8 0 0 1 79.5 19 A 8 8 0 0 1 87 31 A 8.5 8.5 0 0 1 82 42 Z"
    hot = d.lin("blast-billow", 'gradientUnits="userSpaceOnUse" x1="0" y1="10" x2="0" y2="38"', [(0, "#FFC23D", .7), (45, "#FFC23D", .5), (100, "#FFE03D", 0)], True)
    d.add(layer("layer-blast", f'<g fill="{fire}"><path d="{stem}" />{blobs}</g>', f'<path d="{billow}" fill="{hot}" />'))
    d.add(f'  <g id="layer-head" {head}>')
    d.add(d.sphere(clip_d=skull))
    edge = "M " + " L ".join(pt(p) for p in rim)
    d.add(f'  <g id="layer-broken-edge" clip-path="{d.ref("clip-face")}"><path d="{edge}" fill="none" stroke="#FFF6B8" stroke-width="4" stroke-linejoin="round" /></g>')
    d.add(layer("layer-eyes", *eyepair(d, y=71, rx=9.2, ry=12)))
    d.add(layer("layer-eyebrows", d.ink((29, 58), (41, 50), (55, 55.5), r=3.1), d.ink((73, 55.5), (87, 50), (99, 58), r=3.1)))
    d.add(layer("layer-mouth", d.open_mouth("M 50 98 C 50 91 56 87.5 64 87.5 C 72 87.5 78 91 78 98 C 78 107 72 112.5 64 112.5 C 56 112.5 50 107 50 98 Z", tongue=(64, 111, 11, 7.4))))
    d.add("  </g>")
    shard = d.lin("shard", 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFF29A"), (55, "#FFC433"), (100, "#FF9F2E")])
    shards = ("M 17 26 L 26 22 L 25 33 Z", "M 102 21 L 112 26 L 103 32 Z", "M 24 9 L 32 7 L 29 15 Z", "M 98 6 L 106 10 L 99 14 Z", "M 10 41 L 16 39 L 15 46 Z", "M 112 40 L 118 42 L 113 47 Z")
    d.add(layer("layer-shards", f'<g fill="{shard}" stroke="{shard}" stroke-width="2.4" stroke-linejoin="round">' + "".join(f'<path d="{x}" />' for x in shards) + "</g>"))
    return d


@reg("1f927")
def g_1f927():
    d = make("1f927", "Sillymoji sneezing face on a lineless circular honey-gold sphere with squeezed chevron eyes, a white tissue gathered over the nose and mouth by a plump pale yellow hand, its corners sticking out, and three blue sneeze droplets spraying out.")
    d.add(d.sphere())
    hand = hands.flat(Place(54, 98, 56, False, 0.94), 0.94, thumb=(-17, -3))
    d.add(hand_shadow(d, hand))
    d.add(layer("layer-eyes", *chevrons(d, y=44, r=3.4)))
    sh = d.filt("blur-shadow")
    # tissue gathered at the nose: uneven corners stick out round the hand, and a pleat runs in from each sag between them
    body = ("M 37 72 Q 37.5 66.5 42 68.5 Q 48 70.5 52.5 63.5 Q 55.5 59 59 63 Q 63.5 68.5 70 64.5 Q 77 59.5 82 60.5 Q 86.5 61.5 85.5 67 Q 84.5 74 90 80 "
            "Q 96.5 86 94 90 Q 92 93.5 88.5 94 Q 86.5 96 87.5 102 Q 87 107.5 81 105.5 Q 74 103.5 69.5 109 Q 65 113.5 61 108.5 Q 52 100 44 104 Q 34 107 36 97 Q 40 84 37 72 Z")
    tg = d.lin("tissue-body", 'x1="15%" y1="0%" x2="85%" y2="100%"', [(0, "#FFFFFF"), (48, "#FAF9FF"), (78, "#E9EBF6"), (100, "#CBD1E9")])
    cl = d.clip("clip-tissue", f'<path d="{body}" />')
    folds = (((46.5, 68), (52, 74), (60, 86), 4.5), ((64, 66), (64, 74), (66, 88), 5), ((85, 73), (78, 78), (70, 88), 5), ((88, 95), (82, 91), (72, 90), 4.5), ((75, 104.5), (74, 98), (70, 92), 4.5))
    d.add(layer("layer-tissue",
                f'<path d="{body}" transform="translate(1 2.4)" fill="#C2661F" fill-opacity="0.34" filter="{sh}" />',
                f'<path d="{body}" fill="{tg}" />',
                f'<g clip-path="{cl}"><path d="{body}" fill="none" stroke="#C5CCE6" stroke-width="2" />'
                f'<g fill="#A7B2DB" fill-opacity="0.75">{"".join(f"""<path d="{sick_strand(*k)}" />""" for k in folds)}</g></g>'))
    d.add(layer("layer-hand", hand.shadow(cl, sh, "#7E88B5", 0.34), draw_hand(d, hand)))
    t1, c1 = drop_path((94, 72), (0.86, -0.51), 13.0, 3.5)
    t2, c2 = drop_path((96, 82), (0.99, 0.02), 14.0, 3.8)
    t3, c3 = drop_path((100, 91), (0.88, 0.47), 12.0, 3.4)
    glints = [(c[0] - 0.9, c[1] - 1.0, 1.3, 0.8, -36) for c in (c1, c2, c3)]
    d.add(layer("layer-sneeze", liquid(d, [t1, t2, t3], glints)))
    return d


@reg("1f975")
def g_1f975():
    d = make("1f975", "Sillymoji hot face on a lineless circular red-tangerine sphere with sagging half-lidded glossy plum eyes, a panting open mouth with a long coral tongue, and five glossy blue sweat drops: three beads on the forehead and two streams running down the temples.", ramp="hot")
    d.add(d.sphere())
    # sweat sits on the skin: three beads on the forehead + one stream down each temple (drawn under the features)
    st1, c1 = cheek_stream((20, 26), (15.5, 45), (17.5, 66), 1.4, 4.8)
    st2, c2 = cheek_stream((107, 25), (112, 44), (110.5, 63), 1.4, 4.4)
    beads = [drop_path((52, 17), (0.12, 1), 9.5, 3.4), drop_path((68, 22.5), (-0.08, 1), 10.5, 3.7), drop_path((83, 15.5), (0.15, 1), 8.5, 3.1)]
    paths = [st1, st2] + [bp for bp, _ in beads]
    glints = [(c1[0] + 1.4, c1[1] - 1.6, 1.7, 1.0, 40), (c2[0] - 1.4, c2[1] - 1.5, 1.6, 0.95, -40)] + \
             [(bc[0] - 0.9, bc[1] - 1.0, 1.0, 0.6, -34) for _, bc in beads]
    d.add(layer("layer-sweat", liquid(d, paths, glints, temple=2)))
    l = d.eye_lidded(44, 52, 8.8, 11.6, 50, 47.5, side=-1, lid_r=2.9)
    r = d.eye_lidded(84, 52, 8.8, 11.6, 47.5, 50, side=1, lid_r=2.9)
    d.add(layer("layer-eyes", l.replace("<g>", '<g id="eye-left">', 1), r.replace("<g>", '<g id="eye-right">', 1)))
    mouth = "M 40 78 C 40 74 44 72.5 48 73.4 Q 64 77.5 80 73.4 C 84 72.5 88 74 88 78 C 87.5 86 78 92 64 92 C 50 92 40.5 86 40 78 Z"
    outer = tongue_out(d, mouth, root=(64, 79.5), bend=(64, 94), tip=(64, 113.5), w=28)
    d.add(layer("layer-mouth", d.open_mouth(mouth, shadow="M 39 80 Q 64 84 89 80 L 89 83 Q 64 87 39 83 Z")))
    d.add(layer("layer-tongue", outer))
    return d


@reg("1f976")
def g_1f976():
    d = make("1f976", "Sillymoji cold face on a lineless circular blue sphere with wide shivering glossy plum eyes, worried brows, a chattering grimace of white teeth and white frost with hanging icicles across the top of the head.", ramp="cold", layout=worried(eye=(0, 1.5)))
    d.add(d.sphere())
    d.add(layer("layer-eyes", *eyepair(d, y=59, rx=9.2, ry=12.4)))
    d.add(layer("layer-eyebrows", d.brow((28, 46), (40, 41), (54, 42)), d.brow((74, 42), (88, 41), (100, 46))))
    mouth = "M 40 80 L 88 80 Q 98 80 98 88 Q 98 98 88 98 L 40 98 Q 30 98 30 88 Q 30 80 40 80 Z"
    ticks = "".join(f'<path d="M {x} {y0} V {y1}" />' for x in (44, 53.5, 64, 74.5, 84) for y0, y1 in ((82.7, 86.1), (91.5, 95.2)))
    d.add(layer("layer-mouth", d.open_mouth(mouth, teeth=["M 31 81 L 97 81 L 97 87.6 L 31 87.6 Z", "M 31 90 L 97 90 L 97 99 L 31 99 Z"],
                                            shadow="M 31 86.8 L 97 86.8 L 97 89.6 L 31 89.6 Z",
                                            extra=f'<g fill="none" stroke="#C9B6D6" stroke-opacity="0.6" stroke-width="1.1" stroke-linecap="round">{ticks}</g>')))
    sh = d.filt("blur-shadow")
    face = d.clip("clip-face-frost", '<circle cx="64" cy="64" r="56" />')
    ice = d.lin("ice-body", 'gradientUnits="userSpaceOnUse" x1="56" y1="8" x2="68" y2="46"', [(0, "#FFFFFF"), (52, "#E6FCFF"), (100, "#9BD8FF")])
    # cap and icicles are one outline, so no icicle can show a cut top; the head clip trims the outer edge
    tips = [(108, 46), (93, 34.5), (78.5, 34), (64, 45), (49.5, 34), (35, 34.5), (20, 46)]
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
                # cool rim: a white rim would dissolve into a white page
                f'<path d="M 16 35.2 A 56 56 0 0 1 112 35.2" fill="none" stroke="#6CC4FF" stroke-opacity="0.75" stroke-width="5" filter="{d.filt("blur-shadow")}" />',
                '<path d="M 28.5 26.5 Q 38.4 18 56 14" fill="none" stroke="#FFFFFF" stroke-opacity="0.9" stroke-width="2" stroke-linecap="round" /></g>'))
    return d


@reg("1f974")
def g_1f974():
    d = make("1f974", "Sillymoji woozy face on a lineless circular honey-gold sphere, head lolling to one side, with one big wide glossy plum eye and one smaller full round eye set higher, one arched and one flatter brow, rosy tipsy cheek blush, and a loose, wobbly mouth.", layout=raised(4, brow_right=(1.5, 0), blush=3))
    d.T = lambda p: rot(p, -12)
    d.add(d.sphere())
    d.add(layer("layer-blush", d.blush(27, 76, 15, 11), d.blush(101, 70, 15, 11)))
    big = d.eye(41, 57, 10.4, 13.4, side=-1).replace("<g>", '<g id="eye-left">', 1)
    small = d.eye(87, 52, 7.4, 9.2, side=1).replace("<g>", '<g id="eye-right">', 1)
    d.add(layer("layer-eyes", big, small))
    d.add(layer("layer-eyebrows", d.brow((25, 33), (39, 20), (55, 29)), d.brow((74, 31), (87, 28), (100, 35))))
    d.add(layer("layer-mouth", d.smooth_ink([(41, 88), (52.5, 84.5), (65, 91.5), (77.5, 85), (89, 89)], r=3.3, kind="mouth", samples=150)))
    return d


# ============================================================ face-hat / face-glasses
def head_tf(d, cy, sc):
    d.add(f'  <g id="layer-head" transform="translate(64 {cy}) scale({sc}) translate(-64 -64)">')


def brown_grad(d, name, attrs):
    return d.rad(name, attrs, [(0, "#DDA05C"), (30, "#DDA05C"), (62, "#BA7342"), (86, "#854434"), (100, "#6B3030")])


@reg("1f920")
def g_1f920():
    d = make("1f920", "Sillymoji cowboy hat face on a lineless circular honey-gold sphere with glossy plum eyes and a wide confident smile, wearing a honey-tan creased cowboy hat with a deep cinnamon band and upturned brim with a stitched edge.")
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
    on_brim = d.clip("clip-hat-brim", f'<path d="{brim}" />')
    d.add(layer("layer-hat",
                f'<g clip-path="{face}"><path d="{brim}" transform="translate(1.2 5)" fill="#A64E29" fill-opacity="0.34" filter="{sh}" /></g>',
                f'<path d="{crown}" fill="{hat}" />',
                f'<g clip-path="{cc}">'
                f'<path d="M 64 14 Q 60 24 62 31" fill="none" stroke="#854434" stroke-opacity="0.55" stroke-width="3" stroke-linecap="round" filter="{fine}" />'
                f'<rect x="26" y="27.5" width="76" height="14" fill="{band}" />'
                '<path d="M 26 27.8 L 102 27.8" stroke="#FFD9A0" stroke-opacity="0.7" stroke-width="1.4" /></g>',
                f'<path d="{brim}" fill="{hat}" stroke="{hat}" stroke-width="3.6" stroke-linejoin="round" />',
                f'<g clip-path="{on_brim}"><path d="M 16 36.5 C 27 44.5 44 47 64 47 C 84 47 101 44.5 112 36.5" fill="none" stroke="#6B3030" stroke-opacity="0.6" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="2.4 2.6" /></g>'))
    return d


def confetti(d, items):
    """items: (kind, x, y, size, rot, colour); flat paper pieces."""
    out = []
    for kind, x, y, sz, rot_, col in items:
        if kind == "dot":
            el = f'<circle cx="{x}" cy="{y}" r="{f(sz / 2)}" fill="{col}" />'
        elif kind == "square":
            el = f'<rect x="{f(x - sz / 2)}" y="{f(y - sz / 2)}" width="{sz}" height="{sz}" rx="1.4" fill="{col}" />'
        elif kind == "strip":
            el = f'<rect x="{f(x - sz / 2)}" y="{f(y - sz / 6)}" width="{sz}" height="{f(sz / 3)}" rx="1.2" fill="{col}" />'
        elif kind == "tri":
            h = sz / 2
            el = f'<path d="{poly_d([(x, y - h), (x + h, y + h * 0.7), (x - h, y + h * 0.7)], close=True)}" fill="{col}" stroke="{col}" stroke-width="1.6" stroke-linejoin="round" />'
        else:
            h = sz / 2
            el = (f'<path d="M {f(x - h)} {f(y)} Q {f(x - h / 2)} {f(y - h * 0.8)} {f(x)} {f(y)} Q {f(x + h / 2)} {f(y + h * 0.8)} {f(x + h)} {f(y)}" '
                  f'fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round" />')
        out.append(f'<g transform="rotate({rot_} {x} {y})">{el}</g>')
    return "\n    ".join(out)


@reg("1f973")
def g_1f973():
    d = make("1f973", "Sillymoji partying face on a lineless circular honey-gold sphere with joyful upward closed-eye arcs and a wide open grin, wearing a tilted magenta party hat with polka dots and a golden pom-pom, with colorful confetti around the face.")
    head_tf(d, 73, 0.88)
    d.add(d.sphere())
    d.add(layer("layer-eyes", *arc_eyes(d, y=56)))
    d.add(layer("layer-mouth", grin(d, sx=0.88, sy=0.86, ty=3.0)))
    d.add("  </g>")
    sh = d.filt("blur-shadow")
    fine = d.filt("blur-fine")
    # hat sits ON the top of the head: its base centre rests on the head contour at the tilt angle (slightly sunk in), hat scaled so the pom stays inside the guard
    import math as _m
    HS, ANG, HC, HR = 0.7, -26.0, (64, 73), 0.88 * 56
    a = _m.radians(ANG)
    bx, by = HC[0] + (HR - 8.5) * _m.sin(a), HC[1] - (HR - 8.5) * _m.cos(a)  # base centre, sunk until both corners lie on the head
    ox, oy = bx - (-6 * HS * _m.sin(a)), by - (6 * HS * _m.cos(a))             # undo local base offset (0, 6)
    pl = Place(ox, oy, ANG, sc=HS)
    tip, bl, br_ = pl(0, -33), pl(-22, 6), pl(22, 6)
    q = lambda x, y: pt(pl(x, y))
    # the base bows like the mouth of a paper cone
    cone = (f"M {q(1.95, -34.2)} L {q(23.05, 3.4)} Q {q(24.6, 7.2)} {q(21.5, 8)} Q {q(0, 12.4)} {q(-21.5, 8)} "
            f"Q {q(-24.6, 7.2)} {q(-23.05, 3.4)} L {q(-1.95, -34.2)} Z")
    # the paper ends under the trim, so no magenta shows along the base (spec 12.10)
    paper = f"M {q(1.95, -34.2)} L {q(23.05, 3.4)} Q {q(0, 10.2)} {q(-23.05, 3.4)} L {q(-1.95, -34.2)} Z"
    hatg = d.lin("party-hat", 'gradientUnits="userSpaceOnUse" x1="%s" y1="%s" x2="%s" y2="%s"' % (f(bl[0]), f(tip[1]), f(br_[0]), f(bl[1] + 6)), [(0, "#FF9BC8"), (36, "#FF6EA6"), (74, "#DE3885"), (100, "#9C1E63")])
    pom = d.rad("party-pom", 'gradientUnits="userSpaceOnUse" cx="%s" cy="%s" r="7" fx="%s" fy="%s"' % (f(tip[0]), f(tip[1]), f(tip[0] - 3), f(tip[1] - 3)),
                [(0, "#FFFCE0"), (45, "#FFE03D"), (100, "#E38D1E")])
    cl = d.clip("clip-party-hat", f'<path d="{cone}" />')
    dots = "".join(f'<circle cx="{f(pl(x, y)[0])}" cy="{f(pl(x, y)[1])}" r="{r}" fill="{c}" />' for x, y, r, c in
                   ((-7, 0, 3.2, "#FFE03D"), (8, -4, 2.8, "#FFFCE0"), (0, -16, 2.6, "#FFE03D"), (14, 4, 3, "#FFE03D")))
    rim = f"M {pt(pl(-28, 4.2))} Q {pt(pl(0, 11.4))} {pt(pl(28, 4.2))}"
    on = d.clip("clip-face-hat", f'<circle cx="{HC[0]}" cy="{HC[1]}" r="{f(HR)}" />')
    d.add(layer("layer-party-hat",
                f'<g clip-path="{on}"><path d="{cone}" transform="translate(1.4 2.6)" fill="#A64E29" fill-opacity="0.3" filter="{sh}" /></g>',
                f'<path d="{paper}" fill="{hatg}" />',
                f'<g clip-path="{cl}">{dots}<path d="{rim}" fill="none" stroke="#FBB4D1" stroke-width="3.6" /></g>',
                f'<g clip-path="{cl}"><circle cx="{f(tip[0])}" cy="{f(tip[1])}" r="5" transform="translate(0.8 1.4)" fill="#A64E29" fill-opacity="0.3" filter="{sh}" /></g>',
                f'<circle cx="{f(tip[0])}" cy="{f(tip[1])}" r="5" fill="{pom}" />'))
    # every piece stays clear of the outline, where it would look like a chip in the face
    d.add(layer("layer-confetti", confetti(d, [
        ("curl", 101, 17, 18, 32, "#2EA6FF"), ("square", 117, 39, 8, 24, "#9E5CFF"), ("tri", 19, 24, 10, -18, "#3BD466"),
        ("strip", 119.5, 62, 13, 80, "#FF6EA6"), ("dot", 9, 54, 6, 0, "#FFB326"), ("tri", 9.8, 74, 7, 24, "#DE3885"), ("curl", 11.5, 98, 13, -62, "#2EA6FF"),
        ("tri", 116, 100, 10, 34, "#3BD466"), ("strip", 101, 116.5, 11, -24, "#FFB326"), ("square", 25, 115, 7, 38, "#9E5CFF"),
        ("dot", 82, 14, 7.5, 0, "#FF6EA6")])))
    return d


def sick_strand(p0, c, p1, w):
    """Hair strand or pleat: a sliver pointed at both ends, about w / 2 thick in the middle."""
    n = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    ox, oy = -(p1[1] - p0[1]) / n * w / 2, (p1[0] - p0[0]) / n * w / 2
    return (f"M {pt(p0)} Q {f(c[0] + ox)} {f(c[1] + oy)} {pt(p1)} "
            f"Q {f(c[0] - ox)} {f(c[1] - oy)} {pt(p0)} Z")


# pale enough to part rim, lens and eye at 16px, blue enough to read as glass and not as the white of an eye
GLASS = [(0, "#D4DDF2"), (50, "#FAF9FF"), (100, "#D4DDF2")]


def glass_glint(cx, cy, r):
    """Upper-left light along the rim of a round lens."""
    at = lambda deg: pt((cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))))
    return f'<path d="M {at(-170)} A {f(r)} {f(r)} 0 0 1 {at(-108)}" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" />'


def round_glasses(d, cy, r, w, eye):
    """Eyes behind round dark-rimmed glasses, on the 16px grid: rim, lens and eye fill whole pixels of their own.
    The lens lies under the eye, because a glass pale enough to part the rim from the eye would wash out the eye."""
    xl, xr = 40, 88
    sh = d.filt("blur-shadow")
    frame = d.lin("frame-slate", f'gradientUnits="userSpaceOnUse" x1="{f(xl - r)}" y1="{f(cy - r)}" x2="{f(xr + r)}" y2="{f(cy + r)}"',
                  [(0, "#4A3B61"), (45, "#2E1E3D"), (100, "#1E1129")])
    glass = d.lin("lens-glass", 'x1="20%" y1="0%" x2="80%" y2="100%"', GLASS)
    circle = lambda cx: f'<circle cx="{cx}" cy="{f(cy)}" r="{f(r)}"'
    line = f'fill="none" stroke="{frame}" stroke-width="{f(w)}"'
    arm, a, b = cy - 4, xl - r, xr + r
    d.add(layer("layer-lenses",
                *(circle(cx) + f' transform="translate(1 2)" fill="none" stroke="#C2661F" stroke-opacity="0.34" stroke-width="{f(w)}" filter="{sh}" />' for cx in (xl, xr)),
                # the arms turn back along the head, so the face circle cuts them off
                f'<g clip-path="{d.ref("clip-face")}"><path d="M {f(a)} {f(arm)} Q {f(a - 8)} {f(arm - 2)} 4 {f(arm + 2)} M {f(b)} {f(arm)} Q {f(b + 8)} {f(arm - 2)} 124 {f(arm + 2)}" {line} /></g>',
                f'<path d="M {f(xl + r - 1)} {f(arm)} Q 64 {f(arm - 4)} {f(xr - r + 1)} {f(arm)}" {line} />',
                *(circle(cx) + f' fill="{glass}" />' + glass_glint(cx, cy, r - w / 2 - 2.4) for cx in (xl, xr))))
    d.add(layer("layer-eyes", *eyepair(d, y=cy, rx=eye[0], ry=eye[1], xl=xl, xr=xr, halo=False)))
    d.add(layer("layer-glasses", *(circle(cx) + f' {line} />' for cx in (xl, xr))))


@reg("1f978")
def g_1f978():
    d = make("1f978", "Sillymoji disguised face on a lineless circular honey-gold sphere wearing round dark-framed glasses with pale lenses over glossy plum eyes, bushy brown disguise eyebrows that rest on the rims, a big rosy bulbous fake nose and a bushy brown mustache with combed strands.")
    d.add(d.sphere())
    round_glasses(d, 49, 20.4, 5.8, (8, 10.6))
    sh = d.filt("blur-shadow")
    fur = [(0, "#BA7342"), (50, "#854434"), (100, "#54222D")]
    # brown like the mustache: in face ink the brows and the rims made one dark block
    brow_g = d.lin("brow-fur", 'gradientUnits="userSpaceOnUse" x1="24" y1="8" x2="140" y2="62"', fur)
    brow_d = "M 25.5 32 Q 26.5 20 41 19 Q 54 18.5 57.5 26.5 Q 58.5 30.5 54.5 29.8 Q 41 24.5 30.5 33.6 Q 26 36.4 25.5 32 Z"
    tufts = (((56.5, 26.6), (43, 20.8), (28, 29.6), 2.4), ((55.5, 28.8), (42, 23.4), (30, 32), 2.2))
    brows = []
    for side, turn, ink in (("left", lambda x, y: (x, y), 'fill="#54222D" fill-opacity="0.55"'), ("right", lambda x, y: (128 - x, y), 'fill="#3B1A2E" fill-opacity="0.6"')):
        p = map_path(brow_d, turn)
        hair = "".join(f'<path d="{sick_strand(*(turn(*q) for q in t[:3]), t[3])}" {ink} />' for t in tufts)
        brows.append(f'<g clip-path="{d.clip(f"clip-brow-{side}", f'<path d="{p}" />')}"><path d="{p}" fill="{brow_g}" />{hair}</g>')
    cast = f'<path d="{brow_d} {map_path(brow_d, lambda x, y: (128 - x, y))}" transform="translate(0.5 1.2)" fill="#3B1A2E" fill-opacity="0.22" filter="{sh}" />'
    d.add(layer("layer-eyebrows", cast, *brows))
    mus = d.lin("mustache-body", 'gradientUnits="userSpaceOnUse" x1="34" y1="84" x2="94" y2="108"', fur)
    mus_d = "M 64 88 Q 52 80 39 87 Q 26 94 29.5 101 Q 33 108 49 103.5 Q 58 101 64 96 Q 70 101 79 103.5 Q 95 108 98.5 101 Q 102 94 89 87 Q 76 80 64 88 Z"
    on_mus = d.clip("clip-mustache", f'<path d="{mus_d}" />')
    combed = (((60.5, 90), (49, 85.5), (33.5, 95.5), 2.8), ((61, 92.6), (50, 91.4), (36, 101.4), 3), ((59, 96), (53.5, 97), (46, 102), 2.4))
    strands = "".join(f'<path d="{sick_strand(*s)}" fill="#54222D" fill-opacity="0.55" />'
                      f'<path d="{sick_strand(*[(128 - p[0], p[1]) for p in s[:3]], s[3])}" fill="#3B1A2E" fill-opacity="0.6" />' for s in combed)
    d.add(layer("layer-mustache",
                f'<path d="{mus_d}" transform="translate(0.8 2.4)" fill="#B8561C" fill-opacity="0.34" filter="{sh}" />',
                f'<path d="{mus_d}" fill="{mus}" />',
                f'<g clip-path="{on_mus}">{strands}</g>'))
    nose = d.rad("fake-nose", 'gradientUnits="userSpaceOnUse" cx="64" cy="76" r="18" fx="58" fy="68"', [(0, "#FF9F78"), (38, "#FF9F78"), (80, "#E8603F"), (100, "#C9483B")])
    d.add(layer("layer-nose",
                f'<g clip-path="{on_mus}"><ellipse cx="64" cy="77" rx="16" ry="13" transform="translate(0.8 2.4)" fill="#54222D" fill-opacity="0.5" filter="{sh}" /></g>',
                f'<ellipse cx="64" cy="77" rx="16" ry="13" fill="{nose}" />'))
    return d


@reg("1f60e")
def g_1f60e():
    d = make("1f60e", "Sillymoji smiling face with sunglasses on a lineless circular honey-gold sphere with glossy dark plum-navy sunglass lenses carrying sunset glints and a cool confident sculpted smile.")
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
                # the temples turn back along the head, so the face circle cuts them off
                f'<g clip-path="{d.clip("clip-face-temple", '<circle cx="64" cy="64" r="56" />')}"><path d="M 24 44 Q 13 43 6 53 M 104 44 Q 115 43 122 53" fill="none" stroke="{lens}" stroke-width="4.8" stroke-linecap="round" /></g>',
                f'<path d="M 61 44.5 Q 64.5 41.5 68 44.5" fill="none" stroke="{lens}" stroke-width="4.4" stroke-linecap="round" />',
                lens_el(L, cl, 22), lens_el(R, cr_, 64.5),
                f'<path d="M 24 41.8 L 61 41.8" stroke="#8C7AA8" stroke-opacity="0.6" stroke-width="1.5" stroke-linecap="round" /><path d="M 67 41.8 L 103 41.8" stroke="#8C7AA8" stroke-opacity="0.6" stroke-width="1.5" stroke-linecap="round" />'))
    d.add(layer("layer-mouth", d.ink((40, 83), (66, 103), (92, 78), r=3.7, kind="mouth")))
    return d


@reg("1f913")
def g_1f913():
    # no brows: above the thick rims they made one grey block with them at 16px
    d = make("1f913", "Sillymoji nerd face on a lineless circular honey-gold sphere with oversized round dark-framed glasses, pale lenses over glossy plum eyes and a wide smile with two prominent white buck teeth.")
    d.add(d.sphere())
    round_glasses(d, 55, 20.4, 5.8, (8, 10.6))
    sh = d.filt("blur-shadow")
    tg = d.lin("tooth-body", 'x1="50%" y1="0%" x2="50%" y2="100%"', STOPS["teeth"])
    tooth = "M 55 92 L 73 92 L 73 103 Q 73 107 69 107 L 59 107 Q 55 107 55 103 Z"
    d.add(layer("layer-mouth",
                f'<path d="{tooth}" transform="translate(0 1.4)" fill="#C2661F" fill-opacity="0.22" filter="{sh}" />',
                f'<path d="{tooth}" fill="{tg}" />',
                '<path d="M 64 93 L 64 106" stroke="#C5CCE6" stroke-width="1.5" stroke-linecap="round" />',
                d.ink((42, 86), (64, 100.5), (86, 86), r=3.6, kind="mouth")))
    return d


@reg("1f9d0")
def g_1f9d0():
    d = make("1f9d0", "Sillymoji face with monocle on a lineless circular honey-gold sphere with one glossy plum eye behind a pale lens in a golden monocle ring with a bold dark russet edge, on a chain that hangs down past the cheek, one brow arched high in scrutiny and a flat inquisitive mouth.",
             layout=Layout(brow_w=5.6))
    d.add(d.sphere())
    x, y = 88, 57
    sh = d.filt("blur-shadow")
    gold = d.lin("monocle-gold", 'gradientUnits="userSpaceOnUse" x1="72" y1="38" x2="104" y2="76"', [(0, "#FFE788"), (34, "#FFCF38"), (72, "#E38D1E"), (100, "#B4661C")])
    glass = d.lin("monocle-glass", 'x1="20%" y1="0%" x2="80%" y2="100%"', GLASS)
    ring = lambda r, w, paint: f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{paint}" stroke-width="{w}" />'
    # the chain is beaded along its whole length and hangs free, past the edge of the face, down to a small ring
    chain = "M 101 74 C 107 81 108.6 92 108.2 105"
    # pale lens under the eye and a wide dark edge: gold and clear glass alone vanished on the gold face at 16px
    d.add(layer("layer-lens",
                f'<g clip-path="{d.ref("clip-face")}"><path d="{chain}" transform="translate(1 1.8)" fill="none" stroke="#A64E29" stroke-opacity="0.3" stroke-width="3.6" filter="{sh}" /></g>'
                f'<path d="{chain}" fill="none" stroke="#7A2E26" stroke-width="4.6" />'
                f'<path d="{chain}" fill="none" stroke="#FFCF38" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="1.4 3.2" stroke-dashoffset="1.4" />',
                '<circle cx="108" cy="108.6" r="3.2" fill="none" stroke="#7A2E26" stroke-width="4.4" /><circle cx="108" cy="108.6" r="3.2" fill="none" stroke="#FFCF38" stroke-width="2" />',
                f'<circle cx="{x}" cy="{y}" r="20.5" transform="translate(1.2 2.2)" fill="none" stroke="#A64E29" stroke-opacity="0.28" stroke-width="6.4" filter="{sh}" />',
                f'<circle cx="{x}" cy="{y}" r="19" fill="{glass}" />' + glass_glint(x, y, 14.8)))
    l = d.eye(40, 57, 8.6, 11.6, side=-1).replace("<g>", '<g id="eye-left">', 1)
    r = d.eye(x, y, 8.8, 11.8, side=1, halo=False).replace("<g>", '<g id="eye-right">', 1)
    d.add(layer("layer-eyes", l, r))
    d.add(layer("layer-monocle", ring(20.4, 6.8, "#7A2E26"), ring(20.05, 3.3, gold)))
    d.add(layer("layer-eyebrows", d.brow((26, 38.5), (39, 33.5), (52.5, 38)), d.brow((73, 30), (86, 22), (99, 30.5))))
    d.add(layer("layer-mouth", d.ink((49, 95), (63, 96), (77, 92), r=3.5, kind="mouth")))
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
