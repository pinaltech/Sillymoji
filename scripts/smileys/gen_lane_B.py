"""Lane B generator: Sillymoji concerned / negative / costume faces, cat + monkey faces, hearts, emotion symbols.

Usage:
    python3 scripts/smileys/gen_lane_B.py            # all 90
    python3 scripts/smileys/gen_lane_B.py 1f615 2764-200d-1fa79   # selected stems
    python3 scripts/smileys/gen_lane_B.py --group concerned       # group (see GROUPS)
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_lane_B import *  # noqa: F401,F403
from lib_lane_B import _map, _unit  # noqa: F401
from gen_anchors import render as render_anchor
from mouths import kiss_d  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {}
for line in open(os.path.join(HERE, "lane_B.txt")):
    parts = line.rstrip("\n").split("\t")
    if len(parts) >= 2:
        NAMES[parts[0]] = parts[1]

REG = {}
GROUPS = {}


def emoji(stem, group):
    def deco(fn):
        REG[stem] = fn
        GROUPS.setdefault(group, []).append(stem)
        return fn
    return deco


def title_for(stem):
    name = NAMES[stem]
    t = " ".join(w if w.isupper() else w.capitalize() for w in name.split(" "))
    t = t.replace("With ", "with ").replace("Of ", "of ").replace("On ", "on ").replace("In ", "in ").replace(" And ", " and ")
    cps = " U+200D ".join(f"U+{c.upper()}" for c in stem.split("-200d-")) if "-200d-" in stem else f"U+{stem.upper()}"
    return f"{t} ({cps})"


def new(stem, desc, ramp=YELLOW, layout=None):
    return Doc(stem, title_for(stem), "Sillymoji " + desc, layout)


def G(id_, *items):
    inner = "\n    ".join(x.strip() for x in items if x)
    return f'<g id="{id_}">\n    {inner}\n  </g>'


def mirror(p):
    return (128 - p[0], p[1])


def oval_d(cx, cy, rx, ry):
    return f"M {f(cx - rx)} {f(cy)} A {f(rx)} {f(ry)} 0 1 0 {f(cx + rx)} {f(cy)} A {f(rx)} {f(ry)} 0 1 0 {f(cx - rx)} {f(cy)} Z"


# ----------------------------------------------------------------------------- standard face parts
EYE_L, EYE_R = (44, 52), (84, 52)


def std_eyes(doc, y=52, dx=0, rx=8.6, ry=11.6, xl=44, xr=84, cl=True):
    return G("layer-eyes",
             eye(doc, "l", xl - dx, y, rx, ry, -1, cl=cl),
             eye(doc, "r", xr + dx, y, rx, ry, 1, cl=cl))


def face_ink(ramp, xml):
    """Contact shadows take a dark shade of the skin they fall on (spec 03, Shader 4); the ink helpers draw them for honey skin."""
    return xml.replace("#C46A1E", ramp["brow_shadow"]).replace("#C2661F", ramp["mouth_shadow"])


def brow_pair(doc, kind, y=0, dx=0, w=7.0):
    """Eyebrow families from spec 5.3 (all single quadratic capsules)."""
    kinds = {
        # concave-up pleading scoop: outer end low, inner end high
        "worry": ((28, 41), (40, 38.5), (49, 29.5)),
        "worry-steep": ((27, 42), (38, 38), (49, 26)),
        # concave-down surprise arch
        "arch": ((30, 36), (43, 22), (56, 34)),
        "arch-high": ((30, 33), (43, 19), (56, 31)),
        # determined / angry: inner end low
        "angry": ((27, 28.5), (41, 32.5), (55, 42.5)),
        "angry-steep": ((26, 27), (40, 31), (55, 44)),
    }
    a, c, b = kinds[kind]
    l = [(a[0] + dx, a[1] + y), (c[0] + dx, c[1] + y), (b[0] + dx, b[1] + y)]
    r = [(128 - p[0], p[1]) for p in l]
    return G("layer-eyebrows",
             G("brow-left", brow(doc, "brow-l", l[0], l[1], l[2], w)),
             G("brow-right", brow(doc, "brow-r", r[0], r[1], r[2], w)))


def frown(doc, kind="small", y=0, name="mouth"):
    kinds = {
        "tiny": ((54, 93), (64, 85), (74, 93), 6.6),
        "small": ((52, 94), (64, 81), (76, 94), 7.0),
        "wide": ((47, 98), (64, 75), (81, 98), 7.0),
    }
    a, c, b, w = kinds[kind]
    return G("layer-mouth", mouth_q(doc, name, (a[0], a[1] + y), (c[0], c[1] + y), (b[0], b[1] + y), w))


def flat_mouth(doc, p0=(48, 92), p1=(80, 92), bend=0.0, w=7.0, name="mouth"):
    c = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + bend)
    return G("layer-mouth", mouth_q(doc, name, p0, c, p1, w))


def open_oval_mouth(doc, cx, cy, rx, ry, tongue=True, name="mouth", teeth=False):
    d = oval_d(cx, cy, rx, ry)
    inner = tongue_ellipse(cx, cy + ry * 0.68, rx * 0.78, ry * 0.5) if tongue else ""
    return G("layer-mouth", cavity(doc, name, d, inner))


def sweat_drop(doc, T, L=16, r=5.8, d=(0, 1)):
    xml, C = liquid_drop(doc, T, d, L, r)
    n = getattr(doc, "_sweat_n", 0) + 1
    doc._sweat_n = n  # ids must be unique per file (lint: duplicate-id)
    return G("layer-sweat" if n == 1 else f"layer-sweat-{n}", xml)


def chevron_eyes(doc, y=0, sw=7.0, dx=0):
    L = [(32 + dx, 46 + y), (50 + dx, 57 + y), (32 + dx, 68 + y)]
    R = [(128 - p[0], p[1]) for p in L]

    def pl(pts):
        return "M " + " L ".join(f"{f(x)} {f(y_)}" for x, y_ in pts)
    return G("layer-eyes",
             G("eye-left", ink_path(doc, "eye-l", pl(L), sw, "#C46A1E", (-1.5, -0.6))),
             G("eye-right", ink_path(doc, "eye-r", pl(R), sw, "#C46A1E", (1.5, -0.6))))


def closed_arcs(doc, y=0, down=False, w=6.2, xl=44, xr=84, span=13.5, rise=11):
    """Tier-3 open-ended closed eyes. up arcs (arch) by default; down => lowered lids."""
    # spec 14.2 closed-eye scale (matches lane A's CLOSED_*); the base shift keeps each arc's visual centre in place
    span2, rise2, w = span * 0.83, rise * 0.8, w * 0.8
    out = []
    for nm, cx in (("l", xl), ("r", xr)):
        if down:
            b = 52 + y + 0.2375 * (rise - rise2)
            p0, c, p1 = (cx - span2, b - rise2 * 0.15), (cx, b + rise2 * 1.4), (cx + span2, b - rise2 * 0.15)
        else:
            b = 60 + y - 0.5 * (rise - rise2)
            p0, c, p1 = (cx - span2, b), (cx, b - rise2 * 2), (cx + span2, b)
        out.append(G(f"eye-{'left' if nm == 'l' else 'right'}", ink_quad(doc, f"eye-{nm}", p0, c, p1, w, "#C46A1E")))
    return G("layer-eyes", *out)


def halflid_eyes(doc, y=54, w=6.0, lid=True):
    """Heavy-lidded downcast eyes: lower part of the glossy lens under a plum lid capsule."""
    eye_defs(doc)
    out = []
    for nm, cx, side in (("l", 44, -1), ("r", 84, 1)):
        # lid line slopes down toward the outer corner (sad)
        if side < 0:
            a, b = (cx - 12, y - 4.0), (cx + 12, y - 9.5)
        else:
            a, b = (cx - 12, y - 9.5), (cx + 12, y - 4.0)
        slope = (b[1] - a[1]) / (b[0] - a[0])

        def yl(x):
            return a[1] + slope * (x - a[0])
        poly = f"M {f(cx - 14)} {f(yl(cx - 14))} L {f(cx + 14)} {f(yl(cx + 14))} L {f(cx + 14)} {f(y + 20)} L {f(cx - 14)} {f(y + 20)} Z"
        doc.d(f"clip-lid-{nm}", f'<clipPath id="@clip-lid-{nm}"><path d="{poly}" /></clipPath>')
        doc.d(f"clip-eye-{nm}", f'<clipPath id="@clip-eye-{nm}"><ellipse cx="{cx}" cy="{y}" rx="8.6" ry="11.6" /></clipPath>')
        lens = (f'<g clip-path="url(#@clip-lid-{nm})">\n'
                f'        <ellipse cx="{f(cx)}" cy="{f(y)}" rx="8.6" ry="11.6" fill="url(#@eye-base)" />\n'
                f'        <g clip-path="url(#@clip-eye-{nm})"><ellipse cx="{f(cx)}" cy="{f(y + 7.2)}" rx="6.8" ry="5.5" fill="url(#@eye-berry)" /></g>\n'
                f'        <ellipse cx="{f(cx - 2.2)}" cy="{f(y - 1.2)}" rx="2.5" ry="3.1" transform="rotate(-20 {f(cx - 2.2)} {f(y - 1.2)})" fill="url(#@catchlight)" />\n'
                f'        <circle cx="{f(cx + 3.6)}" cy="{f(y + 5.6)}" r="1.5" fill="#FFFDF8" fill-opacity="0.88" />\n'
                f'      </g>')
        lid_ink = ink_quad(doc, f"lid-{nm}", (a[0] - 1, a[1] - 0.5 + (0 if side < 0 else 0)), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 0.8), (b[0] + 1, b[1]), w, "#C46A1E")
        out.append(G(f"eye-{'left' if nm == 'l' else 'right'}", lens, f'<g class="sm-lid">{lid_ink}</g>') if lid else G(f"eye-{'left' if nm == 'l' else 'right'}", lens))
    return G("layer-eyes", *out)


def on_face(xml):
    """Cuts temple sweat at the outline: the stream starts just outside the face and its shadow never tints the background."""
    return f'<g clip-path="url(#@clip-face)">\n      {xml}\n    </g>'


def cheek_blush(doc, ys=80, strength=0.32, rx=14, ry=10.5, xs=(25.5, 102.5)):
    return "\n      ".join(blush(doc, x, ys, rx, ry, strength) for x in xs)


def face(doc, ramp=YELLOW, blush_y=None, blush_strength=0.32, extra="", **kw):
    ex = cheek_blush(doc, blush_y, blush_strength, **kw) if blush_y else ""
    doc.add(face_sphere(doc, ramp, ex + extra))


def tongue_in_mouth(mouth, cx, w, h, inset=4.2, rot_fill="url(#@tongue)"):
    """A complete rounded tongue that rests on the lower lip: its base follows the mouth's lower contour, inset by the
    lip rim plus a small gap, so it never runs into (or gets cut by) the lip line. mouth must end in a cubic lower lip."""
    nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", mouth)]
    # the lower lip is the last cubic: start point = end of the previous segment
    x0, y0 = nums[-8], nums[-7]
    c1x, c1y, c2x, c2y, ex, ey = nums[-6:]

    def lip_y(x):
        best = None
        for k in range(401):
            t = k / 400
            a, b, c, e = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
            px = a * x0 + b * c1x + c * c2x + e * ex
            if best is None or abs(px - x) < best[0]:
                best = (abs(px - x), a * y0 + b * c1y + c * c2y + e * ey)
        return best[1]
    xl, xr = cx - w, cx + w
    yl, ym, yr = lip_y(xl) - inset, lip_y(cx) - inset, lip_y(xr) - inset
    ctrl = 2 * ym - (yl + yr) / 2
    top = h * 1.33
    path = (f"M {f(xl)} {f(yl)} C {f(xl)} {f(yl - top)} {f(xr)} {f(yr - top)} {f(xr)} {f(yr)} "
            f"Q {f(cx)} {f(ctrl)} {f(xl)} {f(yl)} Z")
    crest = (yl + yr) / 2 - 0.75 * top
    # the crease starts just under the crest, so its round cap stays on the tongue
    crease = f'<path d="M {f(cx)} {f(crest + 0.9)} Q {f(cx + 0.4)} {f(ym - h * 0.5)} {f(cx)} {f(ym - 1.2)}" fill="none" stroke="#DB4A55" stroke-opacity="0.45" stroke-width="1.1" stroke-linecap="round" />'
    return f'      <path d="{path}" fill="{rot_fill}" />\n      {crease}'


# ============================================================================= FACE CONCERNED
@emoji("1f615", "concerned")
def e_1f615():
    d = new("1f615", "confused face on a lineless circular honey-gold sphere with level eyebrows over glossy plum eyes and a small lopsided frown.")
    face(d)
    d.add(std_eyes(d, 53))
    d.add(G("layer-eyebrows",
            G("brow-left", brow(d, "brow-l", (29, 34), (41, 30), (53, 33), 6.8)),
            G("brow-right", brow(d, "brow-r", (75, 33), (87, 30), (99, 34), 6.8))))
    # the right corner drops lower than the left: a curve, unlike 1fae4's straight slant
    d.add(G("layer-mouth", mouth_q(d, "mouth", (48, 90), (66, 78), (81, 99), 7.0)))
    return d


@emoji("1fae4", "concerned")
def e_1fae4():
    d = new("1fae4", "face with diagonal mouth on a lineless circular honey-gold sphere with glossy plum eyes, and a long slanted skeptical mouth capsule.")
    face(d)
    d.add(std_eyes(d, 52))
    d.add(G("layer-mouth", mouth_q(d, "mouth", (42, 96), (62, 90), (86, 79), 7.2)))
    return d


@emoji("1f61f", "concerned")
def e_1f61f():
    d = new("1f61f", "worried face on a lineless circular honey-gold sphere with glossy plum eyes under concave-up worried brows and a small sculpted frown.")
    face(d)
    d.add(std_eyes(d, 54))
    d.add(brow_pair(d, "worry", y=1))
    d.add(frown(d, "small", 1))
    return d


@emoji("1f641", "concerned")
def e_1f641():
    d = new("1f641", "slightly frowning face on a lineless circular honey-gold sphere with glossy plum eyes and a small downturned sculpted mouth.")
    face(d)
    d.add(std_eyes(d, 52))
    d.add(frown(d, "tiny", 2))
    return d


@emoji("2639", "concerned")
def e_2639():
    d = new("2639", "frowning face on a lineless circular honey-gold sphere with glossy plum eyes and a wide sculpted frown.")
    face(d)
    d.add(std_eyes(d, 52))
    d.add(frown(d, "wide", 0))
    return d


@emoji("1f62e", "concerned")
def e_1f62e():
    d = new("1f62e", "face with open mouth on a lineless circular honey-gold sphere with glossy plum eyes, raised surprise arch brows, and a rounded open mouth with a coral tongue.")
    face(d)
    d.add(std_eyes(d, 56))
    d.add(brow_pair(d, "arch", y=1))
    d.add(open_oval_mouth(d, 64, 91, 11.5, 14.5))
    return d


@emoji("1f62f", "concerned")
def e_1f62f():
    d = new("1f62f", "hushed face on a lineless circular honey-gold sphere with glossy plum eyes, gentle worried brows, and a small round open mouth.")
    face(d)
    d.add(std_eyes(d, 54))
    d.add(brow_pair(d, "worry", y=1))
    d.add(open_oval_mouth(d, 64, 91, 7.8, 9.6, tongue=False))
    return d


@emoji("1f632", "concerned")
def e_1f632():
    d = new("1f632", "astonished face on a lineless circular honey-gold sphere with oversized wide glossy eyes, high arched brows, rosy cheeks, and a big round open mouth.")
    face(d, blush_y=82, blush_strength=0.3)
    d.add(G("layer-eyes", eye(d, "l", 41, 55, 12.5, 15.2, -1), eye(d, "r", 87, 55, 12.5, 15.2, 1)))
    d.add(brow_pair(d, "arch-high", y=-1, dx=-3))
    d.add(open_oval_mouth(d, 64, 92, 12.5, 14.5))
    return d


@emoji("1f633", "concerned")
def e_1f633():
    d = new("1f633", "flushed face on a lineless circular honey-gold sphere with wide round white eyes with glossy plum irises looking straight ahead, high brows, strong rosy cheek blush, and a flat mouth.",
            layout=Layout(brow_w=4.7, brow_len=0.85, brow=(2, 3), eye=(2, 2), mouth=4, blush=5))
    face(d, blush_y=79, blush_strength=0.7, rx=17, ry=12, xs=(23, 105))
    d.add(G("layer-eyes", eye_wide(d, "l", 42, 51.5, 15, 16, 8.55), eye_wide(d, "r", 86, 51.5, 15, 16, 8.55)))
    d.add(brow_pair(d, "arch-high", y=-3, dx=-2))
    d.add(flat_mouth(d, (47, 95), (81, 95), 0, 7.0))
    return d


def smooth_path(q, closed=True):
    n = len(q)
    at = (lambda i: q[i % n]) if closed else (lambda i: q[max(0, min(n - 1, i))])
    d = f"M {f(q[0][0])} {f(q[0][1])}"
    for i in range(n if closed else n - 1):
        a, b, c, e = at(i - 1), at(i), at(i + 1), at(i + 2)
        d += (f" C {f(b[0] + (c[0] - a[0]) / 6)} {f(b[1] + (c[1] - a[1]) / 6)} "
              f"{f(c[0] - (e[0] - b[0]) / 6)} {f(c[1] - (e[1] - b[1]) / 6)} {f(c[0])} {f(c[1])}")
    return d + (" Z" if closed else "")


def fisheye(p, k=1.4, c=(64, 51), to=(64, 58.5), scale=(1.03, 0.94), r=56):
    """Barrel distortion about c, a point between the eyes: enlarged 1 + k times at c, shrunk towards the rim at radius r."""
    dx, dy = p[0] - c[0], p[1] - c[1]
    m = (1 + k) / (1 + k * math.hypot(dx, dy) / r)
    return to[0] + dx * m * scale[0], to[1] + dy * m * scale[1]


def fisheye_oval(cx, cy, rx, ry, n=24):
    turn = 2 * math.pi / n
    return [fisheye((cx + rx * math.cos(i * turn), cy + ry * math.sin(i * turn))) for i in range(n)]


def fisheye_head():
    """An egg with the broad end up, so the face is widest where the lens enlarges most: at the eyes."""
    turn = math.pi / 12
    return [fisheye((64 + 54 * math.cos(i * turn) * (1 - 0.19 * math.sin(i * turn)), 64 + 63 * math.sin(i * turn))) for i in range(24)]


def extent(q):
    xs, ys = [p[0] for p in q], [p[1] for p in q]
    return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2


def fisheye_eye(doc, name, cx, cy, rx, ry, iris, pr):
    q = fisheye_oval(cx, cy, rx, ry)
    ex, ey, ew, eh = extent(q)
    ix, iy = fisheye(iris)
    return eye_wide(doc, name, ex, ey, ew, eh, pr, look=(ix - ex, iy - ey), outline=smooth_path(q))


@emoji("1faea", "concerned")
def e_1faea():
    d = new("1faea", "distorted face: a honey-gold head swollen at eye level by a fisheye lens and shrinking towards the chin, two huge bulging white eyes that almost meet, their glossy plum irises looking up, short, thin raised brows bent by the lens, and a tiny round open mouth.")
    head = fisheye_head()
    hx, hy, hw, hh = extent(head)
    # bry covers the whole bounce gradient: the stock ellipse cuts it off mid-fade and leaves a line under the eyes
    d.add(G("layer-face", volume(d, "face", [f'<path d="{smooth_path(head)}" />'], dict(YELLOW, bry=46), (hx - hw, hy - hh, 2 * hw, 2 * hh))))
    d.add(G("layer-eyes",
            fisheye_eye(d, "l", 44.4, 56, 18.4, 20.5, (48.6, 48.4), 10.4),
            fisheye_eye(d, "r", 83.6, 56, 18.4, 20.5, (79.4, 48.4), 10.4)))
    brow_l = [(36.5, 30.5), (44.5, 20.5), (55, 26.8)]
    d.add(G("layer-eyebrows",
            brow(d, "brow-l", *map(fisheye, brow_l), 4.7),
            brow(d, "brow-r", *(fisheye(mirror(p)) for p in brow_l), 4.7)))
    d.add(G("layer-mouth", cavity(d, "mouth", smooth_path(fisheye_oval(64, 91.5, 6, 9.5)))))
    return d


@emoji("1f626", "concerned")
def e_1f626():
    d = new("1f626", "frowning face with open mouth on a lineless circular honey-gold sphere with glossy plum eyes and an arched open frowning mouth with a coral tongue.")
    face(d)
    d.add(std_eyes(d, 52))
    mouth = "M 45 99 C 45 85 53 78 64 78 C 75 78 83 85 83 99 C 75 95.5 53 95.5 45 99 Z"
    d.add(G("layer-mouth", cavity(d, "mouth", mouth, tongue_in_mouth(mouth, 64, 12, 6.4))))
    return d


@emoji("1f627", "concerned")
def e_1f627():
    d = new("1f627", "anguished face on a lineless circular honey-gold sphere with glossy plum eyes under steep worried brows and a wide open frowning mouth with an upper tooth bar and coral tongue.")
    face(d)
    d.add(std_eyes(d, 54))
    d.add(brow_pair(d, "worry-steep", y=1))
    # taller mouth so the tooth bar and the tongue each get their own band (tongue no longer collides with the teeth)
    mouth = "M 40 105 C 40 85 50 76 64 76 C 78 76 88 85 88 105 C 78 101.4 50 101.4 40 105 Z"
    # the bar runs past the lip on top and sides and the mouth clip trims it, so no cavity shows above the teeth
    inner = teeth_bar("M 30 70 L 98 70 L 98 91 C 84 82.2 44 82.2 30 91 Z", "M 30 91 C 44 82.2 84 82.2 98 91 L 98 94 C 84 85.2 44 85.2 30 94 Z") + "\n" + tongue_in_mouth(mouth, 64, 13, 5.6)
    d.add(G("layer-mouth", cavity(d, "mouth", mouth, inner)))
    return d


@emoji("1f628", "concerned")
def e_1f628():
    d = new("1f628", "fearful face on a lineless circular honey-gold sphere with oversized glossy plum eyes, steep worried brows, and an open trembling frown showing a lower coral tongue.")
    face(d)
    d.add(G("layer-eyes", eye(d, "l", 41, 55, 12.5, 14.8, -1), eye(d, "r", 87, 55, 12.5, 14.8, 1)))
    d.add(brow_pair(d, "worry-steep", y=-1, dx=-1))
    mouth = "M 45 99 C 45 85 53 79 64 79 C 75 79 83 85 83 99 C 75 96 53 96 45 99 Z"
    d.add(G("layer-mouth", cavity(d, "mouth", mouth, tongue_in_mouth(mouth, 64, 11, 6.2))))
    return d


@emoji("1f630", "concerned")
def e_1f630():
    d = new("1f630", "anxious face with sweat on a lineless circular honey-gold sphere with glossy plum eyes, worried brows, a small open frowning mouth, and a glossy blue sweat stream running down the temple.")
    face(d)
    # cold sweat beads at the hairline and runs down the temple as one wet stream hugging the face contour
    d.add(G("layer-sweat", on_face(liquid_stream(d, (106.5, 25.5), (114, 41), (110.5, 58), 1.4, 5.4, side=1, root="#3DBBFF"))))
    d.add(std_eyes(d, 55))
    d.add(brow_pair(d, "worry", y=2))
    mouth = "M 47 99 C 47 86 54 80.5 64 80.5 C 74 80.5 81 86 81 99 C 74 96 54 96 47 99 Z"
    d.add(G("layer-mouth", cavity(d, "mouth", mouth, tongue_ellipse(64, 100.5, 10.5, 7.6))))
    return d


@emoji("1f625", "concerned")
def e_1f625():
    d = new("1f625", "sad but relieved face on a lineless circular honey-gold sphere with glossy plum eyes, worried brows, a small sculpted frown, and a glossy blue sweat stream running down the temple into a bead.")
    face(d)
    d.add(std_eyes(d, 55))
    d.add(brow_pair(d, "worry", y=2))
    d.add(frown(d, "tiny", 2))
    # one bead of sweat slides from the hairline down the right temple, hugging the face (spec 5.4b)
    d.add(G("layer-sweat", on_face(liquid_stream(d, (102.5, 20), (112.5, 35), (111, 52), 1.3, 5.0, side=1, root="#3DBBFF"))))
    return d


@emoji("1f622", "concerned")
def e_1f622():
    d = new("1f622", "crying face on a lineless circular honey-gold sphere with glossy plum eyes, sad worried brows, a small frown, and one big glossy tear rolling down the cheek.")
    face(d)
    # one tear slips out from under the lid and rolls down the cheek into a bead
    d.add(G("layer-tears", liquid_stream(d, (40, 62), (31, 68), (29, 87), 1.5, 5.6, side=-1)))
    d.add(std_eyes(d, 53))
    d.add(brow_pair(d, "worry", y=1))
    d.add(frown(d, "tiny", 3))
    return d


@emoji("1f616", "concerned")
def e_1f616():
    d = new("1f616", "confounded face on a lineless circular honey-gold sphere with squeezed chevron eyes and a wobbly wavy mouth.")
    face(d)
    d.add(chevron_eyes(d, y=-2))
    d.add(G("layer-mouth", ink_path(d, "mouth", "M 38 96 C 45 86 53 86 60 93 S 76 101 90 90", 7.0, "#C2661F")))
    return d


@emoji("1f623", "concerned")
def e_1f623():
    d = new("1f623", "persevering face on a lineless circular honey-gold sphere with squeezed chevron eyes and a wide strained frown.")
    face(d)
    d.add(chevron_eyes(d, y=-2))
    d.add(G("layer-mouth", mouth_q(d, "mouth", (44, 100), (64, 80), (84, 100), 7.4)))
    return d


@emoji("1f61e", "concerned")
def e_1f61e():
    d = new("1f61e", "disappointed face on a lineless circular honey-gold sphere with downturned closed eyes and a small sculpted frown.")
    face(d)
    # no brows: closed arcs under brows read as two stacked bars per eye (spec 5.2, 14.2)
    d.add(closed_arcs(d, y=4, down=True, w=6.2))
    d.add(frown(d, "small", 4))
    return d


@emoji("1f613", "concerned")
def e_1f613():
    d = new("1f613", "downcast face with sweat on a lineless circular honey-gold sphere with heavy-lidded glossy eyes, worried brows, a small frown, and a glossy blue sweat stream running down the temple into a bead.")
    face(d)
    d.add(halflid_eyes(d, 58, lid=False))  # brows act as the lids; a lid stroke would read as a second brow
    d.add(brow_pair(d, "worry", y=3))
    d.add(frown(d, "tiny", 4))
    d.add(G("layer-sweat", on_face(liquid_stream(d, (25.5, 20), (15.5, 35), (17, 52), 1.3, 5.0, side=-1))))
    return d


@emoji("1f629", "concerned")
def e_1f629():
    d = new("1f629", "weary face on a lineless circular honey-gold sphere with heavy, drooping half-lidded glossy eyes under slanted worried brows and a wide wailing open mouth with a coral tongue.")
    face(d)
    # half-lidded (brows act as the lids, no lid stroke) so it no longer reads as a copy of the wide-eyed fearful face
    d.add(halflid_eyes(d, 57, lid=False))
    d.add(brow_pair(d, "worry-steep", y=2))
    mouth = "M 40 103 C 40 86 50 77 64 77 C 78 77 88 86 88 103 C 78 97 50 97 40 103 Z"
    d.add(G("layer-mouth", cavity(d, "mouth", mouth, tongue_in_mouth(mouth, 64, 14, 8.0))))
    return d


@emoji("1f62b", "concerned")
def e_1f62b():
    d = new("1f62b", "tired face on a lineless circular honey-gold sphere with squeezed chevron eyes and a wide strained grimace baring two clenched rows of teeth with a dark bite line between them, framed by a plum lip rim.")
    face(d)
    d.add(chevron_eyes(d, y=-4))
    mouth = "M 33 99 Q 64 68 95 99 Q 64 112 33 99 Z"
    # clenched grimace: two tooth rows with short tooth ticks inset from the rim and gap, split by a curved dark bite gap, framed by a wide plum rim
    # (a single white lens with one seam read as a pasted blob)
    def _edge(x, c0, c1, c2, x0=33.0, x1=95.0, ctrl=64.0):
        # y on the quadratic x(t) = x0..x1 with control x=ctrl (x(t) is linear here since ctrl is the midpoint)
        t = (x - x0) / (x1 - x0)
        return (1 - t) ** 2 * c0 + 2 * t * (1 - t) * c1 + t * t * c2
    rim, gap = 2.7, 1.7  # half rim width / half bite-gap width, plus a small margin so ticks never touch either
    segs = []
    for x in (46, 55, 64, 73, 82):
        yu, ym, yl = _edge(x, 99, 68, 99), _edge(x, 99.5, 91, 99.5), _edge(x, 99, 112, 99)
        for a, b in ((yu + rim + 1.4, ym - gap - 1.4), (ym + gap + 1.4, yl - rim - 1.4)):
            if b - a > 2.0:
                segs.append(f'<path d="M {x} {a:.1f} L {x} {b:.1f}" />')
    divs = ('<g fill="none" stroke="#C9B6D6" stroke-opacity="0.6" stroke-width="1.1" stroke-linecap="round">' + "".join(segs) + '</g>')
    inner = ('      <path d="M 33 99 Q 64 68 95 99 Q 64 112 33 99 Z" fill="url(#@teeth)" />\n'
             f'      {divs}\n'
             '      <path d="M 33 99.5 Q 64 91 95 99.5" fill="none" stroke="#5C1D2C" stroke-width="3.4" stroke-linecap="round" />')
    d.add(G("layer-mouth", cavity(d, "mouth", mouth, inner, seam_w=5.4)))
    return d


# ----------------------------------------------------------------------------- shared helpers for props
def scaled_layers(doc, start, s, ty, tx=None):
    """Wrap every layer added since `start` in a uniform scale so face + props fit inside the 4..124 trim zone."""
    tx = 64 - 64 * s if tx is None else tx
    inner = "\n\n".join(doc.layers[start:])
    doc.layers[start:] = [f'<g id="layer-fit" transform="translate({f(tx)} {f(ty)}) scale({f(s)})">\n{inner}\n  </g>']


def circles_shapes(cs):
    return [f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" />' for x, y, r in cs]


def cbox(cs):
    x0 = min(x - r for x, y, r in cs)
    y0 = min(y - r for x, y, r in cs)
    x1 = max(x + r for x, y, r in cs)
    y1 = max(y + r for x, y, r in cs)
    return (x0, y0, x1 - x0, y1 - y0)


def cloud(doc, name, cs, ramp=WHITE, shadow="#C46A1E", shadow_op=0.18):
    blur_filters(doc)
    sh = "".join(circles_shapes(cs))
    out = f'<g transform="translate(1.2 1.8)" fill="{shadow}" fill-opacity="{f(shadow_op)}" filter="url(#@blur-shadow)">{sh}</g>\n    ' if shadow else ""
    return out + volume(doc, name, circles_shapes(cs), ramp, cbox(cs))


def shadow_path(doc, d, dx=1.2, dy=1.8, color="#C46A1E", op=0.2, blur="blur-shadow"):
    blur_filters(doc)
    return f'<path d="{d}" transform="translate({f(dx)} {f(dy)})" fill="{color}" fill-opacity="{f(op)}" filter="url(#@{blur})" />'


def on_heart(xml, name):
    """Keep a contact shadow on the heart() called `name` that it falls on (spec 12.8)."""
    return f'<g clip-path="url(#@clip-{name})">{xml}</g>'


def pbox(pts, pad=0):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return (min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad)


# ============================================================================= FACE NEGATIVE
def neutral_steam_fold(a, b, side, sweep, w):
    (ax, ay, ar), (bx, by, br) = a, b
    D = math.hypot(bx - ax, by - ay)
    base = math.atan2(by - ay, bx - ax)
    half = math.acos((ar * ar + D * D - br * br) / (2 * ar * D))
    # y grows downward, so the upper notch is the one with the smaller sine
    t0, k = min(((base + s * half, -s) for s in (-1, 1)), key=lambda t: side * math.sin(t[0]))
    outer, inner = [], []
    for i in range(13):
        u = i / 12
        t = t0 + k * math.radians(sweep) * u
        h = w * math.sin(math.pi * u ** 0.7)
        outer.append((ax + (ar + h) * math.cos(t), ay + (ar + h) * math.sin(t)))
        inner.append((ax + ar * math.cos(t), ay + ar * math.sin(t)))
    return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in outer + inner[::-1]) + " Z"


@emoji("1f624", "negative")
def e_1f624():
    d = new("1f624", "face with steam from nose on a lineless circular honey-gold sphere with glossy plum eyes under determined inward-slanting brows, a firm small frown, and two white jets of steam that shoot out of the nostrils and swell into clouds with soft billow folds over the cheeks.")
    face(d)
    d.add(std_eyes(d, 54))
    d.add(brow_pair(d, "angry", y=1))
    d.add(G("layer-mouth", mouth_q(d, "mouth", (52, 102), (64, 91), (76, 102), 7.0)))
    # each jet leaves a nostril as a thin stream and swells into a puff on the cheek, one outline with no gap at the nose
    def jet(k):
        x = lambda v: 64 + k * (v - 64)
        path = (f"M {f(x(69))} 74.5 C {f(x(76))} 77.5 {f(x(84))} 79 {f(x(93))} 78 L {f(x(95))} 95 C {f(x(86))} 92 {f(x(76))} 86 {f(x(66.5))} 79.5 "
                f"A 2.9 2.9 0 0 {1 if k > 0 else 0} {f(x(69))} 74.5 Z")
        puffs = [(x(93), 87, 9), (x(101), 79.5, 9.2), (x(111), 88, 8.2), (x(103), 95.5, 8.4)]
        shapes = [f'<path d="{path}" />'] + circles_shapes(puffs)
        side = "r" if k > 0 else "l"
        x0 = 66 if k > 0 else 7
        return (f'<g clip-path="url(#@clip-face)"><g transform="translate(1 1.8)" fill="#C46A1E" fill-opacity="0.24" filter="url(#@blur-shadow)">{"".join(shapes)}</g></g>\n    '
                + volume(d, f"steam-{side}", shapes, WHITE, (x0, 70, 55, 34))
                + f'\n    <path d="{neutral_steam_fold(puffs[1], puffs[2], 1, 60, 1.8)} {neutral_steam_fold(puffs[0], puffs[3], -1, 55, 1.8)}" fill="#A7B2DB" fill-opacity="0.8" />')
    blur_filters(d)
    d.add(G("layer-steam", jet(-1), jet(1)))
    d.add('<g id="layer-nostrils" fill="#8A3A24"><ellipse cx="59.6" cy="75.6" rx="2.6" ry="2" transform="rotate(-18 59.6 75.6)" /><ellipse cx="68.4" cy="75.6" rx="2.6" ry="2" transform="rotate(18 68.4 75.6)" /></g>')
    return d


@emoji("1f621", "negative")
def e_1f621():
    d = new("1f621", "enraged face on a lineless circular crimson-ramp sphere with glossy plum eyes under steep furious brows and a wide shouting open mouth baring an upper tooth bar.")
    face(d, RED_FACE)
    d.add(std_eyes(d, 55))
    d.add(face_ink(RED_FACE, brow_pair(d, "angry-steep", y=3)))
    mouth = "M 38 99 C 38 84 49 77 64 77 C 79 77 90 84 90 99 C 80 93 48 93 38 99 Z"
    # the bar runs past the lip on top and sides and the mouth clip trims it, so no cavity shows above the teeth
    inner = teeth_bar("M 30 70 L 98 70 L 98 92 C 84 83.5 44 83.5 30 92 Z", "M 30 92 C 44 83.5 84 83.5 98 92 L 98 95 C 84 86.5 44 86.5 30 95 Z") + "\n" + tongue_ellipse(64, 99, 14, 7.6)
    d.add(G("layer-mouth", face_ink(RED_FACE, cavity(d, "mouth", mouth, inner))))
    return d


@emoji("1f620", "negative")
def e_1f620():
    d = new("1f620", "angry face on a lineless circular tangerine-vermilion sunset sphere with glossy plum eyes under determined inward-slanting brows and a firm sculpted frown.")
    face(d, ANGRY)
    d.add(std_eyes(d, 55))
    d.add(brow_pair(d, "angry", y=3))
    d.add(frown(d, "small", 6))
    return d


def symbol_bar(doc):
    bar = round_poly([(32, 81.5), (96, 81.5), (96, 104.5), (32, 104.5)], 10)
    doc.d("bar-grad", """<linearGradient id="@bar-grad" x1="46%" y1="0%" x2="54%" y2="100%">
      <stop offset="0%" stop-color="#2E1420" />
      <stop offset="60%" stop-color="#3B1A2E" />
      <stop offset="100%" stop-color="#6E3434" />
    </linearGradient>""")
    doc.d("clip-bar", f'<clipPath id="@clip-bar"><path d="{bar}" /></clipPath>')
    blur_filters(doc)
    sym = ('<g transform="translate(2.1 0)"><g fill="none" stroke="#FFE4EE" stroke-width="2.35" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M 42.8 87.5 L 41.4 98.5 M 47.8 87.5 L 46.4 98.5 M 39.2 91 L 49.8 91 M 38.4 95.2 L 49 95.2" />'
           '<path d="M 58.6 87.8 L 58.6 98.2 M 54.2 90.4 L 63 95.6 M 54.2 95.6 L 63 90.4" />'
           '<path d="M 70.6 87.4 L 70.6 94" />'
           '<path d="M 78.6 90.2 C 78.6 86.8 85.4 86.8 85.4 89.8 C 85.4 92.3 82 92.4 82 94.4" />'
           '</g>'
           '<g fill="#FFE4EE">'
           '<circle cx="70.6" cy="98.2" r="1.45" />'
           '<circle cx="82" cy="98.2" r="1.45" />'
           '</g></g>')
    return f'''<path d="{bar}" transform="translate(0 1.4)" fill="#C2661F" fill-opacity="0.2" filter="url(#@blur-shadow)" />
    <path d="{bar}" fill="url(#@bar-grad)" />
    <g clip-path="url(#@clip-bar)">
      <path d="M 38 84 L 90 84" stroke="#8C5978" stroke-opacity="0.5" stroke-width="2.4" stroke-linecap="round" filter="url(#@blur-ridge)" />
      {sym}
    </g>'''


@emoji("1f92c", "negative")
def e_1f92c():
    d = new("1f92c", "face with symbols on mouth on a lineless circular crimson-ramp sphere with glossy plum eyes under furious brows and a plum censor bar over the mouth bursting with pink swear symbols.")
    face(d, RED_FACE)
    d.add(std_eyes(d, 55))
    d.add(face_ink(RED_FACE, brow_pair(d, "angry-steep", y=3)))
    d.add(G("layer-mouth", face_ink(RED_FACE, symbol_bar(d))))
    return d


HORN_L = "M 20 38 C 8 26 7.5 11 16 -0.5 Q 21.5 -7 23 1 C 26 11 35 18 50 22 Z"
HORN_R = "M 108 38 C 120 26 120.5 11 112 -0.5 Q 106.5 -7 105 1 C 102 11 93 18 78 22 Z"
HORN = dict(
    base=[(0, "#E6BAFF"), (30, "#B06BFF"), (62, "#7A3DE6"), (88, "#4D24A8"), (100, "#401C8C")],
    bounce=[(0, "#DE6BFF", 0.55), (46, "#DE6BFF", 0.22), (100, "#DE6BFF", 0)],
)


def creature_mark(p0, c, p1, w):
    """Curved groove, w wide at its root p0 and running out to a point at p1."""
    n0, n1 = _unit((p0[1] - c[1], c[0] - p0[0])), _unit((p0[1] - p1[1], p1[0] - p0[0]))
    a, b = [(p0[0] + k * n0[0] * w / 2, p0[1] + k * n0[1] * w / 2) for k in (1, -1)]
    ca, cb = [(c[0] + k * n1[0] * w * 0.36, c[1] + k * n1[1] * w * 0.36) for k in (1, -1)]
    return f"M {pt(a)} Q {pt(ca)} {pt(p1)} Q {pt(cb)} {pt(b)} Z"


def creature_marks(clip, color, op, *marks):
    return f'<g {clip} fill="{color}" fill-opacity="{f(op)}">' + "".join(f'<path d="{m}" />' for m in marks) + "</g>"


def creature_horn_ridges(color, op, dx=0, dy=0):
    """Growth rings rooted on the outer edge of both horns, clipped to the horn-l and horn-r volumes."""
    rings = [((9, 7.5), (17, 12.5), (23, 8.2), 2.2), ((8, 17), (18, 22), (26.5, 14), 2.6), ((10, 27), (22, 29), (31, 18.8), 3.0)]
    left = [creature_mark(*[(x + dx, y + dy) for x, y in ring[:3]], ring[3]) for ring in rings]
    return (creature_marks('clip-path="url(#@clip-horn-l)"', color, op, *left)
            + creature_marks('clip-path="url(#@clip-horn-r)"', color, op, *[mirror_d(m) for m in left]))


def devil_horns(doc):
    return G("layer-horns",
             volume(doc, "horn-l", [f'<path d="{HORN_L}" />'], HORN, (8, -4, 44, 40)),
             volume(doc, "horn-r", [f'<path d="{HORN_R}" />'], HORN, (76, -4, 44, 40)),
             creature_horn_ridges("#401C8C", 0.42))


@emoji("1f608", "negative")
def e_1f608():
    d = new("1f608", "smiling face with horns on a lineless circular violet-ramp sphere with two curved round-tipped violet horns with growth ridges, glossy plum eyes under mischievous slanted brows, and a wide open grin with a tooth bar and coral tongue.")
    start = len(d.layers)
    d.add(devil_horns(d))
    face(d, PURPLE_FACE)
    d.add(std_eyes(d, 55))
    d.add(face_ink(PURPLE_FACE, brow_pair(d, "angry", y=3, w=7.0)))
    grin = "M 38 81 C 38 79 40 77.5 42.5 77.9 Q 64 81 85.5 77.9 C 88 77.5 90 79 90 81 C 89 96 79 105 64 105 C 49 105 39 96 38 81 Z"
    inner = teeth_bar("M 40 78.5 Q 64 82 88 78.5 L 87.8 83 C 87.5 84.6 86 85.6 84 85.9 Q 64 88 44 85.9 C 42 85.6 40.5 84.6 40.2 83 Z", "M 40 85 Q 64 89 88 85 L 88 88 Q 64 92 40 88 Z") + "\n" + tongue_ellipse(64, 104, 17, 9.5)
    d.add(G("layer-mouth", face_ink(PURPLE_FACE, cavity(d, "mouth", grin, inner))))
    scaled_layers(d, start, 0.9, 9.5)
    return d


@emoji("1f47f", "negative")
def e_1f47f():
    d = new("1f47f", "angry face with horns on a lineless circular deep-violet sphere with two curved round-tipped violet horns with growth ridges, glossy plum eyes under steep furious brows, and a snarling open frown with an upper fang bar.")
    start = len(d.layers)
    d.add(devil_horns(d))
    face(d, WINE_FACE)
    d.add(std_eyes(d, 56))
    d.add(face_ink(WINE_FACE, brow_pair(d, "angry-steep", y=4, w=7.6)))
    mouth = "M 38 100 C 38 85 49 78 64 78 C 79 78 90 85 90 100 C 80 94 48 94 38 100 Z"
    # the bar runs past the lip on top and sides and the mouth clip trims it, so no cavity shows above the teeth
    inner = teeth_bar("M 30 70 L 98 70 L 98 93 C 84 84.5 44 84.5 30 93 Z", "M 30 93 C 44 84.5 84 84.5 98 93 L 98 96 C 84 87.5 44 87.5 30 96 Z") + "\n" + tongue_ellipse(64, 100, 14, 7.4)
    d.add(G("layer-mouth", face_ink(WINE_FACE, cavity(d, "mouth", mouth, inner))))
    scaled_layers(d, start, 0.9, 9.5)
    return d


def skull_group(doc):
    """Exact 1f480 skull, re-namespaced; defs registered on `doc`."""
    src = render_anchor("1f480")
    defs = src.split("<defs>")[1].split("</defs>")[0].replace("s1f480-", "@sk-")
    body = src.split("</defs>")[1].split("</svg>")[0].replace("s1f480-", "@sk-")
    for m in re.finditer(r'<(clipPath|filter|radialGradient|linearGradient)\b[^>]*id="@sk-([^"]+)"[\s\S]*?</\1>', defs):
        doc.d("sk-" + m.group(2), m.group(0))
    return body.strip()


BONE = dict(
    base=[(0, "#FFFFFF"), (26, "#F6F4FF"), (56, "#DDE0F2"), (86, "#B5BFE0"), (100, "#98A4D2")],
    bounce=[(0, "#9CA8FF", 0.62), (50, "#B9B4F5", 0.26), (100, "#9CA8FF", 0)],
    bry=40,
)


def bone(doc, name, a, b, r=7.6):
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    ang = math.degrees(math.atan2(dy, dx))
    cx, cy = (ax + bx) / 2, (ay + by) / 2
    shapes = [f'<rect x="{f(cx - L / 2)}" y="{f(cy - r)}" width="{f(L)}" height="{f(2 * r)}" rx="{f(r)}" transform="rotate({f(ang)} {f(cx)} {f(cy)})" />']
    kn = []
    for e in (a, b):
        for sgn in (-1, 1):
            kn.append((e[0] + nx * sgn * 6.8, e[1] + ny * sgn * 6.8, 6.4))
    shapes += circles_shapes(kn)
    box = pbox([a, b] + [(k[0], k[1]) for k in kn], 6)
    # a mask keeps one gradient across shaft and knuckles; filling the rotated rect directly rotates the gradient with it
    return volume_masked(doc, name, f'<g fill="#FFFFFF">{"".join(shapes)}</g>', BONE, box)


@emoji("2620", "negative")
def e_2620():
    d = new("2620", "skull and crossbones: a plump pearl-white skull with a hairline crack in the crown, deep plum eye sockets and jaw seams resting over two crossed lineless pearl-white bones, all separated by cool periwinkle-lavender hems.")
    blur_filters(d)
    d.add(G("layer-bones", bone(d, "bone-a", (26, 40), (102, 104)), bone(d, "bone-b", (102, 40), (26, 104))))
    sk = skull_group(d)
    outline = re.search(r'<path d="([^"]+)"', sk).group(1)
    d.d("on-bones", '<mask id="@on-bones" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><g fill="none" stroke="#FFFFFF" stroke-width="15.2" stroke-linecap="round"><path d="M 26 40 L 102 104" /><path d="M 102 40 L 26 104" /></g></mask>')
    d.add(f'<g id="layer-skull-shadow" mask="url(#@on-bones)"><g filter="url(#@blur-shadow)"><path d="{outline}" transform="translate(20.2 8) scale(0.70)" fill="#5C678F" fill-opacity="0.42" /></g></g>')
    # low enough that the jaw corners cover the bones: at y=4 a sliver of bone showed in the notch under each cheek
    d.add(f'<g id="layer-skull-wrap" transform="translate(19 5) scale(0.70)">\n{sk}\n  </g>')
    return d


# ============================================================================= FACE COSTUME
def ell(cx, cy, rx, ry, rot=0):
    tr = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ""
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}"{tr} />'


def ebox(cx, cy, rx, ry):
    return (cx - rx, cy - ry, 2 * rx, 2 * ry)


@emoji("1f4a9", "costume")
def e_1f4a9():
    d = new("1f4a9", "pile of poo: a plump lineless three-tier cinnamon-brown swirl with a curled tip and fold grooves, soft scalloped tier shadows, glossy plum eyes with dual catchlights, and a cheerful open smile with a coral tongue.")
    blur_filters(d)
    t1, t2, t3 = (64, 96, 50, 21), (64, 70, 39, 19), (64, 46, 27, 16)
    tip = "M 50 38 C 44 26 54 14 68 9 C 76 6.5 79.5 11.5 74.5 14.5 C 73 17 80 22 80 34 C 80 44 54 46 50 38 Z"
    parts = []
    parts.append(volume(d, "tier1", [ell(*t1)], BROWN, ebox(*t1)))
    parts.append(creature_marks('clip-path="url(#@clip-tier1)"', "#54222D", 0.44, creature_mark((13, 85), (19.5, 109), (52, 110), 3.8)))
    parts.append(f'<g clip-path="url(#@clip-tier1)"><ellipse cx="{t2[0]}" cy="{t2[1] + 4.5}" rx="{t2[2] - 1}" ry="{t2[3]}" fill="#54222D" fill-opacity="0.34" filter="url(#@blur-soft)" /></g>')
    parts.append(volume(d, "tier2", [ell(*t2)], BROWN, ebox(*t2)))
    parts.append(creature_marks('clip-path="url(#@clip-tier2)"', "#54222D", 0.44, creature_mark((24, 61.5), (27.5, 81), (45, 85), 3.2)))
    parts.append(f'<g clip-path="url(#@clip-tier2)"><ellipse cx="{t3[0]}" cy="{t3[1] + 4.5}" rx="{t3[2] - 1}" ry="{t3[3]}" fill="#54222D" fill-opacity="0.34" filter="url(#@blur-soft)" /></g>')
    parts.append(volume(d, "tier3", [ell(*t3)], BROWN, ebox(*t3)))
    parts.append(f'<g clip-path="url(#@clip-tier3)"><path d="{tip}" transform="translate(0 4.6)" fill="#54222D" fill-opacity="0.34" filter="url(#@blur-soft)" /></g>')
    parts.append(volume(d, "tip", [f'<path d="{tip}" />'], BROWN, (50, 8, 30, 38)))
    parts.append(creature_marks('clip-path="url(#@clip-tip)"', "#54222D", 0.44, creature_mark((77, 15.8), (62, 17), (57, 31), 2.4)))
    d.add(G("layer-poo", *parts))
    d.add(G("layer-eyes", eye(d, "l", 49, 64, 7.6, 10.2, -1), eye(d, "r", 79, 64, 7.6, 10.2, 1)))
    mouth = "M 47 84 C 47 82.6 48.4 81.8 50 82.1 Q 64 84.8 78 82.1 C 79.6 81.8 81 82.6 81 84 C 80.5 95 73 102 64 102 C 55 102 47.5 95 47 84 Z"
    inner = teeth_bar("M 48.4 82.8 Q 64 85.4 79.6 82.8 L 79.4 86.6 C 79.2 88 78 88.8 76.4 89 Q 64 90.8 51.6 89 C 50 88.8 48.8 88 48.6 86.6 Z") + "\n" + tongue_ellipse(64, 101, 12, 7.4)
    d.add(G("layer-mouth", face_ink(BROWN, cavity(d, "mouth", mouth, inner, seam_w=2.4))))
    return d


def pearl_blush(doc, strength):
    """Pink to the edge: the honey-skin blush ends in orange. Call before the first blush()."""
    doc.d("blush", f'''<radialGradient id="@blush" cx="50%" cy="50%" r="50%">
{stops(T.blush(strength, 56, strength * 0.44)[:2] + [(100, T.BLUSH_MID, 0)])}
    </radialGradient>''')


@emoji("1f921", "costume")
def e_1f921():
    d = new("1f921", "clown face on a lineless pearl-white sphere with scalloped tangerine hair puffs at the sides, a red ball nose, rosy cheeks, glossy plum eyes under raised arch brows, and a wide red painted smile.")
    start = len(d.layers)
    hairL = [(16, 40, 11.5), (11, 57, 11), (13, 74, 10.5), (22, 27, 9)]
    hairR = [(128 - x, y, r) for x, y, r in hairL]
    d.add(G("layer-hair", cloud(d, "hair-l", hairL, ORANGE, None), cloud(d, "hair-r", hairR, ORANGE, None)))
    pearl_blush(d, 0.7)
    face(d, WHITE, blush_y=75, blush_strength=0.7, rx=15, ry=11, xs=(27, 101))
    d.add(G("layer-eyes", eye(d, "l", 41, 51, 8.6, 11.6, -1, halo=False), eye(d, "r", 87, 51, 8.6, 11.6, 1, halo=False)))
    d.add(face_ink(WHITE, brow_pair(d, "arch", y=-4, dx=-3, w=6.6)))
    smile = quad_capsule((30, 82), (64, 114), (98, 82), 13.5)
    nose_sh = f'<circle cx="64" cy="70" r="10.5" transform="translate(1.0 1.8)" fill="#9C1143" fill-opacity="0.24" filter="url(#@blur-shadow)" />'
    d.add(G("layer-mouth", shadow_path(d, smile, 0.8, 1.8, "#9C1143", 0.22), volume(d, "smile", [f'<path d="{smile}" />'], RED_FACE, (22, 78, 84, 36))))
    d.add(G("layer-nose", nose_sh, volume(d, "nose", [ell(64, 69, 10.5, 10.5)], RED_FACE, (53.5, 58.5, 21, 21))))
    scaled_layers(d, start, 0.89, 7.5)
    return d


IVORY = dict(
    base=[(0, "#FFFCE0"), (28, "#FFF0C4"), (60, "#F5D9A0"), (86, "#E0B67A"), (100, "#C48F55")],
    bounce=[(0, "#FF9DB0", 0.5), (50, "#FF9DB0", 0.2), (100, "#FF9DB0", 0)],
    bry=40,
)
ONI = dict(
    base=[(0, "#FFA67A"), (26, "#FF5E4A"), (56, "#EA3040"), (84, "#C41C48"), (100, "#921242")],
    bounce=[(0, "#FF78A8", 0.72), (48, "#FF5C8D", 0.34), (100, "#D91E4D", 0)],
    bry=40,
    brow_shadow="#7A1038", mouth_shadow="#7A1038",
)


def fang(doc, pts, r=2.0):
    return f'<path d="{round_poly(pts, r)}" fill="url(#@teeth)" />'


@emoji("1f479", "costume")
def e_1f479():
    d = new("1f479", "ogre: a lineless circular vermilion-crimson mask-face with two curved ivory horns with growth ridges, thick furious plum brows cutting across glaring round white eyes with glossy plum irises turned inward, flared nostrils, and a wide snarling mouth with ivory fangs and tusks.")
    start = len(d.layers)
    hl = "M 22 36 C 10 24 9.5 9 18 -2 Q 23.5 -8.5 25 -0.5 C 28 10 37 16.5 52 20 Z"
    hr = "M 106 36 C 118 24 118.5 9 110 -2 Q 104.5 -8.5 103 -0.5 C 100 10 91 16.5 76 20 Z"
    d.add(G("layer-horns", volume(d, "horn-l", [f'<path d="{hl}" />'], IVORY, (8, -6, 44, 42)), volume(d, "horn-r", [f'<path d="{hr}" />'], IVORY, (76, -6, 44, 42)),
            creature_horn_ridges("#A8703C", 0.42, 2.2, -1.8)))
    face(d, ONI)
    d.add(G("layer-nose",
            '<ellipse cx="58.5" cy="73" rx="2.8" ry="2.2" fill="#3B1A2E" /><ellipse cx="69.5" cy="73" rx="2.8" ry="2.2" fill="#3B1A2E" />'))
    d.add(G("layer-eyes", eye_wide(d, "l", 41.5, 56, 13.2, 13.2, 7.4, look=(3, 1.6), shadow=ONI["brow_shadow"]), eye_wide(d, "r", 86.5, 56, 13.2, 13.2, 7.4, look=(-3, 1.6), shadow=ONI["brow_shadow"])))
    d.add(face_ink(ONI, brow_pair(d, "angry-steep", y=4, w=9.4)))
    mouth = "M 28 86 C 40 90 52 90 64 90 C 76 90 88 90 100 86 C 100 104 84 114 64 114 C 44 114 28 104 28 86 Z"
    fangs = (fang(d, [(36, 88), (48, 89), (42, 102)]) + fang(d, [(80, 89), (92, 88), (86, 102)]) +
             fang(d, [(49.5, 118), (64.5, 118), (57, 100)], 1.6) + fang(d, [(63.5, 118), (78.5, 118), (71, 100)], 1.6))
    inner = tongue_ellipse(64, 114, 15, 8.5) + "\n      " + fangs
    d.add(G("layer-mouth", face_ink(ONI, cavity(d, "mouth", mouth, inner))))
    scaled_layers(d, start, 0.9, 10)
    return d


# the tengu nose is lit a step warmer/brighter than the face so the long snout separates from the cheeks
TENGU_NOSE = dict(
    base=[(0, "#FFC2A6"), (26, "#FF7A62"), (56, "#F4424A"), (84, "#C9164B"), (100, "#9C1143")],
    bounce=[(0, "#FF78A8", 0.6), (46, "#FF78A8", 0.26), (100, "#FF78A8", 0)],
    bry=40,
)


def taper_d(p0, p1, r0, r1):
    """Straight cone with round ends, r0 at p0 down to r1 at p1; sides are the common tangents of both end circles."""
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    u = _unit((p1[0] - p0[0], p1[1] - p0[1]))
    s, c = (r0 - r1) / L, math.sqrt(1 - ((r0 - r1) / L) ** 2)
    a = (u[0] * s - u[1] * c, u[1] * s + u[0] * c)
    b = (u[0] * s + u[1] * c, u[1] * s - u[0] * c)
    q = lambda p, n, r: pt((p[0] + n[0] * r, p[1] + n[1] * r))
    return (f"M {q(p0, a, r0)} L {q(p1, a, r1)} A {f(r1)} {f(r1)} 0 0 0 {q(p1, b, r1)} "
            f"L {q(p0, b, r0)} A {f(r0)} {f(r0)} 0 1 0 {q(p0, a, r0)} Z")


@emoji("1f47a", "costume")
def e_1f47a():
    d = new("1f47a", "goblin: a lineless circular vermilion-crimson tengu mask with swept white brows combed into strands, glaring gold eyes with plum pupils, a long nose growing from the middle of the face and jutting down to one side, and a stern wide frown.")
    face(d, ONI)
    blur_filters(d)
    eye_defs(d)
    d.d("gold-eye", '''<radialGradient id="@gold-eye" cx="50%" cy="42%" r="60%">
      <stop offset="0%" stop-color="#FFE75E" />
      <stop offset="62%" stop-color="#FFD53A" />
      <stop offset="100%" stop-color="#FF9F2E" />
    </radialGradient>''')
    eyes = []
    for nm, x, px in (("l", 36, 39), ("r", 92, 89)):
        eyes.append(f'<g id="eye-{"left" if nm == "l" else "right"}">'
                    f'<ellipse cx="{x}" cy="58" rx="14" ry="12.5" transform="translate(0 1.8)" fill="#7A1038" fill-opacity="0.4" filter="url(#@blur-shadow)" />'
                    f'<ellipse cx="{x}" cy="58" rx="14" ry="12.5" fill="url(#@gold-eye)" />'
                    f'<ellipse cx="{px}" cy="59" rx="6.6" ry="7.8" fill="url(#@eye-base)" />{catchlights(px, 59, 0.72)}</g>')
    d.add(G("layer-eyes", *eyes))
    mouth = face_ink(ONI, mouth_q(d, "mouth", (42, 108.5), (67, 92), (92.5, 106.5), 8.0))
    d.add(G("layer-mouth", f'<g clip-path="url(#@clip-face)">{mouth}</g>'))
    # broad base with a nostril wing, tapering to a small tip: no bulb, and clear of both eyes and the mouth
    parts = [f'<path d="{taper_d((64, 68), (24.2, 94.1), 12.5, 4.6)}" />',
             '<path d="M 59 48 Q 64 45 69 48 L 75 68 L 53 67 Z" />', '<circle cx="72" cy="72" r="9" />']
    nose = "".join(parts)
    d.d("nose-edge", '<linearGradient id="@nose-edge" gradientUnits="userSpaceOnUse" x1="68" y1="52" x2="48" y2="82">'
        '<stop offset="0%" stop-color="#8A0F3C" stop-opacity="0" /><stop offset="100%" stop-color="#8A0F3C" stop-opacity="0.9" /></linearGradient>')
    # one mask for the whole edge: separate translucent strokes double up where the nose parts overlap
    d.d("clip-nose-edge", '<mask id="@clip-nose-edge" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">'
        f'<g fill="#FFFFFF" stroke="#FFFFFF" stroke-width="3">{nose}</g></mask>')
    blur_filters(d)
    d.add(G("layer-nose",
            f'<g clip-path="url(#@clip-face)"><g transform="translate(3 6)" fill="#5A0E2E" opacity="0.42" filter="url(#@blur-shadow)">{nose}</g></g>',
            '<rect width="128" height="128" fill="url(#@nose-edge)" mask="url(#@clip-nose-edge)" />',
            volume_masked(d, "nose", f'<g fill="#FFFFFF">{nose}</g>', TENGU_NOSE, (16, 44, 68, 57)),
            '<ellipse cx="68" cy="76" rx="4.4" ry="2.6" transform="rotate(-30 68 76)" fill="#6E1038" />'))
    brow_l = "M 57 47 C 49 29 33 19 9 17 C 16 23 17 26 17 29 C 13 30 11 31 9 34 C 24 34 39 40 51 51 C 56 54 59 51 57 47 Z"
    strands = [creature_mark((16.8, 28.6), (37, 29), (52, 45), 2.0), creature_mark((25.9, 19.3), (40.5, 29), (50.5, 41), 1.8)]
    brows = []
    for nm, path in (("l", brow_l), ("r", mirror_d(brow_l))):
        brows.append(f'<g clip-path="url(#@clip-face)">{shadow_path(d, path, 0.8, 2.6, "#7A1038", 0.4)}</g>')
        brows.append(volume(d, f"tengu-brow-{nm}", [f'<path d="{path}" />'], WHITE, (9 if nm == "l" else 69, 17, 50, 37)))
        brows.append(creature_marks(f'clip-path="url(#@clip-tengu-brow-{nm})"', "#7E8BC4", 0.7, *(strands if nm == "l" else [mirror_d(m) for m in strands])))
    d.add(G("layer-brows", *brows))
    return d


@emoji("1f47b", "costume")
def e_1f47b():
    d = new("1f47b", "ghost: a plump lineless pearl-white ghost with a scalloped wavy hem, small stubby arms, periwinkle-lavender shadow hems, glossy plum eyes, rosy cheeks, and a small round open mouth.")
    blur_filters(d)
    body = '<path d="M 21.4 60 C 21.4 28 40 8 64 8 C 88 8 106.6 28 106.6 60 L 106.6 104 L 21.4 104 Z" />'
    lobes = circles_shapes([(36, 104, 14.6), (64, 104, 14.6), (92, 104, 14.6)])
    # Tilted by arc flags, not transform=: a transform would turn the body gradient with it and show the arm's inner edge.
    dx, dy = 13 * math.sin(math.radians(28)), 13 * math.cos(math.radians(28))
    arms = [f'<path d="M {f(x - k * dx)} {f(66 - dy)} A 7.5 13 {k * -28} 1 1 {f(x + k * dx)} {f(66 + dy)} A 7.5 13 {k * -28} 1 1 {f(x - k * dx)} {f(66 - dy)} Z" />'
            for x, k in ((20, 1), (108, -1))]
    shapes = [body] + lobes + arms
    d.add(G("layer-ghost",
            volume(d, "ghost", shapes, WHITE, (6, 8, 116, 111))))
    pearl_blush(d, 0.5)
    d.add(f'<g id="layer-cheeks">{blush(d, 33, 74, 11, 8, 0.5)}{blush(d, 95, 74, 11, 8, 0.5)}</g>')
    d.add(G("layer-eyes", eye(d, "l", 46.5, 56, 8.6, 11.6, -1, halo=False), eye(d, "r", 81.5, 56, 8.6, 11.6, 1, halo=False)))
    d.add(G("layer-mouth", face_ink(WHITE, cavity(d, "mouth", oval_d(64, 80, 8, 10.5), tongue_ellipse(64, 87.5, 6.4, 4.6)))))
    return d


@emoji("1f47d", "costume")
def e_1f47d():
    d = new("1f47d", "alien: a lineless lime-to-jade green egg-shaped head with two huge slanted glossy plum eyes with dual catchlights and berry caustics, tiny nostrils, and a small friendly mouth.")
    blur_filters(d)
    head = "M 64 8 C 98 8 120 30 120 60 C 120 90 92 118 64 118 C 36 118 8 90 8 60 C 8 30 30 8 64 8 Z"
    d.add(G("layer-head", volume(d, "head", [f'<path d="{head}" />'], GREEN_FACE, (8, 8, 112, 110))))
    d.add(G("layer-eyes", eye(d, "l", 39, 60, 12, 19, -1, halo=False, rot=-30), eye(d, "r", 89, 60, 12, 19, 1, halo=False, rot=30)))
    d.add(f'<g id="layer-nose"><ellipse cx="60" cy="86" rx="1.8" ry="2.6" fill="#0D696B" fill-opacity="0.7" /><ellipse cx="68" cy="86" rx="1.8" ry="2.6" fill="#0D696B" fill-opacity="0.7" /></g>')
    d.add(G("layer-mouth", ink_quad(d, "mouth", (52, 98), (64, 107), (76, 98), 5.8, "#0D696B", shadow_op=0.28)))
    return d


def grid_outline(rows, u, x0, y0):
    """Boundary loops (vertex lists) of a rectilinear union of filled grid cells."""
    edges = {}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch != "X":
                continue
            for e in (((c, r), (c + 1, r)), ((c + 1, r), (c + 1, r + 1)), ((c + 1, r + 1), (c, r + 1)), ((c, r + 1), (c, r))):
                rev = (e[1], e[0])
                if rev in edges:
                    del edges[rev]
                else:
                    edges[e] = True
    nxt = {}
    for a_, b_ in edges:
        nxt[a_] = b_
    loops = []
    seen = set()
    for start in list(nxt):
        if start in seen:
            continue
        loop = [start]
        seen.add(start)
        cur = nxt[start]
        while cur != start:
            loop.append(cur)
            seen.add(cur)
            cur = nxt[cur]
        # drop collinear vertices
        out = []
        n = len(loop)
        for i in range(n):
            p0, p1, p2 = loop[i - 1], loop[i], loop[(i + 1) % n]
            if (p1[0] - p0[0]) * (p2[1] - p1[1]) - (p1[1] - p0[1]) * (p2[0] - p1[0]) != 0:
                out.append(p1)
        loops.append([(x0 + x * u, y0 + y * u) for x, y in out])
    return loops


@emoji("1f47e", "costume")
def e_1f47e():
    d = new("1f47e", "alien monster: a plump lineless violet space-invader with softly rounded pixel-block silhouette, antennae, claw legs, and two glossy plum eyes with dual catchlights.")
    blur_filters(d)
    rows = ["..X.....X..", "..XX...XX..", "..XXXXXXX..", ".XXXXXXXXX.", "XXXXXXXXXXX", "X.XXXXXXX.X", "X.X.....X.X", "..XX...XX.."]
    loops = grid_outline(rows, 10, 9, 22)
    path = " ".join(round_poly(lp, 3.6) for lp in loops)
    shape = f'<path d="{path}" />'
    d.add(G("layer-invader", volume(d, "inv", [shape], PURPLE_FACE, (9, 22, 110, 80))))
    d.add(G("layer-eyes", eye(d, "l", 44, 58, 7.8, 10, -1, halo=False), eye(d, "r", 84, 58, 7.8, 10, 1, halo=False)))
    return d


@emoji("1f916", "costume")
def e_1f916():
    d = new("1f916", "robot: a plump lineless chrome-silver square head with corner rivets, a glowing pink antenna orb on a slate collar, grooved slate ear bolts, a soft sky-glass visor screen holding two glossy plum eyes with dual catchlights, and a slim grille mouth.")
    blur_filters(d)
    head = '<rect x="14" y="34" width="100" height="80" rx="26" />'
    d.d("screen", '''<linearGradient id="@screen" x1="30%" y1="0%" x2="70%" y2="100%">
      <stop offset="0%" stop-color="#F4FBFF" />
      <stop offset="45%" stop-color="#CFE6FF" />
      <stop offset="100%" stop-color="#9FB8FF" />
    </linearGradient>''')
    d.d("orb", '''<radialGradient id="@orb" gradientUnits="userSpaceOnUse" cx="61" cy="12" r="11" fx="60" fy="10">
      <stop offset="0%" stop-color="#FFFCE0" />
      <stop offset="34%" stop-color="#FFA595" />
      <stop offset="72%" stop-color="#FF4F86" />
      <stop offset="100%" stop-color="#DB4A55" />
    </radialGradient>''')
    d.d("bezel", '''<linearGradient id="@bezel" x1="30%" y1="0%" x2="70%" y2="100%">
      <stop offset="0%" stop-color="#82759E" />
      <stop offset="60%" stop-color="#4A3B61" />
      <stop offset="100%" stop-color="#2E1E3D" />
    </linearGradient>''')
    d.d("grille", '''<linearGradient id="@grille" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#2E1E3D" />
      <stop offset="100%" stop-color="#4A3B61" />
    </linearGradient>''')
    scr = round_poly([(29, 47), (99, 47), (99, 83), (29, 83)], 15)
    bez = round_poly([(24, 42), (104, 42), (104, 88), (24, 88)], 19)
    grl = round_poly([(42, 93), (86, 93), (86, 105), (42, 105)], 6)
    d.d("clip-scr", f'<clipPath id="@clip-scr"><path d="{scr}" /></clipPath>')
    for nm, x in (("l", 13), ("r", 115)):
        d.d(f"clip-ear-{nm}", f'<clipPath id="@clip-ear-{nm}">{ell(x, 74, 7.5, 13)}</clipPath>')
    parts = []
    parts.append(G("layer-ears",
                   f'<ellipse cx="13" cy="74" rx="7.5" ry="13" fill="url(#@bezel)" /><ellipse cx="115" cy="74" rx="7.5" ry="13" fill="url(#@bezel)" />',
                   '<g fill="none" stroke="#2E1E3D" stroke-opacity="0.6" stroke-width="1.6"><path clip-path="url(#@clip-ear-l)" d="M 11 59 Q 7.8 74 11 89" />'
                   '<path clip-path="url(#@clip-ear-r)" d="M 117 59 Q 120.2 74 117 89" /></g>'))
    parts.append(G("layer-antenna",
                   volume(d, "stem", ['<rect x="60.6" y="14" width="6.8" height="24" rx="3.4" />'], SILVER, (60.6, 10, 6.8, 34)),
                   '<circle cx="64" cy="14.5" r="9.5" fill="#FF4F86" fill-opacity="0.24" filter="url(#@blur-shadow)" /><circle cx="64" cy="13.5" r="8.5" fill="url(#@orb)" />',
                   '<ellipse cx="60.6" cy="10.2" rx="2.8" ry="1.8" transform="rotate(-30 60.6 10.2)" fill="#FFFFFF" fill-opacity="0.85" />'))
    parts.append(G("layer-head", volume(d, "head", [head], SILVER, (14, 34, 100, 80)),
                   '<path d="M 55 34 L 73 34 L 73 35 Q 73 38 70 38 L 58 38 Q 55 38 55 35 Z" fill="url(#@bezel)" />',
                   "".join(f'<circle cx="{x + 0.5}" cy="{y + 0.7}" r="2.3" fill="#3D4470" fill-opacity="0.55" /><circle cx="{x}" cy="{y}" r="1.9" fill="#C9D3F0" />'
                           for x, y in ((25, 44.5), (103, 44.5), (27, 102), (101, 102)))))
    parts.append(G("layer-visor",
                   f'<path d="{bez}" fill="url(#@bezel)" />',
                   f'<path d="{scr}" fill="url(#@screen)" />',
                   f'<g clip-path="url(#@clip-scr)"><path d="M 24 44 Q 64 56 104 44 L 104 40 L 24 40 Z" fill="#8C5978" fill-opacity="0.0" />'
                   f'<ellipse cx="46" cy="52" rx="22" ry="5" transform="rotate(-6 46 52)" fill="#FFFFFF" fill-opacity="0.55" filter="url(#@blur-soft)" /></g>'))
    parts.append(G("layer-eyes", eye(d, "l", 47, 65, 6.8, 9.2, -1, halo=False), eye(d, "r", 81, 65, 6.8, 9.2, 1, halo=False)))
    parts.append(G("layer-mouth", f'<path d="{grl}" fill="url(#@grille)" />',
                   '<g stroke="#B8C8F5" stroke-opacity="0.8" stroke-width="2" stroke-linecap="round"><path d="M 50.5 96.5 L 50.5 101.5 M 59.5 96.5 L 59.5 101.5 M 68.5 96.5 L 68.5 101.5 M 77.5 96.5 L 77.5 101.5" /></g>'))
    for p_ in parts:
        d.add(p_)
    scaled_layers(d, 0, 1.0, 3.5, tx=0)
    return d


# ============================================================================= CAT FACES
EAR_L = [(7, 52), (15, -7), (59, 17)]
# outer edge leaves the head circle tangentially (point on r=56 at 200 deg), base is tucked inside the head
EAR_D = "M 11.4 44.8 C 18.9 24 6 14 15 -3 Q 18.5 -9.5 24 -5.5 C 35 2 48 9 58 18 L 40 52 Z"
EAR_IN_D = "M 16.5 38 C 20.5 26 14.5 18.5 20 8.5 Q 22.5 4.5 26.5 7 C 34 11.5 42 16.5 47 21 L 34 42 Z"


def cat_head(doc, ramp=YELLOW, blush_y=None, blush_strength=0.34, whiskers=None):
    """Scalloped-ear cat head: same honey sphere as every hero face, plus ears, whiskers and a rosy nose (local r=56 frame)."""
    ex = cheek_blush(doc, blush_y, blush_strength, rx=15, ry=10.5, xs=(26, 102)) if blush_y else ""
    sph = face_sphere(doc, ramp, ex)
    earL = EAR_D
    earR = mirror_d(EAR_D)
    inL = EAR_IN_D
    inR = mirror_d(EAR_IN_D)
    doc.d("ear-in", """<linearGradient id="@ear-in" x1="30%" y1="0%" x2="70%" y2="100%">
      <stop offset="0%" stop-color="#FFD0DE" />
      <stop offset="55%" stop-color="#FF8DB0" />
      <stop offset="100%" stop-color="#EA5088" />
    </linearGradient>""")
    doc.d("nose", """<linearGradient id="@nose" x1="30%" y1="0%" x2="60%" y2="100%">
      <stop offset="0%" stop-color="#FFB3C9" />
      <stop offset="50%" stop-color="#FF6EA6" />
      <stop offset="100%" stop-color="#DB4A55" />
    </linearGradient>""")
    blur_filters(doc)
    doc.add(G("layer-ears",
              f'<path d="{earL}" fill="url(#@face-base)" /><path d="{earR}" fill="url(#@face-base)" />',
              f'<path d="{inL}" fill="url(#@ear-in)" /><path d="{inR}" fill="url(#@ear-in)" />'))
    doc.add(sph)
    if whiskers is None:
        w_paths = ('<path d="M 14 74 Q 26 74.5 38 78" /><path d="M 15 86 Q 27 84 38 85" />'
                   '<path d="M 114 74 Q 102 74.5 90 78" /><path d="M 113 86 Q 101 84 90 85" />')
    else:
        w_paths = whiskers
    wh = f'<g fill="none" stroke="#3B1A2E" stroke-opacity="0.5" stroke-width="2.7" stroke-linecap="round">{w_paths}</g>'
    nose = round_poly([(55.5, 64.5), (72.5, 64.5), (64, 76)], 3.6)
    doc.add(G("layer-whiskers", wh))
    doc.add(G("layer-nose",
              f'<path d="{nose}" transform="translate(0.6 1.6)" fill="#C2661F" fill-opacity="0.24" filter="url(#@blur-shadow)" />',
              f'<path d="{nose}" fill="url(#@nose)" />'))


def cat_fit(doc, start):
    scaled_layers(doc, start, 0.9, 11.5)


def cat_eyes(doc, y=50, xl=40, xr=88, **kw):
    return G("layer-eyes", eye(doc, "l", xl, y, 8.4, 11.2, -1, **kw), eye(doc, "r", xr, y, 8.4, 11.2, 1, **kw))


CAT_GRIN = "M 41 80 C 41 78.4 42.6 77.6 44.4 77.9 Q 64 81.4 83.6 77.9 C 85.4 77.6 87 78.4 87 80 C 86.5 94 77 103 64 103 C 51 103 41.5 94 41 80 Z"


def cat_grin(doc, tongue=True):
    inner = tongue_ellipse(64, 102, 16, 9) if tongue else ""
    return G("layer-mouth", cavity(doc, "mouth", CAT_GRIN, inner))


def cat_frown(doc, w=5.6):
    return G("layer-mouth", ink_path(doc, "mouth", "M 46 94 C 47 85 50.5 80.5 55.5 80.5 C 60 80.5 62.4 82.6 64 86 C 65.6 82.6 68 80.5 72.5 80.5 C 77.5 80.5 81 85 82 94", w, "#C2661F"))


@emoji("1f63a", "cat")
def e_1f63a():
    d = new("1f63a", "grinning cat: a lineless circular honey-gold cat face with pink-lined pointed ears, glossy plum eyes with dual catchlights, a rosy nose with whiskers, and a wide open grin with a coral tongue.")
    s0 = len(d.layers)
    cat_head(d)
    d.add(cat_eyes(d))
    d.add(cat_grin(d))
    cat_fit(d, s0)
    return d


@emoji("1f638", "cat")
def e_1f638():
    d = new("1f638", "grinning cat with smiling eyes: a lineless circular honey-gold cat face with pink-lined ears, upward-arched smiling eyes, rosy nose and whiskers, and a wide open grin with a coral tongue.")
    s0 = len(d.layers)
    cat_head(d)
    d.add(closed_arcs(d, y=-2, w=6.0, xl=40, xr=88, span=12.5, rise=9))
    d.add(cat_grin(d))
    cat_fit(d, s0)
    return d


@emoji("1f639", "cat")
def e_1f639():
    d = new("1f639", "cat with tears of joy: a lineless circular honey-gold cat face with pink-lined ears, squeezed chevron laughing eyes, rosy nose and whiskers, a wide open laughing mouth, and glossy blue tears streaming from under both eyes down the cheeks.")
    s0 = len(d.layers)
    # nudge whiskers lower (+5..6px Y) so cheek-hugging tears clear the upper whiskers cleanly with zero overlap
    wh = ('<path d="M 16 80 Q 26.5 80.5 37 83" /><path d="M 19 90.5 Q 28.5 89 38 90" />'
          '<path d="M 112 80 Q 101.5 80.5 91 83" /><path d="M 109 90.5 Q 99.5 89 90 90" />')
    cat_head(d, blush_y=84, whiskers=wh)
    d.add(G("layer-tears",
            liquid_stream(d, (37, 60), (25, 62.5), (18, 68.5), 1.4, 4.7, side=-1),
            liquid_stream(d, (91, 60), (103, 62.5), (110, 68.5), 1.4, 4.7, side=1)))
    d.add(chevron_eyes(d, y=-6, sw=6.6, dx=2))
    d.add(cat_grin(d))
    cat_fit(d, s0)
    return d


@emoji("1f63b", "cat")
def e_1f63b():
    d = new("1f63b", "smiling cat with heart-eyes: a lineless circular honey-gold cat face with pink-lined ears, two plump red hearts for eyes, rosy cheeks and nose, whiskers, and a wide open smile with a coral tongue.")
    s0 = len(d.layers)
    cat_head(d, blush_y=82)
    hl, hxml = heart(d, "hl", "red", Place(0.33, 42 - 64, 52 - 65))
    hr, hxml2 = heart(d, "hr", "red", Place(0.33, 86 - 64, 52 - 65))
    d.add(G("layer-eyes", G("eye-left", hxml), G("eye-right", hxml2)))
    d.add(cat_grin(d))
    cat_fit(d, s0)
    return d


@emoji("1f63c", "cat")
def e_1f63c():
    d = new("1f63c", "cat with wry smile: a lineless circular honey-gold cat face with pink-lined ears, glossy plum eyes, one raised brow beside a low flat one, rosy nose and whiskers, and a lopsided smirking mouth.")
    s0 = len(d.layers)
    # inner whisker tips stop short of the raised mouth corner
    wh = ('<path d="M 14 74 Q 22.5 74.3 30.5 76.1" /><path d="M 15 86 Q 22.5 84.8 30.5 84.6" />'
          '<path d="M 114 74 Q 105.5 74.3 97.5 76.1" /><path d="M 113 86 Q 105.5 84.8 97.5 84.6" />')
    cat_head(d, whiskers=wh)
    d.add(cat_eyes(d, y=52))
    d.add(G("layer-eyebrows",
            G("brow-left", brow(d, "brow-l", (26, 35), (39, 32), (53, 37), 6.8)),
            G("brow-right", brow(d, "brow-r", (76, 36), (89, 24), (102, 36), 6.8))))
    d.add(G("layer-mouth", mouth_q(d, "mouth", (45, 90), (64, 96), (90, 78), 6.6)))
    cat_fit(d, s0)
    return d


@emoji("1f63d", "cat")
def e_1f63d():
    d = new("1f63d", "kissing cat: a lineless circular honey-gold cat face with pink-lined ears, peaceful closed arched eyes, rosy cheeks, nose and whiskers, and a small plum kiss mouth puckered into two lobes.")
    s0 = len(d.layers)
    cat_head(d, blush_y=82)
    d.add(closed_arcs(d, y=-2, w=6.0, xl=40, xr=88, span=12.5, rise=9))
    d.add(G("layer-mouth", ink_path(d, "mouth", kiss_d(64, 93, 0.95), 5.6, "#C2661F")))
    cat_fit(d, s0)
    return d


@emoji("1f640", "cat")
def e_1f640():
    d = new("1f640", "weary cat: a lineless circular honey-gold cat face with pink-lined ears, tall wide-open white eyes with small glossy plum irises, high brows, rosy nose and whiskers, and a tall round screaming mouth.",
            layout=Layout(brow_w=5.2, brow_len=0.9, brow=(2, 2.5), eye=(2, 2), mouth=1.5))
    s0 = len(d.layers)
    cat_head(d)
    d.add(G("layer-eyes", eye_wide(d, "l", 40, 47.5, 14, 16, 7.4), eye_wide(d, "r", 88, 47.5, 14, 16, 7.4)))
    d.add(brow_pair(d, "arch-high", y=-5, dx=1.2, w=6.4))
    d.add(G("layer-mouth", cavity(d, "mouth", oval_d(64, 94, 11.5, 15), tongue_ellipse(64, 108, 9, 6.6))))
    cat_fit(d, s0)
    return d


@emoji("1f63f", "cat")
def e_1f63f():
    d = new("1f63f", "crying cat: a lineless circular honey-gold cat face with pink-lined ears, glossy plum eyes under sad worried brows, rosy nose and whiskers, a small downturned mouth, and a big glossy blue tear rolling down the cheek.")
    s0 = len(d.layers)
    # trim whisker inner tips outward symmetrically so the tear falls steeply down the inner cheek with zero overlap
    wh = ('<path d="M 12 74 Q 20 74.5 27.5 76.5" /><path d="M 14 85 Q 21 84 27 84.5" />'
          '<path d="M 116 74 Q 108 74.5 100.5 76.5" /><path d="M 114 85 Q 107 84 101 84.5" />')
    cat_head(d, whiskers=wh)
    d.add(G("layer-tears", liquid_stream(d, (39.5, 63), (36.5, 75), (34.8, 87), 1.5, 4.8, side=-1)))
    d.add(cat_eyes(d, y=55))
    d.add(brow_pair(d, "worry", y=-3, dx=0, w=6.4))
    d.add(cat_frown(d))
    cat_fit(d, s0)
    return d


@emoji("1f63e", "cat")
def e_1f63e():
    d = new("1f63e", "pouting cat: a lineless circular tangerine-vermilion cat face with pink-lined ears, glossy plum eyes under furious brows, rosy nose and whiskers, and a stern pouting mouth.")
    s0 = len(d.layers)
    cat_head(d, ANGRY)
    d.add(cat_eyes(d, y=54))
    d.add(brow_pair(d, "angry", y=4, dx=1, w=6.8))
    d.add(cat_frown(d))
    cat_fit(d, s0)
    return d


# ============================================================================= MONKEY FACES
HAND = dict(
    base=[(0, "#FFD9A6"), (30, "#E6A56A"), (62, "#BA7342"), (86, "#96553A"), (100, "#7A3F33")],
    bounce=[(0, "#B85E6B", 0.6), (46, "#B85E6B", 0.26), (100, "#B85E6B", 0)],
    bry=40,
)


def hand_shapes(th, color=None, s=1.0):
    """Local-frame hand (fingers up): palm, four finger capsules, thumb capsule."""
    fill = f'fill="{color}"' if color else 'fill="#FFFFFF"'
    strk = color or "#FFFFFF"
    out = f'<rect x="-13" y="-3" width="26" height="21" rx="8.5" {fill} />'
    for x, top in ((-9.6, -13), (-3.2, -18), (3.2, -17), (9.6, -12)):
        out += f'<rect x="{x - 3.5}" y="{top}" width="7" height="{13 - top}" rx="3.5" {fill} />'
    out += f'<path d="M {th * 7.9} 12.5 L {th * 20} -1" fill="none" stroke="{strk}" stroke-width="8" stroke-linecap="round" />'
    return out


def hand(doc, name, cx, cy, s=1.0, rot=0.0, thumb=1):
    """Plump mitten hand with four finger capsules, 1.2px seam grooves and a thumb; contact shadow cast onto the face."""
    blur_filters(doc)
    T = f"translate({f(cx)} {f(cy)}) rotate({f(rot)}) scale({f(s)})"
    Ts = f"translate({f(cx + 1.2)} {f(cy + 2.6)}) rotate({f(rot)}) scale({f(s)})"
    sh = f'<g mask="url(#@skin-under)"><g filter="url(#@blur-shadow)"><g transform="{Ts}" fill-opacity="0.42" opacity="1">{hand_shapes(thumb, "#54222D")}</g></g></g>'
    w = 1.2 / s
    seams = (f'<g transform="{T}" fill="none" stroke="#54222D" stroke-opacity="0.55" stroke-width="{f(w)}" stroke-linecap="round">'
             + "".join(f'<path d="M {x} {y0} L {x} -3.5" />' for x, y0 in ((-6.4, -11), (0, -14.6), (6.4, -10)))
             + '</g>')
    edge = hand_shapes(thumb, "#54222D").replace('stroke-width="8"', 'stroke-width="9.6"')
    # the edge line separates hand from head; past the head it would outline the glyph (spec 12.7)
    sh += f'\n    <g mask="url(#@skin-under)"><g transform="{T}" stroke="#54222D" stroke-width="{f(1.5 / s)}" opacity="0.6">{edge}</g></g>'
    mask = f'<g transform="{T}">{hand_shapes(thumb)}</g>'
    return sh + "\n    " + volume_masked(doc, name, mask, HAND, (cx - 24 * s, cy - 22 * s, 48 * s, 44 * s), inside=seams)


def monkey_head(doc, nostril_y=84, ear_r=15, ear_x=20, ear_y=64, ear_in=0.55, head_rx=50):
    blur_filters(doc)
    parts = []
    doc.d("skin-under", '<mask id="@skin-under" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><g fill="#FFFFFF">'
          + ell(64, 64, head_rx, 50) + "".join(circles_shapes([(ear_x, ear_y, ear_r), (128 - ear_x, ear_y, ear_r)])) + "</g></mask>")
    for nm, x in (("l", ear_x), ("r", 128 - ear_x)):
        parts.append(volume(doc, f"ear-{nm}", circles_shapes([(x, ear_y, ear_r)]), BROWN, cbox([(x, ear_y, ear_r)])))
        parts.append(volume(doc, f"ear-in-{nm}", [ell(x, ear_y + 1, ear_r * ear_in, ear_r * (ear_in + 0.09))], HONEY, ebox(x, ear_y + 1, ear_r * ear_in, ear_r * (ear_in + 0.09))))
    parts.append(volume(doc, "head", [ell(64, 64, head_rx, 50)], BROWN, (64 - head_rx, 14, 2 * head_rx, 100)))
    doc.add(G("layer-head", *parts))
    mask_shapes = [ell(46, 60, 20, 20), ell(82, 60, 20, 20), ell(64, 86, 27, 23)]
    doc.add(G("layer-face-patch",
              f'<g transform="translate(0.8 1.6)" fill="#54222D" fill-opacity="0.24" filter="url(#@blur-shadow)">{"".join(mask_shapes)}</g>',
              volume(doc, "patch", mask_shapes, HONEY, (26, 40, 76, 69))))
    doc.add(f'<g id="layer-nostrils"><ellipse cx="58.8" cy="{f(nostril_y)}" rx="1.9" ry="2.5" fill="#54222D" fill-opacity="0.8" /><ellipse cx="69.2" cy="{f(nostril_y)}" rx="1.9" ry="2.5" fill="#54222D" fill-opacity="0.8" /></g>')


def monkey_eyes(doc):
    return G("layer-eyes", eye(doc, "l", 46, 58, 9.4, 12.2, -1, halo=False), eye(doc, "r", 82, 58, 9.4, 12.2, 1, halo=False))


def monkey_smile(doc):
    return G("layer-mouth", mouth_q(doc, "mouth", (51, 95), (64, 108), (77, 95), 5.8))


@emoji("1f648", "monkey")
def e_1f648():
    d = new("1f648", "see-no-evil monkey: a lineless plush cinnamon-brown monkey with a honey-tan face mask and ears, a gentle smile, and two plump caramel hands with separated finger capsules and thumbs covering its eyes.")
    s0 = len(d.layers)
    monkey_head(d)
    d.add(monkey_smile(d))
    d.add(G("layer-hands", hand(d, "hand-l", 45, 62, 1.18, 8, -1), hand(d, "hand-r", 83, 62, 1.18, -8, 1)))
    scaled_layers(d, s0, 0.93, 6.5)
    return d


@emoji("1f649", "monkey")
def e_1f649():
    d = new("1f649", "hear-no-evil monkey: a lineless plush cinnamon-brown monkey with a honey-tan face mask, glossy plum eyes, a gentle smile, and two plump caramel hands pressed over its ears.")
    s0 = len(d.layers)
    # The head hides the inner half of each ear, so the hands centre on the visible outer half.
    monkey_head(d, ear_r=21, ear_x=22.5, ear_y=57, ear_in=0.7, head_rx=46)
    d.add(monkey_eyes(d))
    d.add(monkey_smile(d))
    d.add(G("layer-hands", hand(d, "hand-l", 17.5, 59.5, 0.94, 28, 0), hand(d, "hand-r", 110.5, 59.5, 0.94, -28, 0)))
    scaled_layers(d, s0, 0.9, 6.4)
    return d


@emoji("1f64a", "monkey")
def e_1f64a():
    d = new("1f64a", "speak-no-evil monkey: a lineless plush cinnamon-brown monkey with a honey-tan face mask, glossy plum eyes, and two plump caramel hands covering its mouth.")
    s0 = len(d.layers)
    monkey_head(d, nostril_y=77)
    d.add(monkey_eyes(d))
    d.add(G("layer-hands", hand(d, "hand-l", 46, 97, 1.0, 84, 0), hand(d, "hand-r", 82, 97, 1.0, -84, 0)))
    scaled_layers(d, s0, 0.93, 6.5)
    return d


# ============================================================================= HEARTS
def heart_doc(stem, fam, desc, place=None):
    d = new(stem, desc)
    dd, xml = heart(d, "heart", fam, place)
    d.add(G("layer-heart", xml))
    return d


def _plain(stem, fam, label, ramp_desc):
    @emoji(stem, "heart")
    def _e():
        return heart_doc(stem, fam, f"plump lineless {label} heart emoji shaded with the {ramp_desc}, and a luminous ambient bounce along the bottom curve.")
    return _e


_plain("1fa77", "pink", "pink", "Pink Ramp from bubblegum through raspberry to a lavender-pink bounce")
_plain("1f9e1", "orange", "orange", "Orange Ramp from apricot through tangerine and vermilion-orange to a coral-pink bounce")
_plain("1f49b", "yellow", "yellow", "golden-yellow ramp from sunny gold through amber to a peach bounce")
_plain("1f49a", "green", "green", "Green Ramp from sunlit lime through emerald and jade-teal to a mint-aqua bounce")
_plain("1f499", "blue", "blue", "Blue Ramp from glacier-aqua through sky-blue and cobalt to a periwinkle bounce")
_plain("1fa75", "teal", "light blue", "Teal-Cyan Ramp from ice-mint through turquoise and cerulean to a sky-periwinkle bounce")
_plain("1f49c", "purple", "purple", "Purple Ramp from pastel-lilac through amethyst and royal violet to an orchid bounce")
_plain("1f90e", "brown", "brown", "Brown Ramp from honey-tan through caramel and cinnamon to a dusty-rosewood bounce")
@emoji("1f5a4", "heart")
def e_1f5a4():
    # a near-black heart vanishes on dark UI (#1E1F22): an inner periwinkle rim, clipped to the heart so it never haloes
    # on white, lights the lower-right edge away from the 315 deg key (spec 15.2 separation, applied to a dark object)
    d = new("1f5a4", "plump lineless black heart emoji shaded with the Dark Slate Ramp from slate-lavender through dusk-aubergine and plum-navy to a plum-violet bounce, and a periwinkle inner rim light on the lower-right edge so it separates from dark backgrounds.")
    hd = Place().d(HEART_D)
    d.d("blur-soft", '<filter id="@blur-soft" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><feGaussianBlur stdDeviation="1.2" /></filter>')
    rim = (f'<path d="{hd}" transform="translate(-1.6 -1.8)" fill="none" stroke="#B3BCFF" stroke-opacity="0.5" stroke-width="5" '
           f'stroke-linejoin="round" filter="url(#@blur-soft)" />')
    dd, xml = heart(d, "heart", "slate", extra_clipped="      " + rim)
    d.add(G("layer-heart", xml))
    return d
_plain("1fa76", "grey", "grey", "cool steel-periwinkle ramp from pale chrome through lavender-slate to an indigo-steel rim and sky-silver bounce")
_plain("1f90d", "white", "white", "White Object Ramp with periwinkle-lavender shadow hems and a soft lavender bounce")


def heart_fissure(pts, w):
    """Path data for a jagged crack along pts, w wide at pts[0] and tapering to a point at the end."""
    left, right = [], []
    for i, (x, y) in enumerate(pts[:-1]):
        (ax, ay), (bx, by) = pts[max(i - 1, 0)], pts[i + 1]
        l = math.hypot(bx - ax, by - ay)
        h = w / 2 * (1 - i / (len(pts) - 1))
        nx, ny = -(by - ay) / l * h, (bx - ax) / l * h
        left.append((x + nx, y + ny))
        right.append((x - nx, y - ny))
    return "M " + " L ".join(pt(q) for q in left + [pts[-1]] + right[::-1]) + " Z"


@emoji("1f494", "heart")
def e_1f494():
    d = new("1f494", "broken heart: a plump lineless red heart split by a jagged crack into two slightly rotated halves with a bright lit edge and fine hairline cracks spreading from the break, shaded with the Red Ramp and a hot rose bounce.")
    zig = [(64, 6), (64, 29.4), (73, 48), (58, 66), (71, 82), (61, 98), (67, 124)]
    pl_l = Place(1.0, -4.0, 1.5, -5)
    pl_r = Place(1.0, 4.0, -1.0, 4)
    # each crack spreads from a notch of its own half; it starts past the break, so the half's clip cuts the root flush
    cracks = {-1: ([(64, 63), (51, 69), (45, 67), (34, 75)],), 1: ([(67, 46), (81, 51), (85, 48), (98, 56)], [(66, 81), (78, 84), (83, 91)])}
    halves = []
    for nm, pl_, side in (("hl", pl_l, -1), ("hr", pl_r, 1)):
        hl_line = ""
        if side > 0:
            zp0 = " L ".join(pt(pl_.p(x, y)) for x, y in zig)
            hl_line = f'      <path d="M {zp0}" fill="none" stroke="#FFD4B8" stroke-opacity="0.6" stroke-width="2.4" stroke-linejoin="round" />'
        hl_line = "".join(f'<path d="{heart_fissure([pl_.p(x, y) for x, y in c], 2.8)}" fill="#8E0F3C" fill-opacity="0.55" />' for c in cracks[side]) + hl_line
        _, xml = heart(d, nm, "red", pl_, extra_clipped=hl_line)
        poly = [(-30 if side < 0 else 160, 6)] + zig + [(-30 if side < 0 else 160, 124)]
        pts = [pl_.p(x, y) for x, y in poly]
        d.d(f"clip-half-{nm}", f'<clipPath id="@clip-half-{nm}"><path d="M {" L ".join(pt(p) for p in pts)} Z" /></clipPath>')
        halves.append(f'<g clip-path="url(#@clip-half-{nm})">\n    {xml}\n    </g>')
    d.add(G("layer-heart", *halves))
    return d


def arrow_xml(d, ang, c=(64, 64), part="all"):
    """Gold arrow along local +x (head) / -x (fletching).  part='back' = fletching + rear half of the shaft (drawn BEHIND
    the heart), part='front' = front half of the shaft + head (drawn over it), so the arrow pierces the heart."""
    def R(pts):
        return [rot_pt((c[0] + x, c[1] + y), ang, c) for x, y in pts]
    x0, x1 = {"all": (-62, 42), "back": (-62, 4), "front": (-2, 42)}[part]
    shaft = round_poly(R([(x0, -3.8), (x1, -3.8), (x1, 3.8), (x0, 3.8)]), 3.8)
    head = round_poly(R([(30, -13), (58, 0), (30, 13), (36, 0)]), [2.6, 2.6, 2.6, 1.5])
    def vane(s):
        return round_poly(R([(-29, s * 1), (-46, s * 15), (-66, s * 15), (-51, s * 1)]), [2.0, 5.5, 6.5, 2.0])
    fl_t, fl_b = vane(-1), vane(1)
    barbs = "".join(f'<path d="M {pt(a)} L {pt(b_)}" />' for s_ in (-1, 1) for x in (-40, -48)
                    for a, b_ in [R([(x, s_ * 4), (x - 8, s_ * 11.5)])])
    out = []
    if part != "back":
        out.append(on_heart(shadow_path(d, shaft, 1.2, 2.0, "#7A1038", 0.3) + shadow_path(d, head, 1.2, 2.0, "#7A1038", 0.3), "heart"))
    if part != "front":
        out.append(volume(d, "fletch-b", [f'<path d="{fl_b}" />'], PINK, pbox(R([(-66, 1), (-66, 15), (-46, 15), (-29, 1)]), 2)))
        out.append(volume(d, "fletch-t", [f'<path d="{fl_t}" />'], PINK, pbox(R([(-66, -1), (-66, -15), (-46, -15), (-29, -1)]), 2)))
        out.append(f'<g fill="none" stroke="#9C1E63" stroke-opacity="0.55" stroke-width="1.6" stroke-linecap="round">{barbs}</g>')
    out.append(volume(d, f"shaft-{part}", [f'<path d="{shaft}" />'], GOLD, pbox(R([(x0, -4), (x1, -4), (x1, 4), (x0, 4)]), 3)))
    if part != "back":
        out.append(volume(d, "head", [f'<path d="{head}" />'], GOLD, pbox(R([(30, -13), (58, 0), (30, 13)]), 2)))
    return out


@emoji("1f498", "heart")
def e_1f498():
    d = new("1f498", "heart with arrow: a plump lineless red heart pierced diagonally by a gold satin-metal arrow that comes out of a small puncture wound: the pink-fletched tail enters behind the upper-right lobe and the shaft and rounded arrowhead come out of the front toward the lower left.")
    d.add(G("layer-arrow-back", *arrow_xml(d, 138, (64, 64), "back")))
    _, xml = heart(d, "heart", "red", Place(0.78, -5, 7))
    d.add(G("layer-heart", xml))
    # the shaft comes out of a small torn hole: a bruised rim, a lit lower lip and a dark opening the shaft starts inside of
    hx, hy = 67.2, 61.2
    tear = round_poly([rot_pt((hx + x, hy + y), 138, (hx, hy)) for x, y in ((-4.4, -0.6), (-2.8, -5), (-0.3, -6.6), (1.6, -5), (4, -4.4), (3.4, 0), (4.4, 3.6), (1.4, 5), (0.2, 6.8), (-2.6, 5))], 1.2)
    d.d("bruise", '''<radialGradient id="@bruise">
      <stop offset="50%" stop-color="#8E0F3C" stop-opacity="0.5" />
      <stop offset="76%" stop-color="#8E0F3C" stop-opacity="0.24" />
      <stop offset="100%" stop-color="#8E0F3C" stop-opacity="0" />
    </radialGradient>''')
    d.add(G("layer-wound", f'<ellipse cx="{hx}" cy="{hy}" rx="12" ry="10" transform="rotate(48 {hx} {hy})" fill="url(#@bruise)" />',
            f'<path d="{tear}" transform="translate(0.9 1.3)" fill="#FF9A9A" fill-opacity="0.75" />', f'<path d="{tear}" fill="#5A0A2C" />'))
    d.add(G("layer-arrow-front", *arrow_xml(d, 138, (64, 64), "front")))
    return d


def ribbon_wrap(d, clip, cx, cy, w=13):
    """Two satin bands that cross at (cx, cy) and run round the heart: each is clipped to it and bows with its belly, and
    darkens where it turns away at the edge."""
    h = w / 2
    vert = f"M {cx - h} 0 Q {cx - h - 1.5} 70 {cx - h + 1} 128 L {cx + h - 1} 128 Q {cx + h + 1.5} 70 {cx + h} 0 Z"
    horiz = f"M 0 {cy - h - 9} Q {cx} {cy - h + 9} 128 {cy - h - 9} L 128 {cy + h - 9} Q {cx} {cy + h + 9} 0 {cy + h - 9} Z"
    ramp = lambda name, axis: d.d(name, f'''<linearGradient id="@{name}" gradientUnits="userSpaceOnUse" {axis}>
      <stop offset="0%" stop-color="#C46A22" />
      <stop offset="18%" stop-color="#FFC234" />
      <stop offset="42%" stop-color="#FFE98A" />
      <stop offset="74%" stop-color="#F5A623" />
      <stop offset="100%" stop-color="#B4551F" />
    </linearGradient>''')
    ramp("band-h", 'x1="12" y1="0" x2="116" y2="0"')
    ramp("band-v", 'x1="0" y1="18" x2="0" y2="116"')
    cast = lambda p: f'<path d="{p}" transform="translate(1.2 2.6)" fill="#7A1038" fill-opacity="0.42" filter="url(#@blur-shadow)" />'
    return (f'<g clip-path="{clip}">{cast(vert)}<path d="{vert}" fill="url(#@band-v)" />{cast(horiz)}<path d="{horiz}" fill="url(#@band-h)" /></g>')


SATIN = dict(GOLD, metal=False)   # ribbon, not metal


def heart_crease(p0, c, p1, w):
    """Path data for a crease that is w wide at its root p0 and runs out to nothing at p1."""
    l = math.hypot(c[0] - p0[0], c[1] - p0[1])
    nx, ny = -(c[1] - p0[1]) / l * w / 2, (c[0] - p0[0]) / l * w / 2
    return (f"M {pt(p0, nx, ny)} Q {pt(c, nx * 0.7, ny * 0.7)} {pt(p1)} Q {pt(c, -nx * 0.7, -ny * 0.7)} {pt(p0, -nx, -ny)} Z")


def bow_xml(d, cx, cy):
    """Tied bow: two notched tails, two open loops that show their inside, and a knot that pinches them."""
    m = lambda k, pts: [(cx + k * x, cy + y) for x, y in pts]
    C = lambda k, *v: " ".join(f"{f(cx + k * v[i])} {f(cy + v[i + 1])}" for i in range(0, len(v), 2))
    out = []
    for k, side in ((-1, "l"), (1, "r")):
        tail = f"M {C(k, 1, 2)} C {C(k, 8, 10, 11, 20, 13, 34)} L {C(k, 19.5, 28.5)} L {C(k, 27, 31)} C {C(k, 24, 18, 18, 8, 7, -1)} Z"
        out += [shadow_path(d, tail, 1.0, 2.2, "#7A1038", 0.36), volume(d, f"tail-{side}", [f'<path d="{tail}" />'], SATIN, pbox(m(k, [(0, 0), (27, 34)])))]
    for k, side in ((-1, "l"), (1, "r")):
        loop = f"M {C(k, 2, 0)} C {C(k, 10, -14, 24, -23, 33, -18)} C {C(k, 40, -13, 39, 4, 32, 8)} C {C(k, 24, 12, 11, 7, 2, 0)} Z"
        hole = f"M {C(k, 10, -1.5)} C {C(k, 16, -9, 25, -14.5, 30, -11.5)} C {C(k, 33.5, -8.5, 33, 0, 29.5, 2.5)} C {C(k, 25, 5, 16, 2.5, 10, -1.5)} Z"
        out += [shadow_path(d, loop, 1.0, 2.2, "#7A1038", 0.36), volume(d, f"loop-{side}", [f'<path d="{loop}" />'], SATIN, pbox(m(k, [(2, -21), (38, 9)]))),
                f'<path d="{hole}" fill="#A84F1C" />', f'<path d="{hole}" transform="translate(0.8 1.4)" fill="#D9822B" fill-opacity="0.55" filter="url(#@blur-soft)" />']
    for k in (-1, 1):
        for w, *q in ((1.7, (6, -3.8), (12.5, -10.6), (20, -14.2)), (1.7, (6, 5), (12.5, 11), (16.5, 22))):
            out.append(f'<path d="{heart_crease(*m(k, q), w)}" fill="#9A4A1C" fill-opacity="0.6" />')
    knot = round_poly([(cx - 7.4, cy - 7), (cx + 7.4, cy - 7), (cx + 8, cy + 7), (cx - 8, cy + 7)], 5)
    out += [shadow_path(d, knot, 0.8, 1.8, "#7A1038", 0.36), volume(d, "knot", [f'<path d="{knot}" />'], SATIN, (cx - 8, cy - 7, 16, 14))]
    return out


@emoji("1f49d", "heart")
def e_1f49d():
    d = new("1f49d", "heart with ribbon: a plump lineless red heart wrapped like a gift by two crossing gold satin ribbon bands, tied in front with a bow that has two open loops and two notched tails, creased where the knot gathers them.")
    blur_filters(d)
    pl = Place(1.0, 0, 0)
    _, xml = heart(d, "heart", "red", pl)
    d.d("clip-wrapped", f'<clipPath id="@clip-wrapped"><path d="{pl.d(HEART_D)}" /></clipPath>')
    d.add(G("layer-heart", xml))
    d.add(G("layer-ribbon", ribbon_wrap(d, "url(#@clip-wrapped)", 64, 52), *bow_xml(d, 64, 52)))
    return d


@emoji("1f496", "heart")
def e_1f496():
    d = new("1f496", "sparkling heart: a plump lineless pink heart shaded with the Pink Ramp surrounded by three glowing self-lit four-point gold sparkles.")
    _, xml = heart(d, "heart", "pink", Place(0.78, -3, 7))
    d.add(G("layer-heart", xml))
    d.add(G("layer-sparkles", sparkle(d, "sp1", 98, 28, 19, 0.17), sparkle(d, "sp2", 20, 36, 11, 0.18), sparkle(d, "sp3", 108, 88, 11.5, 0.18)))
    return d


@emoji("1f497", "heart")
def e_1f497():
    d = new("1f497", "growing heart: a plump lineless pink heart at the centre with two translucent larger pink heart halos swelling outward around it.")
    outer = heart(d, "ring2", "pink", Place(1.02, 0, -0.5))[1]
    mid = heart(d, "ring1", "pink", Place(0.88, 0, 1.5))[1]
    _, main = heart(d, "heart", "pink", Place(0.72, 0, 5))
    d.add(G("layer-halos", f'<g opacity="0.26">{outer}</g>', f'<g opacity="0.46">{mid}</g>'))
    d.add(G("layer-heart", main))
    return d


def tick(d, name, p0, p1, w=6.4):
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]
    mask = f'<path d="M {pt(p0)} L {pt(p1)}" stroke="#FFFFFF" stroke-width="{w}" stroke-linecap="round" fill="none" />'
    return volume_masked(d, name, mask, fam_ramp("pink"), pbox([p0, p1], 4))


@emoji("1f493", "heart")
def e_1f493():
    d = new("1f493", "beating heart: a plump lineless red heart with glowing rosy pulse ticks radiating from both upper lobes.")
    blur_filters(d)
    _, xml = heart(d, "heart", "red", Place(0.78, 0, 9))
    d.add(G("layer-heart", xml))
    d.add(G("layer-pulse",
            tick(d, "tk1", (17, 22), (26, 31)), tick(d, "tk2", (9, 45), (21, 45)),
            tick(d, "tk3", (111, 22), (102, 31)), tick(d, "tk4", (119, 45), (107, 45))))
    return d


def arc_stroke(d, name, center, rx, ry, a0, a1, ang, w, fam, inside=""):
    p0 = (center[0] + rx * math.cos(math.radians(a0)), center[1] + ry * math.sin(math.radians(a0)))
    p1 = (center[0] + rx * math.cos(math.radians(a1)), center[1] + ry * math.sin(math.radians(a1)))
    p0, p1 = rot_pt(p0, ang, center), rot_pt(p1, ang, center)
    large = 1 if abs(a1 - a0) > 180 else 0
    dd = f"M {pt(p0)} A {f(rx)} {f(ry)} {f(ang)} {large} 1 {pt(p1)}"
    d.d(f"{name}-fade", f'''<linearGradient id="@{name}-fade" gradientUnits="userSpaceOnUse" x1="{f(p0[0])}" y1="{f(p0[1])}" x2="{f(p1[0])}" y2="{f(p1[1])}">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0" />
      <stop offset="45%" stop-color="#FFFFFF" stop-opacity="1" />
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="1" />
    </linearGradient>''')
    mask = f'<path d="{dd}" fill="none" stroke="url(#@{name}-fade)" stroke-width="{w}" stroke-linecap="round" />'
    return volume_masked(d, name, mask, fam_ramp(fam), pbox([p0, p1, (center[0] - rx, center[1] - ry), (center[0] + rx, center[1] + ry)]), inside)


@emoji("1f49e", "heart")
def e_1f49e():
    d = new("1f49e", "revolving hearts: a large pink heart and a smaller red heart tilted toward each other, circling inside two glowing curved orbit trails.")
    big_at, small_at = Place(0.62, -14, -9, -10), Place(0.5, 19, 17, 14)
    # each heart shades the trail that passes behind it, or a trail in the same colour reads as a third lobe
    shade = lambda at: shadow_path(d, at.d(HEART_D), 0, 0, "#8E1048", 0.6)
    d.add(G("layer-orbit", arc_stroke(d, "orb1", (64, 64), 54, 38, 190, 330, -28, 6.6, "pink", shade(big_at)),
            arc_stroke(d, "orb2", (64, 64), 54, 38, 10, 150, -28, 6.6, "red", shade(small_at))))
    _, big = heart(d, "heart-b", "pink", big_at)
    _, small = heart(d, "heart-s", "red", small_at)
    d.add(G("layer-hearts", big, on_heart(shadow_path(d, small_at.d(HEART_D), 0, 2.2, "#8E1048", 0.3), "heart-b"), small))
    return d


@emoji("1f495", "heart")
def e_1f495():
    d = new("1f495", "two hearts: a larger plump pink heart and a smaller rose-pink heart tilted toward each other, shaded with the Pink Ramp and a lavender-pink bounce.")
    _, back = heart(d, "heart-a", "pink", Place(0.7, -14, -10, -9))
    _, front = heart(d, "heart-b", "pink", Place(0.54, 24, 21, 14))
    d.add(G("layer-hearts", back, on_heart(shadow_path(d, Place(0.54, 24, 21, 14).d(HEART_D), 0, 2.2, "#8E1048", 0.3), "heart-a"), front))
    return d


@emoji("1f49f", "heart")
def e_1f49f():
    d = new("1f49f", "heart decoration: a satin violet rounded-square badge with a bold white plump heart pictogram.")
    blur_filters(d)
    badge = round_poly([(15, 15), (113, 15), (113, 113), (15, 113)], 22)
    d.d("glyph", '''<linearGradient id="@glyph" x1="25%" y1="0%" x2="75%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="100%" stop-color="#FFE4F4" />
    </linearGradient>''')
    pl = Place(0.52, 0, 2)
    hd = pl.d(HEART_D)
    d.add(G("layer-badge", volume(d, "badge", [f'<path d="{badge}" />'], fam_ramp("purple"), (15, 15, 98, 98))))
    d.add(G("layer-pictogram", f'<path d="{hd}" transform="translate(0.8 1.8)" fill="#401C8C" fill-opacity="0.34" filter="url(#@blur-shadow)" />', f'<path d="{hd}" fill="url(#@glyph)" />'))
    return d


@emoji("2763", "heart")
def e_2763():
    d = new("2763", "heart exclamation: a tall plump lineless red exclamation bar with a rounded tapering body whose dot is a small plump red heart, shaded with the Red Ramp.")
    bar = "M 49 22 C 49 12 56 8 64 8 C 72 8 79 12 79 22 C 79 38 73 56 71 66 C 70.4 72 67.6 74 64 74 C 60.4 74 57.6 72 57 66 C 55 56 49 38 49 22 Z"
    d.add(G("layer-bar", volume(d, "bar", [f'<path d="{bar}" />'], fam_ramp("red"), (49, 8, 30, 66))))
    blur_filters(d)
    _, xml = heart(d, "dot", "red", Place(0.42, 0, 35.5))
    d.add(G("layer-dot", xml))
    return d


def fire_gradient(d, name, cx, cy, r):
    d.d(name, f'''<radialGradient id="@{name}" gradientUnits="userSpaceOnUse" cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fx="{f(cx)}" fy="{f(cy + r * 0.25)}">
      <stop offset="0%" stop-color="#FFFCE0" />
      <stop offset="28%" stop-color="#FFE03D" />
      <stop offset="62%" stop-color="#FF832B" />
      <stop offset="100%" stop-color="#FF4545" />
    </radialGradient>''')
    return f"url(#@{name})"


@emoji("2764-200d-1f525", "heart")
def e_heart_fire():
    d = new("2764-200d-1f525", "heart on fire: a plump lineless red heart sitting in a blaze of swaying flame tongues, orange-red outside and glowing yellow inside, with the yellow flames licking up over the front of the heart.")
    blur_filters(d)

    def blaze(*curves):
        def t(pt):
            x, y = map(float, pt.split())
            return f"{f(64 + (x - 64) * 0.92)} {f(118 + (y - 121) * 0.92)}"
        return f"M {t(curves[-1][-1])} " + " ".join("C " + " ".join(map(t, c)) for c in curves) + " Z"

    outer_d = blaze(("46 121", "13 98", "12 72"), ("12 58", "23 50", "21 32"), ("29 36", "35 42", "37 50"), ("35 30", "47 20", "55 6"),
                    ("58 22", "77 28", "80 47"), ("87 41", "91 32", "89 19"), ("103 33", "116 50", "116 72"), ("115 98", "82 121", "64 121"))
    # its tips and valleys sit inside the outer tongues; a scaled copy pushes the right tip through the orange edge
    inner_d = blaze(("50 115", "22 96", "20 74"), ("20 63", "28 58", "27 47"), ("33 50", "38 55", "41 62"), ("41 46", "51 38", "56 25"),
                    ("60 38", "73 42", "78 60"), ("88 55", "94 47", "94 38"), ("102 49", "108 60", "108 74"), ("106 96", "78 115", "64 115"))

    # Shares the inner fire's gradient, so it merges with the yellow beside the heart and only shows where it crosses the red.
    # It stays on the lower third: licks along the sides hide the heart's V and look like dripping.
    front_d = ("M 64 112 C 53 112 41 102 34 88 C 40 90 45 86 44 77 C 51 83 52 92 56 100 C 62 94 65 86 62 74 "
               "C 72 80 72 92 75 101 C 80 96 85 89 84 80 C 87 85 90 88 94 88 C 87 102 75 112 64 112 Z")

    def ramp(name, y0, y1, stops):
        d.d(name, f'<linearGradient id="@{name}" gradientUnits="userSpaceOnUse" x1="58" y1="{y0}" x2="68" y2="{y1}">'
            + "".join(f'<stop offset="{o}%" stop-color="{c}" />' for o, c in stops) + "</linearGradient>")
        return f"url(#@{name})"

    outer = ramp("fire-outer", 12, 118, [(0, "#FF4545"), (45, "#FF832B"), (100, "#FF4545")])
    inner = ramp("fire-inner", 30, 114, [(0, "#FFB02E"), (40, "#FFE03D"), (100, "#FFB02E")])
    d.add(G("layer-fire", f'<path d="{outer_d}" fill="{outer}" />', f'<path d="{inner_d}" fill="{inner}" />'))
    pl = Place(0.74, 0, 10)
    _, xml = heart(d, "heart", "red", pl)
    d.d("clip-heart-lit", f'<clipPath id="@clip-heart-lit"><path d="{pl.d(HEART_D)}" /></clipPath>')
    d.add(G("layer-heart", xml, f'<g clip-path="url(#@clip-heart-lit)"><path d="{front_d}" fill="#FF832B" stroke="#FF832B" stroke-width="3.6" stroke-linejoin="round" filter="url(#@blur-soft)" /></g>'))
    d.add(G("layer-flame-front", f'<path d="{front_d}" fill="{inner}" />'))
    return d


@emoji("2764-200d-1fa79", "heart")
def e_heart_mend():
    d = new("2764-200d-1fa79", "mending heart: a plump lineless red heart held together by a sandy-tan adhesive bandage strip with a cream centre pad and tiny perforations, wrapping around the heart, with a crack running from the cleft into the bandage and out toward the tip.")
    blur_filters(d)
    _, xml = heart(d, "heart", "red", Place(0.96, 0, 1))
    d.add(G("layer-heart", xml))
    pl = Place(0.96, 0, 1)
    hd = pl.d(HEART_D)
    d.d("clip-heart-mend", f'<clipPath id="@clip-heart-mend"><path d="{hd}" /></clipPath>')
    hclip = "url(#@clip-heart-mend)"
    # one crack from the cleft toward the tip; the bandage covers its middle
    crack = "M 64 22 L 64 32 L 71 41 L 63 60"

    def draw(color, op, end):
        tail = heart_fissure([(58, 72), (69, 89), (61, 97), end], 4.6)
        return (f'<path d="{crack}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="2.6" stroke-linejoin="round" />'
                f'<path d="{tail}" fill="{color}" fill-opacity="{op}" />')
    d.add(G("layer-crack", f'<g clip-path="{hclip}"><g transform="translate(1.4 1.2)">{draw("#FFD4B8", 0.55, (64, 103))}</g>{draw("#762B39", 1, (66, 107))}</g>'))
    c = (64, 66)
    ANG = -38
    bow = lambda x: 0.0034 * x * x  # the strip bends with the heart's belly instead of staying a straight rod

    def band(x0, x1, half, n=24):
        top = [(x0 + (x1 - x0) * k / n) for k in range(n + 1)]
        pts = [(x, -half + bow(x)) for x in top] + [(x, half + bow(x)) for x in top[::-1]]
        return [rot_pt((c[0] + x, c[1] + y), ANG, c) for x, y in pts]
    strip_pts = band(-64, 64, 14)
    pad_pts = band(-15, 15, 14, 8)
    strip = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in strip_pts) + " Z"
    pad = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pad_pts) + " Z"
    box = pbox(strip_pts, 2)
    holes = ""
    for lx in (-42, -34, -26, 26, 34, 42):
        for ly in (-5.2, 5.2):
            hx, hy = rot_pt((c[0] + lx, c[1] + ly + bow(lx)), ANG, c)
            holes += f'<circle cx="{f(hx)}" cy="{f(hy)}" r="1.5" fill="#C98B63" fill-opacity="0.7" />'
    d.d("clip-strip-mend", f'<clipPath id="@clip-strip-mend"><path d="{strip}" /></clipPath>')
    ex0, ey0 = rot_pt((c[0] - 56, c[1]), ANG, c)
    ex1, ey1 = rot_pt((c[0] + 56, c[1]), ANG, c)
    d.d("turn", f'<linearGradient id="@turn" gradientUnits="userSpaceOnUse" x1="{f(ex0)}" y1="{f(ey0)}" x2="{f(ex1)}" y2="{f(ey1)}">'
        + "".join(f'<stop offset="{o}%" stop-color="#A65E44" stop-opacity="{a}" />' for o, a in ((0, 0.75), (20, 0), (80, 0), (100, 0.75))) + "</linearGradient>")
    d.add(G("layer-bandage", f'<g clip-path="{hclip}">', shadow_path(d, strip, 1.2, 2.0, "#7A1038", 0.32), volume(d, "strip", [f'<path d="{strip}" />'], HONEY, box),
            f'<path d="{pad}" fill="url(#@pad)" />', holes, f'<path d="{strip}" fill="url(#@turn)" />', '</g>'))
    d.d("pad", '''<linearGradient id="@pad" x1="30%" y1="0%" x2="70%" y2="100%">
      <stop offset="0%" stop-color="#FFFCE8" />
      <stop offset="100%" stop-color="#F2D2A6" />
    </linearGradient>''')
    return d


PAPER = dict(
    base=[(0, "#FFFFFF"), (30, "#FFF1F6"), (62, "#FFD4E6"), (88, "#F2A6C6"), (100, "#DE86B2")],
    bounce=[(0, "#E87DFF", 0.5), (46, "#E87DFF", 0.2), (100, "#E87DFF", 0)],
    bry=40,
)


@emoji("1f48c", "heart")
def e_1f48c():
    d = new("1f48c", "love letter: a wide lineless blush-pink envelope with a lighter folded flap, soft lavender-rose fold shading, and a plump red heart seal in the middle.")
    blur_filters(d)
    body = round_poly([(10, 28), (118, 28), (118, 106), (10, 106)], 13)
    flap = round_poly([(10, 28), (118, 28), (64, 74)], [13, 13, 5])
    d.d("flap", '''<linearGradient id="@flap" x1="30%" y1="0%" x2="70%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="55%" stop-color="#FFF4F8" />
      <stop offset="100%" stop-color="#FFD9E8" />
    </linearGradient>''')
    d.add(G("layer-envelope", volume(d, "env", [f'<path d="{body}" />'], PAPER, (10, 28, 108, 78)),
            '<g clip-path="url(#@clip-env)"><path d="M 8 107.6 L 52 68 M 120 107.6 L 76 68" fill="none" stroke="#B85A92" stroke-opacity="0.27" stroke-width="2.2" /></g>'))
    d.add(G("layer-flap", f'<g clip-path="url(#@clip-env)">{shadow_path(d, flap, 0.6, 2.4, "#9C1E63", 0.3)}</g>', f'<path d="{flap}" fill="url(#@flap)" />'))
    _, xml = heart(d, "seal", "red", Place(0.38, 0, 2))
    d.add(G("layer-seal", xml))
    return d


LIPS = dict(
    base=[(0, "#FFB58A"), (26, "#FF5454"), (56, "#EE2B47"), (84, "#C9164B"), (100, "#9C1143")],
    bounce=[(0, "#FF78A8", 0.72), (48, "#FF5C8D", 0.34), (100, "#D91E4D", 0)],
    bry=34,
)


@emoji("1f48b", "emotion")
def e_1f48b():
    d = new("1f48b", "kiss mark: plump lineless red lips with a double cupid's-bow upper lip and a deep wine centre seam, shaded with the Red Ramp.")
    blur_filters(d)
    ang = 0  # symmetric lip print (the -12 deg tilt made one corner read pointed and the seam off-centre)
    upper = rot_d("M 10 70 C 22 54 40 44 54 50 C 59 52 61 56 64 56 C 67 56 69 52 74 50 C 88 44 106 54 118 70 C 100 80 82 82 64 82 C 46 82 28 80 10 70 Z", ang, (64, 72))
    lower = rot_d("M 10 70 C 28 77 46 78 64 78 C 82 78 100 77 118 70 C 108 98 90 112 64 112 C 38 112 20 98 10 70 Z", ang, (64, 72))
    seam = rot_d("M 11 70.6 C 30 79.4 47 80.7 64 80.7 C 81 80.7 98 79.4 117 70.6 C 98 83.6 81 85.3 64 85.3 C 47 85.3 30 83.6 11 70.6 Z", ang, (64, 72))
    d.add(G("layer-lips",
            volume(d, "lower", [f'<path d="{lower}" />'], LIPS, (10, 70, 108, 42)),
            volume(d, "upper", [f'<path d="{upper}" />'], LIPS, (10, 44, 108, 38)),
            f'<path d="{seam}" fill="#6E1038" />',
            f'<path d="M 32 78.4 C 43 80.8 53 81.6 64 81.6 C 75 81.6 85 80.8 96 78.4" fill="none" stroke="#8C5978" stroke-opacity="0.4" stroke-width="1.6" stroke-linecap="round" filter="url(#@blur-ridge)" />'))
    return d


# ============================================================================= EMOTION SYMBOLS
def smask(d_, w, extra=""):
    return f'<path d="{d_}" fill="none" stroke="#FFFFFF" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round"{extra} />'


def sshadow(doc, inner, color="#9C1143", op=0.24):
    blur_filters(doc)
    return f'<g transform="translate(1.2 1.8)" fill="none" stroke="{color}" stroke-opacity="{f(op)}" stroke-linecap="round" stroke-linejoin="round" filter="url(#@blur-shadow)">{inner}</g>'


@emoji("1f4af", "emotion")
def e_1f4af():
    d = new("1f4af", "hundred points: a bold tilted red 100 with plump round-capped numerals shaded with the Red Ramp and two rounded underlines.")
    blur_filters(d)
    parts = ['<path d="M 17 36 L 31 26 L 31 74" />', '<path d="M 59 26 A 13 24 0 1 0 59 74 A 13 24 0 1 0 59 26 Z" />',
             '<path d="M 95 26 A 13 24 0 1 0 95 74 A 13 24 0 1 0 95 26 Z" />']
    lines = ['<path d="M 22 90 L 108 90" />', '<path d="M 36 103 L 96 103" />']

    def strk(p, w):
        return p.replace("<path ", f'<path fill="none" stroke="#FFFFFF" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" ')
    mask = '<g transform="rotate(-8 64 64)">' + "".join(strk(p, 12) for p in parts) + "".join(strk(p, 6.4) for p in lines) + "</g>"
    d.add(G("layer-100", volume_masked(d, "num", mask, fam_ramp("red"), (6, 14, 116, 100))))
    return d


@emoji("1f4a2", "emotion")
def e_1f4a2():
    d = new("1f4a2", "anger symbol: the manga popping-vein mark, four thick red strokes, each bending through its own quadrant with the bend toward the centre, leaving an open cross between them, shaded with the Red Ramp and lit from the upper left.")
    veins = []
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        p = [(64 + sx * (x - 64), 64 + sy * (y - 64)) for x, y in ((50, 17), (53, 42), (42, 53), (17, 50))]
        veins.append(f"M {pt(p[0])} C {pt(p[1])} {pt(p[2])} {pt(p[3])}")
    d.add(G("layer-anger", volume_masked(d, "veins", "".join(smask(v, 14) for v in veins), fam_ramp("red"), (10, 10, 108, 108))))
    return d


@emoji("1f4a5", "emotion")
def e_1f4a5():
    d = new("1f4a5", "collision: a self-lit starburst with rounded spiky tips glowing from a bright cream core through gold and tangerine to a hot vermilion edge, with a lighter inner burst.")
    # tip and notch radii vary around the ring so the burst does not read as a cog
    def burst(radii, corner):
        return round_poly([(64 + r * math.sin(math.radians(22.5 * k)), 64 - r * math.cos(math.radians(22.5 * k))) for k, r in enumerate(radii)], corner)
    outer = burst((56, 34, 50, 30, 58, 32, 48, 30, 54, 32, 50, 30, 58, 34, 52, 30), 3.4)
    inner = burst((32, 20, 30, 19, 33, 20, 29, 19, 31, 20, 30, 19, 33, 20, 30, 19), 2.6)
    fire = fire_gradient(d, "burst", 62, 60, 62)
    d.d("burst-in", '''<radialGradient id="@burst-in" gradientUnits="userSpaceOnUse" cx="60" cy="58" r="34">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="50%" stop-color="#FFFCE0" />
      <stop offset="100%" stop-color="#FFE03D" />
    </radialGradient>''')
    d.add(G("layer-burst", f'<path d="{outer}" fill="{fire}" />', f'<path d="{inner}" fill="url(#@burst-in)" />'))
    return d


@emoji("1f4ab", "emotion")
def e_1f4ab():
    d = new("1f4ab", "dizzy: a plump self-lit gold star with a bright cream core inside a glowing circular swirl trail, with two small gold sparkles.")
    blur_filters(d)
    d.d("star-g", '''<radialGradient id="@star-g" gradientUnits="userSpaceOnUse" cx="58" cy="62" r="40">
      <stop offset="0%" stop-color="#FFFCE0" />
      <stop offset="40%" stop-color="#FFE03D" />
      <stop offset="80%" stop-color="#FFB326" />
      <stop offset="100%" stop-color="#FF832B" />
    </radialGradient>''')
    star = round_poly(star_pts(62, 68, 34, 16), 5)
    # the tail fades through the stroke's own gradient (COLRv1 has no gradient masks); the axis starts at the tail's end,
    # because a flatter one brings the end back after the leftmost point
    d.d("swirl-g", '''<linearGradient id="@swirl-g" gradientUnits="userSpaceOnUse" x1="22" y1="97" x2="112" y2="55">
      <stop offset="2.4%" stop-color="#FFE03D" stop-opacity="0" />
      <stop offset="16%" stop-color="#FFE03D" stop-opacity="0.35" />
      <stop offset="47%" stop-color="#FFE650" stop-opacity="1" />
      <stop offset="74%" stop-color="#FFD235" stop-opacity="1" />
      <stop offset="100%" stop-color="#FFA81E" stop-opacity="1" />
    </linearGradient>''')
    d.d("swirl-end", '''<radialGradient id="@swirl-end" gradientUnits="userSpaceOnUse" cx="106" cy="98" r="42">
      <stop offset="0%" stop-color="#E0711F" stop-opacity="0.9" />
      <stop offset="100%" stop-color="#E0711F" stop-opacity="0" />
    </radialGradient>''')
    a0, a1 = math.radians(150), math.radians(395)
    p0, p1 = ((64 + 52 * math.cos(a), 66 + 52 * math.sin(a)) for a in (a0, a1))
    swirl = f'd="M {pt(p0)} A 52 52 0 1 1 {pt(p1)}" fill="none" stroke-width="7.5" stroke-linecap="round"'
    d.add(G("layer-swirl", f'<path {swirl} stroke="url(#@swirl-g)" />', f'<path {swirl} stroke="url(#@swirl-end)" />'))
    d.add(G("layer-star", f'<path d="{star}" fill="url(#@star-g)" />'))
    d.add(G("layer-sparkles", sparkle(d, "sp1", 18, 100, 9), sparkle(d, "sp2", 112, 104, 8)))
    return d


@emoji("1f4a6", "emotion")
def e_1f4a6():
    d = new("1f4a6", "sweat droplets: three glossy blue liquid drops of different sizes splashing apart, shaded with the cerulean-to-indigo liquid ramp with white glints.")
    drops = [((44, 12), (-0.08, 1), 66, 23), ((96, 38), (0.12, 1), 42, 15.5), ((88, 84), (-0.1, 1), 32, 12)]
    d.add(G("layer-drops", *[liquid_drop(d, T, v, L, r, None)[0] for T, v, L, r in drops]))
    return d


def mitten(doc, name, cx, cy, s, rot, ramp, thumb=1):
    cs = [(cx, cy, 13 * s)]
    for a in (-128, -103, -77, -52):
        ar = math.radians(a + rot)
        cs.append((cx + math.cos(ar) * 13.2 * s, cy + math.sin(ar) * 13.2 * s, 5.6 * s))
    ta = math.radians((20 if thumb > 0 else 160) + rot)
    cs.append((cx + math.cos(ta) * 13.6 * s, cy + math.sin(ta) * 13.6 * s, 6.2 * s))
    return cloud(doc, name, cs, ramp, "#7A1038", 0.24)


def limb(doc, name, cx, cy, s, rot, ramp, mask_shapes, seams, box, under=None):
    blur_filters(doc)
    T = f"translate({f(cx)} {f(cy)}) rotate({f(rot)}) scale({f(s)})"
    Ts = f"translate({f(cx + 1.2)} {f(cy + 2.4)}) rotate({f(rot)}) scale({f(s)})"
    shadow = f'<g filter="url(#@blur-shadow)"><g transform="{Ts}" fill="#7A1038" fill-opacity="0.3" stroke="#7A1038" stroke-opacity="0.3">{mask_shapes("#7A1038")}</g></g>'
    # shadow only onto the part underneath, never onto the empty background
    shadow = f'<g mask="url(#@clip-{under})">{shadow}</g>\n    ' if under else ""
    inside = f'<g transform="{T}" fill="none" stroke="#54222D" stroke-opacity="0.5" stroke-width="{f(1.2 / s)}" stroke-linecap="round">{seams}</g>'
    return shadow + volume_masked(doc, name, f'<g transform="{T}">{mask_shapes(None)}</g>', ramp, box, inside=inside)


def fist_shapes(color):
    fill = f'fill="{color}"' if color else 'fill="#FFFFFF"'
    out = f'<rect x="-16" y="-6" width="32" height="25" rx="9" {fill} /><rect x="-10" y="10" width="20" height="44" rx="6" {fill} />'
    for x, top in ((-12, -13), (-4, -15.5), (4, -15), (12, -12)):
        out += f'<rect x="{x - 4.3}" y="{top}" width="8.6" height="24" rx="4.3" {fill} />'
    return out


def thumb_shapes(color):
    return f'<path d="M -12 8.5 Q -2 11 8.5 6" fill="none" stroke="{color or "#FFFFFF"}" stroke-width="9.4" stroke-linecap="round" />'


def leg_shapes(color):
    return f'<rect x="-10" y="-56" width="20" height="54" rx="4" fill="{color or "#FFFFFF"}" />'


def shoe_shapes(color):
    return f'<path d="M -11.5 -9 Q -11.5 -13 -7.5 -13 L 7 -13 Q 11 -13 12.5 -9 Q 15 -3 23 -1.5 Q 31 0.5 31 8 L 31 11 L -11.5 11 Z" fill="{color or "#FFFFFF"}" />'


def sole_shapes(color):
    return f'<rect x="-13.5" y="8" width="46.5" height="7.4" rx="3.7" fill="{color or "#FFFFFF"}" />'


@emoji("1faef", "emotion")
def e_1faef():
    d = new("1faef", "fight cloud: a plump lineless scalloped pearl-white dust cloud with periwinkle-lavender hems, a golden-yellow clenched fist punching out of the upper left, a leg in blue trousers and a red laced sneaker with a toe cap kicking out of the lower right, and gold sparkle accents.")
    blur_filters(d)
    fx, fy, fs, fr = 31, 31, 1.08, -42
    sx, sy, ss, sr = 91.5, 95.5, 0.8, -48
    fbox, sbox = (8, 8, 52, 52), (66, 62, 58, 58)
    seams = "".join(f'<path d="M {x} {y} L {x} 0" />' for x, y in ((-8, -8.5), (0, -11), (8, -8)))
    hem = '<path d="M -10 -17.5 L 10 -17.5" stroke="#2D32A6" />'
    trim = ('<path d="M 20.5 -4 Q 16 2 18.5 9" stroke="#8E0F3C" stroke-width="1.8" />'
            '<path d="M 13 -10 L 6.5 -6.5 M 17 -5 L 10.5 -1.5" stroke="#F4F5FD" stroke-opacity="0.95" stroke-width="2.8" />')
    limbs = [limb(d, "fist", fx, fy, fs, fr, YELLOW, fist_shapes, seams, fbox),
             limb(d, "thumb", fx, fy, fs, fr, YELLOW, thumb_shapes, "", (18, 24, 46, 46), "fist"),
             limb(d, "leg", sx, sy, ss, sr, BLUE, leg_shapes, hem, sbox),
             limb(d, "shoe", sx, sy, ss, sr, fam_ramp("red"), shoe_shapes, trim, sbox, "leg"),
             limb(d, "sole", sx, sy, ss, sr, WHITE, sole_shapes, "", sbox, "shoe")]
    d.add(G("layer-limbs", *limbs))
    # the cloud goes on last: its puffs cover the arm and leg roots, so both limbs come out of the dust
    cs = [(64, 65, 21)] + [(64 + 21 * math.cos(math.radians(a)), 65 + 19 * math.sin(math.radians(a)), r)
                           for a, r in ((-90, 12), (-42, 14), (0, 13), (45, 7.5), (95, 13.5), (140, 14), (182, 11), (225, 6.5))]
    cs += [(31, 82, 10), (95, 47, 10)]
    under = "".join(f'<g transform="translate({f(x)} {f(y)}) rotate({f(r)}) scale({f(k)})">{"".join(part("#FFFFFF") for part in parts)}</g>'
                    for x, y, r, k, parts in ((fx, fy, fr, fs, (fist_shapes, thumb_shapes)), (sx, sy, sr, ss, (leg_shapes, shoe_shapes, sole_shapes))))
    d.d("limbs-under", f'<mask id="@limbs-under" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">{under}</mask>')
    on_limbs = "".join(circles_shapes(cs))
    d.add(G("layer-cloud-shadow", f'<g mask="url(#@limbs-under)"><g transform="translate(1.2 1.8)" fill="#5C678F" fill-opacity="0.34" filter="url(#@blur-shadow)">{on_limbs}</g></g>'))
    d.add(G("layer-cloud", cloud(d, "dust", cs, THOUGHT, None)))
    d.add(G("layer-sparkles", sparkle(d, "sp1", 100, 24, 13, 0.18), sparkle(d, "sp2", 24, 106, 9), sparkle(d, "sp3", 72, 15, 7)))
    return d


WIND = dict(
    base=[(0, "#CDD4EF"), (30, "#BCC5E8"), (62, "#A7B2DB"), (88, "#8F9BCB"), (100, "#7684BC")],
    bounce=[(0, "#9CA8FF", 0.5), (50, "#B9B4F5", 0.2), (100, "#9CA8FF", 0)],
    bry=40,
)


@emoji("1f4a8", "emotion")
def e_1f4a8():
    d = new("1f4a8", "dashing away: three periwinkle-lavender wind streaks with curled ends rushing left to right.")
    # each curl is a 270 deg hook wide enough to keep its eye open at 16px (R11)
    paths = ["M 18 40 L 71 40 A 13.5 13.5 0 1 0 57.5 26.5", "M 18 63 L 94 63 A 15.5 15.5 0 1 1 78.5 78.5", "M 32 86 L 57 86 A 11 11 0 1 1 46 97"]
    ws = [10, 10, 9]
    mask = "".join(smask(p, w) for p, w in zip(paths, ws))
    d.add(G("layer-wind", volume_masked(d, "wind", mask, WIND, (6, 14, 112, 92))))
    return d


@emoji("1f573", "emotion")
def e_1f573():
    d = new("1f573", "hole: a dark plum pit sunk into a plump lineless caramel-brown ground disc, with a sunlit lower lip, soft inner wall shading, and a deep glowing-berry void.")
    blur_filters(d)
    d.d("pit", '''<radialGradient id="@pit" gradientUnits="userSpaceOnUse" cx="64" cy="84" r="44" fx="64" fy="88">
      <stop offset="0%" stop-color="#2A0E18" />
      <stop offset="55%" stop-color="#2E1420" />
      <stop offset="100%" stop-color="#6A3030" />
    </radialGradient>''')
    d.d("pit-glow", '''<radialGradient id="@pit-glow">
      <stop offset="0%" stop-color="#E08A55" stop-opacity="0.36" />
      <stop offset="50%" stop-color="#E08A55" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#E08A55" stop-opacity="0" />
    </radialGradient>''')
    d.d("clip-rim", '<clipPath id="@clip-rim"><ellipse cx="64" cy="70" rx="54" ry="33" /></clipPath>')
    d.add(G("layer-ground", volume(d, "rim", [ell(64, 70, 54, 33)], HAND, (10, 37, 108, 66))))
    d.add(G("layer-pit",
            '<ellipse cx="64" cy="72" rx="42" ry="22" fill="#54222D" fill-opacity="0.45" filter="url(#@blur-shadow)" />',
            '<ellipse cx="64" cy="72" rx="40" ry="21" fill="url(#@pit)" />',
            '<ellipse cx="64" cy="84" rx="32" ry="9" fill="url(#@pit-glow)" />',
            '<g clip-path="url(#@clip-rim)"><path d="M 20 80 A 46 30.2 0 0 0 108 80 A 46 26 0 0 1 20 80 Z" fill="#FFD9A6" fill-opacity="0.7" filter="url(#@blur-ridge)" /></g>'))
    return d


BUBBLE_PTS = [(10, 16), (118, 16), (118, 88), (60, 88), (34, 112), (36, 88), (10, 88)]
BUBBLE_R = [26, 26, 26, 4, 3, 3, 26]


def bubble(d, name, ramp, shadow="#2D32A6", box=(10, 16, 108, 96), pts=BUBBLE_PTS, rr=BUBBLE_R):
    p_ = round_poly(pts, rr)
    drop = shadow_path(d, p_, 1.2, 2.0, shadow, 0.28) + "\n    " if shadow else ""
    return p_, drop + volume(d, name, [f'<path d="{p_}" />'], ramp, box)


@emoji("1f4ac", "emotion")
def e_1f4ac():
    d = new("1f4ac", "speech balloon: a plump lineless sky-blue satin speech bubble with a rounded tail at the lower left and three white dots.")
    blur_filters(d)
    _, b = bubble(d, "bub", fam_ramp("blue"), None)
    d.d("dot", '''<linearGradient id="@dot" x1="30%" y1="0%" x2="70%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="100%" stop-color="#D2E4FF" />
    </linearGradient>''')
    dots = "".join(f'<circle cx="{x}" cy="52" r="7.6" fill="#1E4B9E" fill-opacity="0.26" transform="translate(0.8 1.6)" filter="url(#@blur-shadow)" /><circle cx="{x}" cy="52" r="7.6" fill="url(#@dot)" />' for x in (35, 64, 93))
    d.add(G("layer-bubble", b))
    d.add(G("layer-dots", dots))
    return d


@emoji("1f5e8", "emotion")
def e_1f5e8():
    d = new("1f5e8", "left speech bubble: a plump lineless pearl-white speech bubble with periwinkle-lavender hems and a tail pointing down-left, holding two soft slate-lavender text lines.")
    blur_filters(d)
    p_, b = bubble(d, "bub", WHITE, None)
    d.d("line", '''<linearGradient id="@line" gradientUnits="userSpaceOnUse" x1="28" y1="0" x2="100" y2="0">
      <stop offset="0%" stop-color="#7E88B5" />
      <stop offset="100%" stop-color="#5C678F" />
    </linearGradient>''')
    # the lit top would melt into a white page without an inner hem
    d.add(G("layer-bubble", b, f'<g clip-path="url(#@clip-bub)"><path d="{p_}" fill="none" stroke="#98A4D2" stroke-opacity="0.7" stroke-width="3.2" filter="url(#@blur-ridge)" /></g>'))
    d.add(G("layer-text", '<path d="M 30 40 L 98 40" stroke="url(#@line)" stroke-width="7" stroke-linecap="round" />',
            '<path d="M 30 62 L 72 62" stroke="url(#@line)" stroke-width="7" stroke-linecap="round" />'))
    return d


@emoji("1f5ef", "emotion")
def e_1f5ef():
    d = new("1f5ef", "right anger bubble: a plump lineless pearl-white spiky burst-shaped speech bubble with periwinkle-lavender hems and a pointed tail at the lower right, marked with a bold coral anger zigzag.")
    blur_filters(d)
    pts = star_pts(60, 54, 50, 37, 9)
    pts[8] = (92, 114)
    pts[9] = (72, 90)
    p_ = round_poly(pts, 4.4)
    d.add(G("layer-bubble", volume(d, "bub", [f'<path d="{p_}" />'], THOUGHT, (10, 4, 108, 110)),
            # the lit top would melt into a white page without an inner hem
            f'<g clip-path="url(#@clip-bub)"><path d="{p_}" fill="none" stroke="#98A4D2" stroke-opacity="0.75" stroke-width="3.6" filter="url(#@blur-ridge)" /></g>'))
    d.add(G("layer-mark", sshadow(d, '<path d="M 46 40 L 64 56 L 50 62 L 72 78" stroke-width="7.5" />', "#9C1143", 0.2),
            volume_masked(d, "zig", smask("M 46 40 L 64 56 L 50 62 L 72 78", 7.5), fam_ramp("red"), (40, 34, 38, 50))))
    return d


THOUGHT = dict(
    base=[(0, "#FFFFFF"), (30, "#F4F5FD"), (60, "#D8DDF1"), (86, "#B3BDE0"), (100, "#98A4D2")],
    bounce=[(0, "#9CA8FF", 0.6), (50, "#B9B4F5", 0.26), (100, "#9CA8FF", 0)],
    bry=40,
)


@emoji("1f4ad", "emotion")
def e_1f4ad():
    d = new("1f4ad", "thought balloon: a plump lineless pearl-white scalloped cloud bubble with periwinkle-lavender hems and two small trailing thought bubbles at the lower left.")
    cs = [(34, 50, 20), (56, 32, 23), (82, 32, 22), (98, 50, 19), (84, 65, 21), (60, 67, 21), (36, 65, 17)]
    d.add(G("layer-cloud", cloud(d, "cloud", cs, THOUGHT, None)))
    d.add(G("layer-trail", cloud(d, "t1", [(28, 97, 9)], THOUGHT, None), cloud(d, "t2", [(15, 111, 5)], THOUGHT, None)))
    return d


@emoji("1f441-200d-1f5e8", "emotion")
def e_eye_bubble():
    d = new("1f441-200d-1f5e8", "eye in speech bubble: a plump lineless sky-blue satin speech bubble holding a wide pearl-white eye with a glossy plum iris and dual catchlights.")
    blur_filters(d)
    eye_defs(d)
    _, b = bubble(d, "bub", fam_ramp("blue"), None)
    almond = "M 24 52 C 40 26 88 26 104 52 C 88 78 40 78 24 52 Z"
    d.d("sclera", '''<radialGradient id="@sclera" gradientUnits="userSpaceOnUse" cx="66" cy="54" r="46" fx="46" fy="38">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="50%" stop-color="#FAF9FF" />
      <stop offset="82%" stop-color="#E9EBF6" />
      <stop offset="100%" stop-color="#C5CCE6" />
    </radialGradient>''')
    d.d("clip-almond", f'<clipPath id="@clip-almond"><path d="{almond}" /></clipPath>')
    d.d("clip-iris", '<clipPath id="@clip-iris"><circle cx="64" cy="52" r="14.5" /></clipPath>')
    d.add(G("layer-bubble", b))
    d.add(G("layer-eye", shadow_path(d, almond, 0.8, 1.8, "#1E4B9E", 0.3),
            f'<path d="{almond}" fill="url(#@sclera)" />',
            '<g clip-path="url(#@clip-almond)"><circle cx="64" cy="52" r="14.5" fill="url(#@eye-base)" />'
            '<g clip-path="url(#@clip-iris)"><ellipse cx="64" cy="62" rx="11.5" ry="7" fill="url(#@eye-berry)" /></g>'
            '<ellipse cx="59.4" cy="46.6" rx="4.4" ry="5.5" transform="rotate(-22 59.4 46.6)" fill="url(#@catchlight)" />'
            '<circle cx="70" cy="59" r="2.3" fill="#FFFDF8" fill-opacity="0.9" /></g>'))
    return d


@emoji("1f4a4", "emotion")
def e_1f4a4():
    d = new("1f4a4", "ZZZ: three plump periwinkle-blue letter Zs growing in size up and to the right, shaded with the Blue Ramp and a soft periwinkle bounce.")
    # Three staggered Z's (small bottom-left, medium middle, large top-right) with >=8px clear air gaps between strokes
    zs = [(16, 95, 19, 17, 6.8), (37, 56, 25, 23, 8.6), (76, 15, 34, 32, 10.6)]
    paths = [f"M {x} {y} L {x + w} {y} L {x} {y + h} L {x + w} {y + h}" for x, y, w, h, sw in zs]
    mask = "".join(smask(p, z[4]) for p, z in zip(paths, zs))
    # the family's indigo rim would swallow the small Z on dark UI
    ramp = fam_ramp(dict(HEARTS["blue"], rim="#3F66F2"))
    d.add(G("layer-zzz", volume_masked(d, "zzz", mask, ramp, (10, 8, 108, 110))))
    return d


# ============================================================================= main
def run(stems):
    ok = []
    for s in stems:
        doc = REG[s]()
        doc.write()
        ok.append(s)
    return ok


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        stems = list(REG)
    elif args[0] == "--group":
        stems = GROUPS[args[1]]
    else:
        stems = args
    done = run(stems)
    print(f"wrote {len(done)} svgs")
