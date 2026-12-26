#!/usr/bin/env python3
"""Sillymoji flags, lane B (Lithuania .. Aland Islands + non-country flags).

Writes src/10-flags/<stem>.svg for every stem in lane_B.txt using flaglib's shared
waving-cloth mesh. Run:  python3 scripts/flags/gen_lane_B.py
Optional env ONLY="stem,stem" or ONLY="i:j" (index slice of lane_B.txt) regenerates a subset.
"""
import os, sys, math, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import emblem
import flaglib as F
import heraldry
from flaglib import X0, Y0, W, H, dens, rect, circ, star, sun, crescent, band, clip, ujack, ell, cr, shield_pts

# ---------------------------------------------------------------- extra ramps (highlight -> core -> deep)
F.GRAD.update({
    "lblue":  ["#8BE3FF", "#4FBDF7", "#3A8FEA"],
    "pink":   ["#FFD0E4", "#FF93BF", "#E86AAE"],
    "orange": ["#FFB05A", "#FF8426", "#E8502A"],
    "violet": ["#C99BFF", "#8E5BF2", "#5C32CB"],
    "silver": ["#FFFFFF", "#D4DDF2", "#92A0C4"],
    "teal":   ["#7DEBD9", "#29C7C0", "#178CB8"],
    "steel":  ["#E4E9F7", "#B2BEDD", "#8C99C2"],
    "brown":  ["#F2BE8A", "#BA7342", "#854434"],
    "stone":  ["#C9CFE6", "#9AA6CC", "#6F7BA8"],
})

NAMES = {}
ORDER = []
for _l in open(os.path.join(HERE, "lane_B.txt"), encoding="utf-8"):
    _l = _l.rstrip("\n")
    if not _l.strip():
        continue
    _s, _n = _l.split("\t")
    NAMES[_s] = _n
    ORDER.append(_s)

# ---------------------------------------------------------------- geometry helpers
BX = 14                       # overshoot past the cloth (clipped away; covers the +-6px wave)
CX, CY = X0 + W / 2, Y0 + H / 2
px = lambda f: X0 + W * f
py = lambda g: Y0 + H * g


def box(f0, g0, f1, g1, key, s=5):
    """Fractional rectangle of the cloth; edges at 0/1 overshoot the cloth."""
    x0 = px(f0) - (BX if f0 <= 0 else 0); x1 = px(f1) + (BX if f1 >= 1 else 0)
    y0 = py(g0) - (BX if g0 <= 0 else 0); y1 = py(g1) + (BX if g1 >= 1 else 0)
    return (rect(x0, y0, x1, y1, s), key, None)


def _bands(cols, wts, ov, horizontal):
    n = len(cols); wts = wts or [1] * n; tot = float(sum(wts)); acc = 0; out = []; prev = False
    span = H if horizontal else W
    for i, (c, w) in enumerate(zip(cols, wts)):
        a = acc / tot; b = (acc + w) / tot; acc += w
        if c:
            a0 = 0 if i == 0 else a - (ov / span if prev else 0)
            b0 = 1 if i == n - 1 else b
            out.append(box(0, a0, 1, b0, c) if horizontal else box(a0, 0, b0, 1, c))
        prev = bool(c)
    return out


def hbands(cols, wts=None, ov=0.8): return _bands(cols, wts, ov, True)
def vbands(cols, wts=None, ov=0.8): return _bands(cols, wts, ov, False)


def D(poly, s=4): return dens(poly, s)


def st(cx, cy, R, key, rot=0, stk=0.5):
    """Five-point star with a small same-color round-join stroke."""
    return (star(cx, cy, R, rot), key, (key, stk))


def sunp(cx, cy, R, n, ratio, key, rot=0, stk=0.5):
    return (sun(cx, cy, R, n, ratio, rot), key, (key, stk))


def disc(cx, cy, r, key, n=64, stk=None):
    return (circ(cx, cy, r, n), key, (key, stk) if stk else None)


def ring(cx, cy, r, key, w, n=72):
    return (circ(cx, cy, r, n), None, (key, w))


def line(pts, key, w):
    return (pts, None, (key, w), "o")


def poly(pts, key, stk=None, step=1.5, w=0.6):
    return (dens(pts, step), key, (stk or key, w) if (stk or w) else None)


def crosspoly(cx, cy, h, t):
    a, b = t / 2, h
    pts = [(-a, -b), (a, -b), (a, -a), (b, -a), (b, a), (a, a), (a, b), (-a, b), (-a, a), (-b, a), (-b, -a), (-a, -a)]
    return dens([(cx + x, cy + y) for x, y in pts], 1.5)


def cross_layers(cx, cy, t, key):
    return [(rect(X0 - BX, cy - t / 2, X0 + W + BX, cy + t / 2, 5), key, None),
            (rect(cx - t / 2, Y0 - BX, cx + t / 2, Y0 + H + BX, 5), key, None)]


def strip(a, b, d0, d1, key):
    """Band of points whose signed perpendicular distance from line a->b is in [d0,d1].
    Positive d is the left normal (-uy,ux): below a left->right line, lower-right of a lower-left->upper-right line."""
    dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy); ux, uy = dx / l, dy / l
    nx, ny = -uy, ux; mid = (d0 + d1) / 2; hw = (d1 - d0) / 2
    p0 = (a[0] - ux * 400 + nx * mid, a[1] - uy * 400 + ny * mid)
    p1 = (b[0] + ux * 400 + nx * mid, b[1] + uy * 400 + ny * mid)
    q = clip(band(*p0, *p1, hw), X0 - BX, Y0 - BX, X0 + W + BX, Y0 + H + BX)
    return dens(q, 4)


def clipbox(pts, x0=-1e4, y0=-1e4, x1=1e4, y1=1e4, step=1.5):
    return dens(clip(pts, x0, y0, x1, y1), step)


def rot(pts, ang, c):
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return [(c[0] + (x - c[0]) * ca - (y - c[1]) * sa, c[1] + (x - c[0]) * sa + (y - c[1]) * ca) for x, y in pts]


def tri3(a, b, c, step=2): return dens([a, b, c], step)


