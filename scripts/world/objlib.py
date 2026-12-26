"""Sillymoji Objects (08) and Travel & Places (06) construction kit.

Builds on the Symbols kit (scripts/symbols/symlib.py, read-only here).  An emoji is a stack of
*parts*; every part is a Shape poured through `lit()` with its own colour ramp (satin volume +
bounce, plus a crown bloom on glass and metal).  One unified contact shadow is generated per glyph from every part flagged
`sh=True` and inserted underneath (Spec 03 lighting rig, 12.2 bleed guard).

Authoring is done upright in 128x128 space; `g.xf` (a matrix) is applied to every subsequent part so
diagonal tools can be drawn straight and then rotated.
"""
import math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "symbols"))
from symlib import *  # noqa: F401,F403
from pics import catmull, center, circ_arrow, star5, drop_d  # noqa: F401
import symlib

sys.path.insert(0, os.path.join(HERE, "..", "lib"))
import tokens as _tok  # noqa: E402

ROOT = symlib.ROOT

RAMPS["glass"] = dict(highlight="#E6FCFF", core="#9BEBFF", falloff="#4BB6FF", deep="#2B62F0", bounce="#9CA8FF")
RAMPS["cream"] = dict(highlight="#FFFFFF", core="#FFF3C9", falloff="#F5CE8C", deep="#C98A55", bounce="#FFB07A")
RAMPS["wood"] = dict(highlight="#F7CE9B", core="#D9A062", falloff="#AE6B38", deep="#6E3A26", bounce="#C9704E")
RAMPS["sand"] = dict(highlight="#FFF3C9", core="#F7DC96", falloff="#E2B25E", deep="#A8702E", bounce="#FF9E7A")
RAMPS["rock"] = dict(highlight="#C4BDE0", core="#948CB8", falloff="#615886", deep="#3C3258", bounce="#7A4E94")
RAMPS["storm"] = dict(highlight="#FFFFFF", core="#DDE3F3", falloff="#9CA8D6", deep="#5C678F", bounce="#9CA8FF")
RAMPS["steel"] = dict(highlight="#FFFFFF", core="#D4DDF2", falloff="#92A0C4", deep="#5C678F", bounce="#B8C8F5")
RAMPS["rose"] = dict(highlight="#FFE3EE", core="#FFA3C4", falloff="#F2639C", deep="#B02E6E", bounce="#E87DFF")
RAMPS["tongue"] = dict(highlight=_tok.TONGUE[0], core=_tok.TONGUE[1], falloff="#EE6263", deep=_tok.TONGUE[2], bounce=_tok.TONGUE[0])
RAMPS["navy"] = dict(highlight="#6B7BE8", core="#3A3FB5", falloff="#262A82", deep="#14164F", bounce="#5C4AD0")
RAMPS["brick"] = dict(highlight="#FFB58A", core="#E8693F", falloff="#C13B2E", deep="#7A1E2E", bounce="#FF7388")
RAMPS["fire"] = dict(highlight="#FFFCE0", core="#FFE03D", falloff="#FF832B", deep="#FF4545", bounce="#FF6BA6")
RAMPS["skin"] = dict(highlight="#FFE3C7", core="#EDB58E", falloff="#CC8264", deep="#B0615B", bounce="#EB8F9B")

INKC = "#3B1A2E"
PAPER_SHADE = RAMPS["storm"]["deep"]  # contact shadow on white paper, where a coloured one leaves a tinted smudge
SHADOW = "#4A2A66"


class W(G):
    def __init__(self, *a):
        super().__init__(*a)
        self.k = 0
        self.sh = []
        self.xf = None
        self.fit = None
        self.place = None


def ell(cx, cy, rx, ry):
    return arc(cx, cy, rx, -90, 270, ry=ry) + " Z"


def star_d(cx, cy, Ro, k=0.5, n=5, r=6, rot=-90):
    return rpoly(star_pts(cx, cy, Ro, Ro * k, n, rot), r)


def sh_of(d, r=0.0):
    return d if isinstance(d, Shape) else Shape().fill(d, r)


