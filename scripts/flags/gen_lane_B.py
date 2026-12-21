#!/usr/bin/env python3
"""Sillymoji flags, lane B (Lithuania .. Aland Islands + non-country flags).

Writes src/10-flags/<stem>.svg for every stem in lane_B.txt using flaglib's shared
waving-cloth mesh. Run:  python3 scripts/flags/gen_lane_B.py
Optional env ONLY="stem,stem" or ONLY="i:j" (index slice of lane_B.txt) regenerates a subset.
"""
import os, sys, math, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import flaglib as F
from flaglib import X0, Y0, W, H, dens, rect, circ, star, sun, crescent, band, clip, ujack, ell, cr

# ---------------------------------------------------------------- extra ramps (highlight -> core -> deep)
F.GRAD.update({
    "lblue":  ["#8BE3FF", "#4FBDF7", "#3A8FEA"],
    "pink":   ["#FFD0E4", "#FF93BF", "#E86AAE"],
    "orange": ["#FFB05A", "#FF8426", "#E8502A"],
    "violet": ["#C99BFF", "#8E5BF2", "#5C32CB"],
    "silver": ["#FFFFFF", "#D4DDF2", "#92A0C4"],
    "teal":   ["#7DEBD9", "#29C7C0", "#178CB8"],
    "steel":  ["#E4E9F7", "#B2BEDD", "#8C99C2"],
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


def shield_pts(cx, cy, w, h, n=7):
    """Heater shield: flat top, straight sides to 55% height, curved point."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    ys = y0 + 0.50 * h
    right = []
    for i in range(n + 1):
        t = i / n
        right.append(((1 - t) ** 2 * x1 + 2 * (1 - t) * t * x1 + t * t * cx,
                      (1 - t) ** 2 * ys + 2 * (1 - t) * t * (ys + 0.34 * h) + t * t * y1))
    left = [(2 * cx - x, y) for x, y in right[::-1]]
    return dens([(x0, y0), (x1, y0)] + right + left, 1.5)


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


def lion_walk(cx, cy, s, key):
    """Small lion passant guardant facing left (hoist side)."""
    k = lambda v: v * s
    L = [(ell(cx + k(1), cy, k(8), k(3.4), 0), key, (key, 0.4)),
         (circ(cx - k(7.2), cy - k(2.6), k(3.8), 24), key, (key, 0.4)),
         (ell(cx - k(10.4), cy - k(1.2), k(2.0), k(1.5), 0), key, (key, 0.4))]
    for dx, dy, ex in [(-4.6, 2.5, -5.2), (-1.4, 2.8, -1.8), (4.2, 2.8, 4.6), (7.4, 2.2, 8.8)]:
        L.append(line([(cx + k(dx), cy + k(dy)), (cx + k(ex), cy + k(dy + 4.2))], key, k(1.9)))
    L.append(line(cr([(cx + k(8.6), cy - k(1.2)), (cx + k(12), cy - k(3.4)), (cx + k(11.6), cy - k(7)), (cx + k(13.6), cy - k(8))]), key, k(1.4)))
    return L


def lion_stand(cx, cy, s, key):
    """Heraldic rampant lion facing left (hoist), raised fore-paw (sword added by caller)."""
    k = lambda v: v * s
    L = [(ell(cx + k(2), cy + k(1), k(9), k(5.6), -12), key, (key, 0.5)),
         (circ(cx - k(8.4), cy - k(4.6), k(5.8), 28), key, (key, 0.5)),
         (ell(cx - k(13.6), cy - k(2.8), k(2.6), k(2.0), 0), key, (key, 0.5))]
    for (x0, y0, x1, y1, w) in [(-4, 4, -13, -3, 2.6), (-3, 6.5, -4.5, 14, 2.8), (7, 5, 6.5, 14, 3.0), (10, 3, 14, 12, 2.8)]:
        L.append(line([(cx + k(x0), cy + k(y0)), (cx + k(x1), cy + k(y1))], key, k(w)))
    L.append(line(cr([(cx + k(10), cy - k(1)), (cx + k(16), cy - k(3)), (cx + k(15), cy - k(9)), (cx + k(17.5), cy - k(10.5))]), key, k(1.9)))
    return L


def eagle(cx, cy, s, key, double=False, stk=0.7, skey=None):
    """Heraldic eagle displayed; s = half wingspan in px. Head(s) face outward."""
    sk = skey or key
    def wing(sg):
        w = [(0.18, -0.25), (0.45, -0.62), (0.95, -0.80), (1.0, -0.45), (0.92, -0.15), (0.86, 0.05), (0.70, -0.02),
             (0.64, 0.2), (0.48, 0.08), (0.36, 0.3), (0.22, 0.22)]
        return [(cx + sg * x * s, cy + y * s) for x, y in w]
    L = [(dens(wing(-1)[::-1], 1.5), key, (sk, stk)), (dens(wing(1), 1.5), key, (sk, stk)),
         (dens([(cx - .22 * s, cy + .42 * s), (cx - .32 * s, cy + .9 * s), (cx - .1 * s, cy + .8 * s), (cx, cy + .98 * s),
                (cx + .1 * s, cy + .8 * s), (cx + .32 * s, cy + .9 * s), (cx + .22 * s, cy + .42 * s)], 1.5), key, (sk, stk)),
         (ell(cx, cy + .05 * s, .3 * s, .48 * s, 0), key, (sk, stk))]
    if double:
        for sg in (-1, 1):
            L.append(line([(cx, cy - .2 * s), (cx + sg * .24 * s, cy - .5 * s)], key, .26 * s + .5))
            L.append((circ(cx + sg * .27 * s, cy - .58 * s, .15 * s, 20), key, (sk, stk)))
            L.append((dens([(cx + sg * .38 * s, cy - .66 * s), (cx + sg * .6 * s, cy - .58 * s), (cx + sg * .4 * s, cy - .5 * s)], 1.0), key, (sk, 0.5)))
    else:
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
    desc = f"Sillymoji {subj} emoji: {phrase}, with satin wave overlay and periwinkle hem."
    return html.escape(title, quote=False), html.escape(desc, quote=False)


def _cloth_group(cp, idx, body, layers, base, extra_shadow_clip=None):
    clipid = f"s{cp}-clip-cloth" + ("" if idx == 0 else str(idx + 1))
    inner = ""
    for item in layers:
        pts, fill, stroke = item[:3]; op = len(item) > 3
        f = f'fill="url(#s{cp}-{fill})"' if fill else 'fill="none"'
        s = (f' stroke="url(#s{cp}-{stroke[0]})" stroke-width="{stroke[1]}" stroke-linejoin="round" stroke-linecap="round"'
             if stroke else "")
        inner += f'    <path d="{F.path(pts, not op)}" {f}{s} />\n'
    basefill = f"url(#s{cp}-cloth-base)" if base == "pearl" else f"url(#s{cp}-{base})"
    return f'''  <g id="layer-cloth{'' if idx == 0 else idx + 1}" clip-path="url(#{clipid})">
    <path d="{body}" fill="{basefill}" />
{inner}    <path d="{body}" fill="url(#s{cp}-bounce)" />
    <path d="{body}" fill="url(#s{cp}-satin)" />
    <path d="{body}" fill="none" stroke="#A7B2DB" stroke-opacity="0.24" stroke-width="3" />
  </g>
'''


def pole_svg(cp, poles):
    """Satin wooden flagpoles with a gold ball finial, drawn behind the cloth (v1.3.7: 🚩 and 🎌 are flags on posts)."""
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
        out += _cloth_group(cp, i, body, layers, base) + ("\n" if i < len(parts) - 1 else "")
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
        parts = [(None, res, base)]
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


# ---- 3  Macao
@flag("1f1f2-1f1f4", "a softly waving emerald cloth with a pearl-white lotus over a bridge and water and an arc of five sunny gold stars", base="green")
def _():
    cx, cy = CX, py(0.66)
    L = []
    for (dx, rx_, ry_, a, ddy) in [(-8.2, 3.7, 8.4, -44, -3.4), (8.2, 3.7, 8.4, 44, -3.4), (0, 4.0, 9.6, 0, -6.0)]:
        L.append((ell(cx + dx, cy + ddy, rx_, ry_, a), "pearl", ("pearl", 0.5)))
    L.append(line([(cx - 20, cy + 7.5), (cx - 10, cy + 4.4), (cx, cy + 3.6), (cx + 10, cy + 4.4), (cx + 20, cy + 7.5)], "pearl", 2.8))
    for yy in (12.5, 17.5):
        L.append(line([(cx - 18 + i * 4.5, cy + yy + 1.2 * math.sin(i * 1.3)) for i in range(9)], "pearl", 1.7))
    for dxs, g, R in [(-26, .40, 3.7), (-13, .27, 4.0), (0, .17, 7.0), (13, .27, 4.0), (26, .40, 3.7)]:
        L.append(st(cx + dxs, py(g), R, "gold"))
    return L


# ---- 4  Madagascar
@flag("1f1f2-1f1ec", "a softly waving cloth with a pearl-white hoist band, a crimson-red upper fly and an emerald lower fly")
def _():
    return [box(1 / 3, 0, 1, 0.5, "red"), box(1 / 3, 0.5 - 0.8 / H, 1, 1, "green")]


# ---- 5  Malawi
@flag("1f1f2-1f1fc", "a softly waving cloth with plum-ink, crimson-red and emerald stripes and a crimson rising sun on the ink stripe")
def _():
    yl = py(1 / 3)
    rays = clipbox(sun(CX, yl, 15, 9, 0.70), y1=yl + 0.8)
    return hbands(["ink", "red", "green"]) + [(rays, "red", ("red", 0.8))]


# ---- 6  Malaysia
@flag("1f1f2-1f1fe", "a softly waving cloth with fourteen crimson-red and pearl-white stripes and a cobalt canton holding a gold crescent and fourteen-point star")
def _():
    sh = H / 14; L = []
    for i in range(0, 14, 2):
        L.append((rect(0, Y0 + i * sh - (BX if i == 0 else 0), 140, Y0 + (i + 1) * sh, 5), "red", None))
    ch = 8 * sh
    L.append((rect(0, 0, px(0.5), Y0 + ch, 4), "navy", None))
    cy = Y0 + ch / 2; c1 = (px(0.155), cy)
    L.append((D(crescent(c1, 11.5, (c1[0] + 3.8, cy), 9.4), 1.2), "gold", ("gold", 0.6)))
    L.append(sunp(c1[0] + 16.5, cy, 8.4, 14, 0.58, "gold"))
    return L


# ---- 7  Maldives
@flag("1f1f2-1f1fb", "a softly waving crimson-red cloth with an emerald center panel holding a pearl-white crescent", base="red")
def _():
    cy = CY - 0.5
    return [box(0.2, 0.2, 0.8, 0.8, "green"),
            (D(crescent((CX - 1.5, cy), 11.5, (CX + 2.6, cy), 9.6), 1.2), "pearl", ("pearl", 0.6))]


# ---- 8  Mali
@flag("1f1f2-1f1f1", "a softly waving cloth with emerald, sunny gold and crimson-red vertical stripes")
def _():
    return vbands(["green", "gold", "red"])


# ---- 9  Malta
@flag("1f1f2-1f1f9", "a softly waving cloth with a pearl-white hoist half, a crimson-red fly half and a silver George Cross edged in red in the upper hoist corner")
def _():
    return [box(0.5, 0, 1, 1, "red"),
            (crosspoly(px(0.15), py(0.25), 12.5, 7.2), "steel", ("red", 1.8))]


# ---- 10  Marshall Islands
@flag("1f1f2-1f1ed", "a softly waving cobalt cloth with orange and pearl-white diagonal stripes rising to the fly and a pearl-white star with four long rays in the upper hoist corner", base="cobalt")
def _():
    A = (X0, Y0 + H)
    far = lambda g: raypt(A, (X0 + W, Y0 + g * H), 1.2)
    white = dens([A, far(0.22 - 0.01), far(0.46)], 4)
    orange = dens([A, far(0.0 - 0.1), far(0.22)], 4)
    sc = (px(0.19), py(0.24))
    return [(white, "pearl", None), (orange, "orange", None),
            sunp(sc[0], sc[1], 8.2, 12, 0.62, "pearl"), sunp(sc[0], sc[1], 14.5, 4, 0.13, "pearl")]


# ---- 11  Martinique (official 2023 flag: emerald top, plum-ink bottom, crimson hoist triangle)
@flag("1f1f2-1f1f6", "a softly waving cloth with an emerald upper half, a plum-ink lower half and a crimson-red hoist triangle", base="ink")
def _():
    return [box(0, 0, 1, 0.5, "green"), (hoist_tri(px(0.50)), "red", None)]


# ---- 12  Mauritania
@flag("1f1f2-1f1f7", "a softly waving emerald cloth with crimson-red bands top and bottom and a sunny gold upward crescent and star", base="green")
def _():
    cy = py(0.5)
    return [box(0, 0, 1, 1 / 6, "red"), box(0, 5 / 6, 1, 1, "red"),
            (D(crescent((CX, cy + 1.5), 16, (CX, cy - 4.5), 13.6), 1.2), "gold", ("gold", 0.6)),
            st(CX, cy - 5.5, 6.2, "gold")]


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
    return [(arm((X0, Y0)), key, None), (arm((X0, Y0 + H)), key, None), (circ(J[0], J[1], hw, 32), key, None),
            (rect(Jx, jy - hw, X0 + W + BX, jy + hw, 5), key, None)]


def ensign(*emblem_layers):
    return ujack(X0, Y0, W / 2, H / 2) + list(emblem_layers)


FRENCH = lambda: vbands(["cobalt", None, "red"])


# ---- 14  Mayotte (current official flag: French tricolor)
@flag("1f1fe-1f1f9", "a softly waving vertical tricolor of cobalt-blue, pearl-white and crimson-red")
def _():
    return FRENCH()


# ---- 15  Micronesia
@flag("1f1eb-1f1f2", "a softly waving light sky-blue cloth with four pearl-white stars set in a diamond", base="lblue")
def _():
    d = 21
    return [st(CX, CY - d, 8.2, "pearl"), st(CX, CY + d, 8.2, "pearl"), st(CX - d - 3, CY, 8.2, "pearl"), st(CX + d + 3, CY, 8.2, "pearl")]


# ---- 16  Moldova
@flag("1f1f2-1f1e9", "a softly waving vertical tricolor of cobalt-blue, sunny gold and crimson-red with an amber eagle holding a red-and-blue shield on the gold band")
def _():
    L = vbands(["cobalt", "gold", "red"])
    L += eagle(CX, CY - 1, 15.5, "amber")
    sp = shield_pts(CX, CY + 4, 13, 16.5)
    L += [(clipbox(sp, y1=CY + 4), "red", None), (clipbox(sp, y0=CY + 4), "cobalt", None), (sp, None, ("amber", 1.3))]
    return L


# ---- 17  Monaco
@flag("1f1f2-1f1e8", "a softly waving cloth with a crimson-red upper half and a pearl-white lower half")
def _():
    return hbands(["red", None])


# ---- 18  Mongolia
@flag("1f1f2-1f1f3", "a softly waving cloth with crimson-red, cobalt-blue and crimson-red vertical bands and a gold soyombo emblem on the hoist band")
def _():
    L = vbands(["red", "cobalt", "red"])
    cx, cy = px(1 / 6), CY + 1.5
    g = lambda dx, dy: (cx + dx, cy + dy)
    L.append(poly([g(0, -23.5), g(2.4, -18.5), g(1.8, -14.5), g(0, -12.8), g(-1.8, -14.5), g(-2.4, -18.5)], "gold"))
    L.append(poly([g(-3.6, -18), g(-1.9, -14), g(-5.4, -13)], "gold"))
    L.append(poly([g(3.6, -18), g(5.4, -13), g(1.9, -14)], "gold"))
    L.append(disc(*g(-3.8, -9), 2.5, "gold", 20))
    L.append((D(crescent(g(3.8, -9), 3.0, g(3.8, -10.6), 2.4), 1.0), "gold", ("gold", 0.5)))
    L.append(poly([g(-4, -4.6), g(4, -4.6), g(0, -0.4)], "gold"))
    L.append(ring(*g(0, 4.6), 3.9, "gold", 1.6, 40)); L.append(disc(*g(0, 4.6), 1.5, "gold", 16))
    L.append(poly([g(-4.4, 10.8), g(4.4, 10.8), g(4.4, 12.8), g(-4.4, 12.8)], "gold"))
    L.append(poly([g(-4.4, 14.6), g(4.4, 14.6), g(4.4, 16.6), g(-4.4, 16.6)], "gold"))
    for sg in (-1, 1):
        L.append(poly([g(sg * 7.4, -17), g(sg * 10, -17), g(sg * 10, 16.6), g(sg * 7.4, 16.6)], "gold"))
    return L


# ---- 19  Montenegro
@flag("1f1f2-1f1ea", "a softly waving crimson-red cloth with a thin gold border and a gold double-headed eagle bearing a small blue-and-green shield", base="red")
def _():
    L = [(F.rrect(X0 + 3.6, Y0 + 3.6, W - 7.2, H - 7.2, 5), None, ("gold", 1.8))]
    L += eagle(CX, CY + 1, 22, "gold", double=True)
    sp = shield_pts(CX, CY + 4, 12.5, 15.5)
    L += [(clipbox(sp, y1=CY + 3), "cobalt", None), (clipbox(sp, y0=CY + 3), "green", None), (sp, None, ("gold", 1.3))]
    return L


# ---- 20  Montserrat
@flag("1f1f2-1f1f8", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged green-and-blue shield badge in the fly", base="navy")
def _():
    sp = shield_pts(px(0.75), py(0.55), 21, 26)
    cx, cy = px(0.75), py(0.55)
    hill = dens([(cx - 12, cy + 4), (cx - 5, cy - 2), (cx + 2, cy + 1), (cx + 12, cy + 6), (cx + 12, cy + 16), (cx - 12, cy + 16)], 1.5)
    return ensign((sp, "lblue", None),
                  (clipbox(hill, x0=cx - 10.5, x1=cx + 10.5), "green", None),
                  disc(cx + 5.5, cy - 7, 2.4, "gold", 20),
                  (sp, None, ("pearl", 1.6)))


# ---- 21  Morocco
@flag("1f1f2-1f1e6", "a softly waving crimson-red cloth with a bold emerald five-pointed pentagram line star at the center", base="red")
def _():
    cx, cy, R = CX, CY + 1.5, 20
    p = [(cx + R * math.sin(math.radians(144 * k)), cy - R * math.cos(math.radians(144 * k))) for k in range(5)]
    return [(dens(p, 1.5), None, ("green", 2.8))]


# ---- 22  Mozambique
@flag("1f1f2-1f1ff", "a softly waving cloth with emerald, plum-ink and sunny gold stripes separated by pearl lines, a crimson hoist triangle with a gold star behind an open pearl book and crossed plum rifle and hoe")
def _():
    L = hbands(["green", None, "ink", None, "gold"], [29, 4.5, 33, 4.5, 29])
    ax = px(0.42)
    L.append((hoist_tri(ax), "red", None))
    cx, cy = X0 + 18.5, CY
    # Yellow 5-pointed star behind the open white book
    L.append(st(cx, cy, 13.2, "gold", stk=0.6))
    # Open pearl-white book resting across lower-center of star
    L.append(poly([(cx - 8.0, cy - 0.5), (cx, cy + 1.5), (cx, cy + 8.2), (cx - 8.0, cy + 6.2)], "pearl", w=0.4))
    L.append(poly([(cx + 8.0, cy - 0.5), (cx, cy + 1.5), (cx, cy + 8.2), (cx + 8.0, cy + 6.2)], "pearl", w=0.4))
    # Crossed dark-plum hoe (TL->BR) and rifle (BL->TR) cleanly over star and book
    L.append(line([(cx + 8.2, cy + 8.8), (cx - 6.8, cy - 7.8)], "ink", 2.0))
    L.append(line([(cx - 4.8, cy - 8.8), (cx - 9.8, cy - 4.6)], "ink", 2.7))
    L.append(line([(cx - 8.8, cy + 8.6), (cx + 8.8, cy - 8.4)], "ink", 2.0))
    L.append(line([(cx - 9.2, cy + 9.0), (cx - 5.2, cy + 5.2)], "ink", 3.1))
    L.append(line([(cx + 0.6, cy + 0.2), (cx + 2.8, cy + 3.8)], "ink", 1.8))
    return L


# ---- 23  Myanmar
@flag("1f1f2-1f1f2", "a softly waving cloth with sunny gold, emerald and crimson-red horizontal stripes and a large pearl-white star at the center")
def _():
    return hbands(["gold", "green", "red"]) + [st(CX, CY + 1, 23, "pearl", stk=1.0)]


# ---- 24  Namibia
@flag("1f1f3-1f1e6", "a softly waving cloth with a cobalt upper hoist triangle holding a gold sun, an emerald lower fly triangle and a crimson diagonal band edged in pearl white", base="green")
def _():
    A, B = (X0, Y0 + H), (X0 + W, Y0)
    sc = (px(0.19), py(0.23))
    return [(strip(A, B, -300, -7.5, None), "cobalt", None),
            (strip(A, B, -11.8, 11.8, None), "pearl", None),
            (strip(A, B, -8.8, 8.8, None), "red", None),
            sunp(sc[0], sc[1], 12.5, 12, 0.52, "gold", stk=0.6), disc(sc[0], sc[1], 5.6, "gold", 32)]


# ---- 25  Nauru
@flag("1f1f3-1f1f7", "a softly waving indigo-blue cloth with a thin sunny gold horizontal stripe and a twelve-pointed pearl-white star below it near the hoist", base="navy")
def _():
    return [box(0, 0.5 - 0.043, 1, 0.5 + 0.043, "gold"), sunp(px(0.2), py(0.72), 10.5, 12, 0.56, "pearl")]


# ---- 26  Nepal (double-pennant silhouette)
@flag("1f1f3-1f1f5", "a softly waving crimson double-pennant cloth with a cobalt border and a pearl-white moon on the upper pennant and a white sun on the lower pennant", base="red")
def _():
    wn = 78; x0 = CX - wn / 2 - 2
    Nn = lambda u, v: (x0 + u * wn, Y0 + v * H)
    shape = roundpoly([Nn(0, 0), Nn(0.74, 0.44), Nn(0.28, 0.44), Nn(1, 1), Nn(0, 1)], 5, 6)
    mx, my = Nn(0.27, 0.30)
    sx, sy = Nn(0.30, 0.74)
    L = [(shape, "red", ("navy", 5.4)),
         (D(crescent((mx, my + 2.5), 7.4, (mx, my - 2.2), 6.1), 1.0), "pearl", ("pearl", 0.6)),
         sunp(mx, my - 2.6, 3.2, 8, 0.55, "pearl", stk=0.4),
         sunp(sx, sy, 11.5, 12, 0.62, "pearl"), disc(sx, sy, 5.2, "pearl", 32)]
    return {"body": shape, "layers": L}


# ---- 27  Netherlands
@flag("1f1f3-1f1f1", "a softly waving cloth with crimson-red, pearl-white and cobalt-blue horizontal stripes")
def _():
    return hbands(["red", None, "cobalt"])


# ---- 28  New Caledonia (FLNKS flag)
@flag("1f1f3-1f1e8", "a softly waving cloth with cobalt-blue, crimson-red and emerald horizontal stripes and a gold disc bearing a plum-ink totem spire near the hoist")
def _():
    L = hbands(["cobalt", "red", "green"])
    cx, cy = px(0.40), CY
    L += [disc(cx, cy, 19, "gold", 72), ring(cx, cy, 19, "ink", 1.3)]
    L.append(poly([(cx, cy - 16), (cx + 1.8, cy - 10), (cx + 2.3, cy + 9), (cx, cy + 16), (cx - 2.3, cy + 9), (cx - 1.8, cy - 10)], "ink", w=0.7))
    L.append(disc(cx, cy - 4.5, 3.6, "ink", 24))
    L.append(poly([(cx - 5.5, cy + 4), (cx + 5.5, cy + 4), (cx + 5.5, cy + 6), (cx - 5.5, cy + 6)], "ink", w=0.6))
    return L


# ---- 29  Nicaragua
@flag("1f1f3-1f1ee", "a softly waving cloth with cobalt-blue, pearl-white and cobalt-blue horizontal stripes and a small gold-ringed triangle emblem with green volcanoes and a rainbow")
def _():
    L = hbands(["cobalt", None, "cobalt"])
    cx, cy = CX, CY + 0.5
    tp = [(cx, cy - 12.5), (cx + 12, cy + 8.5), (cx - 12, cy + 8.5)]
    L += [ring(cx, cy, 17, "gold", 1.4), (dens(tp, 1.5), "lblue", None)]
    for i, dx in enumerate((-7.5, -2.5, 2.5, 7.5)):
        L.append(poly([(cx + dx - 4.2, cy + 8.5), (cx + dx, cy + 2.6 + (i % 2) * 1.5), (cx + dx + 4.2, cy + 8.5)], "green"))
    for r_, k in ((4.2, "red"), (5.7, "gold")):
        L.append(line(arcpts(cx, cy - 1, r_, 180, 360, 14), k, 1.4))
    L.append((dens(tp, 1.5), None, ("gold", 1.6)))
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
    L = vbands(["green", None, "green"])
    cx = CX
    for top, hw, bot in ((CY - 21, 8.5, CY - 7), (CY - 13, 11.5, CY + 1), (CY - 5, 14, CY + 9)):
        L.append(poly([(cx, top), (cx + hw, bot), (cx - hw, bot)], "green", w=1.0))
    L.append(poly([(cx - 2, CY + 9), (cx + 2, CY + 9), (cx + 2, CY + 16), (cx - 2, CY + 16)], "green"))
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
    L = []
    for k in range(8):
        d = (math.cos(math.radians(45 * k)), math.sin(math.radians(45 * k))); n = (-d[1], d[0])
        t = math.tan(math.radians(6.5)); r0, D_ = 8, 110
        w = [(CX + d[0] * r0 + n[0] * 1.5, CY + d[1] * r0 + n[1] * 1.5), (CX + d[0] * D_ + n[0] * (1.5 + (D_ - r0) * t), CY + d[1] * D_ + n[1] * (1.5 + (D_ - r0) * t)),
             (CX + d[0] * D_ - n[0] * (1.5 + (D_ - r0) * t), CY + d[1] * D_ - n[1] * (1.5 + (D_ - r0) * t)), (CX + d[0] * r0 - n[0] * 1.5, CY + d[1] * r0 - n[1] * 1.5)]
        L.append((clipbox(w, X0 - BX, Y0 - BX, X0 + W + BX, Y0 + H + BX, 4), "gold", None))
    L += [disc(CX, CY, 15.4, "red", 56), disc(CX, CY, 13.4, "gold", 56), ring(CX, CY, 9.2, "red", 1.6, 48)]
    return L


# ---- 36  Northern Mariana Islands
@flag("1f1f2-1f1f5", "a softly waving cobalt cloth with a stone latte pillar topped by a cap and bearing a white star, ringed by a wreath of green leaves and pink plumeria flowers", base="cobalt")
def _():
    cx, cy = CX, CY + 0.5
    L = []
    for i in range(18):
        a = math.radians(20 * i - 90); rr = 21.5
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        if i % 2 == 0:
            L.append((ell(x, y, 3.8, 1.9, math.degrees(a) + 90), "green", ("green", 0.4)))
        else:
            L.append(disc(x, y, 2.5, "pink", 16))
    L.append(poly([(cx - 7, cy - 4.5), (cx + 7, cy - 4.5), (cx + 5.2, cy + 14.5), (cx - 5.2, cy + 14.5)], "stone", w=0.8))
    L.append((ell(cx, cy - 7.4, 11, 5.0, 0), "steel", ("steel", 0.6)))
    L.append(st(cx, cy + 4.8, 4.6, "pearl", stk=0.4))
    return L


# ---- 37  Norway
@flag("1f1f3-1f1f4", "a softly waving crimson-red cloth with a pearl-white Nordic cross edged by a narrower cobalt-blue cross", base="red")
def _():
    cx = px(0.355)
    return cross_layers(cx, CY, 18, "pearl") + cross_layers(cx, CY, 9, "cobalt")


# ---- 38  Oman
@flag("1f1f4-1f1f2", "a softly waving cloth with pearl-white, crimson-red and emerald horizontal stripes, a crimson hoist band and a small pearl-white dagger-and-swords emblem")
def _():
    L = hbands([None, "red", "green"]) + [box(0, 0, 0.25, 1, "red")]
    cx, cy = px(0.125), py(0.2)
    L.append(line([(cx - 11, cy - 8.5), (cx + 11, cy + 2)], "pearl", 1.6))
    L.append(line([(cx + 11, cy - 8.5), (cx - 11, cy + 2)], "pearl", 1.6))
    L.append(line(arcpts(cx, cy - 8.5, 11.5, 48, 132, 14), "pearl", 2.6))
    L.append(ring(cx, cy + 8.6, 2.6, "pearl", 1.5, 24))
    return L


# ---- 39  Pakistan
@flag("1f1f5-1f1f0", "a softly waving emerald cloth with a pearl-white hoist stripe and a pearl-white crescent and star in the field", base="green")
def _():
    cx, cy = px(0.63), CY
    a = math.radians(-33)
    c2 = (cx + 5.8 * math.cos(a), cy + 5.8 * math.sin(a))
    return [box(0, 0, 0.25, 1, "pearl"),
            (D(crescent((cx, cy), 18, c2, 14.8), 1.2), "pearl", ("pearl", 0.6)),
            st(cx + 12.5, cy - 8.5, 7.2, "pearl", rot=57)]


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
@flag("1f1f5-1f1ec", "a softly waving cloth split diagonally into a crimson upper-fly triangle with a gold bird of paradise and a plum-ink lower-hoist triangle with five pearl-white Southern Cross stars", base="ink")
def _():
    A, B = (X0, Y0), (X0 + W, Y0 + H)
    bx, by = px(0.70), py(0.33)
    L = [(strip(A, B, -300, 0, None), "red", None)]
    L += [(ell(bx, by, 7.2, 3.8, -28), "gold", ("gold", 0.5)), disc(bx - 7.2, by - 4.4, 2.9, "gold", 20),
          poly([(bx - 9.4, by - 5.2), (bx - 12.6, by - 3.6), (bx - 9.6, by - 3.0)], "gold", w=0.5),
          poly([(bx - 3, by - 2), (bx + 4, by - 11), (bx + 8, by - 2)], "gold", w=0.7),
          line(cr([(bx + 5, by + 1), (bx + 11, by + 6), (bx + 14, by + 12)], 8), "gold", 2.0),
          line(cr([(bx + 3, by + 2), (bx + 6, by + 9), (bx + 6.5, by + 16)], 8), "gold", 2.0)]
    for fxs, fys, R in [(0.27, 0.58, 5.4), (0.27, 0.92, 5.4), (0.13, 0.76, 5.0), (0.40, 0.74, 5.0), (0.33, 0.84, 2.8)]:
        L.append(st(px(fxs), py(fys), R, "pearl"))
    return L


# ---- 43  Paraguay
@flag("1f1f5-1f1fe", "a softly waving cloth with crimson-red, pearl-white and cobalt-blue horizontal stripes and a small gold star in an emerald ring on the white band")
def _():
    return hbands(["red", None, "cobalt"]) + [ring(CX, CY, 9.2, "green", 2.2, 48), st(CX, CY + 0.4, 6.2, "gold")]


# ---- 44  Peru
@flag("1f1f5-1f1ea", "a softly waving cloth with crimson-red, pearl-white and crimson-red vertical bands and a green-edged shield with a sky quarter, a pearl quarter and a red base on the white band")
def _():
    L = vbands(["red", None, "red"])
    cx, cy = CX, CY
    sp = shield_pts(cx, cy, 19, 23)
    L += [(clipbox(sp, x1=cx, y1=cy - 1.5), "lblue", None), (clipbox(sp, x0=cx, y1=cy - 1.5), "pearl", None), (clipbox(sp, y0=cy - 1.5), "red", None)]
    L += [(ell(cx - 4.6, cy - 6.4, 3.0, 1.8, -20), "amber", ("amber", 0.4)),
          disc(cx + 4.8, cy - 8.6, 3.0, "green", 20), line([(cx + 4.8, cy - 6), (cx + 4.8, cy - 2.4)], "amber", 1.2),
          line(cr([(cx - 5, cy + 7), (cx, cy + 2.4), (cx + 5, cy + 4.5)], 6), "gold", 2.2)]
    L.append((sp, None, ("green", 1.9)))
    return L


# ---- 45  Philippines
@flag("1f1f5-1f1ed", "a softly waving cloth with a cobalt-blue upper half and a crimson-red lower half, a pearl-white hoist triangle holding an eight-ray gold sun and three gold stars")
def _():
    ax = px(0.47)
    L = hbands(["cobalt", "red"], ov=0) + [(hoist_tri(ax), "pearl", None)]
    sx = X0 + (ax - X0) / 3 + 1
    L += [sunp(sx, CY, 11.5, 8, 0.50, "gold"), disc(sx, CY, 5.2, "gold", 32),
          st(X0 + 8.5, Y0 + 11, 4.8, "gold"), st(X0 + 8.5, Y0 + H - 11, 4.8, "gold"), st(ax - 14, CY, 4.6, "gold", rot=90)]
    return L


# ---- 46  Pitcairn Islands
@flag("1f1f5-1f1f3", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged green, gold and wave-blue shield in the fly", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 21, 26)
    wave = [(cx - 13 + i * 3.25, cy + 3.5 + 1.6 * math.sin(i * 1.7)) for i in range(9)]
    return ensign((clipbox(sp, y1=cy - 2), "green", None), (clipbox(sp, y0=cy - 2), "lblue", None),
                  (clipbox(rect(cx - 12, cy - 3.2, cx + 12, cy - 0.4, 2), cx - 10.5, cy - 4, cx + 10.5, cy), "gold", None),
                  (ell(cx, cy - 9, 3.0, 2.3, 0), "gold", ("gold", 0.4)),
                  line(wave, "pearl", 1.5), line([(w[0], w[1] + 5) for w in wave], "pearl", 1.5),
                  (sp, None, ("pearl", 1.6)))


# ---- 47  Poland
@flag("1f1f5-1f1f1", "a softly waving cloth with a pearl-white upper half and a crimson-red lower half")
def _():
    return hbands([None, "red"])


# ---- 48  Portugal
@flag("1f1f5-1f1f9", "a softly waving cloth with an emerald hoist band and a crimson-red field, with a gold armillary ring and a red-and-white shield with five blue marks at the join", base="red")
def _():
    cx, cy = px(0.40), CY
    L = [box(0, 0, 0.40, 1, "green"), ring(cx, cy, 16.5, "gold", 2.6, 72), (ell(cx, cy, 16.5, 6.5, 0), None, ("gold", 1.6))]
    sp = shield_pts(cx, cy - 0.5, 16.5, 20); ip = shield_pts(cx, cy - 0.5, 10.5, 12.8)
    L += [(sp, "wine", ("gold", 1.3)), (ip, "pearl", None)]
    for dx, dy in [(0, 0), (0, -4.2), (0, 3.3), (-3.3, 0), (3.3, 0)]:
        L.append(disc(cx + dx, cy - 0.5 + dy, 1.5, "cobalt", 12))
    return L


# ---- 49  Puerto Rico
@flag("1f1f5-1f1f7", "a softly waving cloth with three crimson-red and two pearl-white horizontal stripes and a cobalt hoist triangle holding a pearl-white star")
def _():
    ax = px(0.40)
    return hbands(["red", None, "red", None, "red"]) + [(hoist_tri(ax), "navy", None), st(X0 + (ax - X0) / 3 + 0.5, CY + 0.6, 10.5, "pearl", stk=0.8)]


# ---- 50  Qatar
@flag("1f1f6-1f1e6", "a softly waving maroon cloth with a pearl-white hoist band whose edge has nine serrated points", base="wine")
def _():
    bx, tx = px(0.27), px(0.355)
    pts = [(X0 - BX, Y0 - BX), (bx, Y0 - BX), (bx, Y0)]
    for i in range(9):
        pts += [(tx, Y0 + H * (i + 0.5) / 9), (bx, Y0 + H * (i + 1) / 9)]
    pts += [(bx, Y0 + H + BX), (X0 - BX, Y0 + H + BX)]
    return [(dens(pts, 3), "pearl", None)]


# ---- 51  Romania
@flag("1f1f7-1f1f4", "a softly waving cloth with cobalt-blue, sunny gold and crimson-red vertical stripes")
def _():
    return vbands(["cobalt", "gold", "red"])


# ---- 52  Rwanda
@flag("1f1f7-1f1fc", "a softly waving cloth with a wide light sky-blue band, a sunny gold stripe and an emerald stripe, and a gold sun with rays in the upper fly corner")
def _():
    return hbands(["lblue", "gold", "green"], [2, 1, 1]) + [sunp(px(0.81), py(0.245), 11.5, 12, 0.55, "gold"), disc(px(0.81), py(0.245), 5.2, "gold", 32)]


# ---- 53  Réunion (current official flag: French tricolor)
@flag("1f1f7-1f1ea", "a softly waving vertical tricolor of cobalt-blue, pearl-white and crimson-red")
def _():
    return FRENCH()


# ---- 54  Samoa
@flag("1f1fc-1f1f8", "a softly waving crimson-red cloth with a cobalt canton holding five pearl-white Southern Cross stars", base="red")
def _():
    L = [box(0, 0, 0.5, 0.5, "navy")]
    for fxs, fys, R in [(0.26, 0.10, 4.8), (0.115, 0.215, 4.4), (0.395, 0.17, 4.4), (0.26, 0.405, 4.8), (0.34, 0.30, 2.6)]:
        L.append(st(px(fxs), py(fys), R, "pearl"))
    return L


# ---- 55  San Marino
@flag("1f1f8-1f1f2", "a softly waving cloth with a pearl-white upper half and a light sky-blue lower half and a small coat of arms: gold crown, cobalt shield with three white towers, green wreath")
def _():
    L = hbands([None, "lblue"])
    cx, cy = CX, CY + 2.5
    for a0, a1 in ((100, 265), (-85, 80)):
        L.append(line(arcpts(cx, cy - 1, 11.5, a0, a1, 14), "green", 2.2))
    sp = shield_pts(cx, cy - 0.5, 14, 18)
    L += [(sp, "navy", ("gold", 1.3))]
    for dx in (-4.2, 0, 4.2):
        L.append(poly([(cx + dx - 1.7, cy + 3.5), (cx + dx - 1.7, cy - 2.6), (cx + dx - 0.6, cy - 2.6), (cx + dx - 0.6, cy - 3.6), (cx + dx + 0.6, cy - 3.6), (cx + dx + 0.6, cy - 2.6), (cx + dx + 1.7, cy - 2.6), (cx + dx + 1.7, cy + 3.5)], "pearl", w=0.3))
    L.append(poly([(cx - 5, cy - 9.6), (cx - 5, cy - 14.2), (cx - 2.6, cy - 11.4), (cx, cy - 15.2), (cx + 2.6, cy - 11.4), (cx + 5, cy - 14.2), (cx + 5, cy - 9.6)], "gold", w=0.8))
    return L


# ---- 56  Sark
@flag("1f1e8-1f1f6", "a softly waving pearl-white cloth with a crimson St George's cross and a red upper-hoist canton carrying two gold lions")
def _():
    cx, cy, t = CX, CY, 12
    L = cross_layers(cx, cy, t, "red")
    L.append((rect(X0 - BX, Y0 - BX, cx + 1, cy + 1, 4), "red", None))
    mx = (X0 + cx) / 2
    L += lion_walk(mx, Y0 + 10.5, 0.90, "gold") + lion_walk(mx, Y0 + 26.5, 0.90, "gold")
    return L


# ---- 57  Saudi Arabia
@flag("1f1f8-1f1e6", "a softly waving emerald cloth with a pearl-white flowing script line above a white sword pointing to the hoist", base="green")
def _():
    cx, cy = CX, CY
    ys = [(-0.2), (-5.2), (0.6), (-6.4), (-0.4), (-5.0), (0.8), (-5.8), (-0.2), (-4.6), (0.4), (-5.4)]
    sc = cr([(cx - 25 + i * 4.6, cy - 10 + y) for i, y in enumerate(ys)], 6)
    L = [line(sc, "pearl", 2.1)]
    L.append(poly([(cx - 28, cy + 11), (cx - 20, cy + 9), (cx + 14, cy + 9), (cx + 14, cy + 13), (cx - 20, cy + 13)], "pearl", w=0.5))
    L.append(poly([(cx + 14, cy + 5.6), (cx + 17, cy + 5.6), (cx + 17, cy + 16.4), (cx + 14, cy + 16.4)], "pearl", w=0.5))
    L.append(poly([(cx + 17, cy + 9.8), (cx + 25, cy + 9.8), (cx + 25, cy + 12.2), (cx + 17, cy + 12.2)], "pearl", w=0.5))
    L.append(disc(cx + 26, cy + 11, 2.6, "pearl", 20))
    return L


# ---- 58  Senegal
@flag("1f1f8-1f1f3", "a softly waving cloth with emerald, sunny gold and crimson-red vertical stripes and an emerald star on the gold band")
def _():
    return vbands(["green", "gold", "red"]) + [st(CX, CY + 0.6, 14, "green", stk=0.8)]


# ---- 59  Serbia
@flag("1f1f7-1f1f8", "a softly waving cloth with crimson-red, cobalt-blue and pearl-white horizontal stripes and a coat of arms with a white double-headed eagle, red shield and gold crown toward the hoist")
def _():
    L = hbands(["red", "cobalt", None])
    cx, cy = px(0.31), py(0.40)
    L += eagle(cx, cy + 1, 19, "pearl", double=True, stk=0.8)
    sp = shield_pts(cx, cy + 2, 14, 17)
    L += [(sp, "red", ("gold", 1.2)),
          (rect(cx - 1.0, cy - 4.4, cx + 1.0, cy + 9.4, 1.5), "pearl", None), (rect(cx - 4.8, cy + 0.8, cx + 4.8, cy + 2.8, 1.5), "pearl", None)]
    L.append(poly([(cx - 5, cy - 12), (cx - 5, cy - 17), (cx - 2.5, cy - 14.4), (cx, cy - 18), (cx + 2.5, cy - 14.4), (cx + 5, cy - 17), (cx + 5, cy - 12)], "gold", w=0.8))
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
    cx, cy = px(0.155), py(0.25)
    L = [box(0, 0, 1, 0.5, "red"), (D(crescent((cx, cy), 11.8, (cx + 4.4, cy), 9.8), 1.2), "pearl", ("pearl", 0.6))]
    sx = cx + 22.5
    for k in range(5):
        a = math.radians(72 * k)
        L.append(st(sx + 8.2 * math.sin(a), cy - 8.2 * math.cos(a), 3.4, "pearl", rot=72 * k, stk=0.4))
    return L


# ---- 63  Sint Maarten
@flag("1f1f8-1f1fd", "a softly waving cloth with a crimson-red upper half and a cobalt-blue lower half, a pearl-white hoist triangle bearing a small sky-and-orange shield")
def _():
    ax = px(0.46)
    L = hbands(["red", "cobalt"], ov=0) + [(hoist_tri(ax), "pearl", None)]
    cx, cy = X0 + (ax - X0) / 3 + 1, CY
    sp = shield_pts(cx, cy, 16, 20)
    L += [(clipbox(sp, y1=cy), "lblue", None), (clipbox(sp, y0=cy), "orange", None), disc(cx + 3, cy - 5, 2.8, "gold", 20),
          (rect(cx - 4.4, cy + 2, cx + 4.4, cy + 6.8, 1.5), "pearl", None), (sp, None, ("navy", 1.4))]
    return L


# ---- 64  Slovakia
@flag("1f1f8-1f1f0", "a softly waving cloth with pearl-white, cobalt-blue and crimson-red horizontal stripes and a red shield with a white double cross over blue hills toward the hoist")
def _():
    L = hbands([None, "cobalt", "red"])
    cx, cy = px(0.32), CY
    sp = shield_pts(cx, cy, 26, 34)
    L += [(sp, "red", ("pearl", 2.0))]
    hills = dens([(cx - 11, cy + 10), (cx - 8.4, cy + 4.6), (cx - 5, cy + 7.6), (cx, cy + 2.4), (cx + 5, cy + 7.6), (cx + 8.4, cy + 4.6), (cx + 11, cy + 10), (cx + 6, cy + 14), (cx - 6, cy + 14)], 1.5)
    L += [(clipbox(hills, cx - 11.5, -1e4, cx + 11.5, 1e4), "cobalt", None),
          line([(cx, cy - 12), (cx, cy + 5)], "pearl", 2.4), line([(cx - 5.4, cy - 7.2), (cx + 5.4, cy - 7.2)], "pearl", 2.2),
          line([(cx - 3.6, cy - 2.4), (cx + 3.6, cy - 2.4)], "pearl", 2.2)]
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
          line([(cx - 6.4 + i * 3.2, cy + 8 + 1.1 * math.sin(i * 2.2)) for i in range(5)], "pearl", 1.5),
          line([(cx - 4.8 + i * 3.2, cy + 11.6 + 1.1 * math.sin(i * 2.2)) for i in range(4)], "pearl", 1.5),
          st(cx - 4.6, cy - 10, 2.7, "gold", stk=0.4), st(cx + 4.6, cy - 10, 2.7, "gold", stk=0.4), st(cx, cy - 6.4, 2.7, "gold", stk=0.4)]
    return L


# ---- 66  Solomon Islands
@flag("1f1f8-1f1e7", "a softly waving cloth with a cobalt upper-hoist triangle holding five pearl-white stars, an emerald lower-fly triangle and a thin gold diagonal band", base="green")
def _():
    A, B = (X0, Y0 + H), (X0 + W, Y0)
    L = [(strip(A, B, -300, -2, None), "cobalt", None), (strip(A, B, -4.2, 4.2, None), "gold", None)]
    for fxs, fys, R in [(0.12, 0.14, 4.9), (0.33, 0.14, 4.9), (0.12, 0.48, 4.9), (0.31, 0.50, 4.9), (0.215, 0.31, 4.9)]:
        L.append(st(px(fxs), py(fys), R, "pearl"))
    return L


# ---- 67  Somalia
@flag("1f1f8-1f1f4", "a softly waving light sky-blue cloth with a large pearl-white five-pointed star at the center", base="lblue")
def _():
    return [st(CX, CY + 1.5, 22, "pearl", stk=0.9)]


# ---- 68  South Africa
@flag("1f1ff-1f1e6", "a softly waving cloth with a crimson-red upper half, a deep blue lower half, a pearl-edged emerald Y-shape, and a plum-ink hoist triangle fringed in gold")
def _():
    Jx = px(0.43); hwp, hwg, bd = 12.2, 7.4, 4.8
    return ([box(0, 0, 1, 0.5, "red"), box(0, 0.5 - 0.8 / H, 1, 1, "navy"),
             (hoist_tri_inset(Jx, hwp - 2.5), "gold", None), (hoist_tri_inset(Jx, hwp + bd - 2.5), "ink", None)]
            + ybands(Jx, hwp, "pearl") + ybands(Jx, hwg, "green"))


# ---- 69  South Georgia & South Sandwich Islands
@flag("1f1ec-1f1f8", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged shield with a gold lion over a red field and blue waves in the fly", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 22, 27)
    wave = [(cx - 12 + i * 3.0, cy + 7 + 1.5 * math.sin(i * 1.7)) for i in range(9)]
    return ensign((clipbox(sp, y1=cy + 1), "red", None), (clipbox(sp, y0=cy + 1), "cobalt", None),
                  *lion_walk(cx + 0.5, cy - 5, 0.95, "gold"),
                  line(wave, "pearl", 1.5), line([(w[0], w[1] + 4.4) for w in wave], "pearl", 1.5),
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
@flag("1f1ea-1f1f8", "a softly waving cloth with crimson-red, double-width sunny gold and crimson-red horizontal stripes and a small crowned quartered shield between pillars toward the hoist")
def _():
    L = hbands(["red", "gold", "red"], [1, 2, 1])
    cx, cy = px(0.31), CY
    sp = shield_pts(cx, cy + 1.8, 18, 21)
    for sg in (-1, 1):
        L.append((rect(cx + sg * 13.4 - 1.9, cy - 10, cx + sg * 13.4 + 1.9, cy + 13, 1.5), "pearl", ("wine", 1.0)))
        L.append((rect(cx + sg * 13.4 - 2.9, cy - 12.4, cx + sg * 13.4 + 2.9, cy - 10, 1.5), "red", ("wine", 0.7)))
    L += [(clipbox(sp, x1=cx, y1=cy + 1.8), "red", None), (clipbox(sp, x0=cx, y1=cy + 1.8), "pearl", None),
          (clipbox(sp, x1=cx, y0=cy + 1.8), "gold", None), (clipbox(sp, x0=cx, y0=cy + 1.8), "red", None),
          line([(cx - 5.6, cy + 5), (cx - 5.6, cy + 11.5)], "red", 1.4), line([(cx - 2, cy + 5), (cx - 2, cy + 11.5)], "red", 1.4),
          disc(cx, cy + 1.8, 3.0, "cobalt", 16), (sp, None, ("wine", 1.4))]
    L.append(poly([(cx - 6.2, cy - 8), (cx - 6.6, cy - 14.6), (cx - 3.3, cy - 11.6), (cx, cy - 16), (cx + 3.3, cy - 11.6), (cx + 6.6, cy - 14.6), (cx + 6.2, cy - 8)], "amber", "wine", w=0.9))
    return L


# ---- 73  Sri Lanka
@flag("1f1f1-1f1f0", "a softly waving gold-bordered cloth with emerald and orange hoist stripes beside a maroon panel holding a gold sword-bearing lion and four gold corner leaves", base="gold")
def _():
    b = 4.2
    y0, y1 = Y0 + b, Y0 + H - b
    L = [(rect(X0 + b, y0, X0 + b + 11.5, y1, 3), "green", None),
         (rect(X0 + b + 11.2, y0, X0 + b + 23.0, y1, 3), "orange", None)]
    x0, x1 = X0 + b + 23.0 + b, X0 + W - b
    L.append((rect(x0, y0, x1, y1, 3), "wine", None))
    cx, cy = (x0 + x1) / 2 + 3.5, CY + 1
    L += lion_stand(cx, cy, 1.0, "gold")
    L += [line([(cx - 18.5, cy - 16), (cx - 18.5, cy + 1)], "gold", 1.9), line([(cx - 22, cy - 8), (cx - 15, cy - 8)], "gold", 1.9)]
    for lx, ly in [(x0 + 6.5, y0 + 6.5), (x1 - 6.5, y0 + 6.5), (x0 + 6.5, y1 - 6.5), (x1 - 6.5, y1 - 6.5)]:
        L.append((ell(lx, ly, 3.1, 1.7, 45 if (lx > cx) == (ly > cy) else -45), "gold", ("gold", 0.4)))
    return L


# ---- 74  St. Barthelemy
@flag("1f1e7-1f1f1", "a softly waving pearl-white cloth with a small crowned coat of arms: cobalt chief with gold lilies, red middle with a white cross, and a white base with blue waves")
def _():
    cx, cy = CX, CY + 3
    sp = shield_pts(cx, cy, 25, 32)
    L = [(clipbox(sp, y1=cy - 5), "navy", None), (clipbox(sp, y0=cy - 5, y1=cy + 3), "red", None), (clipbox(sp, y0=cy + 3), "pearl", None)]
    for dx in (-5.6, 0, 5.6):
        L.append(poly([(cx + dx, cy - 12.6), (cx + dx + 2.1, cy - 9.8), (cx + dx, cy - 7), (cx + dx - 2.1, cy - 9.8)], "gold", w=0.5))
    L += [line([(cx, cy - 3.4), (cx, cy + 1.8)], "pearl", 1.8), line([(cx - 2.8, cy - 0.8), (cx + 2.8, cy - 0.8)], "pearl", 1.8),
          line([(cx - 8 + i * 3.2, cy + 7 + 1.2 * math.sin(i * 2.2)) for i in range(6)], "navy", 1.5),
          line([(cx - 5.6 + i * 3.2, cy + 11 + 1.2 * math.sin(i * 2.2)) for i in range(4)], "navy", 1.5),
          (sp, None, ("navy", 1.5))]
    L.append(poly([(cx - 6, cy - 15.4), (cx - 6.4, cy - 21), (cx - 3.2, cy - 18.2), (cx, cy - 22.4), (cx + 3.2, cy - 18.2), (cx + 6.4, cy - 21), (cx + 6, cy - 15.4)], "gold", "amber", w=0.8))
    return L


# ---- 75  St. Helena, Ascension & Tristan da Cunha
@flag("1f1f8-1f1ed", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged shield showing a sky with a white sail over an amber rocky coast and a green tuft in the fly", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 22, 27)
    hill = dens([(cx - 14, cy + 14), (cx - 14, cy + 3), (cx - 7, cy - 1), (cx + 1, cy + 2), (cx + 8, cy + 8), (cx + 14, cy + 9), (cx + 14, cy + 14)], 1.5)
    return ensign((sp, "lblue", None), (clipbox(hill, cx - 12, -1e4, cx + 12, 1e4), "amber", None),
                  (ell(cx - 5.4, cy - 0.8, 3.4, 1.5, -10), "green", None),
                  poly([(cx + 3, cy - 10.6), (cx + 3, cy - 2.4), (cx + 9, cy - 2.4)], "pearl", w=0.5),
                  line([(cx + 1, cy - 1.6), (cx + 11, cy - 1.6)], "pearl", 1.6),
                  (sp, None, ("pearl", 1.6)))


# ---- 76  St. Kitts & Nevis
@flag("1f1f0-1f1f3", "a softly waving cloth with an emerald upper-hoist triangle, a crimson lower-fly triangle and a plum-ink diagonal band edged in gold bearing two pearl-white stars", base="red")
def _():
    A, B = (X0, Y0 + H), (X0 + W, Y0)
    L = [(strip(A, B, -300, -3, None), "green", None), (strip(A, B, -12.6, 12.6, None), "gold", None), (strip(A, B, -9.4, 9.4, None), "ink", None)]
    for t in (0.36, 0.64):
        L.append(st(A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t, 7.0, "pearl", rot=58, stk=0.6))
    return L


# ---- 77  St. Lucia
@flag("1f1f1-1f1e8", "a softly waving light sky-blue cloth with a pearl-edged plum-ink triangle holding a smaller gold triangle at the center", base="lblue")
def _():
    yb = Y0 + H - 6
    tr = lambda ap_y, hw, base_y: dens([(CX, ap_y), (CX + hw, base_y), (CX - hw, base_y)], 2)
    return [(tr(Y0 + 4.5, 24.5, yb), "pearl", None), (tr(Y0 + 11, 19.5, yb - 3.4), "ink", None), (tr(Y0 + 27, 15.5, yb - 3.4), "gold", None)]


# ---- 78  St. Martin (current official flag: French tricolor)
@flag("1f1f2-1f1eb", "a softly waving vertical tricolor of cobalt-blue, pearl-white and crimson-red")
def _():
    return FRENCH()


# ---- 79  St. Pierre & Miquelon
@flag("1f1f5-1f1f2", "a softly waving cobalt-blue cloth with a hoist column of Basque, Breton ermine and Norman red-and-gold regional panels beside a gold three-masted sailing ship riding pearl-white waves", base="navy")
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
    for ly in (y2 + 6.8, y2 + 16.8):
        L += lion_walk(mx + 0.5, ly, 0.62, "gold")
    # Fly field: golden three-masted sailing ship riding pearl-white waves
    cx, cy = px(0.66), CY - 3
    L.append(poly([(cx - 21, cy + 8), (cx + 21, cy + 8), (cx + 14.5, cy + 15.5), (cx - 14.5, cy + 15.5)], "gold", w=1.0))
    for mx_, top in ((cx - 10.5, cy - 8), (cx, cy - 15.5), (cx + 10.5, cy - 8)):
        L.append(line([(mx_, cy + 8), (mx_, top - 1)], "gold", 1.5))
        L.append(poly([(mx_ - 6.0, cy + 3), (mx_ + 6.0, cy + 3), (mx_ + 4.4, top + 2), (mx_ - 4.4, top + 2)], "gold", w=0.9))
    for yy in (19.5, 24.5):
        L.append(line([(cx - 21 + i * 4.7, cy + yy + 1.4 * math.sin(i * 1.5 + yy)) for i in range(10)], "pearl", 1.7))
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
    return hbands(["green", None, "red", None, "green"], [20, 10, 40, 10, 20]) + [st(CX, CY + 0.5, 17, "gold", stk=0.8)]


def nordic_cross_norway():
    cx = px(0.355)
    return cross_layers(cx, CY, 18, "pearl") + cross_layers(cx, CY, 9, "cobalt")


# ---- 83  Svalbard & Jan Mayen (uses the Norwegian flag)
@flag("1f1f8-1f1ef", "a softly waving crimson-red cloth with a pearl-white Nordic cross edged by a narrower cobalt-blue cross", base="red")
def _():
    return nordic_cross_norway()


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
    return hbands(["green", "gold", "green"], [3, 4, 3]) + [(hoist_tri(px(0.36)), "red", None), st(px(0.55), CY, 9.2, "ink", stk=0.7), st(px(0.76), CY, 9.2, "ink", stk=0.7)]


# ---- 88  Tajikistan
@flag("1f1f9-1f1ef", "a softly waving cloth with crimson-red, wide pearl-white and emerald horizontal stripes and a gold crown under an arc of seven gold stars at the center")
def _():
    L = hbands(["red", None, "green"], [2, 3, 2])
    cx, cy = CX, CY + 3
    L.append(poly([(cx - 10, cy + 8), (cx - 10, cy - 2), (cx - 5, cy + 2.6), (cx, cy - 5.4), (cx + 5, cy + 2.6), (cx + 10, cy - 2), (cx + 10, cy + 8)], "gold", w=1.0))
    for i in range(7):
        a = math.radians(-155 + 130 * i / 6)
        L.append(st(cx + 17.5 * math.cos(a), cy + 3 + 17.5 * math.sin(a), 2.9, "gold", rot=(i - 3) * 20, stk=0.4))
    return L


# ---- 89  Tanzania
@flag("1f1f9-1f1ff", "a softly waving cloth with an emerald upper-hoist triangle, a light sky-blue lower-fly triangle and a plum-ink diagonal band edged in gold", base="lblue")
def _():
    A, B = (X0, Y0 + H), (X0 + W, Y0)
    return [(strip(A, B, -300, -3, None), "green", None), (strip(A, B, -12, 12, None), "gold", None), (strip(A, B, -8.6, 8.6, None), "ink", None)]


# ---- 90  Thailand
@flag("1f1f9-1f1ed", "a softly waving cloth with crimson-red, pearl-white, double-width indigo-blue, pearl-white and crimson-red horizontal stripes")
def _():
    return hbands(["red", None, "navy", None, "red"], [1, 1, 2, 1, 1])


# ---- 91  Timor-Leste
@flag("1f1f9-1f1f1", "a softly waving crimson-red cloth with a gold hoist triangle holding a smaller plum-ink triangle with a tilted pearl-white star", base="red")
def _():
    return [(hoist_tri(px(0.45)), "gold", None), (hoist_tri(px(0.31)), "ink", None), st(X0 + 12, CY, 8.8, "pearl", rot=-30)]


# ---- 92  Togo
@flag("1f1f9-1f1ec", "a softly waving cloth with five emerald and sunny gold horizontal stripes and a crimson canton holding a pearl-white star")
def _():
    L = hbands(["green", "gold", "green", "gold", "green"])
    s_ = H * 0.6
    L += [(rect(0, 0, X0 + s_, Y0 + s_, 4), "red", None), st(X0 + s_ / 2, Y0 + s_ / 2, 12.5, "pearl", stk=0.8)]
    return L


# ---- 93  Tokelau
@flag("1f1f9-1f1f0", "a softly waving indigo-blue cloth with four pearl-white Southern Cross stars at the hoist and a sweeping gold sailing canoe across the center and fly", base="navy")
def _():
    L = []
    # Four white Southern Cross stars on the hoist (left)
    for fxs, fys, R in [(0.20, 0.18, 4.6), (0.105, 0.42, 4.1), (0.295, 0.38, 4.6), (0.20, 0.66, 5.4)]:
        L.append(st(px(fxs), py(fys), R, "pearl"))
    # Sweeping golden vaka (sailing canoe) across the center and fly (right)
    hull = [(px(0.24), py(0.79)), (px(0.35), py(0.86)), (px(0.83), py(0.86)), (px(0.92), py(0.76)),
            (px(0.85), py(0.80)), (px(0.32), py(0.80))]
    L.append(poly(hull, "gold", w=0.8))
    # Curved triangular sail sweeping from hoist-center up to the upper fly
    lead = cr([(px(0.35), py(0.74)), (px(0.49), py(0.46)), (px(0.66), py(0.26)), (px(0.84), py(0.14))], 8)
    trail = cr([(px(0.84), py(0.14)), (px(0.78), py(0.43)), (px(0.81), py(0.74))], 8)[1:]
    sail = lead + trail
    L.append((dens(sail, 1.5), "gold", ("gold", 0.9)))
    return L


# ---- 94  Tonga
@flag("1f1f9-1f1f4", "a softly waving crimson-red cloth with a pearl-white upper-hoist canton bearing a bold crimson cross", base="red")
def _():
    x1, y1 = px(0.42), py(0.56)
    return [(rect(0, 0, x1, y1, 4), "pearl", None), (crosspoly((X0 + x1) / 2, (Y0 + y1) / 2, 12.8, 7.8), "red", None)]


# ---- 95  Trinidad & Tobago
@flag("1f1f9-1f1f9", "a softly waving crimson-red cloth with a plum-ink diagonal band edged in pearl white running from the upper hoist to the lower fly", base="red")
def _():
    A, B = (X0, Y0), (X0 + W, Y0 + H)
    return [(strip(A, B, -12.2, 12.2, None), "pearl", None), (strip(A, B, -8.6, 8.6, None), "ink", None)]


# ---- 96  Tristan da Cunha
@flag("1f1f9-1f1e6", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged shield with a gold ship under a sky and blue waves on white in the fly", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 22, 27)
    wave = [(cx - 12 + i * 3.0, cy + 8 + 1.4 * math.sin(i * 1.7)) for i in range(9)]
    return ensign((clipbox(sp, y1=cy + 1.5), "lblue", None), (clipbox(sp, y0=cy + 1.5), "pearl", None),
                  poly([(cx - 8, cy - 1), (cx + 8, cy - 1), (cx + 5, cy + 2.6), (cx - 5, cy + 2.6)], "gold", w=0.7),
                  line([(cx, cy - 1), (cx, cy - 11)], "gold", 1.3), poly([(cx + 0.5, cy - 11), (cx + 0.5, cy - 2.4), (cx + 7, cy - 2.4)], "gold", w=0.7),
                  poly([(cx - 0.5, cy - 9), (cx - 0.5, cy - 2.4), (cx - 5.6, cy - 2.4)], "gold", w=0.7),
                  line(wave, "navy", 1.5), line([(w[0], w[1] + 4.2) for w in wave], "navy", 1.5),
                  (sp, None, ("pearl", 1.6)))


# ---- 97  Tunisia
@flag("1f1f9-1f1f3", "a softly waving crimson-red cloth with a pearl-white disc holding a red crescent and a red five-pointed star", base="red")
def _():
    return [disc(CX, CY, 21.5, "pearl", 72),
            (D(crescent((CX - 1.2, CY), 14.2, (CX + 3.0, CY), 11.8), 1.2), "red", ("red", 0.6)),
            st(CX + 3.6, CY, 7.8, "red", rot=-18, stk=0.6)]


# ---- 98  Turks & Caicos Islands
@flag("1f1f9-1f1e8", "a softly waving cobalt-blue ensign with a Union Flag canton and a pearl-edged gold shield bearing a pink conch, a red lobster and a green cactus in the fly", base="navy")
def _():
    cx, cy = px(0.75), py(0.55)
    sp = shield_pts(cx, cy, 24, 29)
    return ensign((sp, "gold", None),
                  (ell(cx - 5.6, cy - 6.4, 4.8, 3.1, -35), "pink", ("pink", 0.5)), disc(cx - 8.4, cy - 4.6, 1.5, "orange", 12),
                  (ell(cx + 5.6, cy - 6.2, 4.4, 2.6, 25), "red", ("red", 0.5)),
                  poly([(cx + 8.6, cy - 4.4), (cx + 12, cy - 2.8), (cx + 8.2, cy - 2)], "red", w=0.5),
                  line([(cx, cy + 3), (cx, cy + 12)], "green", 2.6), line([(cx - 4.4, cy + 6), (cx - 4.4, cy + 9.4)], "green", 2.1),
                  line([(cx - 4.4, cy + 7.6), (cx, cy + 7.6)], "green", 2.1), line([(cx + 4.4, cy + 4.8), (cx + 4.4, cy + 8)], "green", 2.1),
                  line([(cx + 4.4, cy + 6.4), (cx, cy + 6.4)], "green", 2.1),
                  (sp, None, ("pearl", 1.6)))


# ---- 99  Tuvalu
@flag("1f1f9-1f1fb", "a softly waving light sky-blue cloth with a Union Flag canton and nine gold stars arranged like the islands in the fly", base="lblue")
def _():
    L = ujack(X0, Y0, W / 2, H / 2)
    for fxs, fys in [(0.58, 0.88), (0.67, 0.78), (0.60, 0.64), (0.73, 0.71), (0.80, 0.52), (0.88, 0.63), (0.85, 0.32), (0.94, 0.47), (0.93, 0.15)]:
        L.append(st(px(fxs), py(fys), 4.2, "gold", stk=0.5))
    return L


# ---- 100  Turkiye
@flag("1f1f9-1f1f7", "a softly waving crimson-red cloth with a pearl-white crescent and star", base="red")
def _():
    cx = px(0.355)
    return [(D(crescent((cx, CY), 19, (cx + 5.4, CY), 15.2), 1.2), "pearl", ("pearl", 0.6)), st(cx + 24.5, CY, 9.6, "pearl", rot=-90, stk=0.6)]


def us_flag_layers():
    sh = H / 13; L = []
    for i in range(0, 13, 2):
        L.append((rect(0, Y0 + i * sh - (BX if i == 0 else 0), 140, Y0 + (i + 1) * sh + (BX if i == 12 else 0), 5), "red", None))
    cw, ch = 0.4 * W, 7 * sh
    L.append((rect(0, 0, X0 + cw, Y0 + ch, 4), "navy", None))
    for r in range(5):
        n = 3 if r % 2 == 0 else 2
        for c in range(n):
            x = X0 + cw * (0.2 + 0.3 * c + (0 if n == 3 else 0.15)); y = Y0 + ch * (0.14 + 0.18 * r)
            L.append(st(x, y, 3.6, "pearl"))
    return L


# ---- 101  U.S. Outlying Islands (uses the United States flag)
@flag("1f1fa-1f1f2", "a softly waving cloth with seven crimson-red stripes on pearl white and a cobalt canton holding thirteen rounded white stars")
def _():
    return us_flag_layers()


# ---- 102  U.S. Virgin Islands
@flag("1f1fb-1f1ee", "a softly waving pearl-white cloth with a gold eagle bearing a striped shield, a green branch and blue arrows, between a cobalt V and I")
def _():
    cx, cy = CX, CY - 1
    L = [line([(px(0.145) - 6, cy - 10), (px(0.145), cy + 9), (px(0.145) + 6, cy - 10)], "navy", 3.4),
         (rect(px(0.855) - 1.8, cy - 10, px(0.855) + 1.8, cy + 9, 1.5), "navy", None)]
    L += eagle(cx, cy - 1, 18.5, "gold", stk=0.9, skey="amber")
    sp = shield_pts(cx, cy + 2.6, 15, 18)
    L += [(sp, "pearl", None), (clipbox(sp, y1=cy - 2.4), "navy", None)]
    for dx in (-3.8, 0, 3.8):
        L.append((clipbox(sp, cx + dx - 1.1, cy - 2.4, cx + dx + 1.1, 1e4), "red", None))
    L.append((sp, None, ("amber", 1.1)))
    L += [line(cr([(cx - 15, cy + 12), (cx - 9, cy + 9.5), (cx - 4, cy + 13)]), "green", 2.0),
          line([(cx + 5, cy + 13), (cx + 16, cy + 8.5)], "cobalt", 1.6), line([(cx + 5, cy + 11), (cx + 16, cy + 6.5)], "cobalt", 1.6)]
    return L


# ---- 103  Uganda
@flag("1f1fa-1f1ec", "a softly waving cloth with six plum-ink, gold and crimson-red horizontal stripes and a pearl-white disc holding a crowned crane")
def _():
    L = hbands(["ink", "gold", "red", "ink", "gold", "red"])
    cx, cy = CX, CY
    L += [disc(cx, cy, 16, "pearl", 64),
          (ell(cx + 1.4, cy + 4, 7.0, 4.2, -12), "stone", ("stone", 0.6)),
          line(cr([(cx - 3.6, cy + 2.4), (cx - 6.6, cy - 2.4), (cx - 5.6, cy - 7.4), (cx - 7.6, cy - 10.4)]), "stone", 2.4),
          disc(cx - 7.8, cy - 11, 2.0, "ink", 16),
          poly([(cx - 9.4, cy - 11.6), (cx - 13, cy - 10.6), (cx - 9.5, cy - 9.6)], "ink", w=0.4),
          line([(cx - 8, cy - 14.2), (cx - 7.2, cy - 16.8)], "gold", 1.2), line([(cx - 6.6, cy - 14), (cx - 4.8, cy - 16.2)], "gold", 1.2),
          (ell(cx + 4.4, cy + 4.6, 3.2, 1.6, -10), "pearl", None),
          line([(cx + 1, cy + 8), (cx + 1.6, cy + 13)], "ink", 1.3), line([(cx + 4.4, cy + 8), (cx + 5, cy + 13)], "ink", 1.3)]
    return L


# ---- 104  United Arab Emirates
@flag("1f1e6-1f1ea", "a softly waving cloth with emerald, pearl-white and plum-ink horizontal stripes and a crimson vertical band at the hoist")
def _():
    return hbands(["green", None, "ink"]) + [box(0, 0, 0.25, 1, "red")]


# ---- 105  United Nations
@flag("1f1fa-1f1f3", "a softly waving light sky-blue cloth with a pearl-white globe encircled by a wreath of olive leaves", base="lblue")
def _():
    cx, cy = CX, CY + 0.5
    L = [ring(cx, cy - 1, 11, "pearl", 2.0, 48), (ell(cx, cy - 1, 5.0, 11, 0, 36), None, ("pearl", 1.5)),
         line([(cx - 11, cy - 1), (cx + 11, cy - 1)], "pearl", 1.5),
         line(arcpts(cx, cy - 10.6, 11, 62, 118, 8), "pearl", 1.4), line(arcpts(cx, cy + 8.6, 11, -118, -62, 8), "pearl", 1.4)]
    for i in range(14):
        a = math.radians(-20 + 17.3 * i)
        x, y = cx + 23.5 * math.cos(a), cy - 1 + 23.5 * math.sin(a)
        L.append((ell(x, y, 5.0, 2.5, math.degrees(a) + 90), "pearl", ("pearl", 0.4)))
    return L


# ---- 106  Uruguay
@flag("1f1fa-1f1fe", "a softly waving cloth with five pearl-white and four cobalt-blue horizontal stripes and a white canton holding a golden Sun of May")
def _():
    L = hbands([None, "cobalt"] * 4 + [None])
    s_ = H * 5 / 9
    L.append((rect(0, 0, X0 + s_, Y0 + s_, 4), "pearl", None))
    cx, cy = X0 + s_ / 2, Y0 + s_ / 2
    L += [sunp(cx, cy, 16.5, 16, 0.58, "gold"), disc(cx, cy, 8.2, "gold", 40)]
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
@flag("1f1fb-1f1fa", "a softly waving cloth with a crimson upper half and an emerald lower half, a plum-ink hoist triangle and a black-edged gold Y, with a gold boar-tusk ring and crossed fern leaves")
def _():
    Jx = px(0.44)
    L = hbands(["red", "green"], ov=0) + [(hoist_tri(Jx), "ink", None)] + ybands(Jx, 6.4, "ink") + ybands(Jx, 2.8, "gold")
    cx, cy = X0 + 16.5, CY
    L += [line(arcpts(cx, cy, 6.2, -52, 268, 36), "gold", 2.1),
          (ell(cx - 0.8, cy + 0.4, 3.8, 1.15, 45), "gold", ("gold", 0.3)),
          (ell(cx + 0.8, cy + 0.4, 3.8, 1.15, -45), "gold", ("gold", 0.3))]
    return L


# ---- 109  Vatican City
@flag("1f1fb-1f1e6", "a softly waving cloth with a sunny gold hoist half and a pearl-white fly half bearing a gold tiara over crossed gold and silver keys")
def _():
    L = vbands(["gold", None])
    cx, cy = px(0.75), CY
    for sg, key in ((1, "gold"), (-1, "stone")):
        L.append(line([(cx - sg * 9.6, cy + 14), (cx + sg * 8, cy - 4)], key, 2.6))
        L.append(ring(cx + sg * 10.6, cy - 7.6, 3.5, key, 2.0, 28))
        L.append(line([(cx - sg * 9.6, cy + 14.5), (cx - sg * 9.6 + sg * 3.6, cy + 14.5)], key, 2.4))
        L.append(line([(cx - sg * 6.6, cy + 11.5), (cx - sg * 6.6 + sg * 3.4, cy + 11.5)], key, 2.4))
    L += [(ell(cx, cy - 8.6, 6.6, 8.2, 0), "gold", ("amber", 0.9)), line([(cx - 6.2, cy - 8.2), (cx + 6.2, cy - 8.2)], "red", 1.5),
          line([(cx - 4.8, cy - 12.6), (cx + 4.8, cy - 12.6)], "red", 1.4), line([(cx, cy - 16.8), (cx, cy - 20.4)], "amber", 1.5),
          line([(cx - 1.8, cy - 18.8), (cx + 1.8, cy - 18.8)], "amber", 1.4)]
    return L


# ---- 110  Venezuela
@flag("1f1fb-1f1ea", "a softly waving cloth with sunny gold, cobalt-blue and crimson-red horizontal stripes and an arc of eight pearl-white stars on the blue stripe")
def _():
    L = hbands(["gold", "cobalt", "red"])
    for i in range(8):
        a = -148 + 116 * i / 7
        L.append(st(CX + 27 * math.cos(math.radians(a)), CY + 20.5 + 27 * math.sin(math.radians(a)), 3.7, "pearl", rot=a + 90, stk=0.4))
    return L


# ---- 111  Vietnam
@flag("1f1fb-1f1f3", "a softly waving crimson-red cloth with a large sunny gold five-pointed star at the center", base="red")
def _():
    return [st(CX, CY + 1.5, 24, "gold", stk=1.0)]


# ---- 112  Wallis & Futuna
@flag("1f1fc-1f1eb", "a softly waving crimson-red cloth with a white-fimbriated cobalt, white and red tricolor canton and four pearl-white triangles pointing in toward the center of the fly", base="red")
def _():
    cw, chh, fb = 35.4, 33.0, 2.2
    L = [(rect(0, 0, X0 + cw + fb, Y0 + chh + fb, 4), "pearl", None),
         (rect(0, 0, X0 + cw / 3 + 0.8, Y0 + chh, 4), "cobalt", None),
         (rect(X0 + cw / 3, 0, X0 + 2 * cw / 3 + 0.8, Y0 + chh, 4), "pearl", None),
         (rect(X0 + 2 * cw / 3, 0, X0 + cw, Y0 + chh, 4), "red", None)]
    cx, cy = px(0.66), CY
    for (dx, dy) in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        nx, ny = -dy, dx
        L.append(poly([(cx + dx * 20 + nx * 9.5, cy + dy * 20 + ny * 9.5),
                       (cx + dx * 20 - nx * 9.5, cy + dy * 20 - ny * 9.5),
                       (cx + dx * 3.5, cy + dy * 3.5)], "pearl", w=0.8))
    return L


# ---- 113  Western Sahara
@flag("1f1ea-1f1ed", "a softly waving cloth with plum-ink, pearl-white and emerald horizontal stripes, a crimson hoist triangle and a red crescent and star on the white band")
def _():
    return hbands(["ink", None, "green"]) + [(hoist_tri(px(0.33)), "red", None),
                                             (D(crescent((CX, CY + 1.6), 8.6, (CX, CY - 2.6), 7.2), 1.0), "red", ("red", 0.5)), st(CX, CY - 1, 4.0, "red", stk=0.4)]


# ---- 114  Yemen
@flag("1f1fe-1f1ea", "a softly waving cloth with crimson-red, pearl-white and plum-ink horizontal stripes")
def _():
    return hbands(["red", None, "ink"])


# ---- 115  Zambia
@flag("1f1ff-1f1f2", "a softly waving emerald cloth with crimson-red, plum-ink and orange vertical bars in the lower fly under an orange eagle in flight", base="green")
def _():
    x0, bw = px(0.655), 0.07 * W
    L = [(rect(x0, py(0.52), x0 + bw + 0.8, Y0 + H + BX, 4), "red", None), (rect(x0 + bw, py(0.52), x0 + 2 * bw + 0.8, Y0 + H + BX, 4), "ink", None),
         (rect(x0 + 2 * bw, py(0.52), x0 + 3 * bw, Y0 + H + BX, 4), "orange", None)]
    L += eagle(x0 + 1.5 * bw, py(0.30), 13.5, "orange", stk=0.6)
    return L


# ---- 116  Zimbabwe
@flag("1f1ff-1f1fc", "a softly waving cloth with seven emerald, gold, red and plum-ink stripes, a white hoist triangle edged in ink and a red star with a gold bird")
def _():
    ax = px(0.41)
    L = hbands(["green", "gold", "red", "ink", "red", "gold", "green"])
    L += [(hoist_tri_inset(ax, 0), "ink", None), (hoist_tri_inset(ax, 3.6), "pearl", None)]
    sx = X0 + (ax - X0) / 3 + 0.5
    L += [st(sx, CY, 9.6, "red", stk=0.8), (ell(sx, CY + 0.6, 3.4, 2.0, -15), "gold", ("gold", 0.4)), disc(sx - 2.6, CY - 1.4, 1.4, "gold", 12)]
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
@flag("1f38c", "two softly waving pearl-white flags with crimson-red discs, tilted and crossing in a V, each with satin wave overlay and periwinkle hem")
def _():
    # two poles crossing near the bottom, each flag flying outward from the top of its pole (v1.3.7: was two
    # floating cloths with no poles)
    def jp(top, bot, side):
        ang = math.degrees(math.atan2(top[0] - bot[0], bot[1] - top[1]))   # pole lean from vertical
        x0 = top[0] - 42 if side < 0 else top[0]
        body = rot(F.rrect(x0, top[1] + 2, 42, 30, 5), ang, top)
        c = rot([(x0 + 21, top[1] + 17)], ang, top)[0]
        return (body, [disc(c[0], c[1], 9, "red", 56)], "pearl")
    L_top, L_bot, R_top, R_bot = (48, 18), (74, 120), (80, 18), (54, 120)
    return {"parts": [jp(L_top, L_bot, -1), jp(R_top, R_bot, 1)], "poles": [(L_bot, L_top, 4.6), (R_bot, R_top, 4.6)]}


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
    # a pennant on a post: the post runs from the ground up past the hoist, gold finial on top
    shape = roundpoly([(24, 18), (24, 70), (114, 40)], 6.5, 6)
    return {"body": shape, "layers": [], "poles": [((22, 121), (22, 12), 6)]}


# ---- 124  white flag
@flag("1f3f3", "a softly waving pearl-white cloth with a periwinkle hem that keeps its edge visible on light backgrounds")
def _():
    return []


# ---- 125  Aland Islands
@flag("1f1e6-1f1fd", "a softly waving cobalt-blue cloth with a sunny gold Nordic cross carrying a narrower crimson-red cross", base="cobalt")
def _():
    cx = px(0.36)
    return cross_layers(cx, CY, 17, "gold") + cross_layers(cx, CY, 8.5, "red")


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