def roundpoly(pts, r, n=6):
    out = []; m = len(pts)
    for i in range(m):
        p, v, q = pts[i - 1], pts[i], pts[(i + 1) % m]
        dp, dq = math.dist(p, v), math.dist(q, v); t = min(r, dp / 2.2, dq / 2.2)
        a = (v[0] + (p[0] - v[0]) / dp * t, v[1] + (p[1] - v[1]) / dp * t)
        b = (v[0] + (q[0] - v[0]) / dq * t, v[1] + (q[1] - v[1]) / dq * t)
        for k in range(n + 1):
            s = k / n
            out.append(((1 - s) ** 2 * a[0] + 2 * (1 - s) * s * v[0] + s * s * b[0],
                        (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * v[1] + s * s * b[1]))
    return dens(out, 2.0)


def arcpts(cx, cy, r, a0, a1, n=24):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def raypt(a, t, k=1.25): return (a[0] + (t[0] - a[0]) * k, a[1] + (t[1] - a[1]) * k)


def eagle(cx, cy, s, key, stk=0.7, skey=None):
    """Heraldic eagle displayed; s = half wingspan in px."""
    sk = skey or key
    def wing(sg):
        w = [(0.18, -0.25), (0.45, -0.62), (0.95, -0.80), (1.0, -0.45), (0.92, -0.15), (0.86, 0.05), (0.70, -0.02),
             (0.64, 0.2), (0.48, 0.08), (0.36, 0.3), (0.22, 0.22)]
        return [(cx + sg * x * s, cy + y * s) for x, y in w]
    L = [(dens(wing(-1)[::-1], 1.5), key, (sk, stk)), (dens(wing(1), 1.5), key, (sk, stk)),
         (dens([(cx - .22 * s, cy + .42 * s), (cx - .32 * s, cy + .9 * s), (cx - .1 * s, cy + .8 * s), (cx, cy + .98 * s),
                (cx + .1 * s, cy + .8 * s), (cx + .32 * s, cy + .9 * s), (cx + .22 * s, cy + .42 * s)], 1.5), key, (sk, stk)),
         (ell(cx, cy + .05 * s, .3 * s, .48 * s, 0), key, (sk, stk))]
    L.append((circ(cx, cy - .5 * s, .17 * s, 20), key, (sk, stk)))
    L.append((dens([(cx - .12 * s, cy - .58 * s), (cx - .36 * s, cy - .46 * s), (cx - .1 * s, cy - .42 * s)], 1.0), key, (sk, 0.5)))
    return L


# ---------------------------------------------------------------- output machinery
REG = {}


def flag(stem, phrase, base="pearl"):
    def deco(fn):
        REG[stem] = (phrase, base, fn)
        return fn
    return deco


def _used(layers, base):
    used = []
    for it in layers:
        for k in (it[1], it[2][0] if it[2] else None):
            if k and k not in used: used.append(k)
    if base != "pearl" and base not in used: used.append(base)
    return used


def _text(stem, phrase):
    name = NAMES[stem]
    title = name[0].upper() + name[1:] + " (" + " ".join("U+" + p.upper() for p in stem.split("-")) + ")"
    subj = "flag of " + name[6:] if name.startswith("flag: ") else name
    desc = f"Sillymoji {subj} emoji: {phrase}, with soft wave shading and periwinkle hem."
    return html.escape(title, quote=False), html.escape(desc, quote=False)


def _cloth_group(cp, idx, body, layers, base, extra_shadow_clip=None, rim=0.24):
    clipid = f"s{cp}-clip-cloth" + ("" if idx == 0 else str(idx + 1))
    inner = ""
    for item in layers:
        pts, fill, stroke = item[:3]; op = len(item) > 3
        f = f'fill="url(#s{cp}-{fill})"' if fill else 'fill="none"'
        s = (f' stroke="url(#s{cp}-{stroke[0]})" stroke-width="{stroke[1]}" stroke-linejoin="round" stroke-linecap="round"'
             if stroke else "")
        d = " ".join(F.path(sub, True) for sub in pts) if emblem.multi(pts) else F.path(pts, not op)
        inner += f'    <path d="{d}" {f}{s} />\n'
    basefill = f"url(#s{cp}-cloth-base)" if base == "pearl" else f"url(#s{cp}-{base})"
    return f'''  <g id="layer-cloth{'' if idx == 0 else idx + 1}" clip-path="url(#{clipid})">
    <path d="{body}" fill="{basefill}" />
{inner}    <path d="{body}" fill="url(#s{cp}-bounce)" />
    <path d="{body}" fill="url(#s{cp}-wave)" />
    <path d="{body}" fill="none" stroke="#A7B2DB" stroke-opacity="{rim}" stroke-width="{3 if rim < 0.3 else 5}" />
  </g>
'''


# plum-ink cloths that must still read on dark backgrounds
RIMMED = {"1f3f4", "1f3f4-200d-2620"}


def pole_svg(cp, poles):
    """Satin wooden flagpoles with a gold ball finial, drawn behind the cloth (unused since 🚩 and 🎌 dropped their posts for §13.4)."""
    if not poles:
        return "", ""
    defs = (f'    <linearGradient id="s{cp}-pole" gradientUnits="objectBoundingBox" x1="0" y1="0" x2="1" y2="0">\n'
            '      <stop offset="0" stop-color="#F7CE9B" /><stop offset="0.45" stop-color="#D9A062" /><stop offset="1" stop-color="#6E3A26" />\n'
            '    </linearGradient>\n'
            f'    <radialGradient id="s{cp}-finial" cx="0.35" cy="0.3" r="0.75">\n'
            '      <stop offset="0" stop-color="#FFFAD1" /><stop offset="0.5" stop-color="#FFCF38" /><stop offset="1" stop-color="#A64E29" />\n'
            '    </radialGradient>\n')
    g = '  <g id="layer-poles">\n'
    for (x0, y0), (x1, y1), w in poles:
        ang = math.degrees(math.atan2(x1 - x0, -(y1 - y0)))
        L = math.hypot(x1 - x0, y1 - y0)
        g += (f'    <rect x="{x0 - w / 2:.2f}" y="{y0 - L:.2f}" width="{w}" height="{L:.2f}" rx="{w / 2}" fill="url(#s{cp}-pole)" '
              f'transform="rotate({ang:.2f} {x0:.2f} {y0:.2f})" />\n')
        g += f'    <circle cx="{x1:.2f}" cy="{y1:.2f}" r="{w * 0.85:.2f}" fill="url(#s{cp}-finial)" />\n'
    return defs, g + "  </g>\n\n"


def write_svg(cp, title, desc, parts, used, poles=None):
    """parts: list of (body_pts, layers, base). Single part = standard cloth (uses flaglib rounded rect when body_pts is None)."""
    bodies = []
    for bp, _, _ in parts:
        bodies.append(F.path(F.rrect(F.X0, F.Y0, F.W, F.H, 8)) if bp is None else F.path(bp))
    defs = F.defs_for(cp, used, bodies[0])
    for i, b in enumerate(bodies[1:], 1):
        defs += f'    <clipPath id="s{cp}-clip-cloth{i + 1}">\n      <path d="{b}" />\n    </clipPath>\n'
    shadow = " ".join(bodies)
    pdefs, pg = pole_svg(cp, poles)
    defs += pdefs
    out = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-{cp} desc-{cp}">
  <title id="title-{cp}">{title}</title>
  <desc id="desc-{cp}">{desc}</desc>

  <defs>
{defs}  </defs>

  <g id="layer-shadow" clip-path="url(#s{cp}-clip-guard)">
    <path d="{shadow}" transform="translate(1.2 1.8)" fill="#7E88B5" fill-opacity="0.22" filter="url(#s{cp}-blur-shadow)" />
  </g>

'''
    out += pg
    for i, ((bp, layers, base), body) in enumerate(zip(parts, bodies)):
        if i > 0:
            prev = "s%s-clip-cloth%s" % (cp, "" if i == 1 else str(i))
            out += f'''  <g id="layer-contact{i + 1}" clip-path="url(#{prev})">
    <path d="{body}" transform="translate(1.2 1.8)" fill="#7E88B5" fill-opacity="0.22" filter="url(#s{cp}-blur-shadow)" />
  </g>

'''
        out += _cloth_group(cp, i, body, layers, base, rim=0.55 if cp in RIMMED else 0.24) + ("\n" if i < len(parts) - 1 else "")
    out += "</svg>\n"
    open(os.path.join(F.OUT, f"{cp}.svg"), "w", encoding="utf-8").write(out)


def emit(stem):
    phrase, base, fn = REG[stem]
    res = fn()
    title, desc = _text(stem, phrase)
    if isinstance(res, dict) and "parts" in res:
        parts = res["parts"]
    elif isinstance(res, dict):
        parts = [(res["body"], res["layers"], res.get("base", base))]
    else:
        parts = [(None, emblem.settle(stem, res), base)]
    if stem in F.TWINS:
        _, layers, b = parts[0]
        F.build(stem, title, desc, layers, _used(layers, b), base=b)
        return
    used = []
    for _, layers, b in parts:
        for k in _used(layers, b):
            if k not in used: used.append(k)
    write_svg(stem, title, desc, parts, used, res.get("poles") if isinstance(res, dict) else None)


# ================================================================ FLAGS
# ---- 1  Lithuania
@flag("1f1f1-1f1f9", "a softly waving cloth with sunny gold, emerald and crimson-red horizontal stripes")
def _():
    return hbands(["gold", "green", "red"])


# ---- 2  Luxembourg
@flag("1f1f1-1f1fa", "a softly waving cloth with crimson-red, pearl-white and light sky-blue horizontal stripes")
def _():
    return hbands(["red", None, "lblue"])


def quads(x0, y0, *segs, n=16):
    """Outline of quadratic curves from (x0, y0); each segment is (control x, control y, end x, end y)."""
    out = [(x0, y0)]
    for qx, qy, x1, y1 in segs:
        a = out[-1]
        out += [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * qx + t * t * x1, (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * qy + t * t * y1)
                for t in (i / n for i in range(1, n + 1))]
    return out


def whole(layers):
    """Crest whose parts do not touch: turned as one piece, where settle() would turn each part by itself."""
    return [(F.Field(it[0]),) + tuple(it[1:]) for it in emblem.rigid(layers)]


# ---- 3  Macao
@flag("1f1f2-1f1f4", "a softly waving emerald cloth with a pearl-white lotus over a bridge and water and an arc of five sunny gold stars", base="green")
def _():
    cx, cy, k = CX, py(0.48), 0.25
    P = lambda *pts: [(cx + x * k, cy + y * k) for x, y in pts]
    L = [(D(P(*quads(0, 32, (-36, -10, 0, -56), (36, -10, 0, 32))), 1), "pearl", ("pearl", 1.0))]
    for sg in (-1, 1):
        side = quads(0, 32, (sg * 32, -14, sg * 80, 4), (sg * 54, 50, 0, 32))
        L.append((D(P(*side), 1), "pearl", ("pearl", 1.0)))
    L.append(line(cr(P((-82, 51), (-36, 51), (0, 40), (36, 51), (82, 51))), "pearl", 1.7))
    L += [line(P((-hw, y), (hw, y)), "pearl", 1.5) for hw, y in ((72, 64), (56, 77), (30, 90))]
    for sg, x, y, R in ((0, 0, -87, 4.6), (-1, 46, -74, 3.1), (1, 46, -74, 3.1), (-1, 74, -44, 3.1), (1, 74, -44, 3.1)):
        L.append(st(cx + sg * x * k, cy + y * k, R, "gold", rot=sg * (10 if x < 60 else 18)))
    return L


# ---- 4  Madagascar
@flag("1f1f2-1f1ec", "a softly waving cloth with a pearl-white hoist band, a crimson-red upper fly and an emerald lower fly")
def _():
    return [box(1 / 3, 0, 1, 0.5, "red"), box(1 / 3, 0.5 - 0.8 / H, 1, 1, "green")]


# ---- 5  Malawi
@flag("1f1f2-1f1fc", "a softly waving cloth with plum-ink, crimson-red and emerald stripes and a crimson rising sun with even rays on the ink stripe")
def _():
    base = py(1 / 3) - 2.4
    dome = [(CX + 10.5 * math.cos(math.radians(a)), base + 10.5 * math.sin(math.radians(a))) for a in range(180, 361, 6)]
    L = hbands(["ink", "red", "green"]) + [(F.Field(dens(dome, 1.2)), "red", ("red", 0.6))]
    for i in range(11):
        a = math.radians(188 + 16.4 * i)
        ray = [(CX + r * math.cos(a + t), base + r * math.sin(a + t)) for r, t in ((12.6, -0.11), (21, 0), (12.6, 0.11))]
        L.append((F.Field(dens(ray, 1.0)), "red", ("red", 0.5)))
    return L


# ---- 6  Malaysia
@flag("1f1f2-1f1fe", "a softly waving cloth with fourteen crimson-red and pearl-white stripes and a cobalt canton holding a gold crescent and fourteen-point star")
def _():
    sh = H / 14; L = []
    for i in range(0, 14, 2):
        L.append((rect(0, Y0 + i * sh - (BX if i == 0 else 0), 140, Y0 + (i + 1) * sh, 5), "red", None))
    ch = 8 * sh
    L.append((rect(0, 0, px(0.5), Y0 + ch, 4), "navy", None))
    cy = Y0 + ch / 2; c1 = (px(0.155), cy)
    L.append((heraldry.crescent_open(c1[0], cy, 11.5, 3.4, 9.8, 0), "gold", ("gold", 0.6)))
    L.append(sunp(c1[0] + 16.5, cy, 8.4, 14, 0.58, "gold"))
    return L


# ---- 7  Maldives
@flag("1f1f2-1f1fb", "a softly waving crimson-red cloth with an emerald center panel holding a pearl-white crescent", base="red")
def _():
    return [box(1 / 6, 0.25, 5 / 6, 0.75, "green"), (heraldry.crescent_open(CX - 1, CY, 11.5, 3.6, 9.8, 0), "pearl", ("pearl", 0.6))]


# ---- 8  Mali
@flag("1f1f2-1f1f1", "a softly waving cloth with emerald, sunny gold and crimson-red vertical stripes")
def _():
    return vbands(["green", "gold", "red"])


# ---- 9  Malta
@flag("1f1f2-1f1f9", "a softly waving cloth with a pearl-white hoist half, a crimson-red fly half and a silver George Cross with a round medallion, edged in red, in the upper hoist corner")
def _():
    cx, cy = px(0.14), py(0.22)
    cross = crosspoly(cx, cy, 11, 6.6)
    return [box(0.5, 0, 1, 1, "red"), (cross, "red", ("red", 2.4)), disc(cx, cy, 6, "red", 40),
            (cross, "steel", None), disc(cx, cy, 4.8, "steel", 40), ring(cx, cy, 2.9, "stone", 1.2, 32)]


# ---- 10  Marshall Islands
@flag("1f1f2-1f1ed", "a softly waving cobalt cloth with orange and pearl-white diagonal stripes rising to the fly and a pearl-white star with four long rays in the upper hoist corner", base="cobalt")
def _():
    A = (X0, Y0 + H)
    far = lambda g: raypt(A, (X0 + W, Y0 + g * H), 1.2)
    white = dens([A, far(0.22 - 0.01), far(0.46)], 4)
    orange = dens([A, far(0.0 - 0.1), far(0.22)], 4)
    sc = (px(0.19), py(0.24))
    return [(white, "pearl", None), (orange, "orange", None),
            sunp(sc[0], sc[1], 9.2, 24, 0.58, "pearl", stk=0.3), sunp(sc[0], sc[1], 14.5, 4, 0.13, "pearl")]


# ---- 11  Martinique (official 2023 flag: emerald top, plum-ink bottom, crimson hoist triangle)
@flag("1f1f2-1f1f6", "a softly waving cloth with an emerald upper half, a plum-ink lower half and a crimson-red hoist triangle")
def _():
    return [box(0, 0.48, 1, 1, "ink"), box(0, 0, 1, 0.5, "green"), (hoist_tri(px(0.50)), "red", None)]


# ---- 12  Mauritania
@flag("1f1f2-1f1f7", "a softly waving emerald cloth with crimson-red bands top and bottom and a sunny gold upward crescent and star", base="green")
def _():
    cy = py(0.5)
    return [box(0, 0, 1, 1 / 6, "red"), box(0, 5 / 6, 1, 1, "red"),
            (heraldry.crescent_open(CX, cy - 12.6, 26.5, 8.8, 28, -90), "gold", ("gold", 0.6)), st(CX, cy - 6.4, 7.6, "gold")]


# ---- 13  Mauritius
@flag("1f1f2-1f1fa", "a softly waving cloth with crimson-red, cobalt-blue, sunny gold and emerald horizontal stripes")
def _():
    return hbands(["red", "cobalt", "gold", "green"])


# ---- shared: hoist triangle (apex on the horizontal midline by default), extended past the cloth corners
def hoist_tri(ax, ay=None, ext=BX):
    ay = CY if ay is None else ay
    s_top = (ay - Y0) / (ax - X0); s_bot = (Y0 + H - ay) / (ax - X0)
    return dens([(ax, ay), (X0 - ext, Y0 - s_top * ext), (X0 - ext, Y0 + H + s_bot * ext)], 3)


def hoist_tri_inset(ax, d, ay=None):
    """Hoist triangle whose slanted edges are offset inward by d (parallel to hoist_tri(ax)'s edges)."""
    ay = CY if ay is None else ay
    L_ = math.hypot(ax - X0, ay - Y0); cth = (ax - X0) / L_; s_ = (ay - Y0) / (ax - X0)
    a = X0 + (ax - X0) * (1 - d / ((ay - Y0) * cth))
    return dens([(a, ay), (X0 - BX, ay - s_ * (a - X0 + BX)), (X0 - BX, ay + s_ * (a - X0 + BX))], 3)


def ybands(Jx, hw, key, jy=None):
    """Sideways Y of half-width hw: arms from the two hoist corners meet at (Jx, jy) and run to the fly."""
    jy = CY if jy is None else jy
    J = (Jx, jy)
    def arm(a):
        d = (J[0] - a[0], J[1] - a[1]); l = math.hypot(*d); u = (d[0] / l, d[1] / l)
        return dens(band(a[0] - u[0] * 30, a[1] - u[1] * 30, J[0], J[1], hw), 3)
    return ([(arm((X0, Y0)), key, None), (arm((X0, Y0 + H)), key, None)]
            + [(rect(Jx, jy - hw, X0 + W + BX, jy + hw, 5), key, None)])


def ensign(*emblem_layers):
    return ujack(X0, Y0, W / 2, H / 2) + list(emblem_layers)


# ---- 14  Mayotte (current official flag: French tricolor)
@flag("1f1fe-1f1f9", "a softly waving vertical tricolor of cobalt-blue, pearl-white and crimson-red")
def _():
    return F.france_flag()


# ---- 15  Micronesia
@flag("1f1eb-1f1f2", "a softly waving light sky-blue cloth with four pearl-white stars set in a diamond, each pointing outward", base="lblue")
def _():
    d = 21
    return [st(CX + dx, CY + dy, 8.2, "pearl", rot=r) for dx, dy, r in ((0, -d, 0), (0, d, 180), (-d - 3, 0, -90), (d + 3, 0, 90))]


# ---- 16  Moldova
@flag("1f1f2-1f1e9", "a softly waving vertical tricolor of cobalt-blue, sunny gold and crimson-red with an amber eagle holding a red-and-blue shield on the gold band")
def _():
    L = vbands(["cobalt", "gold", "red"])
    cx, cy = CX, CY
    for sg in (-1, 1):
        wing = [(2, -8), (5, -10), (8, -15), (11.6, -12.4), (12.6, -8), (12.6, 11), (10.8, 9), (9.8, 12.4), (8.2, 9), (7, 11.6), (5, 6)]
        L.append(poly([(cx + sg * x, cy + y) for x, y in wing], "amber", w=0.7))
    L.append(poly([(cx - 2.6, cy + 8), (cx + 2.6, cy + 8), (cx + 6, cy + 16.4), (cx + 2.4, cy + 15.4), (cx, cy + 18.4), (cx - 2.4, cy + 15.4), (cx - 6, cy + 16.4)], "amber", w=0.7))
    L.append(poly([(cx - 3.6, cy - 6), (cx - 2, cy - 13), (cx + 2, cy - 13), (cx + 3.6, cy - 6)], "amber"))
    L += [disc(cx, cy - 14, 2.9, "amber", 24), poly([(cx - 1.6, cy - 16), (cx - 6, cy - 13), (cx - 1.8, cy - 12.6)], "amber", w=0.4)]
    sp = shield_pts(cx, cy + 1, 13, 16)
    L += [(clipbox(sp, y1=cy + 0.4), "red", None), (clipbox(sp, y0=cy + 0.4), "cobalt", None), (sp, None, ("gold", 1.3))]
    return L


# ---- 17  Monaco
@flag("1f1f2-1f1e8", "a softly waving cloth with a crimson-red upper half and a pearl-white lower half")
def _():
    return hbands(["red", None])


# ---- 18  Mongolia
@flag("1f1f2-1f1f3", "a softly waving cloth with crimson-red, cobalt-blue and crimson-red vertical bands and a gold soyombo emblem on the hoist band: flame, sun and crescent above a yin-yang between two pillars")
def _():
    L = vbands(["red", "cobalt", "red"])
    cx, cy = px(1 / 6), CY - 2
    P = lambda *pts: [(cx + x, cy + y) for x, y in pts]
    flame = quads(0, -24, (0.4, -21.6, 1.9, -19.8), (4, -15.2, 0, -15), (-4, -15.2, -1.9, -19.8), (-0.4, -21.6, 0, -24))
    E = [(D(P(*flame), 0.8), "gold", ("gold", 0.4)), disc(cx, cy - 10.5, 3.5, "gold", 32), (heraldry.crescent_open(cx, cy - 8.8, 6.2, 2.6, 5.7, -90), "gold", ("gold", 0.6))]
    E += [poly(P((-4.4, -1), (4.4, -1), (0, 1.8)), "gold", w=0.4), poly(P((-4.6, 3.4), (4.6, 3.4), (4.6, 5), (-4.6, 5)), "gold", w=0.4)]
    y = cy + 11
    E += [disc(cx, y, 4.6, "gold", 40), line(arcpts(cx, y - 2.3, 2.3, -90, 90, 12) + arcpts(cx, y + 2.3, 2.3, 270, 90, 12), "red", 1.2)]
    E += [poly(P((-4.6, 17), (4.6, 17), (4.6, 18.6), (-4.6, 18.6)), "gold", w=0.4), poly(P((-4.4, 20.2), (4.4, 20.2), (0, 23)), "gold", w=0.4)]
    for sg in (-1, 1):
        E.append(poly(P((sg * 6.4, -1), (sg * 10.4, -1), (sg * 10.4, 23), (sg * 6.4, 23)), "gold", w=0.4))
    return L + whole(E)


# ---- 19  Montenegro
@flag("1f1f2-1f1ea", "a softly waving crimson-red cloth with a thin gold border and a gold double-headed eagle under a crown, bearing a small blue-and-green shield", base="gold")
def _():
    b = 3.6
    L = [(rect(X0 + b, Y0 + b, X0 + W - b, Y0 + H - b, 3), "red", None)]
    L += heraldry.double_eagle(CX, CY + 2, 1.13, "gold", "amber")
    sp = shield_pts(CX, CY + 5, 13, 16)
    L += [(clipbox(sp, y1=CY + 4), "cobalt", None), (clipbox(sp, y0=CY + 4), "green", None), (sp, None, ("amber", 1.3))]
    L.append(poly([(CX - 5.4, CY - 16), (CX - 6, CY - 23), (CX - 2.8, CY - 20.4), (CX, CY - 24.6), (CX + 2.8, CY - 20.4), (CX + 6, CY - 23), (CX + 5.4, CY - 16)], "gold", "amber", w=1.0))
    return L


# ---- 20  Montserrat
@flag("1f1f2-1f1f8", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged shield in the fly showing a woman in green with a harp beside a dark cross", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 24, 30)
    ground = heraldry.clipc([(cx - 13, cy + 7), (cx + 13, cy + 7), (cx + 13, cy + 16), (cx - 13, cy + 16)], sp)
    return ensign((sp, "lblue", None), (ground, "brown", None),
                  line([(cx + 4, cy - 11), (cx + 4, cy + 8)], "ink", 2.0), line([(cx - 0.4, cy - 6), (cx + 8.4, cy - 6)], "ink", 2.0),
                  poly([(cx - 3.4, cy - 4), (cx + 0.2, cy - 4), (cx + 2.4, cy + 9), (cx - 6, cy + 9)], "green", w=0.6),
                  line([(cx - 1, cy - 3), (cx + 4, cy - 2)], "saffron", 1.7), disc(cx - 1.6, cy - 6.6, 2.4, "saffron", 20),
                  line([(cx - 8, cy + 6.4), (cx - 8.8, cy - 1), (cx - 4.4, cy + 0.6), (cx - 8, cy + 6.4)], "gold", 1.3),
                  (sp, None, ("pearl", 1.6)))



# ---- 21  Morocco
@flag("1f1f2-1f1e6", "a softly waving crimson-red cloth with a bold emerald five-pointed pentagram line star at the center", base="red")
def _():
    cx, cy, R = CX, CY + 1.5, 20
    p = [(cx + R * math.sin(math.radians(144 * k)), cy - R * math.cos(math.radians(144 * k))) for k in range(5)]
    return [(dens(p, 1.5), None, ("green", 2.8))]


# ---- 22  Mozambique
@flag("1f1f2-1f1ff", "a softly waving cloth with emerald, plum-ink and sunny gold stripes separated by pearl lines, a crimson hoist triangle with a gold star, a crossed rifle with bayonet and broad hoe, and an open pearl book")
def _():
    L = hbands(["green", None, "ink", None, "gold"], [29, 4.5, 33, 4.5, 29])
    L.append((hoist_tri(px(0.42)), "red", None))
    cx, cy = X0 + 18.5, CY
    L.append(st(cx, cy - 0.5, 15, "gold", stk=0.6))
    L += heraldry.rifle_and_hoe(cx, cy - 0.5, 0.74)
    for sg in (-1, 1):
        L.append(poly([(cx + sg * 6.7, cy + 3), (cx, cy + 4.6), (cx, cy + 9.7), (cx + sg * 6.7, cy + 8.1)], "pearl", "amber", w=0.8))
    return L


# ---- 23  Myanmar
@flag("1f1f2-1f1f2", "a softly waving cloth with sunny gold, emerald and crimson-red horizontal stripes and a large pearl-white star at the center")
def _():
    return hbands(["gold", "green", "red"]) + [st(CX, CY + 2.2, 26, "pearl", stk=1.0)]


# ---- 24  Namibia
@flag("1f1f3-1f1e6", "a softly waving cloth with a cobalt upper hoist triangle holding a gold sun, an emerald lower fly triangle and a crimson diagonal band edged in pearl white", base="green")
def _():
    A, B = (X0, Y0 + H), (X0 + W, Y0)
    sc = (px(0.19), py(0.23))
    return [(strip(A, B, -300, -7.5, None), "cobalt", None),
            (strip(A, B, -11.8, 11.8, None), "pearl", None),
            (strip(A, B, -8.8, 8.8, None), "red", None),
            sunp(sc[0], sc[1], 12.8, 12, 0.66, "gold"), ring(sc[0], sc[1], 7.2, "cobalt", 1.5, 48)]


# ---- 25  Nauru
@flag("1f1f3-1f1f7", "a softly waving indigo-blue cloth with a thin sunny gold horizontal stripe and a twelve-pointed pearl-white star below it near the hoist", base="navy")
def _():
    return [box(0, 0.5 - 0.043, 1, 0.5 + 0.043, "gold"), sunp(px(0.2), py(0.72), 10.5, 12, 0.56, "pearl")]


# ---- 26  Nepal (double-pennant silhouette)
@flag("1f1f3-1f1f5", "a softly waving crimson double-pennant cloth with a cobalt border and a pearl-white crescent cradling a rayed half sun on the upper pennant and a white sun on the lower pennant", base="red")
def _():
    wn = 78; x0 = CX - wn / 2 - 2
    Nn = lambda u, v: (x0 + u * wn, Y0 + v * H)
    shape = roundpoly([Nn(0, 0), Nn(0.74, 0.44), Nn(0.28, 0.44), Nn(1, 1), Nn(0, 1)], 5, 6)
    mx = Nn(0.225, 0)[0]
    sx, sy = Nn(0.30, 0.74)
    L = [(shape, "red", ("navy", 5.4)),
         (heraldry.crescent_open(mx, 49.4, 9.4, 3.8, 9.1, -90), "pearl", ("pearl", 0.6)),
         sunp(mx, 51.4, 5.8, 12, 0.6, "pearl", stk=0.3),
         sunp(sx, sy, 11.5, 12, 0.62, "pearl"), disc(sx, sy, 5.2, "pearl", 32)]
    L[2] = (clipbox(L[2][0], y1=52.4, step=1.0), "pearl", ("pearl", 0.3))
    return {"body": shape, "layers": L}


# ---- 27  Netherlands
@flag("1f1f3-1f1f1", "a softly waving cloth with crimson-red, pearl-white and cobalt-blue horizontal stripes")
def _():
    return F.netherlands_flag()


# ---- 28  New Caledonia (FLNKS flag)
@flag("1f1f3-1f1e8", "a softly waving cloth with cobalt-blue, crimson-red and emerald horizontal stripes and a gold disc near the hoist bearing a plum-ink carved rooftop spire on a mound")
def _():
    L = hbands(["cobalt", "red", "green"])
    cx, cy = px(1 / 3), CY
    P = lambda *pts: [(cx + x, cy + y) for x, y in pts]
    mound = arcpts(cx, cy, 19.6, 60, 120, 16) + P(*quads(-9.8, 17, (-5, 12.6, 0, 12.6), (5, 12.6, 9.8, 17)))
    L += [disc(cx, cy, 20, "gold", 72), (D(mound, 1), "ink", ("ink", 0.4)), ring(cx, cy, 20, "ink", 1.3)]
    L += [line(P((0, -19), (0, 14)), "ink", 1.4), (P(*quads(-2.8, -10.8, (-2.6, -14.2, 3, -17), (2.2, -11.6, -2.8, -10.8))), "ink", ("ink", 0.5))]
    L += [disc(cx, cy - 7.4, 2.7, "ink", 24), (ell(cx, cy + 0.6, 3, 1.8, 0), "ink", None), (ell(cx, cy + 8.6, 2.2, 3.2, 0), "ink", None)]
    for sg, y, d in ((-1, -2.6, -1), (1, -2.6, -1), (-1, 3.8, 1), (1, 3.8, 1)):
        horn = quads(0, y, (sg * 4.2, y, sg * 4.6, y + d * 6), (sg * 2.8, y + d * 2.4, 0, y + d * 2))
        L.append((P(*horn), "ink", ("ink", 0.5)))
    return L


# ---- 29  Nicaragua
@flag("1f1f3-1f1ee", "a softly waving cloth with cobalt-blue, pearl-white and cobalt-blue horizontal stripes and a small gold-ringed triangle emblem with green volcanoes and a rainbow")
def _():
    L = hbands(["cobalt", None, "cobalt"])
    cx, cy = CX, CY
    tp = [(cx, cy - 7.6), (cx + 7.4, cy + 4.6), (cx - 7.4, cy + 4.6)]
    L += [ring(cx, cy, 10.3, "gold", 1.2), (dens(tp, 1.5), "lblue", None)]
    L += [line(arcpts(cx, cy + 3.6, r, 180, 360, 16), k, 1.2) for r, k in ((4.6, "red"), (3.5, "gold"))]
    L.append(poly([(cx - 7, cy + 4.6), (cx - 4.4, cy + 1.6), (cx - 2.2, cy + 3.2), (cx, cy + 1.2), (cx + 2.2, cy + 3.2), (cx + 4.4, cy + 1.6), (cx + 7, cy + 4.6)], "green", w=0.4))
    L.append((dens(tp, 1.5), None, ("gold", 1.2)))
    return L


# ---- 30  Niger
@flag("1f1f3-1f1ea", "a softly waving cloth with orange, pearl-white and emerald horizontal stripes and an orange disc at the center")
def _():
    return hbands(["orange", None, "green"]) + [disc(CX, CY, 10, "orange", 48)]


# ---- 31  Nigeria
@flag("1f1f3-1f1ec", "a softly waving cloth with emerald, pearl-white and emerald vertical stripes")
def _():
    return vbands(["green", None, "green"])


# ---- 32  Niue
@flag("1f1f3-1f1fa", "a softly waving sunny gold cloth with a Union Flag canton carrying a cobalt disc with a gold star and four small gold stars on the cross arms", base="gold")
def _():
    cx, cy = px(0.25), py(0.25)
    L = ensign(disc(cx, cy, 6.8, "cobalt", 40))
    L.append(st(cx, cy, 5.4, "gold"))
    for dx, dy in ((0, -12.6), (0, 12.6), (-17.5, 0), (17.5, 0)):
        L.append(st(cx + dx, cy + dy, 3.1, "gold"))
    return L


# ---- 33  Norfolk Island
@flag("1f1f3-1f1eb", "a softly waving cloth with emerald, pearl-white and emerald vertical stripes and an emerald Norfolk pine tree on the white band")
def _():
    L = vbands(["green", None, "green"], [7, 9, 7])
    cx, cy = CX, CY
    half = [(0, -27), (4, -16.4), (2.6, -16.4), (7, -7.6), (4.6, -7.6), (9.6, 1), (6.4, 1), (12, 9), (7.6, 9), (14, 17), (1.6, 17), (1.6, 24)]
    L.append(poly([(cx + x, cy + y) for x, y in heraldry.both(half)], "green", w=1.0))
    return L


# ---- 34  North Korea
@flag("1f1f0-1f1f5", "a softly waving cloth with cobalt-blue edge stripes, a broad crimson-red center band separated by pearl-white lines, and a red five-pointed star on a white disc near the hoist")
def _():
    L = hbands(["cobalt", None, "red", None, "cobalt"], [16, 4.2, 59.6, 4.2, 16])
    cx = px(0.36)
    return L + [disc(cx, CY, 18, "pearl", 64), st(cx, CY + 0.8, 14.5, "red", stk=0.8)]


# ---- 35  North Macedonia
@flag("1f1f2-1f1f0", "a softly waving crimson-red cloth with a gold sun whose eight broadening rays reach the edges", base="red")
def _():
    # the diagonal rays run out of the four corners, not at 45 degrees
    out = lambda a, b, k=1.6: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    rays = []
    for sg in (-1, 1):
        a, b = (sg * 12.2, 1.4), (sg * 58, 7.2)
        rays.append([a, out(a, b), (out(a, b)[0], -out(a, b)[1]), (a[0], -a[1])])
        a, b = (1.1, sg * 12.2), (5.8, sg * 36)
        rays.append([a, out(a, b), (-out(a, b)[0], out(a, b)[1]), (-a[0], a[1])])
        for sy in (-1, 1):
            a, b, c, d = (sg * 8.9, sy * 8.3), (sg * 40.6, sy * 36), (sg * 58, sy * 36), (sg * 10.7, sy * 5.8)
            rays.append([a, out(a, b), out(d, c), d])
    return [(dens([(CX + x, CY + y) for x, y in r], 3), "gold", None) for r in rays] + [disc(CX, CY, 10, "gold", 56)]


# ---- 36  Northern Mariana Islands
@flag("1f1f2-1f1f5", "a softly waving cobalt cloth with a stone latte pillar with a hemispherical flat-topped capstone behind a white star, ringed by a pearl-white garland with green leaves and pink flowers", base="cobalt")
def _():
    cx, cy = CX, CY + 0.5
    L = []
    for i in range(18):
        a = math.radians(20 * i - 90); rr = 21.5
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        if i == 0:
            L.append(ring(cx, cy, rr, "pearl", 2.4))
        if i % 2 == 0:
            L.append((ell(x, y, 3.8, 1.9, math.degrees(a) + 90), "green", ("green", 0.4)))
        else:
            L.append(disc(x, y, 2.5, "pink", 16))
    L.append(poly([(cx - 4.6, cy - 5), (cx + 4.6, cy - 5), (cx + 6.6, cy + 16.4), (cx - 6.6, cy + 16.4)], "stone", w=1.0))
    cap = [(cx + 9 * math.cos(math.radians(a)), cy - 13.4 + 9 * math.sin(math.radians(a))) for a in range(0, 181, 9)]
    L.append(poly(cap, "stone", w=1.0))
    L.append(st(cx, cy + 1.6, 12, "pearl", stk=0.6))
    return L


# ---- 37  Norway
@flag("1f1f3-1f1f4", "a softly waving crimson-red cloth with a pearl-white Nordic cross edged by a narrower cobalt-blue cross", base="red")
def _():
    return F.norway_flag()


# ---- 38  Oman
@flag("1f1f4-1f1f2", "a softly waving cloth with pearl-white, crimson-red and emerald horizontal stripes, a crimson hoist band and a small pearl-white dagger-and-swords emblem")
def _():
    L = hbands([None, "red", "green"]) + [box(0, 0, 0.25, 1, "red")]
    cx, cy = px(0.125), py(0.24)
    P = lambda *pts: [(cx + x, cy + y) for x, y in pts]
    for sg in (-1, 1):
        L.append(line(cr(P((sg * 9.2, -10.4), (sg * 5.2, -3), (sg * -0.4, 4.4), (sg * -9.4, 11))), "pearl", 1.7))
        L.append(line(P((sg * 5.4, -8), (sg * 9.2, -5.6)), "pearl", 1.4))
    dagger = P((-1.9, -12.2), (1.9, -12.2), (0.8, -10), (0.8, -8.8), (2.4, -7.8), (2.4, -6.4), (1.6, -5.8), (1.7, -3.4), (0.6, -1.6), (-1.4, -0.9),
               (-2.8, -1.9), (-1.6, -3.2), (-1.5, -5.8), (-2.4, -6.4), (-2.4, -7.8), (-0.8, -8.8), (-0.8, -10))
    L += [poly(dagger, "pearl", w=0.5)]
    return L


# ---- 39  Pakistan
@flag("1f1f5-1f1f0", "a softly waving emerald cloth with a pearl-white hoist stripe and a pearl-white crescent and star in the field")
def _():
    cx, cy = px(0.63), CY
    return [box(0.25, 0, 1, 1, "green"), (heraldry.crescent_open(cx, cy, 21.3, 7.4, 20.1, -33), "pearl", ("pearl", 0.6)), st(cx + 12.1, cy - 7.8, 7, "pearl", rot=57)]


# ---- 40  Palau
@flag("1f1f5-1f1fc", "a softly waving light sky-blue cloth with a sunny gold full moon set slightly toward the hoist", base="lblue")
def _():
    return [disc(px(0.45), CY, 20, "gold", 72)]


# ---- 41  Panama
@flag("1f1f5-1f1e6", "a softly waving cloth quartered into a pearl-white quarter with a blue star, a crimson quarter, a cobalt quarter and a pearl-white quarter with a red star")
def _():
    return [box(0.5, 0, 1, 0.5, "red"), box(0, 0.5, 0.5, 1, "cobalt"),
            st(px(0.25), py(0.25), 12, "cobalt", stk=0.8), st(px(0.75), py(0.75), 12, "red", stk=0.8)]


# ---- 42  Papua New Guinea
@flag("1f1f5-1f1ec", "a softly waving cloth split diagonally into a crimson upper-fly triangle with a gold bird of paradise and a plum-ink lower-hoist triangle with five pearl-white Southern Cross stars")
def _():
    A, B = (X0, Y0), (X0 + W, Y0 + H)
    L = [(strip(A, B, -1.5, 300, None), "ink", None), (strip(A, B, -300, 0, None), "red", None)]
    L += heraldry.paradise_bird(px(0.70), py(0.30), 1.06)
    for fxs, fys, R in [(0.25, 0.40, 5.2), (0.25, 0.83, 5.2), (0.14, 0.58, 5.2), (0.35, 0.57, 5.2), (0.30, 0.695, 2.8)]:
        L.append(st(px(fxs), py(fys), R, "pearl"))
    return L


# ---- 43  Paraguay
@flag("1f1f5-1f1fe", "a softly waving cloth with crimson-red, pearl-white and cobalt-blue horizontal stripes and a small gold star in an emerald ring on the white band")
def _():
    return hbands(["red", None, "cobalt"]) + [ring(CX, CY, 9.2, "green", 2.2, 48), st(CX, CY + 0.4, 6.2, "gold")]


# ---- 44  Peru
@flag("1f1f5-1f1ea", "a softly waving cloth with crimson-red, pearl-white and crimson-red vertical bands and a green-edged shield with a vicuna, a cinchona tree and a curled cornucopia on the white band")
def _():
    L = vbands(["red", None, "red"])
    cx, cy = CX, CY
    sp = shield_pts(cx, cy, 27.6, 34)
    L += [(clipbox(sp, x1=cx, y1=cy - 0.6), "lblue", None), (clipbox(sp, x0=cx, y1=cy - 0.6), "pearl", None), (clipbox(sp, y0=cy - 0.6), "red", None)]
    L += heraldry.peru_arms(cx, cy + 0.4, 0.956)
    L.append((sp, None, ("green", 2.0)))
    return L


# ---- 45  Philippines
@flag("1f1f5-1f1ed", "a softly waving cloth with a cobalt-blue upper half and a crimson-red lower half, a pearl-white hoist triangle holding an eight-ray gold sun and three gold stars")
def _():
    ax = px(0.47)
    L = F.bands_beside_triangle(ax, "cobalt", "red") + [(hoist_tri(ax), "pearl", None)]
    sx = X0 + (ax - X0) / 3 + 1
    L += [sunp(sx, CY, 11.5, 8, 0.50, "gold"), disc(sx, CY, 5.2, "gold", 32),
          st(X0 + 6.6, Y0 + 13, 4.4, "gold"), st(X0 + 6.6, Y0 + H - 13, 4.4, "gold"), st(ax - 14, CY, 4.4, "gold", rot=90)]
    return L


# ---- 46  Pitcairn Islands
@flag("1f1f5-1f1f3", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged blue shield in the fly holding a gold-edged green triangle with a white Bible above a gold anchor", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 24, 30)
    peak = [(cx - 20, cy + 16), (cx, cy - 13.4), (cx + 20, cy + 16)]
    hill = heraldry.clipc(dens(peak, 1.5), sp)
    edge = lambda sg: line([(cx, cy - 13), (cx + sg * 11.4, cy + 3.8)], "gold", 1.6)
    return ensign((sp, "lblue", None), (hill, "green", None), edge(-1), edge(1),
                  poly([(cx - 1.7, cy - 7), (cx + 1.7, cy - 7), (cx + 1.7, cy - 3), (cx - 1.7, cy - 3)], "pearl", w=0.4),
                  line([(cx, cy - 0.4), (cx, cy + 10)], "gold", 1.5), line([(cx - 3, cy + 1.6), (cx + 3, cy + 1.6)], "gold", 1.4),
                  line(arcpts(cx, cy + 4.4, 5.4, 165, 15, 14), "gold", 1.5), (sp, None, ("pearl", 1.6)))


# ---- 47  Poland
@flag("1f1f5-1f1f1", "a softly waving cloth with a pearl-white upper half and a crimson-red lower half")
def _():
    return hbands([None, "red"])


# ---- 48  Portugal
@flag("1f1f5-1f1f9", "a softly waving cloth with an emerald hoist band and a crimson-red field, with a gold armillary ring and a red-and-white shield with five blue marks at the join", base="red")
def _():
    cx, cy = px(0.40), CY
    L = [box(0, 0, 0.40, 1, "green"), ring(cx, cy, 16.5, "gold", 2.6, 72), (ell(cx, cy, 16.5, 6.5, 0), None, ("gold", 1.6)),
         line([(cx, cy - 16.5), (cx, cy + 16.5)], "gold", 1.8)]
    sp = shield_pts(cx, cy - 0.5, 16.5, 20); ip = shield_pts(cx, cy - 0.5, 10.5, 12.8)
    L += [(sp, "red", ("gold", 1.3)), (ip, "pearl", None)]
    for dx, dy in [(0, 0), (0, -3.6), (0, 3.6), (-3.4, 0), (3.4, 0)]:
        L.append(disc(cx + dx, cy - 1.1 + dy, 1.4, "cobalt", 24))
    return L


# ---- 49  Puerto Rico
@flag("1f1f5-1f1f7", "a softly waving cloth with three crimson-red and two pearl-white horizontal stripes and a cobalt hoist triangle holding a pearl-white star")
def _():
    ax = px(0.40)
    return hbands(["red", None, "red", None, "red"]) + [(hoist_tri(ax), "navy", None), st(X0 + (ax - X0) / 3 + 0.5, CY + 0.6, 10.5, "pearl", stk=0.8)]


# ---- 50  Qatar
@flag("1f1f6-1f1e6", "a softly waving maroon cloth with a pearl-white hoist band whose edge has nine serrated points")
def _():
    bx, tx = px(0.27), px(0.355)
    pts = [(X0 + W + BX, Y0 - BX), (bx, Y0 - BX), (bx, Y0)]
    for i in range(9):
        pts += [(tx, Y0 + H * (i + 0.5) / 9), (bx, Y0 + H * (i + 1) / 9)]
    pts += [(bx, Y0 + H + BX), (X0 + W + BX, Y0 + H + BX)]
    return [(dens(pts, 3), "wine", None)]


# ---- 51  Romania
@flag("1f1f7-1f1f4", "a softly waving cloth with cobalt-blue, sunny gold and crimson-red vertical stripes")
def _():
    return vbands(["cobalt", "gold", "red"])


# ---- 52  Rwanda
@flag("1f1f7-1f1fc", "a softly waving cloth with a wide light sky-blue band, a sunny gold stripe and an emerald stripe, and a gold sun with rays in the upper fly corner")
def _():
    return hbands(["lblue", "gold", "green"], [2, 1, 1]) + [sunp(px(0.81), py(0.245), 11.8, 24, 0.5, "gold", stk=0.3), ring(px(0.81), py(0.245), 5, "lblue", 1.2, 40)]


# ---- 53  Réunion (current official flag: French tricolor)
@flag("1f1f7-1f1ea", "a softly waving vertical tricolor of cobalt-blue, pearl-white and crimson-red")
def _():
    return F.france_flag()


# ---- 54  Samoa
@flag("1f1fc-1f1f8", "a softly waving crimson-red cloth with a cobalt canton holding five pearl-white Southern Cross stars", base="red")
def _():
    L = [box(0, 0, 0.5, 0.5, "navy")]
    for fxs, fys, R in [(0.26, 0.10, 4.8), (0.115, 0.215, 4.4), (0.395, 0.17, 4.4), (0.26, 0.405, 4.8), (0.34, 0.30, 2.6)]:
        L.append(st(px(fxs), py(fys), R, "pearl"))
    return L


def swell(x0, x1, y, key, w, amp=1.1, waves=2):
    """Water line on a shield or cloth: whole waves, sampled finely enough not to show corners."""
    n = 12 * waves
    return line([(x0 + (x1 - x0) * i / n, y - amp * math.sin(2 * math.pi * waves * i / n)) for i in range(n + 1)], key, w)


# ---- 55  San Marino
@flag("1f1f8-1f1f2", "a softly waving cloth with a pearl-white upper half and a light sky-blue lower half and a small coat of arms: gold crown, light-blue shield with three white towers on green hills, green laurel wreath")
def _():
    L = hbands([None, "lblue"])
    cx, cy = CX, CY + 2
    for sg in (-1, 1):
        def at(a, r):
            return (sg * r * math.sin(math.radians(a)), r * math.cos(math.radians(a)))
        L.append(heraldry.pen(cx, cy, [at(a, 13.4) for a in range(8, 137, 16)], "green", 1.5))
        for a in range(24, 137, 22):
            for r, turn in ((15.1, 24), (11.7, -24)):
                x, y = at(a + 5, r)
                L.append((ell(cx + x, cy + y, 2.8, 1.25, sg * (-a - 5 - turn)), "green", ("green", 0.3)))
    sp = shield_pts(cx, cy - 0.5, 15.5, 20)
    L.append((sp, "lblue", None))
    for dx, y in ((-4.8, 4.6), (4.8, 4.6), (0, 3.2)):
        L.append((heraldry.clipc(dens([(cx + dx - 5.5, cy + 11), (cx + dx, cy + y - 1.6), (cx + dx + 5.5, cy + 11)], 1.5), sp), "green", None))
    for dx, y in ((-4.8, 4.6), (4.8, 4.6), (0, 3.2)):
        L.append(poly([(cx + dx + x, cy + y + v) for x, v in ((-1.6, 0), (-1.6, -7), (-0.6, -7), (-0.6, -6), (0.6, -6), (0.6, -7), (1.6, -7), (1.6, 0))], "pearl", w=0.3))
    L.append((sp, None, ("gold", 1.4)))
    L.append(poly([(cx - 5.4, cy - 10.6), (cx - 5.8, cy - 16), (cx - 2.8, cy - 13), (cx, cy - 17), (cx + 2.8, cy - 13), (cx + 5.8, cy - 16), (cx + 5.4, cy - 10.6)], "gold", "amber", w=0.8))
    return L


# ---- 56  Sark
@flag("1f1e8-1f1f6", "a softly waving pearl-white cloth with a crimson St George's cross and a red upper-hoist canton carrying two gold lions passant")
def _():
    cx, cy, t = CX, CY, 12
    L = cross_layers(cx, cy, t, "red")
    L.append((rect(X0 - BX, Y0 - BX, cx + 1, cy + 1, 4), "red", None))
    mx = (X0 + cx) / 2
    L += heraldry.lion_passant(mx, Y0 + 12, 0.8, "gold") + heraldry.lion_passant(mx, Y0 + 29.6, 0.8, "gold")
    return L


# ---- 57  Saudi Arabia
@flag("1f1f8-1f1e6", "a softly waving emerald cloth with the shahada in two lines of pearl-white script above a white sword pointing to the hoist", base="green")
def _():
    cx, cy = CX, CY
    L = [heraldry.arabic("shahada_1", cx, cy - 17, 0.0112, "pearl"), heraldry.arabic("shahada_2", cx, cy - 3.4, 0.0104, "pearl")]
    L.append(poly([(cx - 28, cy + 16), (cx - 20, cy + 14), (cx + 14, cy + 14), (cx + 14, cy + 18), (cx - 20, cy + 18)], "pearl", w=0.5))
    L.append(poly([(cx + 14, cy + 10.6), (cx + 17, cy + 10.6), (cx + 17, cy + 21.4), (cx + 14, cy + 21.4)], "pearl", w=0.5))
    L.append(poly([(cx + 17, cy + 14.8), (cx + 25, cy + 14.8), (cx + 25, cy + 17.2), (cx + 17, cy + 17.2)], "pearl", w=0.5))
    L.append(disc(cx + 26, cy + 16, 2.6, "pearl", 20))
    return L


# ---- 58  Senegal
@flag("1f1f8-1f1f3", "a softly waving cloth with emerald, sunny gold and crimson-red vertical stripes and an emerald star on the gold band")
def _():
    return vbands(["green", "gold", "red"]) + [st(CX, CY + 0.6, 14, "green", stk=0.8)]


# ---- 59  Serbia
@flag("1f1f7-1f1f8", "a softly waving cloth with crimson-red, cobalt-blue and pearl-white horizontal stripes and a crowned red shield holding a white double-headed eagle toward the hoist")
def _():
    L = hbands(["red", "cobalt", None])
    cx, cy = px(0.345), py(0.575)
    sp = shield_pts(cx, cy, 29, 37)
    L.append((sp, "red", ("pearl", 1.6)))
    for sg in (-1, 1):
        L.append(heraldry.fill(cx, cy, [(sg * 5.2, -15), (sg * 9, -13.4), (sg * 8.4, -11), (sg * 5.2, -11.6)], "gold", w=0.4))
        L.append(heraldry.dot(cx, cy, sg * 4.6, -13, 2.3, "pearl"))
    half = [(0, -9.4), (2.6, -13), (6, -11.8), (5, -9), (8, -9.8), (10.8, -8.8), (11.4, -3), (10.8, 2.6), (9.4, 6.6), (8, 4), (6.6, 7), (5, 4.4), (3, 6.4), (4.4, 13), (2, 12.4), (0, 14.6)]
    L.append(heraldry.fill(cx, cy, heraldry.both(half), "pearl", w=0.5))
    L += [(shield_pts(cx, cy - 0.2, 10, 12.4), "red", None),
          (rect(cx - 1, cy - 6.4, cx + 1, cy + 5, 1.5), "pearl", None), (rect(cx - 5, cy - 2.4, cx + 5, cy - 0.4, 1.5), "pearl", None)]
    L.append(poly([(cx - 7.6, cy - 19.4), (cx - 8.8, cy - 28), (cx - 4, cy - 24.4), (cx, cy - 30), (cx + 4, cy - 24.4), (cx + 8.8, cy - 28), (cx + 7.6, cy - 19.4)], "gold", "amber", w=1.0))
    return L


# ---- 60  Seychelles
@flag("1f1f8-1f1e8", "a softly waving cloth with five oblique bands of cobalt-blue, sunny gold, crimson-red, pearl-white and emerald radiating from the lower hoist corner", base="green")
def _():
    A = (X0, Y0 + H)
    def above(T, key):
        far = raypt(A, T, 1.3)
        if T[1] <= Y0 + 0.1:
            pts = [A, far, (X0 - BX, Y0 - 40), (X0 - BX, A[1])]
        else:
            pts = [A, far, (X0 + W + 60, Y0 - 40), (X0 - BX, Y0 - 40), (X0 - BX, A[1])]
        return (dens(pts, 5), key, None)
    return [above((X0 + W, py(0.667)), "pearl"), above((X0 + W, py(0.333)), "red"),
            above((px(0.667), Y0), "gold"), above((px(0.333), Y0), "cobalt")]


# ---- 61  Sierra Leone
@flag("1f1f8-1f1f1", "a softly waving cloth with emerald, pearl-white and sky-blue horizontal stripes")
def _():
    return hbands(["green", None, "sky"])


# ---- 62  Singapore
@flag("1f1f8-1f1ec", "a softly waving cloth with a crimson-red upper half and pearl-white lower half, a white crescent and five white stars in the upper hoist corner")
def _():
    cx, cy = X0 + 21.5, py(0.25)
    L = [box(0, 0, 1, 0.5, "red"), (D(crescent((cx, cy), 13.2, (cx + 7.2, cy), 14.4), 1.2), "pearl", ("pearl", 0.4))]
    for k in range(5):
        a = math.radians(72 * k)
        L.append(st(cx + 7.6 + 7.8 * math.sin(a), cy - 7.8 * math.cos(a), 3.3, "pearl", stk=0.4))
    return L


# ---- 63  Sint Maarten
@flag("1f1f8-1f1fd", "a softly waving cloth with a crimson-red upper half and a cobalt-blue lower half, a pearl-white hoist triangle bearing a gold sun over a red-edged sky-blue shield with a white courthouse")
def _():
    ax = px(0.46)
    L = F.bands_beside_triangle(ax, "red", "cobalt") + [(hoist_tri(ax), "pearl", None)]
    cx, cy = X0 + (ax - X0) / 3 + 1, CY + 1.5
    sp = shield_pts(cx, cy, 18, 21.5)
    house = [(0, -7.6), (1.9, -6.8), (1.9, -4.4), (3.6, -4.4), (6.4, -1.6), (6.4, -0.6), (5.6, -0.6), (5.6, 4.2)]
    L += [disc(cx, cy - 9.6, 6.0, "gold", 32), (sp, "sky", ("red", 2.0)), heraldry.fill(cx, cy, heraldry.both(house), "pearl", w=0.4),
          (rect(cx - 1.2, cy + 1.2, cx + 1.2, cy + 4.4, 1.5), "sky", None)]
    return L


# ---- 64  Slovakia
@flag("1f1f8-1f1f0", "a softly waving cloth with pearl-white, cobalt-blue and crimson-red horizontal stripes and a red shield with a white double cross over three rounded blue hills toward the hoist")
def _():
    L = hbands([None, "cobalt", "red"])
    cx, cy = px(0.32), CY
    sp = shield_pts(cx, cy, 28, 36)
    L += [(sp, "red", None),
          line([(cx, cy - 13.6), (cx, cy + 6)], "pearl", 3.0), line([(cx - 4.4, cy - 8.6), (cx + 4.4, cy - 8.6)], "pearl", 2.8),
          line([(cx - 6.8, cy - 2.4), (cx + 6.8, cy - 2.4)], "pearl", 2.8)]
    for dx, dy, r in ((-7.8, 12, 6.2), (7.8, 12, 6.2), (0, 9.6, 7)):
        L.append((heraldry.clipc(circ(cx + dx, cy + dy, r, 48), sp), "cobalt", None))
    L.append((heraldry.clipc(dens([(cx - 13, cy + 11.6), (cx + 13, cy + 11.6), (cx + 13, cy + 20), (cx - 13, cy + 20)], 1.5), sp), "cobalt", None))
    L.append((sp, None, ("pearl", 2.0)))
    return L


# ---- 65  Slovenia
@flag("1f1f8-1f1ee", "a softly waving cloth with pearl-white, cobalt-blue and crimson-red horizontal stripes and a blue shield with white peaks, waves and three gold stars in the upper hoist")
def _():
    L = hbands([None, "cobalt", "red"])
    cx, cy = px(0.2), py(0.31)
    sp = shield_pts(cx, cy, 23, 28)
    L += [(sp, "cobalt", ("red", 1.7))]
    mount = dens([(cx - 8.4, cy + 4.6), (cx - 4.4, cy - 1.8), (cx - 1.8, cy + 0.6), (cx + 1.2, cy - 3.4), (cx + 4.2, cy + 0.2), (cx + 6, cy - 1.4), (cx + 8.6, cy + 4.6)], 1.5)
    L += [(mount, "pearl", ("pearl", 0.5)),
          swell(cx - 7, cx + 7, cy + 7.6, "pearl", 1.5, 0.9),
          swell(cx - 3.6, cx + 3.6, cy + 10.8, "pearl", 1.5, 0.9, 1),
          st(cx - 4.6, cy - 10, 2.7, "gold", stk=0.4), st(cx + 4.6, cy - 10, 2.7, "gold", stk=0.4), st(cx, cy - 6.4, 2.7, "gold", stk=0.4)]
    return L


# ---- 66  Solomon Islands
@flag("1f1f8-1f1e7", "a softly waving cloth with a cobalt upper-hoist triangle holding five pearl-white stars, an emerald lower-fly triangle and a thin gold diagonal band", base="green")
def _():
    A, B = (X0, Y0 + H), (X0 + W, Y0)
    L = [(strip(A, B, -300, -2, None), "cobalt", None), (strip(A, B, -3.4, 3.4, None), "gold", None)]
    for fxs, fys, R in [(0.11, 0.15, 4.9), (0.31, 0.15, 4.9), (0.11, 0.49, 4.9), (0.31, 0.49, 4.9), (0.21, 0.32, 4.9)]:
        L.append(st(px(fxs), py(fys), R, "pearl"))
    return L


# ---- 67  Somalia
@flag("1f1f8-1f1f4", "a softly waving light sky-blue cloth with a large pearl-white five-pointed star at the center", base="lblue")
def _():
    return [st(CX, CY + 1.5, 22, "pearl", stk=0.9)]


# ---- 68  South Africa
@flag("1f1ff-1f1e6", "a softly waving cloth with a crimson-red upper half, a deep blue lower half, an emerald sideways Y edged in pearl white toward the red and blue, and a plum-ink hoist triangle edged in gold")
def _():
    Jx = px(0.43); hwp, hwg = 12.2, 7.4
    return ([box(0, 0, 1, 0.5, "red"), box(0, 0.5 - 0.8 / H, 1, 1, "navy")] + ybands(Jx, hwp, "pearl")
            + [(hoist_tri_inset(Jx, hwg - 1), "gold", None), (hoist_tri_inset(Jx, hwp), "ink", None)] + ybands(Jx, hwg, "green"))


# ---- 69  South Georgia & South Sandwich Islands
@flag("1f1ec-1f1f8", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged shield of blue and white lozenges with a gold lion on a green wedge in the fly", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 24, 30)
    lozenges = [(heraldry.clipc(dens([(cx + x, cy + y - 4), (cx + x + 3, cy + y), (cx + x, cy + y + 4), (cx + x - 3, cy + y)], 1.5), sp), "cobalt", None)
                for x in (-12, -6, 0, 6, 12) for y in (-12, -4, 4, 12)]
    lion = [(-1.4, -7.4), (-3.6, -6.4), (-3.4, -4.8), (-2, -4.2), (-2.2, -3), (-5, -3.6), (-5.2, -2.2), (-2.2, -1.2), (-4.4, 0.4), (-3.8, 1.6), (-0.8, 0.8), (-0.6, 2.4),
            (-2.4, 3.4), (-2, 6), (-0.8, 6.2), (-0.8, 4.4), (1.4, 3.8), (1.8, 6), (3, 5.6), (2.6, 2), (1.8, -1), (1.6, -5)]
    return ensign((sp, "pearl", None), *[l for l in lozenges if len(l[0]) > 2],
                  (dens([(cx - 10, cy - 15), (cx + 10, cy - 15), (cx, cy + 12)], 1.5), "green", None),
                  heraldry.fill(cx, cy - 5.4, lion, "gold", w=0.5), heraldry.pen(cx, cy - 5.4, [(2, 1.4), (4, 0), (3.2, -2.4), (4.6, -4.6)], "gold", 1.2),
                  (sp, None, ("pearl", 1.6)))


# ---- 70  South Korea
@flag("1f1f0-1f1f7", "a softly waving pearl-white cloth with a red-and-blue taegeuk circle at the center and four plum-ink trigrams in the corners")
def _():
    cx, cy, R = CX, CY, 17.5
    al = math.radians(33.7); d = (math.cos(al), math.sin(al)); n = (d[1], -d[0])
    if n[1] > 0: n = (-n[0], -n[1])
    g = lambda u, v: (cx + u * d[0] + v * n[0], cy + u * d[1] + v * n[1])
    half = [g(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a in range(0, 181, 5)]
    L = [(circ(cx, cy, R, 72), "cobalt", None), (dens(half, 1.5), "red", None),
         (circ(*g(-R / 2, 0), R / 2, 40), "red", None), (circ(*g(R / 2, 0), R / 2, 40), "cobalt", None)]
    for sx, sy, pat in [(-1, -1, "sss"), (1, -1, "bsb"), (-1, 1, "sbs"), (1, 1, "bbb")]:
        tc = (cx + sx * 38, cy + sy * 21.5)
        rv = (tc[0] - cx, tc[1] - cy); l = math.hypot(*rv); rv = (rv[0] / l, rv[1] / l); tv = (-rv[1], rv[0])
        ang = math.degrees(math.atan2(tv[1], tv[0]))
        for i, ch in enumerate(pat):
            off = (i - 1) * 5.0
            c0 = (tc[0] + rv[0] * off, tc[1] + rv[1] * off)
            segs = [(-8, 8)] if ch == "s" else [(-8, -1.6), (1.6, 8)]
            for a0, a1 in segs:
                pts = [(c0[0] + a0, c0[1] - 1.4), (c0[0] + a1, c0[1] - 1.4), (c0[0] + a1, c0[1] + 1.4), (c0[0] + a0, c0[1] + 1.4)]
                L.append((dens(rot(pts, ang, c0), 1.5), "ink", None))
    return L


# ---- 71  South Sudan
@flag("1f1f8-1f1f8", "a softly waving cloth with plum-ink, crimson-red and emerald stripes separated by pearl lines, and a cobalt hoist triangle holding a gold star")
def _():
    ax = px(0.40)
    return hbands(["ink", None, "red", None, "green"], [28, 6, 32, 6, 28]) + [(hoist_tri(ax), "navy", None), st(X0 + (ax - X0) / 3 + 0.5, CY + 0.5, 9.6, "gold", stk=0.7)]


# ---- 72  Spain
@flag("1f1ea-1f1f8", "a softly waving cloth with crimson-red, double-width sunny gold and crimson-red horizontal stripes and a small crowned quartered shield between pillars toward the hoist", base="gold")
def _():
    return heraldry.spain_flag()


# ---- 73  Sri Lanka
@flag("1f1f1-1f1f0", "a softly waving gold-bordered cloth with emerald and orange hoist stripes beside a maroon panel holding a gold sword-bearing lion and four gold corner leaves", base="gold")
def _():
    b = 4.2
    y0, y1 = Y0 + b, Y0 + H - b
    L = [(rect(X0 + b, y0, X0 + b + 11.5, y1, 3), "green", None),
         (rect(X0 + b + 11.2, y0, X0 + b + 23.0, y1, 3), "orange", None)]
    x0, x1 = X0 + b + 23.0 + b, X0 + W - b
    L.append((rect(x0, y0, x1, y1, 3), "wine", None))
    cx, cy = (x0 + x1) / 2 + 0.5, CY
    L += heraldry.ceylon_lion(cx, cy, 1.12)
    for lx, ly in [(x0 + 6.5, y0 + 6.5), (x1 - 6.5, y0 + 6.5), (x0 + 6.5, y1 - 6.5), (x1 - 6.5, y1 - 6.5)]:
        L.append((ell(lx, ly, 3.1, 1.7, 45 if (lx > cx) == (ly > cy) else -45), "gold", ("gold", 0.4)))
    return L


# ---- 74  St. Barthelemy
@flag("1f1e7-1f1f1", "a softly waving pearl-white cloth with a coat of arms under a gold battlement crown: three gold lilies on blue, a white Maltese cross on red and three gold crowns on blue")
def _():
    cx, cy = CX, CY + 4
    sp = shield_pts(cx, cy, 28, 34)
    L = [(sp, "navy", None), (clipbox(sp, y0=cy - 6, y1=cy + 4), "red", None)]
    lily = heraldry.both([(0, -3.6), (1.2, -1.2), (0.9, 0.5), (2.7, -1), (3, 0.8), (1.2, 1.5), (1.2, 3)])
    crown = heraldry.both([(0, -2.4), (1, -0.4), (2.6, -1.8), (2.3, 1.8)])
    L += [heraldry.fill(cx + dx, cy - 11.4, lily, "gold", w=0.3) for dx in (-8.6, 0, 8.6)]
    L += [heraldry.fill(cx + dx, cy + dy, crown, "gold", w=0.4) for dx, dy in ((-5, 7.8), (5, 7.8), (0, 12.6))]
    for k in range(4):
        L.append((rot(dens([(cx, cy - 0.6), (cx - 1.7, cy - 4.4), (cx, cy - 3.7), (cx + 1.7, cy - 4.4)], 1.2), 90 * k, (cx, cy - 1)), "pearl", ("pearl", 0.4)))
    L.append((sp, None, ("navy", 1.5)))
    wall = heraldry.both([(1.6, -25.4), (1.6, -23), (5, -23), (5, -25.4), (8.6, -25.4), (8.6, -23), (11.4, -23), (11.4, -25.4), (14.4, -25.4), (12, -17.8)])
    L.append(heraldry.fill(cx, cy, wall, "gold", w=0.9, stroke="amber"))
    return L


# ---- 75  St. Helena, Ascension & Tristan da Cunha
@flag("1f1f8-1f1ed", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged shield in the fly: a dark plover on gold above a white-sailed ship beside a rocky coast", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 24, 31)
    cliff = [(cx - 13, cy + 9), (cx - 13, cy - 2), (cx - 9.6, cy - 4), (cx - 7.6, cy + 0.4), (cx - 5.6, cy - 0.6), (cx - 3, cy + 9)]
    return ensign((sp, "lblue", None), (heraldry.clipc(dens(cliff, 1.5), sp), "amber", None),
                  (clipbox(sp, y0=cy + 7), "cobalt", None), swell(cx - 5.4, cx + 5.4, cy + 10.4, "pearl", 1.2, 0.7),
                  (clipbox(sp, y1=cy - 5.4), "gold", None),
                  heraldry.fill(cx, cy - 10.4, [(-5, -1.6), (-2.6, -3), (-0.6, -1.8), (2.4, 0), (5, 2), (1.6, 2), (-1.2, 1.4), (-2.6, -0.4), (-2.8, -1.4)], "ink", w=0.6),
                  heraldry.pen(cx, cy - 10.4, [(-0.2, 1.2), (-0.2, 3.6)], "ink", 0.9, smooth=False), heraldry.pen(cx, cy - 10.4, [(1.4, 1.2), (1.4, 3.6)], "ink", 0.9, smooth=False),
                  poly([(cx - 2.4, cy + 4), (cx + 8.8, cy + 4), (cx + 7.4, cy + 7), (cx - 0.6, cy + 7)], "ink", w=0.4),
                  poly([(cx + 2, cy - 3.4), (cx + 2, cy + 2.6), (cx - 2, cy + 2.6)], "pearl", w=0.4), poly([(cx + 3.6, cy - 3.4), (cx + 3.6, cy + 2.6), (cx + 8, cy + 2.6)], "pearl", w=0.4),
                  (sp, None, ("pearl", 1.6)))


# ---- 76  St. Kitts & Nevis
@flag("1f1f0-1f1f3", "a softly waving cloth with an emerald upper-hoist triangle, a crimson lower-fly triangle and a plum-ink diagonal band edged in gold bearing two pearl-white stars", base="red")
def _():
    A, B = (X0, Y0 + H), (X0 + W, Y0)
    L = [(strip(A, B, -300, -3, None), "green", None), (strip(A, B, -15, 15, None), "gold", None), (strip(A, B, -10.7, 10.7, None), "ink", None)]
    for t in (0.32, 0.68):
        L.append(st(A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t, 8.8, "pearl", rot=-32, stk=0.6))
    return L


# ---- 77  St. Lucia
@flag("1f1f1-1f1e8", "a softly waving light sky-blue cloth with a pearl-edged plum-ink triangle behind a shorter gold triangle on the same base", base="lblue")
def _():
    yb = Y0 + H - 6.6
    tr = lambda ap_y, hw, base_y: dens([(CX, ap_y), (CX + hw, base_y), (CX - hw, base_y)], 2)
    return [(tr(Y0 + 6, 24, yb), "pearl", None), (tr(Y0 + 14.6, 18.4, yb - 6), "ink", None), (tr(Y0 + 35.4, 24, yb), "gold", None)]


# ---- 78  St. Martin (current official flag: French tricolor)
@flag("1f1f2-1f1eb", "a softly waving vertical tricolor of cobalt-blue, pearl-white and crimson-red")
def _():
    return F.france_flag()


# ---- 79  St. Pierre & Miquelon
@flag("1f1f5-1f1f2", "a softly waving sky-blue cloth with a hoist column of Basque, Breton ermine and Norman red-and-gold regional panels beside a gold three-masted sailing ship riding pearl-white waves", base="sky")
def _():
    x1 = px(0.30)
    y1, y2 = py(1 / 3), py(2 / 3)
    mx = (X0 + x1) / 2
    my0 = (Y0 + y1) / 2
    # 1. Top hoist panel: Basque Ikurrina (red field, green saltire, white cross)
    L = [(rect(X0 - BX, Y0 - BX, x1, y1, 3), "red", None)]
    for p0, p1 in [((X0 - 4, Y0 - 2.8), (x1 + 4, y1 + 2.8)), ((X0 - 4, y1 + 2.8), (x1 + 4, Y0 - 2.8))]:
        q = clip(band(*p0, *p1, 2.5), X0 - BX, Y0 - BX, x1, y1)
        if len(q) > 2:
            L.append((dens(q, 2.0), "green", None))
    L += [(rect(X0 - BX, my0 - 2.2, x1, my0 + 2.2, 3), "pearl", None),
          (rect(mx - 2.2, Y0 - BX, mx + 2.2, y1, 3), "pearl", None)]
    # 2. Middle hoist panel: Brittany white/plum ermine
    L.append((rect(X0 - BX, y1, x1, y2, 3), "pearl", None))
    for ry, xs in [(y1 + 5.5, (X0 + 7.5, mx, x1 - 7.5)),
                   (y1 + 12.0, (X0 + 12.4, x1 - 12.4)),
                   (y1 + 18.5, (X0 + 7.5, mx, x1 - 7.5))]:
        for ex in xs:
            L.append(poly([(ex, ry - 2.5), (ex + 1.8, ry + 0.5), (ex + 2.3, ry + 2.4),
                           (ex, ry + 1.4), (ex - 2.3, ry + 2.4), (ex - 1.8, ry + 0.5)], "ink", w=0.3))
    # 3. Bottom hoist panel: Normandy red with two stacked gold lions
    L.append((rect(X0 - BX, y2, x1, Y0 + H + BX, 3), "red", None))
    for ly in (y2 + 6.6, y2 + 17.2):
        L += heraldry.lion_passant(mx + 0.3, ly, 0.47, "gold")
    # Fly field: golden three-masted sailing ship riding pearl-white waves
    cx, cy = px(0.655), CY - 3
    L.append(heraldry.fill(cx, cy, [(-26, 2.4), (-20, 7.4), (-12, 9), (15.6, 9), (17.6, 3.4), (25.6, 1.4), (23.4, 9), (18.4, 15.4), (-12, 15.4), (-20, 11)], "gold", w=1.0))
    for mx_, top, k in ((-13.4, -9.6, 0.86), (-0.8, -16, 1.0), (11, -10.6, 0.86)):
        L.append(line([(cx + mx_, cy + 9), (cx + mx_, cy + top - 4)], "gold", 1.4))
        L.append(heraldry.fill(cx + mx_, cy, [(4 * k, top), (-3.4 * k, top), (-6 * k, top * 0.62), (-7 * k, top * 0.3 + 1.6), (-6.4 * k, 5.4), (5 * k, 5.4), (4 * k, top * 0.3 + 1.6), (3.6 * k, top * 0.62)], "gold", w=0.8))
        L.append(heraldry.fill(cx + mx_, cy + top - 4, [(0, 0), (-5.4, 0.8), (0, 2.4)], "gold", w=0.4))
    L += [swell(cx - 23, cx + 23, cy + 19.4, "pearl", 1.7, 1.3, 4), swell(cx - 17, cx + 17, cy + 24, "pearl", 1.7, 1.3, 3)]
    return L


# ---- 80  St. Vincent & the Grenadines
@flag("1f1fb-1f1e8", "a softly waving cloth with sky-blue, wide gold and emerald vertical bands and three emerald diamonds forming a V on the gold band")
def _():
    L = vbands(["sky", "gold", "green"], [1, 2, 1])
    for dx, dy in [(-7.6, -6.4), (7.6, -6.4), (0, 5.6)]:
        L.append(poly([(CX + dx, CY + dy - 8.2), (CX + dx + 5.2, CY + dy), (CX + dx, CY + dy + 8.2), (CX + dx - 5.2, CY + dy)], "green", w=0.9))
    return L


# ---- 81  Sudan
@flag("1f1f8-1f1e9", "a softly waving cloth with crimson-red, pearl-white and plum-ink horizontal stripes and an emerald hoist triangle")
def _():
    return hbands(["red", None, "ink"]) + [(hoist_tri(px(0.30)), "green", None)]


# ---- 82  Suriname
@flag("1f1f8-1f1f7", "a softly waving cloth with emerald, pearl-white, wide crimson-red, pearl-white and emerald horizontal stripes and a large gold star at the center")
def _():
    return hbands(["green", None, "red", None, "green"], [20, 10, 40, 10, 20]) + [st(CX, CY + 0.6, 13.4, "gold", stk=0.8)]


# ---- 83  Svalbard & Jan Mayen (uses the Norwegian flag)
@flag("1f1f8-1f1ef", "a softly waving crimson-red cloth with a pearl-white Nordic cross edged by a narrower cobalt-blue cross", base="red")
def _():
    return F.norway_flag()


# ---- 84  Sweden
@flag("1f1f8-1f1ea", "a softly waving cobalt-blue cloth with an off-center sunny gold Nordic cross", base="cobalt")
def _():
    return cross_layers(px(0.375), CY, 14, "gold")


# ---- 85  Switzerland
@flag("1f1e8-1f1ed", "a softly waving crimson-red cloth with a bold square-armed pearl-white cross at the center", base="red")
def _():
    return [(crosspoly(CX, CY, 23, 14), "pearl", None)]


# ---- 86  Syria (current flag: three red stars)
@flag("1f1f8-1f1fe", "a softly waving cloth with emerald, pearl-white and plum-ink horizontal stripes and three crimson-red stars on the white band")
def _():
    return hbands(["green", None, "ink"]) + [st(CX + dx, CY, 8.6, "red", stk=0.7) for dx in (-21, 0, 21)]


# ---- 87  Sao Tome & Principe
@flag("1f1f8-1f1f9", "a softly waving cloth with emerald, wide sunny gold and emerald horizontal stripes, a crimson hoist triangle and two plum-ink stars on the gold band")
def _():
    return hbands(["green", "gold", "green"], [2, 3, 2]) + [(hoist_tri(px(0.27)), "red", None), st(px(0.5), CY + 0.5, 11, "ink", stk=0.7), st(px(0.75), CY + 0.5, 11, "ink", stk=0.7)]


# ---- 88  Tajikistan
@flag("1f1f9-1f1ef", "a softly waving cloth with crimson-red, wide pearl-white and emerald horizontal stripes and a gold crown under an arc of seven upright gold stars at the center")
def _():
    L = hbands(["red", None, "green"], [2, 3, 2])
    cx, cy = CX, CY + 4.3
    L.append(poly([(cx - 10, cy + 8), (cx - 10, cy - 2), (cx - 5, cy + 2.6), (cx, cy - 5.4), (cx + 5, cy + 2.6), (cx + 10, cy - 2), (cx + 10, cy + 8)], "gold", w=1.0))
    for i in range(7):
        a = math.radians(-155 + 130 * i / 6)
        L.append(st(cx + 17.5 * math.cos(a), cy + 3 + 17.5 * math.sin(a), 3.2, "gold", stk=0.4))
    return L


# ---- 89  Tanzania
@flag("1f1f9-1f1ff", "a softly waving cloth with an emerald upper-hoist triangle, a light sky-blue lower-fly triangle and a plum-ink diagonal band edged in gold", base="lblue")
def _():
    A, B = (X0, Y0 + H), (X0 + W, Y0)
    return [(strip(A, B, -300, -3, None), "green", None), (strip(A, B, -14.2, 14.2, None), "gold", None), (strip(A, B, -9.8, 9.8, None), "ink", None)]


# ---- 90  Thailand
@flag("1f1f9-1f1ed", "a softly waving cloth with crimson-red, pearl-white, double-width indigo-blue, pearl-white and crimson-red horizontal stripes")
def _():
    return hbands(["red", None, "navy", None, "red"], [1, 1, 2, 1, 1])


# ---- 91  Timor-Leste
@flag("1f1f9-1f1f1", "a softly waving crimson-red cloth with a gold hoist triangle holding a smaller plum-ink triangle with a tilted pearl-white star", base="red")
def _():
    return [(hoist_tri(px(0.5)), "gold", None), (hoist_tri(px(1 / 3)), "ink", None), st(X0 + 13.4, CY, 9.8, "pearl", rot=-20)]


# ---- 92  Togo
@flag("1f1f9-1f1ec", "a softly waving cloth with five emerald and sunny gold horizontal stripes and a crimson canton holding a pearl-white star")
def _():
    L = hbands(["green", "gold", "green", "gold", "green"])
    s_ = H * 0.6
    L += [(rect(0, 0, X0 + s_, Y0 + s_, 4), "red", None), st(X0 + s_ / 2, Y0 + s_ / 2, 12.5, "pearl", stk=0.8)]
    return L


# ---- 93  Tokelau
@flag("1f1f9-1f1f0", "a softly waving indigo-blue cloth with four pearl-white Southern Cross stars at the hoist and a gold canoe with a sweeping sail across the center and fly", base="navy")
def _():
    L = [st(px(x), py(y), R, "pearl") for x, y, R in ((0.19, 0.15, 4.6), (0.085, 0.36, 4.6), (0.29, 0.31, 4.0), (0.19, 0.67, 5.2))]
    luff = cr([(px(0.185), py(0.85)), (px(0.363), py(0.61)), (px(0.58), py(0.32)), (px(0.79), py(0.09))], 8)
    leech = cr([(px(0.79), py(0.09)), (px(0.745), py(0.3)), (px(0.775), py(0.6)), (px(0.856), py(0.8)), (px(0.93), py(0.85))], 8)[1:]
    hull = [(0.175, 0.905), (0.19, 0.89), (0.93, 0.89), (0.95, 0.91), (0.93, 0.93), (0.19, 0.93)]
    return L + [(dens(luff + leech, 1.5), "gold", ("gold", 0.6)), poly([(px(x), py(y)) for x, y in hull], "gold", w=0.6)]


# ---- 94  Tonga
@flag("1f1f9-1f1f4", "a softly waving crimson-red cloth with a pearl-white upper-hoist canton bearing a bold crimson cross")
def _():
    x1, y1 = px(0.42), py(0.56)
    field = [(x1, Y0 - BX), (X0 + W + BX, Y0 - BX), (X0 + W + BX, Y0 + H + BX), (X0 - BX, Y0 + H + BX), (X0 - BX, y1), (x1, y1)]
    return [(D(field), "red", None), (crosspoly((X0 + x1) / 2, (Y0 + y1) / 2, 12.8, 7.8), "red", None)]


# ---- 95  Trinidad & Tobago
@flag("1f1f9-1f1f9", "a softly waving crimson-red cloth with a plum-ink diagonal band edged in pearl white running from the upper hoist to the lower fly", base="red")
def _():
    A, B = (X0, Y0), (X0 + W, Y0 + H)
    return [(strip(A, B, -12.2, 12.2, None), "pearl", None), (strip(A, B, -8.6, 8.6, None), "ink", None)]


# ---- 96  Tristan da Cunha
@flag("1f1f9-1f1e6", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged blue and white shield with a counterchanged diamond between two amber lobsters in the fly", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 20, 27)
    star = [(0, -9.4), (2.3, -3.8), (5.6, 0), (-5.6, 0), (-2.3, -3.8)]
    L = [(clipbox(sp, y1=cy), "sky", None), (clipbox(sp, y0=cy), "pearl", None),
         heraldry.fill(cx, cy, star, "pearl", w=0), heraldry.fill(cx, cy, [(x, -y) for x, y in star], "sky", w=0), (sp, None, ("pearl", 1.6))]
    body = [(15.6, -9.4), (18.2, -9), (19.8, -5), (19.4, 0), (18.4, 5), (16, 9.6), (13, 12.6), (10.2, 13.4), (11, 10.8), (13.4, 8.4), (14.8, 4), (14.2, -1), (14, -6)]
    for sg in (-1, 1):
        for y in (-5, -1.8, 1.4):
            L.append(heraldry.pen(cx, cy, [(sg * 15, y), (sg * 12.4, y + 1.6)], "amber", 1.2, smooth=False))
        L += [heraldry.pen(cx, cy, [(sg * 16.6, -9), (sg * 19.4, -13), (sg * 22, -7.4)], "amber", 1.2),
              heraldry.fill(cx, cy, [(sg * x, y) for x, y in body], "amber", w=0.4, smooth=4)]
    return ensign(*L)


# ---- 97  Tunisia
@flag("1f1f9-1f1f3", "a softly waving crimson-red cloth with a pearl-white disc holding a red crescent and a red five-pointed star", base="red")
def _():
    # everything 1.11 times the official size (disc radius 18): below that the ring closes up at 16px
    return [disc(CX, CY, 20, "pearl", 72),
            (D(crescent((CX, CY), 14.7, (CX + 4, CY), 12.3), 1.2), "red", ("red", 0.6)),
            st(CX + 4, CY, 8.7, "red", rot=-18, stk=0.6)]


# ---- 98  Turks & Caicos Islands
@flag("1f1f9-1f1e8", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged gold shield bearing a spiral pink conch, a spiny lobster and a Turk's head cactus in the fly", base="navy")
def _():
    cx, cy = px(0.76), py(0.54)
    sp = shield_pts(cx, cy, 29, 37)
    return ensign((sp, "gold", None), *heraldry.conch_lobster_cactus(cx, cy - 0.4, 1.06), (sp, None, ("pearl", 1.6)))


# ---- 99  Tuvalu
@flag("1f1f9-1f1fb", "a softly waving light sky-blue cloth with a Union Flag canton and nine gold stars arranged like the islands in the fly, five of them pointing down", base="lblue")
def _():
    L = ujack(X0, Y0, W / 2, H / 2)
    for x, y, turn in ((65.5, 54, 0), (78, 38.5, 180), (78, 51, 180), (90.5, 21.5, 180), (90.5, 47.5, 180), (101, 17.5, 180), (101, 38.5, 0), (111.5, 8, 0), (111.5, 32, 0)):
        L.append(st(px(x / 120), py(y / 60), 5.0, "gold", rot=turn, stk=0.5))
    return L


# ---- 100  Turkiye
@flag("1f1f9-1f1f7", "a softly waving crimson-red cloth with a pearl-white crescent and star", base="red")
def _():
    cx = px(0.355)
    return [(D(crescent((cx, CY), 19, (cx + 5.4, CY), 15.2), 1.2), "pearl", ("pearl", 0.6)), st(cx + 24.5, CY, 9.6, "pearl", rot=-90, stk=0.6)]


# ---- 101  U.S. Outlying Islands (uses the United States flag)
@flag("1f1fa-1f1f2", "a softly waving cloth with seven crimson-red stripes on pearl white and a cobalt canton holding thirteen rounded white stars")
def _():
    return F.us_flag()


# ---- 102  U.S. Virgin Islands
@flag("1f1fb-1f1ee", "a softly waving pearl-white cloth with a gold eagle bearing a striped shield and gripping a green olive branch and three blue arrows, between a cobalt V and I")
def _():
    cx, cy = CX, CY
    L = [line([(px(0.13) - 6, cy - 8), (px(0.13), cy + 11), (px(0.13) + 6, cy - 8)], "cobalt", 3.4),
         line([(px(0.87), cy - 8), (px(0.87), cy + 11)], "cobalt", 3.4)]
    L.append(line(cr([(cx - 9, cy + 15.6), (cx - 14, cy + 9), (cx - 18.4, cy + 0.6)]), "green", 1.6))
    for x, y, a in ((-14.8, 14, 14), (-11.4, 7.4, 84), (-17.6, 9.4, 24), (-14, 2.4, 92), (-20.6, 4.4, 34), (-18.8, -2, 74)):
        L.append((ell(cx + x, cy + y, 3.2, 1.4, a), "green", ("green", 0.3)))
    for tx, ty in ((15.6, 0.6), (19.6, 3), (22.4, 7)):
        ux, uy = tx - 9, ty - 15.6
        d = math.hypot(ux, uy); ux, uy = ux / d, uy / d
        L.append(line([(cx + 9, cy + 15.6), (cx + tx, cy + ty)], "cobalt", 1.5))
        L.append(poly([(cx + tx + ux * 3.6, cy + ty + uy * 3.6), (cx + tx - uy * 2.2 - ux, cy + ty + ux * 2.2 - uy), (cx + tx + uy * 2.2 - ux, cy + ty - ux * 2.2 - uy)], "cobalt", w=0.4))
    wing = [(4, -4), (8, -9), (13, -12.6), (21, -16), (31, -19.4), (30, -16.4), (27.4, -14.6), (27, -12), (23.6, -10.8), (22.6, -8), (19, -7), (17.6, -4.2), (13.6, -3.2), (11.6, -0.4), (5, 1)]
    for sg in (-1, 1):
        L.append(heraldry.fill(cx, cy, [(sg * x, y) for x, y in wing], "gold", w=0.9, stroke="amber"))
    L.append(heraldry.fill(cx, cy, heraldry.both([(0, 8), (3.6, 9), (7.4, 17.4), (4.4, 17.4), (3, 19.4), (0, 20)]), "gold", w=0.9, stroke="amber"))
    for sg in (-1, 1):
        L.append(heraldry.pen(cx, cy, [(sg * 5, 8.6), (sg * 9, 14.8)], "gold", 3.0, smooth=False))
        for dx, dy in ((-2.2, 1.2), (0.2, 2.2), (2.4, 0.8)):
            L.append(line([(cx + sg * 9, cy + 14.8), (cx + sg * (9 + dx), cy + 14.8 + dy)], "gold", 1.7))
    L += [heraldry.fill(cx, cy, [(-2.6, -15.6), (-7.2, -14.6), (-7, -11.4), (-5.4, -12.8), (-2.6, -11.8)], "gold", w=0.8, stroke="amber"),
          heraldry.fill(cx, cy, [(-3.4, -14), (-1.6, -17.4), (1.8, -17.4), (3.8, -14), (5, -5), (-4.4, -5)], "gold", w=0.9, stroke="amber", smooth=3),
          heraldry.dot(cx, cy, -1.4, -14.2, 0.8, "ink")]
    sp = shield_pts(cx, cy + 2.6, 15, 18)
    L += [(sp, "pearl", None), (clipbox(sp, y1=cy - 1.6), "navy", None)]
    for dx in (-3.8, 0, 3.8):
        L.append((clipbox(sp, cx + dx - 1.1, cy - 1.6, cx + dx + 1.1, 1e4), "red", None))
    L.append((sp, None, ("amber", 1.1)))
    return L


# ---- 103  Uganda
@flag("1f1fa-1f1ec", "a softly waving cloth with six plum-ink, gold and crimson-red horizontal stripes and a pearl-white disc holding a crested crane with a red throat patch")
def _():
    L = hbands(["ink", "gold", "red", "ink", "gold", "red"])
    L.append(disc(CX, CY, 19, "pearl", 64))
    L += heraldry.crowned_crane(CX - 0.6, CY + 0.4, 1.06)
    return L


# ---- 104  United Arab Emirates
@flag("1f1e6-1f1ea", "a softly waving cloth with emerald, pearl-white and plum-ink horizontal stripes and a crimson vertical band at the hoist")
def _():
    return hbands(["green", None, "ink"]) + [box(0, 0, 0.25, 1, "red")]


# ---- 105  United Nations
@flag("1f1fa-1f1f3", "a softly waving light sky-blue cloth with a pearl-white polar world map framed by two olive branches", base="lblue")
def _():
    return heraldry.un_emblem(CX, CY + 0.4, 1.08)


# ---- 106  Uruguay
@flag("1f1fa-1f1fe", "a softly waving cloth with five pearl-white and four cobalt-blue horizontal stripes and a white canton holding a golden Sun of May")
def _():
    L = hbands([None, "cobalt"] * 4 + [None])
    s_ = H * 5 / 9
    L.append((rect(0, 0, X0 + s_, Y0 + s_, 4), "pearl", None))
    cx, cy = X0 + s_ / 2, Y0 + s_ / 2
    L += [(sun(cx, cy, 16.5, 16, 0.58), "gold", ("amber", 1.1)), (circ(cx, cy, 8.0, 40), "gold", ("amber", 1.1)),
          disc(cx - 2.6, cy - 1.2, 0.9, "amber", 14), disc(cx + 2.6, cy - 1.2, 0.9, "amber", 14), line(arcpts(cx, cy + 0.6, 3.2, 30, 150, 10), "amber", 1.1)]
    return L


# ---- 107  Uzbekistan
@flag("1f1fa-1f1ff", "a softly waving cloth with light sky-blue, pearl-white and emerald stripes separated by thin red lines and a white crescent with twelve white stars in the upper hoist")
def _():
    L = hbands(["lblue", "red", None, "red", "green"], [32, 3, 30, 3, 32])
    yc = Y0 + H * 0.16; cx = px(0.14)
    L.append((D(crescent((cx, yc), 8.2, (cx + 3.2, yc), 6.7), 1.0), "pearl", ("pearl", 0.5)))
    for r_, n_ in enumerate((3, 4, 5)):
        for k in range(n_):
            col = (5 - n_) + k
            L.append(st(cx + 11.5 + col * 5.6, yc - 5.6 + r_ * 5.6, 2.1, "pearl", stk=0.3))
    return L


# ---- 108  Vanuatu
@flag("1f1fb-1f1fa", "a softly waving cloth with a crimson upper half and an emerald lower half, a plum-ink hoist triangle and an ink-edged gold Y, with a gold spiral boar tusk around two crossed fern leaves")
def _():
    Jx = px(0.44)
    L = hbands(["red", "green"], ov=0) + [(hoist_tri(Jx), "ink", None)] + ybands(Jx, 6.4, "ink") + ybands(Jx, 2.8, "gold")
    cx, cy = X0 + 15.6, CY
    inner, outer = [], []
    for a in range(0, 451, 10):
        r, half = 5.4 + 3.6 * max(0, (a - 90) / 360) ** 1.2, 0.3 + 1.25 * min(1, a / 200)
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        inner.append((cx + (r - half) * ca, cy + (r - half) * sa))
        outer.append((cx + (r + half) * ca, cy + (r + half) * sa))
    L.append((inner + outer[::-1], "gold", ("gold", 0.3)))
    L += [(ell(cx, cy, 3.3, 0.85, a), "gold", ("gold", 0.3)) for a in (45, -45)]
    return L


# ---- 109  Vatican City
@flag("1f1fb-1f1e6", "a softly waving cloth with a sunny gold hoist half and a pearl-white fly half bearing a white tiara with three gold crowns over crossed gold and silver keys tied with a red cord")
def _():
    L = vbands(["gold", None])
    cx, cy = px(0.75), CY
    for sg, key in ((-1, "stone"), (1, "gold")):
        # sg is the side of the bit: key bits point up and outward, the bows hang below the crossing
        at = lambda along, out: (cx + sg * (along + out) * 0.7071, cy + 3 + (out - along) * 0.7071)
        L += [line([at(-9.6, 0), at(13.6, 0)], key, 2.4), ring(*at(-12.6, 0), 3.0, key, 2.0, 28)]
        L += [line([at(d, 0), at(d, 4.2)], key, 2.2) for d in (9.2, 12.8)]
    L += [line([(cx, cy + 3), (cx, cy + 14.6)], "red", 1.4), line([(cx, cy + 14.2), (cx, cy + 15.8)], "red", 2.8)]
    tiara = [(0, -16.6), (3, -15.4), (4.6, -12), (5, -8), (4.2, -3.6), (0, -2.8)]
    L.append(poly(cr([(cx + x, cy + y) for x, y in tiara], 6) + cr([(cx - x, cy + y) for x, y in tiara[::-1]], 6), "pearl", "stone", w=0.9))
    L += [line([(cx - w, cy + y), (cx + w, cy + y)], "gold", 1.9) for w, y in ((3.0, -12.8), (3.7, -9.2), (3.4, -5.6))]
    L += [line([(cx, cy - 17), (cx, cy - 21)], "amber", 1.4), line([(cx - 1.7, cy - 19.4), (cx + 1.7, cy - 19.4)], "amber", 1.4)]
    return L


# ---- 110  Venezuela
@flag("1f1fb-1f1ea", "a softly waving cloth with sunny gold, cobalt-blue and crimson-red horizontal stripes and an arc of eight pearl-white stars on the blue stripe")
def _():
    L = hbands(["gold", "cobalt", "red"])
    for i in range(8):
        a = -70 + 20 * i
        dx = 21.4 * math.sin(math.radians(a))
        # the arc turns a little further with the cloth than settle() takes it, so both ends stay on the blue stripe
        L.append(st(CX + dx, CY + 13.8 + 0.12 * dx - 21.4 * math.cos(math.radians(a)), 3.3, "pearl", rot=a, stk=0.4))
    return L


# ---- 111  Vietnam
@flag("1f1fb-1f1f3", "a softly waving crimson-red cloth with a large sunny gold five-pointed star at the center", base="red")
def _():
    return [st(CX, CY + 1.3, 21.6, "gold", stk=1.0)]


# ---- 112  Wallis & Futuna
@flag("1f1fc-1f1eb", "a softly waving crimson-red cloth with a white-fimbriated cobalt, white and red tricolor canton and a pearl-white square cut by a red saltire into four inward-pointing triangles in the fly", base="red")
def _():
    cw, chh, fb = 0.4 * W, 0.4 * H, 1.4
    L = [(rect(0, 0, X0 + cw + fb, Y0 + chh + fb, 4), "pearl", None),
         (rect(0, 0, X0 + cw / 3 + 0.8, Y0 + chh, 4), "cobalt", None),
         (rect(X0 + cw / 3, 0, X0 + 2 * cw / 3 + 0.8, Y0 + chh, 4), "pearl", None),
         (rect(X0 + 2 * cw / 3, 0, X0 + cw, Y0 + chh, 4), "red", None)]
    cx, cy = px(0.70), CY
    for (dx, dy) in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        nx, ny = -dy, dx
        L.append(poly([(cx + dx * 13 + nx * 9.8, cy + dy * 13 + ny * 9.8),
                       (cx + dx * 13 - nx * 9.8, cy + dy * 13 - ny * 9.8),
                       (cx + dx * 3.2, cy + dy * 3.2)], "pearl", w=0.6))
    return L


# ---- 113  Western Sahara
@flag("1f1ea-1f1ed", "a softly waving cloth with plum-ink, pearl-white and emerald horizontal stripes, a crimson hoist triangle and a red crescent and star on the white band")
def _():
    return hbands(["ink", None, "green"]) + [(hoist_tri(px(0.33)), "red", None),
                                             (heraldry.crescent_open(CX - 1.5, CY, 9.6, 3.4, 8.0, 0), "red", ("red", 0.5)), st(CX + 4.2, CY, 5.0, "red", 0, 0.4)]


# ---- 114  Yemen
@flag("1f1fe-1f1ea", "a softly waving cloth with crimson-red, pearl-white and plum-ink horizontal stripes")
def _():
    return hbands(["red", None, "ink"])


# ---- 115  Zambia
@flag("1f1ff-1f1f2", "a softly waving emerald cloth with crimson-red, plum-ink and orange vertical bars filling the lower fly corner under an orange eagle in flight", base="green")
def _():
    a, b, c, top = 2 / 3, 7 / 9, 8 / 9, 0.40
    L = [box(a, top, b, 1, "red"), box(b, top, c, 1, "ink"), box(c, top, 1, 1, "orange")]
    L += eagle(px((b + c) / 2), py(0.205), 11, "orange", stk=0.6)
    return L


# ---- 116  Zimbabwe
@flag("1f1ff-1f1fc", "a softly waving cloth with seven emerald, gold, red and plum-ink stripes, a white hoist triangle edged in ink and a red star with a gold bird perched on a stepped plinth")
def _():
    ax = px(0.41)
    slope = (H / 2) / (ax - X0)
    tip = lambda d: ax - d * math.hypot(1, slope) / slope

    def edge(d, y):
        return (tip(d) - abs(y - CY) / slope, y)
    # stripes end under the ink edge and the triangle is the bare cloth, so nothing dark reaches the white hoist
    L, fly = [], X0 + W + BX
    for i, key in enumerate(("green", "gold", "red", "ink", "red", "gold", "green")):
        a, b = Y0 + H * i / 7 - (0.8 if i else BX), Y0 + H * (i + 1) / 7 + (BX if i == 6 else 0)
        L.append((D([edge(1.8, a)] + [edge(1.8, CY)] * (a < CY < b) + [edge(1.8, b), (fly, b), (fly, a)]), key, None))
    top, foot = Y0 - BX, Y0 + H + BX
    L.append((D([edge(0, top), edge(0, CY), edge(0, foot), edge(3.6, foot), edge(3.6, CY), edge(3.6, top)]), "ink", None))
    sx = X0 + (ax - X0) / 3 + 0.5
    L += [st(sx, CY, 13.5, "red", stk=0.8)] + heraldry.zimbabwe_bird(sx + 0.3, CY - 0.2, 0.98)
    return L


# ---- 117  black flag
@flag("1f3f4", "a softly waving plum-ink black cloth", base="ink")
def _():
    return []


# ---- 118  chequered flag
@flag("1f3c1", "a softly waving cloth of plum-ink and pearl-white chequered squares, eight columns by five rows")
def _():
    L = []
    for j in range(5):
        for i in range(8):
            if (i + j) % 2 == 0:
                L.append(box(i / 8, j / 5, (i + 1) / 8, (j + 1) / 5, "ink", s=4))
    return L


# ---- 119  crossed flags
@flag("1f38c", "two softly waving pearl-white flags with crimson-red discs, tilted and crossing in a V")
def _():
    # no poles (§13.4): the tilted hoist edges cross in an X at mid-height, so the cloths only overlap in a
    # thin wedge and both discs stay clear
    W, H, A = 53, 39, 22
    def jp(pivot, side):
        x0 = pivot[0] - W if side < 0 else pivot[0]
        body = rot(F.rrect(x0, pivot[1] - H, W, H, 6), -side * A, pivot)
        c = rot([(x0 + W / 2, pivot[1] - H / 2)], -side * A, pivot)[0]
        return (body, emblem.rigid([disc(c[0], c[1], 11, "red", 56)]), "pearl")
    return {"parts": [jp((59.5, 95), -1), jp((68.5, 95), 1)]}


# ---- 120  pirate flag
@flag("1f3f4-200d-2620", "a softly waving plum-ink cloth with a white skull above crossed white bones", base="ink")
def _():
    cx, cy = CX, CY - 2
    L = []
    for sg in (-1, 1):
        a, b = (cx - sg * 25, cy - 14), (cx + sg * 25, cy + 18)
        L.append(line([a, b], "pearl", 3.8))
        for pt, off in ((a, (-sg * 0, 0)), (b, (0, 0))):
            L.append(disc(pt[0] - 2.0 * sg * -1 * 0 - 1.6, pt[1] - 1.8, 2.7, "pearl", 16)); L.append(disc(pt[0] + 1.6, pt[1] + 1.8, 2.7, "pearl", 16))
    L += [disc(cx, cy - 3, 14, "pearl", 56, 0.4), (rrect_(cx - 8, cy + 7, 16, 9, 3.4), "pearl", ("pearl", 0.4)),
          disc(cx - 5.6, cy - 2, 3.9, "ink", 20), disc(cx + 5.6, cy - 2, 3.9, "ink", 20),
          poly([(cx, cy + 2.4), (cx - 2, cy + 6.4), (cx + 2, cy + 6.4)], "ink", w=0.4),
          line([(cx - 2.8, cy + 10), (cx - 2.8, cy + 15)], "ink", 1.3), line([(cx + 2.8, cy + 10), (cx + 2.8, cy + 15)], "ink", 1.3),
          line([(cx, cy + 10), (cx, cy + 15)], "ink", 1.3)]
    return L


def rrect_(x, y, w, h, r): return F.rrect(x, y, w, h, r)


# ---- 121  rainbow flag
@flag("1f3f3-200d-1f308", "a softly waving cloth with six equal horizontal rainbow stripes of crimson-red, orange, sunny gold, emerald, cobalt-blue and violet")
def _():
    return hbands(["red", "orange", "gold", "green", "cobalt", "violet"])


# ---- 122  transgender flag
@flag("1f3f3-200d-26a7", "a softly waving cloth with five equal horizontal stripes of light blue, pink, pearl white, pink and light blue")
def _():
    return hbands(["lblue", "pink", None, "pink", "lblue"])


# ---- 123  triangular flag
@flag("1f6a9", "a softly waving crimson-red triangular pennant cloth pointing to the fly", base="red")
def _():
    shape = roundpoly([(16, 26), (16, 98), (116, 58)], 6.5, 6)
    return {"body": shape, "layers": []}


# ---- 124  white flag
@flag("1f3f3", "a softly waving pearl-white cloth with a periwinkle hem that keeps its edge visible on light backgrounds")
def _():
    return []


# ---- 125  Aland Islands
@flag("1f1e6-1f1fd", "a softly waving cobalt-blue cloth with a sunny gold Nordic cross carrying a narrower crimson-red cross", base="cobalt")
def _():
    cx = px(0.404)
    return cross_layers(cx, CY, 21.2, "gold") + cross_layers(cx, CY, 8.5, "red")


# ================================================================ main
def main():
    only = os.environ.get("ONLY", "")
    if ":" in only:
        i, j = only.split(":"); stems = ORDER[int(i):int(j)]
    elif only:
        stems = only.split(",")
    else:
        stems = ORDER
    for st_ in stems:
        emit(st_)
    if not only:
        missing = [s_ for s_ in ORDER if s_ not in REG]
        assert not missing, f"no generator for: {missing}"
    print(f"wrote {len(stems)} of {len(ORDER)} lane B flags to {os.path.normpath(F.OUT)}")


if __name__ == "__main__":
    main()