def _xf_attr(xf):
    return "" if not xf else f' transform="matrix({" ".join(f(v) for v in xf)})"'


def _xf_bbox(bb, xf):
    if not bb or not xf:
        return bb
    pts = [apply(xf, x, y) for x in (bb[0], bb[2]) for y in (bb[1], bb[3])]
    return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))


def P(g, d, ramp, r=0, sh=True, gloss=False, hem=False, bbox=None, clip=None, crown=0.5, flat=False, name=None, op=1.0, shine=None, shadow="auto"):
    """Pour a satin part. `shadow` recolours its contact shadow (spec 12.8); None casts nothing but still receives."""
    shape = sh_of(d, r)
    if g.xf:
        shape = shape.tf(g.xf)
        if bbox is not None:
            bbox = _xf_bbox(bbox, g.xf)
    name = name or f"p{g.k}"
    g.k += 1
    if sh:
        if g.sh and shadow:  # spec 12.8: contact shadow only onto layers already drawn; clipped to the glyph silhouette in finish()
            rp = RAMPS[ramp] if isinstance(ramp, str) else ramp
            g.k += 1
            bl = g.blur(1.6)
            g.layer(f"cs{g.k}", f'<g mask="url(#{g.i("cs-mask")})"><g transform="translate(1 1.8)" filter="url(#{bl})" opacity="0.22">{shape.render(rp["deep"] if shadow == "auto" else shadow, grow=0.6)}</g></g>')
        g.sh.append(shape)
    lit(g, name, shape, ramp, bbox=bbox, shadow=None, gloss=gloss, hem=hem, crown=crown, flat=flat, shine=shine)
    if op < 1.0:
        g.layers[-1] = g.layers[-1].replace(f'<g id="layer-{name}">', f'<g id="layer-{name}" opacity="{op}">', 1)
    if clip:
        cid = g.i(f"{name}-cl")
        g.defs.append(f'<clipPath id="{cid}"><path d="{clip}"{_xf_attr(g.xf)} /></clipPath>')
        L = g.layers[-1]
        i = L.index("\n    ") + 5
        g.layers[-1] = L[:i] + f'<g clip-path="url(#{cid})">' + L[i:-len("\n  </g>")] + "</g>\n  </g>"


def L(g, d, w, ramp, **kw):
    """Satin stroke."""
    return P(g, Shape().stroke(d, w), ramp, **kw)


def I(g, d, color=INKC, w=None, r=0, op=1.0, name=None, clip=None):
    """Flat ink / solid detail (stroke when w given)."""
    shape = d if isinstance(d, Shape) else (Shape().stroke(d, w) if w else Shape().fill(d, r))
    if g.xf:
        shape = shape.tf(g.xf)
    g.k += 1
    ex = f' opacity="{op}"' if op != 1.0 else ""
    xml = shape.render(color, extra=ex)
    if clip:
        cid = g.i(f"ic{g.k}")
        g.defs.append(f'<clipPath id="{cid}"><path d="{clip}"{_xf_attr(g.xf)} /></clipPath>')
        xml = f'<g clip-path="url(#{cid})">{xml}</g>'
    g.layer(name or f"i{g.k}", xml)


def HL(g, d, w=3.0, op=0.6, color="#FFFFFF", blur=0.9):
    """Soft streak. As a white glare it belongs on glass, gems and metal only (scripts/lib/shine.py)."""
    shape = Shape().stroke(d, w) if isinstance(d, str) else d
    if g.xf:
        shape = shape.tf(g.xf)
    g.k += 1
    b = g.blur(blur)
    g.layer(f"hl{g.k}", f'<g filter="url(#{b})" opacity="{op}">{shape.render(color)}</g>')


def glow(g, cx, cy, r, color, op=0.5):
    if g.xf:
        cx, cy = apply(g.xf, cx, cy)
    r = max(8, min(r, cx - 6, 122 - cx, cy - 6, 122 - cy))
    g.k += 1
    gid = g.i(f"glow{g.k}")
    g.defs.append(f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}">'
                  f'<stop offset="0%" stop-color="{color}" stop-opacity="{op}" /><stop offset="100%" stop-color="{color}" stop-opacity="0" /></radialGradient>')
    guard = g.guard()
    g.layer(f"glow{g.k}", f'<g clip-path="url(#{guard})"><rect x="0" y="0" width="128" height="128" fill="url(#{gid})" /></g>')


# stems whose dark body vanishes on #1E1F22 get dark_rim() on their whole surface silhouette (the union of
# every sh=True part) in finish(); value = rim opacity.  Chosen by the edge-contrast audit (>= 25% of the outer edge
# below 1.9:1 against #1E1F22) and confirmed on the svg-loop plates.  Objects with only one dark part (2712, 1f576,
# 1f460, 1f9e4 ...) call dark_rim() on that part instead, so the rim never tints the light parts.
# stem: opacity, or (opacity, offset) for parts too narrow for the default offset
DARK_RIM = {"1f6d7": 0.5, "1f39a": 0.5, "2328": 0.5, "1f39e": 0.5, "1f4fc": 0.5, "1f4df": 0.5, "1fa7b": 0.5, "1f5b2": 0.5, "1f3b9": 0.5, "1f39b": 0.5, "1f4f8": 0.5, "1f453": (0.5, (1.8, 2.1)), "1f3a9": (0.5, (2.0, 2.3)), "1f4f7": 0.5, "1f4f9": 0.5, "1f4f1": 0.5, "1f4f2": 0.5, "1f4a3": 0.5, "1f5a5": 0.5, "1f393": 0.5, "1f9ff": 0.5, "1f3ac": 0.5, "1f3a5": 0.5, "1f4fd": (0.5, (2.0, 2.4)), "1f4bb": 0.5, "1f484": 0.5, "1fa7a": (0.5, (1.4, 1.7)), "1fa92": 0.5, "1f399": (0.5, (1.4, 1.7)), "1f3a4": (0.5, (2.0, 2.3)), "1f52b": (0.5, (1.8, 2.1))}


def finish(g, shadow_op=0.2):
    if getattr(g, "stem", None) in DARK_RIM and g.sh:
        u = Shape()
        for s_ in g.sh:
            u = u + s_
        xf, g.xf = g.xf, None
        rim = DARK_RIM[g.stem]
        op, k = rim if isinstance(rim, tuple) else (rim, (3.0, 3.4))
        dark_rim(g, u, op=op, k=k)
        g.xf = xf
    if len(g.sh) > 1:
        # one silhouette mask (union of every surface part) shared by all internal contact shadows; shadows that land on
        # parts drawn later are simply painted over, so this equals clipping each shadow to the layers beneath it
        bbs = [s.bbox() for s in g.sh]
        mx0 = min(0, math.floor(min(b[0] for b in bbs)) - 4)
        my0 = min(0, math.floor(min(b[1] for b in bbs)) - 4)
        mx1 = max(128, math.ceil(max(b[2] for b in bbs)) + 4)
        my1 = max(128, math.ceil(max(b[3] for b in bbs)) + 4)
        body = "".join(s.render("#FFFFFF") for s in g.sh)
        g.defs.append(f'<mask id="{g.i("cs-mask")}" maskUnits="userSpaceOnUse" x="{mx0}" y="{my0}" width="{mx1 - mx0}" height="{my1 - my0}">{body}</mask>')
    if g.fit:
        g.layers.insert(0, f'  <g id="fit" transform="matrix({" ".join(f(v) for v in g.fit)})">')
        g.layers.append("  </g>")
    if g.place:  # optical centring / scale of the finished drawing, outside the bleed-guard refit
        g.layers.insert(0, f'  <g id="place" transform="matrix({" ".join(f(v) for v in g.place)})">')
        g.layers.append("  </g>")
    return g


def dark_rim(g, d, op=0.55, k=(3.0, 3.4), color="#B3BCFF", flood=False):
    """Lower-right inner rim for near-black objects (the 15.2 separation rule applied to objects): the band of
    the silhouette NOT covered by a copy of itself shifted up-left (k), feathered and filled periwinkle.  It lies inside
    the object, so there is no halo on white UI, and it sits on the edge facing away from the 315 deg key light.
    flood paints a full rect through the mask: the font build loses the clip on some stroked glyph outlines."""
    shape = sh_of(d, 0) if not isinstance(d, Shape) else d
    if g.xf:
        shape = shape.tf(g.xf)
    g.k += 1
    mid, b = g.i(f"drm{g.k}"), g.blur(1.1)
    g.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">{shape.render("#FFFFFF")}'
                  f'<g transform="translate({f(-k[0])} {f(-k[1])})" filter="url(#{b})">{shape.render("#0A0006")}</g></mask>')
    paint = f'<rect x="0" y="0" width="128" height="128" fill="{color}" />' if flood else shape.render(color)
    g.layer(f"drim{g.k}", f'<g mask="url(#{mid})" opacity="{op}">{paint}</g>')


def write_to(g, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, g.stem + ".svg"), "w") as fh:
        fh.write(g.svg())


def circ(cx, cy, r):
    return circle_d(cx, cy, r)


def rr(x, y, w, h, r):
    return rrect_d(x, y, w, h, r)


def disc_parts(g, cx, cy, r, ramp, **kw):
    P(g, circle_d(cx, cy, r), ramp, bbox=(cx - r, cy - r, cx + r, cy + r), **kw)


def face(g, cx, cy, s=1.0, mood="smile", color=INKC):
    """Minimal friendly face (Tier-3 eyes + thin smile) for moons and suns."""
    for dx in (-1, 1):
        ex, ey = cx + dx * 13 * s, cy - 4 * s
        if mood in ("sleep", "smile"):
            I(g, arc(ex, ey + 2 * s, 6.5 * s, 200, 340), color, w=4.2 * s)
        else:
            I(g, ell(ex, ey, 4.4 * s, 6 * s), color)
            I(g, ell(ex - 1.3 * s, ey - 2.2 * s, 1.5 * s, 2.0 * s), "#FFFFFF")
    I(g, arc(cx, cy + 6 * s, 14 * s, 25, 155), color, w=4 * s)


def soft(g, d, color, op=0.5, blur=2.2, clip=None, r=0):
    """Blurred fill (glows, haze, nebula); optional clip path applied outside the blur."""
    shape = sh_of(d, r)
    if g.xf:
        shape = shape.tf(g.xf)
    g.k += 1
    b = g.blur(blur)
    inner = f'<g filter="url(#{b})" opacity="{op}">{shape.render(color)}</g>'
    if clip:
        cid = g.i(f"sc{g.k}")
        g.defs.append(f'<clipPath id="{cid}"><path d="{clip}"{_xf_attr(g.xf)} /></clipPath>')
        inner = f'<g clip-path="url(#{cid})">{inner}</g>'
    else:
        inner = f'<g clip-path="url(#{g.guard()})">{inner}</g>'
    g.layer(f"soft{g.k}", inner)


def streak_d(x0, y0, x1, y1, w):
    """Teardrop streak: round head of radius w at (x1,y1) tapering to a point at (x0,y0)."""
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    sx, sy = x1 + w * math.cos(math.radians(ang + 90)), y1 + w * math.sin(math.radians(ang + 90))
    return f"M {f(x0)} {f(y0)} L {f(sx)} {f(sy)} " + arc(x1, y1, w, ang + 90, ang - 90, move=False) + " Z"


def spark_d(cx, cy, R, k=0.0):
    return (f"M {f(cx)} {f(cy - R)} Q {f(cx + k)} {f(cy - k)} {f(cx + R)} {f(cy)} Q {f(cx + k)} {f(cy + k)} {f(cx)} {f(cy + R)} "
            f"Q {f(cx - k)} {f(cy + k)} {f(cx - R)} {f(cy)} Q {f(cx - k)} {f(cy - k)} {f(cx)} {f(cy - R)} Z")


def bolt_d(cx, cy, s=1.0, r=2.5):
    pts = [(10, -30), (-12, 4), (0, 4), (-8, 30), (16, -8), (3, -8)]
    return rpoly([(cx + x * s, cy + y * s) for x, y in pts], r * s)


def cloud_shape(cx, cy, s=1.0):
    # One continuous outline: stacked discs leave notches where their hems cross.
    # Arc angles are the exact crossings of the three lobes, whose side lobes both end on the base line.
    lobes = ((-22, 9, 17), (-2, -2, 25), (22, 8, 18))

    def cross(a, b):
        (x0, y0, r0), (x1, y1, r1) = a, b
        dx, dy = x1 - x0, y1 - y0
        q = math.hypot(dx, dy)
        m = (r0 * r0 - r1 * r1 + q * q) / (2 * q)
        h = math.sqrt(r0 * r0 - m * m)
        return x0 + (m * dx + h * dy) / q, y0 + (m * dy - h * dx) / q

    def ang(lobe, p):
        return math.degrees(math.atan2(p[1] - lobe[1], p[0] - lobe[0])) % 360

    p0, p1 = cross(lobes[0], lobes[1]), cross(lobes[1], lobes[2])
    spans = ((90, ang(lobes[0], p0)), (ang(lobes[1], p0), ang(lobes[1], p1)), (ang(lobes[2], p1), 450))
    d = " ".join(arc(cx + x * s, cy + y * s, r * s, a0, a1, move=(i == 0)) for i, ((x, y, r), (a0, a1)) in enumerate(zip(lobes, spans)))
    return Shape().fill(d + " Z")


def cloud(g, cx, cy, s=1.0, ramp="pearl"):
    bb = (cx - 40 * s, cy - 27 * s, cx + 41 * s, cy + 26 * s)
    P(g, cloud_shape(cx, cy, s), ramp, hem=True, bbox=bb, crown=0.6)


def sun(g, cx, cy, R, rays=12, ray_len=0.42):
    glow(g, cx, cy, R * 2.3, "#FFE03D", 0.35)
    for i in range(rays):
        a = math.radians(i * 360 / rays - 90)
        r0, r1 = R + 5, R + 5 + R * ray_len
        tip = (cx + r1 * math.cos(a), cy + r1 * math.sin(a))
        w = R * 0.14
        b1 = (cx + r0 * math.cos(a) - w * math.sin(a), cy + r0 * math.sin(a) + w * math.cos(a))
        b2 = (cx + r0 * math.cos(a) + w * math.sin(a), cy + r0 * math.sin(a) - w * math.cos(a))
        P(g, rpoly([tip, b1, b2], R * 0.07), "orange", sh=False, flat=True)
    P(g, circ(cx, cy, R), "yellow", bbox=(cx - R, cy - R, cx + R, cy + R), crown=0.6)


def heart_d(cx, cy, s):
    pts = "M 0 .9 C -.3 .7 -1.05 .2 -1.05 -.35 C -1.05 -.75 -.75 -.95 -.5 -.95 C -.25 -.95 -.05 -.8 0 -.6 C .05 -.8 .25 -.95 .5 -.95 C .75 -.95 1.05 -.75 1.05 -.35 C 1.05 .2 .3 .7 0 .9 Z"
    import re as _re
    toks = _re.findall(r"[MCZ]|-?\.?\d+\.?\d*", pts)
    out, k = [], 0
    for t in toks:
        if t.isalpha():
            out.append(t); k = 0
        else:
            v = float(t) * s
            out.append(f(cx + v) if k % 2 == 0 else f(cy + v)); k += 1
    return " ".join(out)


def tree(g, cx, base, s=1.0, ramp="green"):
    P(g, rr(cx - 4 * s, base - 30 * s, 8 * s, 30 * s, 3 * s), "wood", sh=False)
    sh_ = Shape().disc(cx, base - 42 * s, 17 * s).disc(cx - 12 * s, base - 32 * s, 12 * s).disc(cx + 12 * s, base - 32 * s, 12 * s)
    P(g, sh_, ramp, sh=True, crown=0.6)


def vgrad(g, d, stops, y0, y1, name=None):
    """Plain vertical linear-gradient fill of a path (scene cards)."""
    g.k += 1
    gid = g.i(f"vg{g.k}")
    st = "".join(f'<stop offset="{o}%" stop-color="{c}" />' for o, c in stops)
    g.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="{f(y0)}" x2="0" y2="{f(y1)}">{st}</linearGradient>')
    g.layer(name or f"vg{g.k}", f'<path d="{d}" fill="url(#{gid})" />')


def windows(g, rects, ramp="glass", r=2.5, **kw):
    sh_ = Shape()
    for x, y, w, h in rects:
        sh_.fill(rr(x, y, w, h, r))
    P(g, sh_, ramp, sh=False, crown=0.4, **kw)


def grid(x, y, cols, rows, w, h, dx, dy):
    return [(x + i * dx, y + j * dy, w, h) for j in range(rows) for i in range(cols)]


CARD = rr(10, 12, 108, 104, 20)


def card(g, stops, d=None):
    """Scene card with a vertical sky gradient (Spec 06: scenic glyphs live on a rounded plate)."""
    d = d or CARD
    g.sh.append(Shape().fill(d))
    vgrad(g, d, stops, 12, 116, "sky")


def taper_d(p0, p1, p2, p3, w0, w1, n=26):
    """Closed polygon around a cubic centre-line whose width tapers from w0 (at p0) to w1 (at p3)."""
    L_, R_ = [], []
    for i in range(n + 1):
        t = i / n
        mt = 1 - t
        x = mt**3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t**3 * p3[0]
        y = mt**3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t**3 * p3[1]
        dx = 3 * mt * mt * (p1[0] - p0[0]) + 6 * mt * t * (p2[0] - p1[0]) + 3 * t * t * (p3[0] - p2[0])
        dy = 3 * mt * mt * (p1[1] - p0[1]) + 6 * mt * t * (p2[1] - p1[1]) + 3 * t * t * (p3[1] - p2[1])
        ln = math.hypot(dx, dy) or 1
        w = (w0 + (w1 - w0) * t) / 2
        L_.append((x - dy / ln * w, y + dx / ln * w))
        R_.append((x + dy / ln * w, y - dx / ln * w))
    return poly_d(L_ + R_[::-1])


def bez(p0, p1, p2, p3, t):
    mt = 1 - t
    return (mt**3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t**3 * p3[0],
            mt**3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t**3 * p3[1])


def tube_outline_d(segs, stops, n=18):
    """Smooth filled outline of a tube along cubic segments [(p0, c1, c2, p3), ...]; stops = [(t, width), ...] over t in 0..1."""
    pts, tans = [], []
    for p0, c1, c2, p3 in segs:
        for k in range(n):
            t, u = k / n, 1 - k / n
            pts.append(tuple(u ** 3 * p0[i] + 3 * u * u * t * c1[i] + 3 * u * t * t * c2[i] + t ** 3 * p3[i] for i in (0, 1)))
            tans.append(tuple(u * u * (c1[i] - p0[i]) + 2 * u * t * (c2[i] - c1[i]) + t * t * (p3[i] - c2[i]) for i in (0, 1)))
    pts.append(segs[-1][3])
    tans.append(tuple(segs[-1][3][i] - segs[-1][2][i] for i in (0, 1)))
    run = [0.0]
    for a, b in zip(pts, pts[1:]):
        run.append(run[-1] + math.dist(a, b))
    left, right = [], []
    for (x, y), (tx, ty), s in zip(pts, tans, run):
        t = s / run[-1]
        (t0, w0), (t1, w1) = next((a, b) for a, b in zip(stops, stops[1:]) if t <= b[0] + 1e-9)
        h = (w0 + (w1 - w0) * (t - t0) / (t1 - t0)) / 2 / (math.hypot(tx, ty) or 1.0)
        left.append((x - ty * h, y + tx * h))
        right.append((x + ty * h, y - tx * h))
    return poly_d(left + right[::-1])
