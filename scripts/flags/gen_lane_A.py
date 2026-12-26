"""Lane A flag generator (Albania .. Liechtenstein). Writes src/10-flags/<stem>.svg via flaglib.build().

Usage: python3 gen_lane_A.py [stem-or-name-substring ...]   (no args = all 125)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import emblem
import flaglib
import heraldry
from flaglib import (X0, Y0, W, H, rect, rrect, circ, star, sun, crescent, ell, cr, clip,
                     band, ujack, dens, fx, fy)

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- extra ramps (highlight -> core -> deep; hue-shifted, never toward black) ----
flaglib.GRAD.update({
    "azure":  ["#B4EAFF", "#6CCBFF", "#3F9CF4"],   # light blue (Argentina, Honduras-like)
    "aqua":   ["#9BF5E4", "#3FD9D0", "#1D9FC4"],   # Bahamas aquamarine
    "violet": ["#D3A8FF", "#A064FF", "#6A32D9"],   # Dominica parrot
    "pine":   ["#2FC47E", "#0E9A6A", "#0D696B"],   # deep green
    "silver": ["#FFFFFF", "#D4DDF2", "#92A0C4"],
    "brown":  ["#F2BE8A", "#BA7342", "#854434"],
    "indigo": ["#2B48C4", "#1F3099", "#1A2070"],   # deep navy-indigo (Chad vs Romania)
})

FLAGS = {}   # stem -> (name, fn)

def flag(stem):
    def deco(fn):
        FLAGS[stem] = fn
        return fn
    return deco

# ---------------------------------------------------------------- geometry helpers
P = lambda a, b: (X0 + W * a, Y0 + H * b)           # fractional -> flat cloth coords

def poly(pts, fill, stroke=None, step=1.4):
    return (dens(pts, step), fill, stroke)

def line(pts, key, w, smooth=False, step=1.6):
    p = cr(pts, 8) if smooth else pts
    return (dens(p, step, closed=False), None, (key, w), "o")

def sm(pts, n=6):
    """Closed Catmull-Rom smoothing."""
    out = []; m = len(pts)
    for i in range(m):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t ** 2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    return out

def xf(pts, cx, cy, s=1.0, rot=0.0, mirror=False):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = []
    for x, y in pts:
        if mirror: x = -x
        x, y = x * s, y * s
        out.append((cx + x * c - y * sn, cy + x * sn + y * c))
    return out

def mir(pts, cx):
    return [(2 * cx - x, y) for x, y in pts][::-1]

def st(x, y, R, key, rot=0, ow=0.5, ratio=0.382):
    return (star(x, y, R, rot, ratio), key, (key, ow))

def star4(x, y, R, key, rot=0, ratio=0.36, ow=0.5):
    return (sun(x, y, R, 4, ratio, rot), key, (key, ow))

def disc(cx, cy, r, fill, stroke=None, n=48):
    return (circ(cx, cy, r, n), fill, stroke)

def ring(cx, cy, r, key, w, n=60):
    return (circ(cx, cy, r, n) + [circ(cx, cy, r, n)[0]], None, (key, w), "o")

def HB(a, b, key):
    y0 = Y0 + H * a - (12 if a <= 0 else 0); y1 = Y0 + H * b + (12 if b >= 1 else 0)
    return (rect(0, y0, 130, y1), key, None)

def VB(a, b, key):
    x0 = X0 + W * a - (12 if a <= 0 else 0); x1 = X0 + W * b + (12 if b >= 1 else 0)
    return (rect(x0, 0, x1, 130), key, None)

def hstripes(keys, weights=None):
    n = len(keys); weights = weights or [1] * n; t = float(sum(weights)); out = []; a = 0
    for k, w in zip(keys, weights):
        out.append(HB(a / t, (a + w) / t, k)); a += w
    return out

def vstripes(keys, weights=None):
    n = len(keys); weights = weights or [1] * n; t = float(sum(weights)); out = []; a = 0
    for k, w in zip(keys, weights):
        out.append(VB(a / t, (a + w) / t, k)); a += w
    return out

def hoist_tri(ax, key, ay=0.5, stroke=None):
    """Triangle from hoist edge (full height) to apex (ax, ay), edges extended past the cloth."""
    A = (0.0, 0.0); B = (0.0, 1.0); C = (ax, ay)
    A2 = (A[0] + (A[0] - C[0]) * 0.15, A[1] + (A[1] - C[1]) * 0.15)
    B2 = (B[0] + (B[0] - C[0]) * 0.15, B[1] + (B[1] - C[1]) * 0.15)
    pts = [P(*A2), P(*B2), P(*C)]
    return poly(pts, key, stroke, 2.0)

def ncross(cxf, w, key, cyf=0.5):
    cx = fx(cxf); cy = fy(cyf)
    return [(rect(0, cy - w / 2, 130, cy + w / 2), key, None),
            (rect(cx - w / 2, 0, cx + w / 2, 130), key, None)]

def shield(cx, cy, w, h):
    ys = cy + h * 0.06
    low = [((1 - t * t) * w / 2, (1 - t) ** 2 * ys + 2 * (1 - t) * t * (ys + 0.30 * h) + t * t * (cy + h / 2)) for t in (i / 12 for i in range(13))]
    return [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2)] + [(cx + x, y) for x, y in low] + [(cx - x, y) for x, y in low[-2::-1]]

def clipc(subj, clp):
    """Sutherland-Hodgman clip of subj by convex polygon clp."""
    n = len(clp)
    area = sum(clp[i][0] * clp[(i + 1) % n][1] - clp[(i + 1) % n][0] * clp[i][1] for i in range(n))
    sg = 1 if area > 0 else -1
    out = list(subj)
    for i in range(n):
        a, b = clp[i], clp[(i + 1) % n]
        side = lambda p: sg * ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]))
        inp, out = out, []
        if not inp: break
        for j in range(len(inp)):
            p, q = inp[j - 1], inp[j]
            sp, sq = side(p), side(q)
            if sq >= 0:
                if sp < 0:
                    t = sp / (sp - sq); out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
                out.append(q)
            elif sp >= 0:
                t = sp / (sp - sq); out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out

def inside(shape, items):
    """items: [(pts, fill, stroke)] each clipped to the convex shape."""
    out = []
    for pts, fill, stroke in items:
        q = clipc(pts, shape)
        if len(q) > 2: out.append((dens(q, 1.4), fill, stroke))
    return out

def halfplane_rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

def ujack_canton():
    return ujack(X0, Y0, W / 2, H / 2)

def palm(cx, cy, s, trunk="brown", leaf="green", n=6):
    out = [line([(cx - 0.4 * s, cy + 9 * s), (cx + 0.2 * s, cy + 2 * s), (cx + 0.7 * s, cy - 4 * s)], trunk, 1.9 * s, True)]
    hx, hy = cx + 0.7 * s, cy - 4 * s
    angs = [-172, -140, -105, -75, -40, -8] if n == 6 else [-165, -125, -90, -55, -15]
    for a in angs:
        ar = math.radians(a)
        ex, ey = hx + 4.6 * s * math.cos(ar), hy + 4.6 * s * math.sin(ar) + 1.4 * s
        out.append((ell(ex, ey, 5.0 * s, 1.7 * s, a + (14 if math.cos(ar) > 0 else -14)), leaf, (leaf, 0.3)))
    return out

# closed band, sampled finely enough for short waves, so inside() can clip it to a shield
def fine_wave(yc, hw, amp, wl, x0, x1):
    xs = [x0 + 0.5 * i for i in range(int((x1 - x0) / 0.5) + 1)]
    dy = [amp * math.sin(2 * math.pi * (x - x0) / wl) for x in xs]
    return [(x, yc - hw + d) for x, d in zip(xs, dy)] + [(x, yc + hw + d) for x, d in zip(xs, dy)][::-1]

def tower(x, yb, w, h, key, taper=0.35):
    return poly([(x - w / 2, yb), (x - w / 2, yb - h * 0.4), (x - w * taper / 2, yb - h * 0.85),
                 (x, yb - h), (x + w * taper / 2, yb - h * 0.85), (x + w / 2, yb - h * 0.4), (x + w / 2, yb)],
                key, (key, 0.6))

def ring_stars(cx, cy, r, n, R, key, rot0=0, ow=0.4, upright=False):
    out = []
    for i in range(n):
        a = math.radians(rot0 + 360 * i / n)
        out.append(st(cx + r * math.sin(a), cy - r * math.cos(a), R, key, 0 if upright else 360 * i / n + rot0, ow))
    return out

# ---------------------------------------------------------------- common flag bodies
def biot_body():
    L = [(fine_wave(Y0 + 3.2 + 12.0 * i, 3.4, 2.0, 24.0, -10, 134), "cobalt", None) for i in range(7)]
    L += ujack_canton()
    cx, cy = P(0.77, 0.5)
    badge = palm(cx, cy - 6, 2.1, "brown", "pine")
    badge.insert(1, line([(cx - 0.9, cy + 10), (cx - 1.2, cy + 27)], "brown", 3.8))
    badge.append(poly([(cx - 7.5, cy + 18), (cx - 8.5, cy + 9), (cx - 4.2, cy + 12.4), (cx, cy + 7.4), (cx + 4.2, cy + 12.4), (cx + 8.5, cy + 9), (cx + 7.5, cy + 18)],
                      "gold", ("gold", 0.8)))
    L += [(it[0], it[1] and "pearl", ("pearl", (it[2][1] if it[2] else 0) + 2.4), *it[3:]) for it in badge]
    return L + badge

# ================================================================ FLAGS (alphabetical)
# ---- batch 1 ----
@flag("1f1e6-1f1f1")  # Albania
def _():
    return ("a crimson-red field with a plum-ink double-headed eagle at the center, with long separate wing feathers, two hooked open beaks, clawed talons and a pointed tail",
            heraldry.albanian_eagle(*P(0.5, 0.5), 1.12), "red")

@flag("1f1e9-1f1ff")  # Algeria
def _():
    cx, cy = P(0.5, 0.5)
    L = [VB(0, 0.5, "green")]
    L.append((dens(crescent((cx, cy), 16.8, (cx + 4.2, cy), 13.4), 1.2), "red", ("red", 0.8)))
    L.append(st(cx + 7.0, cy, 8.4, "red", 90, 0.8))
    return ("an emerald hoist half and a pearl-white fly half with a crimson crescent and five-pointed star at the center", L, "pearl")

@flag("1f1e6-1f1f8")  # American Samoa
def _():
    edge = [P(1.25, -0.125), P(0, 0.5), P(1.25, 1.125)]
    L = [poly([P(-0.1, -0.4), P(1.25, -0.4)] + edge + [P(1.25, 1.4), P(-0.1, 1.4)], "navy", None, 2.0), line(edge, "red", 3.6)] + heraldry.samoa_eagle(*P(0.765, 0.5), 0.9)
    return ("a cobalt-indigo field with a crimson-edged pearl-white triangle pointing to the hoist and a white-headed eagle flying toward the hoist with a staff in its talons", L, "pearl")

@flag("1f1e6-1f1e9")  # Andorra
def _():
    cx, cy = P(0.5, 0.5)
    L = vstripes(["cobalt", "gold", "red"], [8, 11, 8])
    x, y, w, h = cx, cy - 0.6, 13, 14.4      # the quarters meet in the middle

    def scutcheon(w, h):
        foot = [(w * (1 - t * t), (1 - t) ** 2 * (h - 7.5) + 2 * (1 - t) * t * (h - 0.4) + t * t * (h + 1.4)) for t in (i / 12 for i in range(13))]
        return [(x - w, y - h), (x + w, y - h)] + [(x + a, y + b) for a, b in foot] + [(x - a, y + b) for a, b in foot[-2::-1]]
    L.append(poly(scutcheon(w + 1.4, h + 1.4), "brown", ("brown", 1.6)))
    sh = scutcheon(w, h)
    L.append(poly(sh, "gold", None))
    items = [(halfplane_rect(x - w, y - h, x, y), "red", None)]
    items += [(halfplane_rect(x + a, y - h, x + a + 1.9, y), "red", None) for a in (2, 5.6, 9.2)]
    items += [(halfplane_rect(x - a - 1.5, y, x - a, y + h + 2), "red", None) for a in (1.5, 4.4, 7.3, 10.2)]
    L += inside(sh, items)
    L += [line([(x, y - h), (x, y + h + 1.2)], "brown", 1.4), line([(x - w, y), (x + w, y)], "brown", 1.4)]
    L += heraldry.andorran_charges(x, y)
    return ("a vertical tricolor of cobalt, sunny gold and crimson with a tan-framed shield at the center, quartered into a white and gold mitre on crimson, two fields of crimson stripes and a red cow on gold", L, "gold")

@flag("1f1e6-1f1f4")  # Angola
def _():
    cx, cy = P(0.5, 0.5)
    L = [HB(0.48, 1, "ink"), HB(0, 0.5, "red")]
    gx, gy, r0, r1 = cx - 2, cy - 4, 13.2, 16.4
    at = lambda a, r: (gx + r * math.cos(math.radians(a)), gy + r * math.sin(math.radians(a)))
    a0, a1 = -77, 129
    L.append(poly([at(a, r1) for a in range(a0, a1 + 1, 2)] + [at(a, r0) for a in range(a1, a0 - 1, -2)], "gold", ("gold", 0.4)))
    for a in (-72, -49, -26, -3, 20, 42, 104, 124):
        L.append(poly([at(a - 5.4, r1 - 0.6), at(a - 4.4, r1 + 2.4), at(a + 4.4, r1 + 2.4), at(a + 5.4, r1 - 0.6)], "gold", ("gold", 0.4)))
    L.append(st(cx - 2.6, cy - 9.4, 6.4, "gold", 0, 0.8))
    blade = cr([(cx - 10.4, cy - 3.6), (cx - 11.2, cy - 0.4), (cx - 9.6, cy + 3.2), (cx - 5, cy + 6.8), (cx + 9.6, cy + 16.8)], 6)
    blade += cr([(cx + 12, cy + 13.6), (cx - 2, cy + 3.4), (cx - 7.6, cy - 0.8), (cx - 10.4, cy - 3.6)], 6)
    # the ink gap is kept to where the machete crosses the cogwheel: on the red it would show as an outline
    L.append(line([(cx - 1.4, cy + 6.6), (cx + 17.6, cy + 20)], "ink", 6.4))
    L.append(poly(blade, "gold", ("gold", 0.5)))
    L.append(line([(cx + 12.2, cy + 16.4), (cx + 17.8, cy + 20.4)], "gold", 3.2))
    return ("a crimson-red upper band over a plum-ink lower band with a sunny gold half-cogwheel, star and broad machete with its handle at the lower fly side", L, "pearl")


@flag("1f1e6-1f1ee")  # Anguilla
def _():
    L = ujack_canton()
    cx, cy = P(0.765, 0.5)
    sh = shield(cx, cy, 33, 41)
    L.append(poly(sh, "pearl", ("pearl", 1.4)))
    L += inside(sh, [(halfplane_rect(cx - 17, cy + 12.4, cx + 17, cy + 22), "azure", None)])
    L += heraldry.dolphin_ring(cx, cy - 3.0, 0.78, "saffron")
    return ("a cobalt-indigo ensign with a Union Flag canton and a pearl shield holding three orange dolphins circling above a blue base", L, "navy")


@flag("1f1e6-1f1f6")  # Antarctica
def _():
    cx, cy = P(0.5, 0.5)
    # coast from the official flag, Greenwich meridian up; ice shelves and islands smoothed away
    body = [(-1.4, -27), (-5.9, -24.2), (-9.1, -21.3), (-9.9, -18), (-10.9, -11.9), (-12, -10.6), (-19.2, -8.7), (-21.6, -10.9), (-28, -14.1), (-30.9, -17),
            (-29.6, -11.6), (-26.1, -8.7), (-26.2, -5.6), (-24.4, -3.4), (-22.7, -2.1), (-24.7, 0), (-25.2, 4), (-22, 7.1), (-20.8, 12), (-19.5, 14.3),
            (-12, 17.1), (-5.5, 15.9), (1.4, 17.9), (3.2, 16.8), (4.5, 20), (4.1, 21.9), (1.9, 24.8), (6, 26.2), (11.4, 27), (15.6, 26.2),
            (20.4, 23.6), (23, 20.4), (25.6, 16.8), (28, 13.4), (28.6, 9.8), (30.4, 6.6), (29.6, 2.8), (30.2, -0.6), (29.4, -3.4), (24.9, -5),
            (26, -9.3), (24.5, -14.1), (23.7, -18), (17.8, -20), (12.7, -22.8), (5.8, -25.3)]
    pts = sm([(cx + x, cy + y) for x, y in body], 4)
    L = [poly(pts, "pearl", ("pearl", 0.8), 1.5)]
    return ("a sky-cobalt field with a pearl-white silhouette of the Antarctic continent at the centre: a broad rounded mass with the Antarctic Peninsula reaching out to the hoist and the Ross Sea bay below", L, "sky")

@flag("1f1e6-1f1ec")  # Antigua & Barbuda
def _():
    def vt(ya, yb):
        xl = lambda y: 0.5 * y; xr = lambda y: 1 - 0.5 * y
        return [P(xl(ya), ya), P(xr(ya), ya), P(xr(yb), yb), P(xl(yb), yb)]
    top = -0.16
    L = [poly(vt(top, 0.42), "ink", None, 2.0)]
    scx, scy = P(0.5, 0.42)
    L.append((sun(scx, scy, 22.5, 16, 0.52, 0), "gold", ("gold", 0.4)))
    L.append(poly(vt(0.42, 0.62), "cobalt", None, 2.0))
    L.append(poly([P(0.31, 0.62), P(0.69, 0.62), P(0.5, 1.0)], "pearl", None, 2.0))
    return ("a crimson-red field with an inverted triangle of plum-ink, cobalt and pearl bands and a rising sunny gold sun", L, "red")

@flag("1f1e6-1f1f7")  # Argentina
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["azure", "pearl", "azure"])
    L.append((sun(cx, cy, 10.2, 16, 0.68, 0), "gold", ("gold", 0.6)))
    L.append(disc(cx, cy, 4.7, "saffron", ("saffron", 0.4), 24))
    return ("a sky-blue, pearl-white, sky-blue horizontal tricolor with a sunny gold Sun of May at the center", L, "azure")

@flag("1f1e6-1f1f2")  # Armenia
def _():
    return ("crimson-red, cobalt and saffron-orange horizontal stripes", hstripes(["red", "cobalt", "saffron"]), "red")

@flag("1f1e6-1f1fc")  # Aruba
def _():
    L = [HB(12 / 18, 13 / 18, "gold"), HB(14 / 18, 15 / 18, "gold")]
    x, y = P(0.15, 4 / 18)
    L.append(star4(x, y, 13.2, "pearl", 0, 0.34, 0.8))
    L.append(star4(x, y, 10.4, "red", 0, 0.34, 0.6))
    return ("a sky-blue field with two sunny gold stripes low on the cloth and a crimson four-pointed star with a pearl-white edge in the upper hoist corner", L, "sky")

@flag("1f1e6-1f1e8")  # Ascension Island
def _():
    L = ujack_canton()
    cx, cy = P(0.765, 0.53)
    sh = shield(cx, cy, 28, 35)
    L.append(poly(sh, "azure", None))
    L += inside(sh, [([(cx - 11, cy + 3), (cx, cy - 11), (cx + 11, cy + 3)], "green", None),
                     (halfplane_rect(cx - 15, cy + 3, cx + 15, cy + 18), "cobalt", None),
                     (fine_wave(cy + 7.6, 0.9, 1.0, 7.0, cx - 15.75, cx + 15.75), "pearl", None)])
    L.append(poly(sh, None, ("pearl", 1.4)))
    return ("a cobalt-indigo ensign with a Union Flag canton and a pearl-rimmed shield badge showing a green mountain over sea", L, "navy")

@flag("1f1e6-1f1f9")  # Austria
def _():
    return ("crimson-red, pearl-white and crimson-red horizontal stripes", hstripes(["red", "pearl", "red"]), "red")

# ---- batch 2 ----
@flag("1f1e6-1f1ff")  # Azerbaijan
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["sky", "red", "green"])
    # the red band slants more than the settled emblem: 0.6 up and down keeps the crescent clear of both edges
    L.append((dens(crescent((cx - 3.6, cy - 0.6), 10.5, (cx - 1.2, cy - 0.6), 9.2), 1.0), "pearl", ("pearl", 0.5)))
    L.append((sun(cx + 8.4, cy + 0.6, 5.8, 8, 0.5, 0), "pearl", ("pearl", 0.4)))
    return ("sky-blue, crimson-red and emerald horizontal stripes with a pearl-white crescent and eight-pointed star on the red band", L, "red")

@flag("1f1e7-1f1f8")  # Bahamas
def _():
    L = hstripes(["aqua", "gold", "aqua"])
    L.append(hoist_tri(0.42, "ink", 0.5, ("ink", 1.0)))
    return ("aquamarine, sunny gold and aquamarine horizontal stripes with a plum-ink triangle at the hoist", L, "gold")

@flag("1f1e7-1f1ed")  # Bahrain
def _():
    xv, xt = 0.274, 0.444
    pts = [P(1.2, -0.2), P(xv, -0.2), P(xv, 0)] + [P(x, y) for ty in (0.1, 0.3, 0.5, 0.7, 0.9) for x, y in ((xt, ty), (xv, ty + 0.1))]
    L = [poly(pts + [P(xv, 1.2), P(1.2, 1.2)], "red", None, 2.0)]
    return ("a crimson-red field with a pearl-white hoist band edged by five white triangular teeth", L, "pearl")

@flag("1f1e7-1f1e9")  # Bangladesh
def _():
    cx, cy = P(0.45, 0.5)
    L = [disc(cx, cy, 22, "red", ("red", 0.6), 72)]
    return ("a deep green field with a crimson-red disc set slightly toward the hoist", L, "pine")

@flag("1f1e7-1f1e7")  # Barbados
def _():
    cx, cy = P(0.5, 0.5)
    L = vstripes(["cobalt", "gold", "cobalt"])
    # right half of the official broken trident, tip to stump
    half = [(0, -15.9), (2.2, -10.7), (3.2, -9.1), (4.5, -7.6), (1.7, -8.1), (1.7, 4.2), (5.2, 4.6), (5.7, 0.9), (6.4, -2.1), (7.6, -6.3), (8.3, -7.8),
            (6.7, -7.7), (7.9, -8.7), (10, -10.1), (12.2, -11), (14.1, -11.3), (11.1, -6), (9.5, -2.3), (8.3, 1.7), (8, 3.7), (7.6, 8.1), (1.7, 7.3), (1.7, 15.9)]
    L.append(poly([(cx + x, cy + y) for x, y in half] + [(cx - x, cy + y) for x, y in half[:0:-1]], "ink", ("ink", 0.5)))
    return ("cobalt, sunny gold and cobalt vertical stripes with a plum-ink broken trident on the gold band", L, "gold")

@flag("1f1e7-1f1fe")  # Belarus
def _():
    L = [(rect(X0 + W * 0.11, a, 130, b), k, None) for a, b, k in ((0, Y0 + H * 0.67, "red"), (Y0 + H * 0.66, 130, "green"))]
    x = X0 + W * 0.055
    for yf in (0.1, 0.3, 0.5, 0.7, 0.9):
        y = Y0 + H * yf
        L.append(poly([(x, y - 6), (x + 4.4, y), (x, y + 6), (x - 4.4, y)], "red", ("red", 0.8)))
    return ("a crimson-red upper two thirds over a green lower third with a pearl-white hoist strip of red diamond ornaments", L, "pearl")

@flag("1f1e7-1f1ea")  # Belgium
def _():
    return ("plum-ink, sunny gold and crimson-red vertical stripes", vstripes(["ink", "gold", "red"]), "gold")

@flag("1f1e7-1f1ff")  # Belize
def _():
    cx, cy = P(0.5, 0.5)
    L = [HB(0, 0.11, "red"), HB(0.89, 1, "red"), disc(cx, cy, 21, "pearl", ("pearl", 0.6))]
    for sg in (-1, 1):
        for i in range(10):
            a = math.radians(14 + 15.6 * i)
            x, y = cx + sg * 17.4 * math.sin(a), cy + 17.4 * math.cos(a)
            turn = math.degrees(math.atan2(-math.sin(a), sg * math.cos(a)))
            L.append((ell(x, y, 3.2, 1.6, turn - sg * 24), "green", ("green", 0.4)))
    L.append(line([(cx, cy - 3), (cx, cy - 10)], "brown", 2.4))
    for dx, dy, r in ((-4.6, -9, 3.6), (4.6, -9, 3.6), (0, -11.6, 4.4)):
        L.append(disc(cx + dx, cy + dy, r, "green", None, 24))
    sh = shield(cx, cy + 3.4, 18, 20)
    L.append(poly(sh, "gold", None))
    L += inside(sh, [(halfplane_rect(cx, cy - 8, cx + 10, cy + 4), "azure", None),
                     (halfplane_rect(cx - 10, cy + 4, cx + 10, cy + 15), "cobalt", None),
                     ([(cx - 0.6, cy + 4), (cx - 0.6, cy + 10), (cx + 4.6, cy + 10)], "pearl", None),
                     ([(cx - 5.4, cy + 10), (cx + 5.4, cy + 10), (cx + 3.4, cy + 12.6), (cx - 3.4, cy + 12.6)], "brown", None)])
    L.append(line([(cx - 6, cy - 3), (cx - 2, cy + 1.6)], "brown", 1.6))
    L.append(line([(cx - 2, cy - 3), (cx - 6, cy + 1.6)], "brown", 1.6))
    L.append(poly(sh, None, ("amber", 1.2)))
    return ("a cobalt field with crimson stripes top and bottom and a pearl-white disc holding a leaf wreath around a tree and a large shield with tools and a ship", L, "navy")


@flag("1f1e7-1f1ef")  # Benin
def _():
    L = [(rect(X0 + W * 0.4, 0, 130, Y0 + H * 0.5), "gold", None), (rect(X0 + W * 0.4, Y0 + H * 0.5, 130, 130), "red", None),
         VB(0, 0.4, "green")]
    return ("an emerald hoist band with a sunny gold upper fly stripe and a crimson-red lower fly stripe", L, "gold")

@flag("1f1e7-1f1f2")  # Bermuda
def _():
    L = ujack_canton()
    cx, cy = P(0.765, 0.53)
    sh = shield(cx, cy, 29, 36)
    L.append(poly(sh, "pearl", ("pearl", 1.4)))
    L += inside(sh, [(halfplane_rect(cx - 16, cy + 9, cx + 16, cy + 20), "green", None)])
    L += heraldry.bermuda_lion(cx, cy + 0.6, 1.02)
    return ("a crimson-red ensign with a Union Flag canton and a pearl shield holding a seated red lion facing front, gripping a small gold shield with a wrecked ship, above green ground", L, "red")


@flag("1f1e7-1f1f9")  # Bhutan
def _():
    L = [poly([P(-0.2, 1.2), P(1.2, -0.2), P(1.2, 1.2)], "saffron", None, 2.0)]
    L += heraldry.thunder_dragon(*P(0.505, 0.52), 1.04)
    return ("a sunny gold upper-hoist half and a saffron-orange lower-fly half divided on the diagonal and a pearl-white dragon with a mane, open jaws and a crest of spines, clutching a round jewel in each of its four claws", L, "gold")


@flag("1f1e7-1f1f4")  # Bolivia
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "gold", "green"]) + heraldry.bolivian_arms(cx, cy + 0.4, 0.95)
    return ("crimson-red, sunny gold and emerald horizontal stripes with a coat of arms of a condor over a mountain oval flanked by a pair of red flags", L, "gold")


@flag("1f1e7-1f1e6")  # Bosnia & Herzegovina
def _():
    # the blue field ends just under the triangle: as the base it showed as a line above the gold (§12.10)
    L = [poly([P(-0.1, -0.15), P(0.205, -0.15), P(0.78, 1.0), P(0.78, 1.15), P(-0.1, 1.15)], "navy", None, 2.0), VB(0.75, 1, "navy"),
         poly([P(0.19, -0.15), P(0.765, -0.15), P(0.765, 1.0)], "gold", None, 2.0)]
    # the row runs parallel to the diagonal; the first and last star are cut in half by the cloth edge
    for i in range(9):
        L.append(st(*P(0.18 + i / 16, i / 8), 4.3, "pearl", 0, 0.4))
    return ("a cobalt-indigo field with a sunny gold right triangle whose diagonal edge carries a row of white stars", L, "pearl")

@flag("1f1e7-1f1fc")  # Botswana
def _():
    L = [HB(9 / 24, 15 / 24, "pearl"), HB(10 / 24, 14 / 24, "ink")]
    return ("a sky-blue field with a central plum-ink stripe edged in pearl white", L, "azure")

@flag("1f1e7-1f1fb")  # Bouvet Island
def _():
    return ("a crimson-red field with an offset pearl-white Nordic cross containing a cobalt cross", flaglib.norway_flag(), "red")

@flag("1f1e7-1f1f7")  # Brazil
def _():
    cx, cy = P(0.5, 0.5)
    L = [poly([P(0.5, 0.07), P(0.91, 0.5), P(0.5, 0.93), P(0.09, 0.5)], "gold", ("gold", 1.0), 2.0),
         disc(cx, cy, 17, "cobalt", ("cobalt", 0.5), 60)]
    arc = [(cx + u * 14.4, cy + 2.2 + 3.0 * u - 5.2 * (1 - u * u)) for u in (i / 8 - 1.5 for i in range(25))]
    L += inside(circ(cx, cy, 17.25, 60), [([(x, y - 1.5) for x, y in arc] + [(x, y + 1.5) for x, y in arc[::-1]], "pearl", None)])
    for dx, dy in [(5.5, -9.0), (-8.0, 5.5), (-3.5, 9.5), (2.0, 6.5), (5.0, 10.5), (-1.0, 3.0), (9.5, 8.0)]:
        L.append(st(cx + dx, cy + dy, 1.4, "pearl", 0, 0.2))
    return ("an emerald field with a sunny gold rhombus holding a cobalt globe crossed by an upward-arching pearl-white banner", L, "green")

@flag("1f1ee-1f1f4")  # British Indian Ocean Territory
def _():
    return ("pearl-white and cobalt wavy stripes with a Union Flag canton and a tall green palm tree rising through a gold crown", biot_body(), "pearl")

@flag("1f1fb-1f1ec")  # British Virgin Islands
def _():
    L = ujack_canton()
    cx, cy = P(0.77, 0.53)
    sh = shield(cx, cy, 31, 38)
    L.append(poly(sh, "green", ("pearl", 1.6)))
    L += heraldry.virgin_figure(cx - 0.4, cy - 0.6, 1.08)
    return ("a cobalt-indigo ensign with a Union Flag canton and a pearl-edged green shield with a brown-haired woman in a white robe among six gold oil lamps with flames", L, "navy")


@flag("1f1e7-1f1f3")  # Brunei
def _():
    cx, cy = P(0.5, 0.5)
    L = [poly([P(-0.1, y0 - 0.0417), P(1.1, y0 + 0.4583), P(1.1, y1 + 0.4583), P(-0.1, y1 - 0.0417)], k, None, 2.0)
         for k, y0, y1 in (("pearl", 0.0694, 0.31), ("ink", 0.3056, 0.5139))]
    L += heraldry.brunei_crest(cx, cy + 0.4, 1.04)
    return ("a sunny gold field with diagonal pearl-white and plum-ink bands and a crimson crest of a flag, a parasol and a pair of wings on a mast that rises from an upturned crescent, between two raised hands and above a ribbon", L, "gold")

@flag("1f1e7-1f1ec")  # Bulgaria
def _():
    return ("pearl-white, emerald and crimson-red horizontal stripes", hstripes(["pearl", "green", "red"]), "pearl")

@flag("1f1e7-1f1eb")  # Burkina Faso
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "green"]) + [st(cx, cy, 13.5, "gold", 0, 0.9)]
    return ("crimson-red and emerald horizontal halves with a sunny gold star at the center", L, "red")

@flag("1f1e7-1f1ee")  # Burundi
def _():
    cx, cy = P(0.5, 0.5)
    L = [poly([P(-0.15, -0.15), P(1.15, -0.15), P(0.5, 0.5)], "red", None, 2.0),
         poly([P(-0.15, 1.15), P(1.15, 1.15), P(0.5, 0.5)], "red", None, 2.0),
         (dens(band(*P(-0.1, -0.1), *P(1.1, 1.1), 4.6), 2.0), "pearl", None),
         (dens(band(*P(-0.1, 1.1), *P(1.1, -0.1), 4.6), 2.0), "pearl", None),
         disc(cx, cy, 19.5, "pearl", ("pearl", 0.6), 60)]
    for dx, dy in [(0, -10), (-8.7, 5), (8.7, 5)]:
        L.append((sun(cx + dx, cy + dy, 5.4, 6, 0.577), "red", ("green", 0.9)))
    return ("emerald hoist and fly triangles, crimson-red top and bottom triangles, a pearl-white saltire and a white disc with three six-pointed crimson stars edged in green", L, "green")

# ---- batch 3 ----
@flag("1f1f0-1f1ed")  # Cambodia
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["cobalt", "red", "cobalt"], [1, 2, 1])
    k = "pearl"
    for hw, y in ((18.4, 10.6), (16.4, 7.6), (14.4, 4.6)):
        L.append(poly([(cx - hw, cy + y), (cx + hw, cy + y), (cx + hw, cy + y + 3.2), (cx - hw, cy + y + 3.2)], k, (k, 0.4)))
    L.append(poly([(cx - 12.7, cy - 1.4), (cx + 12.7, cy - 1.4), (cx + 12.7, cy + 4.8), (cx - 12.7, cy + 4.8)], k, (k, 0.4)))
    L.append(tower(cx - 9.6, cy + 1, 6, 12.4, k)); L.append(tower(cx + 9.6, cy + 1, 6, 12.4, k))
    L.append(tower(cx, cy + 1, 7.6, 17, k))
    return ("cobalt, crimson-red and cobalt horizontal stripes with a pearl-white three-tower Angkor Wat temple on a stepped base at the center", L, "red")

@flag("1f1e8-1f1f2")  # Cameroon
def _():
    cx, cy = P(0.5, 0.5)
    L = [VB(0.32, 0.68, "red"), VB(0, 1 / 3, "green"), VB(2 / 3, 1, "gold")] + [st(cx, cy, 13, "gold", 0, 0.9)]
    return ("emerald, crimson-red and sunny gold vertical stripes with a gold star on the red band", L, "pearl")

@flag("1f1ee-1f1e8")  # Canary Islands
def _():
    return ("pearl-white, cobalt and sunny gold vertical stripes", vstripes(["pearl", "cobalt", "gold"]), "pearl")

@flag("1f1e8-1f1fb")  # Cape Verde
def _():
    cx, cy = P(0.375, 0.625)
    L = [HB(6 / 12, 9 / 12, "pearl"), HB(7 / 12, 8 / 12, "red")]
    L += ring_stars(cx, cy, 17, 10, 3.7, "gold", upright=True)
    return ("a cobalt field with a pearl-white and crimson stripe band low on the cloth and a ring of ten upright sunny gold stars near the hoist", L, "navy")


@flag("1f1e7-1f1f6")  # Caribbean Netherlands
def _():
    return ("crimson-red, pearl-white and cobalt horizontal stripes", flaglib.netherlands_flag(), "pearl")

@flag("1f1f0-1f1fe")  # Cayman Islands
def _():
    L = ujack_canton()
    cx, cy = P(0.765, 0.52)
    sh = shield(cx, cy, 30, 37)
    L.append(poly(sh, "pearl", ("pearl", 1.4)))
    L += inside(sh, [(halfplane_rect(cx - 16, cy - 20, cx + 16, cy - 3), "red", None)]
                + [(fine_wave(cy + y, 1.1, 1.1, 9.0, cx - 15.75, cx + 15.75), "cobalt", None) for y in (1, 6.4)])
    L += heraldry.lion_passant(cx, cy - 10.4, 0.72, "gold")
    for dx, dy in [(-7, 1.4), (7, 1.4), (0, 9)]:
        L.append(st(cx + dx, cy + dy + 2, 3.0, "green", 0, 0.4))
    return ("a cobalt-indigo ensign with a Union Flag canton and a pearl shield with a gold lion passant on a crimson chief above blue waves and green stars", L, "navy")


@flag("1f1e8-1f1eb")  # Central African Republic
def _():
    L = [HB(0, 0.25, "cobalt"), HB(0.25, 0.5, "pearl"), HB(0.5, 0.75, "green"), HB(0.75, 1, "gold"), VB(0.42, 0.58, "red")]
    x, y = P(0.15, 0.12)
    L.append(st(x, y, 7.6, "gold", 0, 0.8))
    return ("cobalt, pearl-white, emerald and sunny gold horizontal stripes crossed by a crimson vertical band and a gold star at the hoist", L, "pearl")

@flag("1f1ea-1f1e6")  # Ceuta & Melilla
def _():
    return ("crimson-red, double-width sunny gold and crimson-red horizontal stripes and a small crowned quartered shield between pillars toward the hoist", heraldry.spain_flag(), "gold")

@flag("1f1f9-1f1e9")  # Chad
def _():
    return ("deep indigo-navy, sunny gold and crimson-red vertical stripes", vstripes(["indigo", "gold", "red"]), "gold")

@flag("1f1e8-1f1f1")  # Chile
def _():
    L = [HB(0.5, 1, "red"), (rect(0, 0, X0 + H * 0.5, Y0 + H * 0.5), "cobalt", None)]
    L.append(st(X0 + H * 0.25, Y0 + H * 0.25, 8.6, "pearl", 0, 0.8))
    return ("a pearl-white upper half over a crimson-red lower half with a cobalt square canton holding a white star", L, "pearl")

@flag("1f1e8-1f1fd")  # Christmas Island
def _():
    cx, cy = P(0.5, 0.5)
    L = [poly([P(-0.15, -0.15), P(-0.15, 1.15), P(1.15, 1.15)], "cobalt", None, 2.0)]
    for x, y in [(0.18, 0.34), (0.07, 0.59), (0.285, 0.50), (0.18, 0.88)]:
        L.append((sun(*P(x, y), 4.4, 7, 0.5), "pearl", ("pearl", 0.4)))
    L.append(st(*P(0.225, 0.64), 2.7, "pearl", 0, 0.4))
    L.append(disc(cx, cy, 12.8, "gold", ("gold", 0.6), 48))
    isle = [(7.5, -8), (4.7, -6.5), (2.6, -4.1), (-1, -2.5), (-4.6, -2.7), (-7.9, -4.8), (-7.2, -1.4), (-9.4, 1.6), (-8.9, 3), (-5.2, 1.8), (-0.2, 3),
            (0.8, 4.1), (1.7, 8.4), (4.2, 8.6), (5.4, 3.4), (5.3, 1.6), (9, -2), (8.8, -4.9)]
    L.append(poly([(cx + x * 0.98, cy + y * 0.98) for x, y in isle], "green", ("green", 0.8)))
    L += heraldry.bosun_bird(*P(0.835, 0.33), 0.9)
    return ("a green upper-fly triangle and cobalt lower-hoist triangle split on the diagonal with a white Southern Cross, a gold disc holding a green map of the island and a gold tropicbird with raised wings and a long tail streamer", L, "green")


@flag("1f1e8-1f1f5")  # Clipperton Island
def _():
    return ("cobalt, pearl-white and crimson-red vertical stripes", flaglib.france_flag(), "pearl")

@flag("1f1e8-1f1e8")  # Cocos (Keeling) Islands
def _():
    dx, dy = P(0.2, 0.3)
    L = [disc(dx, dy, 10.5, "gold", ("gold", 0.6), 48)]
    L += palm(dx, dy + 0.4, 0.72, "brown", "pine")
    cx, cy = P(0.475, 0.5)
    L.append((heraldry.crescent_open(cx, cy, 13, 4.2, 10.6, 0), "gold", ("gold", 0.6)))
    for x, y in [(0.78, 0.18), (0.66, 0.46), (0.9, 0.40), (0.78, 0.84)]:
        L.append((sun(*P(x, y), 4.4, 7, 0.5), "gold", ("gold", 0.4)))
    L.append(st(*P(0.84, 0.59), 2.7, "gold", 0, 0.4))
    return ("an emerald field with a gold disc holding a palm tree in the upper hoist corner, a gold crescent at the center and the gold Southern Cross", L, "green")

@flag("1f1e8-1f1f4")  # Colombia
def _():
    return ("a sunny gold upper half over cobalt and crimson-red quarter bands", hstripes(["gold", "cobalt", "red"], [2, 1, 1]), "gold")

@flag("1f1f0-1f1f2")  # Comoros
def _():
    cx, cy = P(0.165, 0.5)
    L = hstripes(["gold", "pearl", "red", "cobalt"])
    L.append(hoist_tri(0.5, "green"))
    L.append((heraldry.crescent_open(cx, cy, 15, 5.6, 14.2, 0), "pearl", ("pearl", 0.6)))
    for i in range(4):
        L.append(st(cx + 4.6, cy - 9.3 + 6.2 * i, 2.7, "pearl", 0, 0.3))
    return ("gold, pearl-white, crimson-red and cobalt stripes with a green hoist triangle holding a white crescent and four stars", L, "gold")

@flag("1f1e8-1f1ec")  # Congo - Brazzaville
def _():
    L = [poly([P(-0.15, -0.15), P(0.767, -0.15), P(-0.1, 1.15)], "green", None, 2.0),
         poly([P(1.15, 1.15), P(0.233, 1.15), P(1.1, -0.15)], "red", None, 2.0)]
    return ("a diagonal tricolor of emerald, sunny gold and crimson-red bands", L, "gold")

@flag("1f1e8-1f1e9")  # Congo - Kinshasa
def _():
    L = [(dens(band(*P(-0.1, 1.1), *P(1.1, -0.1), 9.5), 2.0), "gold", None),
         (dens(band(*P(-0.1, 1.1), *P(1.1, -0.1), 6.6), 2.0), "red", None)]
    L.append(st(*P(0.165, 0.245), 11.6, "gold", 0, 0.8))
    return ("a sky-blue field with a crimson diagonal band edged in sunny gold and a gold star at the hoist", L, "sky")

@flag("1f1e8-1f1f0")  # Cook Islands
def _():
    L = ujack_canton()
    cx, cy = P(0.75, 0.5)
    L += ring_stars(cx, cy, 20.5, 15, 3.5, "pearl", 0, 0.3)
    return ("a cobalt-indigo ensign with a Union Flag canton and a ring of fifteen white stars", L, "navy")

@flag("1f1e8-1f1f7")  # Costa Rica
def _():
    return ("cobalt, pearl-white, a wide crimson-red band, pearl-white and cobalt horizontal stripes", hstripes(["cobalt", "pearl", "red", "pearl", "cobalt"], [1, 1, 2, 1, 1]), "red")

def as_one(items, c):
    """Crest that moves as one piece about `c`: settle() would turn its loose parts about centres of their own."""
    return [(flaglib.Field(emblem.rigid_pts(it[0], c)),) + tuple(it[1:]) for it in items]

@flag("1f1ed-1f1f7")  # Croatia
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "pearl", "cobalt"])
    w, top, bot = 20.0, cy - H / 6, cy + 13.4

    def u_shield(w, top, bot):
        r = w / 2
        return [(cx - r, top), (cx + r, top)] + [(cx + r * math.cos(math.radians(a)), bot - r + r * math.sin(math.radians(a))) for a in range(0, 181, 10)]
    # red up to the crown, so the white stripe cannot show between crown and shield
    L.append(poly([(cx - w / 2, top - 1), (cx, top - 2.4), (cx + w / 2, top - 1), (cx + w / 2, top + 1), (cx - w / 2, top + 1)], "red"))
    L.append(poly(u_shield(w, top, bot), "red", ("red", 0.8)))
    cw, ch = (w - 1.6) / 5, (bot - top - 1.6) / 5
    x0, y0 = cx - w / 2 + 0.8, top + 0.8
    L += inside(u_shield(w - 1.6, top + 0.8, bot - 0.8), [(halfplane_rect(x0 + i * cw, y0 + j * ch, x0 + (i + 1) * cw, y0 + (j + 1) * ch), "pearl", None)
                                                        for i in range(5) for j in range(5) if (i + j) % 2])
    # the crown is an arc of five small shields
    R = 26.0
    oy = top - 2.2 + R

    def crown(i):
        mid = (i - 2) * 9.4
        return [(cx + (R + r) * math.sin(math.radians(mid + a)), oy - (R + r) * math.cos(math.radians(mid + a)))
                for r, a in ((0, -4.7), (0, 4.7), (4.6, 4.9), (6.8, 0), (4.6, -4.9))]
    L += [poly(crown(i), "pearl", ("pearl", 1.4)) for i in range(5)]
    L += [poly(crown(i), "azure" if i % 2 == 0 else "navy") for i in range(5)]
    return ("crimson-red, pearl-white and cobalt horizontal stripes with a red and white checkered shield under a crown of five small blue shields at the center", L, "pearl")

@flag("1f1e8-1f1fa")  # Cuba
def _():
    L = hstripes(["cobalt", "pearl", "cobalt", "pearl", "cobalt"])
    L.append(hoist_tri(0.43, "red"))
    L.append(st(*P(0.144, 0.5), 11.6, "pearl", 0, 0.8))
    return ("five cobalt and pearl-white stripes with a crimson hoist triangle holding a white star", L, "cobalt")

@flag("1f1e8-1f1fc")  # Curaçao
def _():
    L = [HB(0.62, 0.76, "gold")]
    L.append(st(*P(0.111, 0.167), 5.8, "pearl", 0, 0.4))
    L.append(st(*P(0.222, 0.333), 7.8, "pearl", 0, 0.5))
    return ("a cobalt-indigo field with a sunny gold stripe low on the cloth and two white stars at the hoist", L, "navy")

@flag("1f1e8-1f1fe")  # Cyprus
def _():
    L = [heraldry.geo(*P(0.5, 0.40), heraldry.CYPRUS, 29.5, "amber", 1.0)] + heraldry.olive_pair(*P(0.5, 0.80), 0.95)
    return ("a pearl-white field with an amber map of the island above two crossed green olive branches", L, "pearl")

@flag("1f1e8-1f1ff")  # Czechia
def _():
    L = flaglib.bands_beside_triangle(fx(0.5), None, "red") + [hoist_tri(0.5, "cobalt")]
    return ("a pearl-white upper half over a crimson-red lower half with a cobalt triangle at the hoist", L, "pearl")

@flag("1f1e8-1f1ee")  # Côte d'Ivoire
def _():
    return ("saffron-orange, pearl-white and emerald vertical stripes", vstripes(["saffron", "pearl", "green"]), "pearl")

@flag("1f1e9-1f1f0")  # Denmark
def _():
    L = ncross(14 / 37, 10.4, "pearl")
    return ("a crimson-red field with an offset pearl-white Nordic cross", L, "red")

@flag("1f1e9-1f1ec")  # Diego Garcia
def _():
    return ("pearl-white and cobalt wavy stripes with a Union Flag canton and a tall green palm tree rising through a gold crown", biot_body(), "pearl")

@flag("1f1e9-1f1ef")  # Djibouti
def _():
    ax, over = 0.434, 0.011   # the blue runs a little under the green, or the white base shows between them
    L = [poly([P(ax, 0.5), P(-0.1, 0.5 - 0.5 * (ax + 0.1) / ax), P(-0.1, -0.3), P(1.2, -0.3), P(1.2, 0.5 + over), P(ax + 0.03, 0.5 + over)], "azure", None, 2.0),
         poly([P(ax, 0.5), P(-0.1, 0.5 + 0.5 * (ax + 0.1) / ax), P(-0.1, 1.3), P(1.2, 1.3), P(1.2, 0.5)], "green", None, 2.0)]
    L.append(st(*P(0.13, 0.5), 8.0, "red", 0, 0.7))
    return ("a sky-blue upper half and an emerald lower half with a pearl-white hoist triangle holding a crimson star", L, "pearl")

@flag("1f1e9-1f1f2")  # Dominica
def _():
    cx, cy = P(0.5, 0.5)
    L = []
    for i, k in enumerate(["gold", "ink", "pearl"]):
        o = (i - 1) * 4.2
        L.append((rect(0, cy + o - 2.1, 130, cy + o + 2.1), k, None))
        L.append((rect(cx + o - 2.1, 0, cx + o + 2.1, 130), k, None))
    L.append(disc(cx, cy, 18.5, "red", ("red", 0.5), 56))
    L += ring_stars(cx, cy, 14.6, 10, 3.1, "green", 0, 0.5, upright=True)
    L += heraldry.parrot(cx + 0.4, cy - 1.0, 0.84)
    return ("an emerald field with a triple-striped gold, plum-ink and white cross, a crimson disc with a violet and green parrot on a perch and ten upright green stars", L, "pine")


@flag("1f1e9-1f1f4")  # Dominican Republic
def _():
    cx, cy = P(0.5, 0.5)
    hw = H / 10
    L = [HB(0, 0.5, "cobalt"), (rect(X0 + W * 0.5, 0, 130, Y0 + H * 0.5), "red", None),
         (rect(0, Y0 + H * 0.5, X0 + W * 0.5, 130), "red", None)]
    L += [(rect(0, cy - hw, 130, cy + hw), "pearl", None), (rect(cx - hw, 0, cx + hw, 130), "pearl", None)]

    def arc(a0, a1, key, w):
        return line([(cx + 8.3 * math.sin(math.radians(a0 + (a1 - a0) * k / 12)), cy - 8.3 * math.cos(math.radians(a0 + (a1 - a0) * k / 12))) for k in range(13)], key, w)
    sh = shield(cx, cy + 0.2, 9.8, 11)
    L += as_one([arc(47, 141, "green", 2.0), arc(-47, -141, "green", 2.0), arc(-26, 26, "cobalt", 1.8), arc(162, 198, "red", 1.8)]
                + inside(sh, [(halfplane_rect(cx - 6, cy - 6, cx - 0.7, cy - 0.7), "cobalt", None),
                              (halfplane_rect(cx + 0.7, cy - 6, cx + 6, cy - 0.7), "red", None),
                              (halfplane_rect(cx - 6, cy + 0.7, cx - 0.7, cy + 7), "red", None),
                              (halfplane_rect(cx + 0.7, cy + 0.7, cx + 6, cy + 7), "cobalt", None)]), (cx, cy))
    return ("cobalt and crimson-red quarters divided by a pearl-white cross with a small quartered shield at the center between two green branches, a blue ribbon above and a red ribbon below", L, "cobalt")

# ---- batch 4 ----
@flag("1f1ea-1f1e8")  # Ecuador
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["gold", "cobalt", "red"], [2, 1, 1]) + heraldry.ecuador_arms(cx, cy + 1.4, 1.02)
    return ("a sunny gold upper half with cobalt and crimson-red lower bands and a coat of arms of a spread condor over a snow-peaked oval flanked by flags", L, "gold")


@flag("1f1ea-1f1ec")  # Egypt
def _():
    L = hstripes(["red", "pearl", "ink"]) + heraldry.saladin_eagle(fx(0.5), fy(0.5) - 0.2, 0.786)
    return ("crimson-red, pearl-white and plum-ink horizontal stripes with a gold Eagle of Saladin, a striped shield on its breast, on the white band", L, "red")

@flag("1f1f8-1f1fb")  # El Salvador
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["cobalt", "pearl", "cobalt"]) + heraldry.salvador_arms(cx, cy - 0.4, 1.025)
    return ("cobalt, pearl-white and cobalt horizontal stripes with a leafed wreath around a gold-edged triangle holding green volcanoes over blue water and a red liberty cap", L, "pearl")


@flag("1f1ec-1f1f6")  # Equatorial Guinea
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["green", "pearl", "red"])
    L.append(hoist_tri(0.28, "cobalt"))
    sh = shield(cx, cy + 2.8, 16, 15.8)
    L.append(poly(sh, "silver", ("silver", 0.8)))
    L.append(poly([(cx - 2.2, cy + 9), (cx - 1, cy + 6.5), (cx - 0.9, cy), (cx + 0.9, cy), (cx + 1, cy + 6.5), (cx + 2.2, cy + 9)], "brown"))
    for dx, dy, r in [(-3.6, 0.6, 2.8), (3.6, 0.6, 2.8), (0, -1.2, 3.8)]:
        L.append(disc(cx + dx, cy + dy, r, "green", None, 24))
    for dx, dy in [(-10.5, 2.0), (-6.3, 0.6), (-2.1, 0), (2.1, 0), (6.3, 0.6), (10.5, 2.0)]:
        L.append((sun(cx + dx, cy - 8.6 + dy, 1.75, 6, 0.56, 0), "gold", ("amber", 0.3)))
    return ("emerald, pearl-white and crimson-red stripes with a cobalt hoist triangle and a tree shield under six gold stars on the white band", L, "pearl")

@flag("1f1ea-1f1f7")  # Eritrea
def _():
    L = [poly([P(-0.15, -0.075), P(1.15, 0.575), P(1.15, -0.15), P(-0.15, -0.15)], "green", None, 2.0),
         poly([P(-0.15, 1.075), P(1.15, 0.425), P(1.15, 1.15), P(-0.15, 1.15)], "sky", None, 2.0)]
    cx, cy = P(0.25, 0.5)

    def leaf(x, y, a, rx=3.0, ry=1.3):
        return (ell(x, y, rx, ry, a), "gold", ("gold", 0.3))
    for sg in (-1, 1):
        L.append(line([(cx + sg * 12.6 * math.sin(math.radians(a)), cy - 12.6 * math.cos(math.radians(a))) for a in range(178, 21, -6)], "gold", 1.3))
        for a in range(154, 27, -21):
            for r, turn in ((14.6, 26), (10.6, -26)):
                x, y = cx + sg * r * math.sin(math.radians(a - 5)), cy - r * math.cos(math.radians(a - 5))
                L.append(leaf(x, y, sg * (a + 180 + turn)))
        x, y = cx + sg * 12.8 * math.sin(math.radians(14)), cy - 12.8 * math.cos(math.radians(14))
        L.append(leaf(x, y, sg * 194))
    L.append(line([(cx, cy + 14.4), (cx, cy - 5)], "gold", 1.4))
    for dy in (-1.4, 4.2):
        for sg in (-1, 1):
            L.append(leaf(cx + sg * 2.5, cy + dy - 1.6, sg * -40, 2.8, 1.2))
    L.append(leaf(cx, cy - 6.4, 90, 2.8, 1.3))
    return ("a crimson-red hoist triangle with a gold olive wreath around an upright olive branch between an emerald upper fly triangle and a sky-blue lower fly triangle", L, "red")

@flag("1f1ea-1f1ea")  # Estonia
def _():
    return ("cobalt, plum-ink and pearl-white horizontal stripes", [HB(0, 1 / 3 + 0.011, "cobalt"), HB(1 / 3, 2 / 3, "ink")], "pearl")

@flag("1f1f8-1f1ff")  # Eswatini
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["cobalt", "gold", "red", "gold", "cobalt"], [3, 1, 8, 1, 3]) + heraldry.swazi_shield(cx, cy, 1.0)
    return ("cobalt, gold, a wide crimson-red band, gold and cobalt stripes with a plum-ink and pearl-white Nguni shield, its halves meeting in a wavy seam, over two white-headed spears and a staff with blue feather tassels", L, "red")


@flag("1f1ea-1f1f9")  # Ethiopia
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["green", "gold", "red"])
    L.append(disc(cx, cy, 17.5, "cobalt", ("cobalt", 0.5), 56))
    R = 13.6
    p = [(cx + R * math.sin(math.radians(144 * k)), cy - R * math.cos(math.radians(144 * k))) for k in range(5)]
    L.append((dens(p, 1.5), None, ("gold", 2.0)))
    for i in range(5):
        a = math.radians(36 + 72 * i)
        L.append(line([(cx + 9.4 * math.sin(a), cy - 9.4 * math.cos(a)), (cx + 15.4 * math.sin(a), cy - 15.4 * math.cos(a))], "gold", 1.4))
    return ("emerald, sunny gold and crimson-red horizontal stripes with a cobalt disc holding an open gold pentagram with a short ray in each gap", L, "gold")


@flag("1f1ea-1f1fa")  # European Union
def _():
    cx, cy = P(0.5, 0.5)
    L = ring_stars(cx, cy, H / 3, 12, 4.2, "gold", 0, 0.5, upright=True)
    return ("a cobalt-indigo field with a ring of twelve upright sunny gold stars", L, "navy")


@flag("1f1eb-1f1f0")  # Falkland Islands
def _():
    L = ujack_canton()
    cx, cy = P(0.77, 0.52)
    sh = shield(cx, cy, 28, 35)
    L.append(poly(sh, "azure", ("pearl", 1.4)))
    L += inside(sh, [(fine_wave(cy + y, 1.5, 0.9, 9.4, cx - 16.45, cx + 16.45), "pearl", None) for y in (1.4, 7.4, 13.4)])
    L.append(poly(sm([(cx - 9.6, cy - 0.6), (cx - 5, cy - 2.6), (cx + 5, cy - 2.6), (cx + 9.6, cy - 0.6)], 5), "green", ("green", 0.6)))
    L += heraldry.ram(cx + 1.0, cy - 8.6, 0.86)
    for dx, h in ((-4.8, 5.0), (0, 6.6), (4.8, 5.0)):
        L.append(line([(cx + dx, cy + 9), (cx + dx, cy + 8 - h)], "brown", 1.2))
        L.append(poly([(cx + dx - 1.7, cy + 8.4 - h), (cx + dx + 1.7, cy + 8.4 - h), (cx + dx + 2.0, cy + 7.4), (cx + dx - 2.0, cy + 7.4)], "gold", ("gold", 0.4)))
    L.append(poly([(cx - 8, cy + 9), (cx + 8, cy + 9), (cx + 5, cy + 12.6), (cx - 5, cy + 12.6)], "brown", ("brown", 0.8)))
    return ("a cobalt-indigo ensign with a Union Flag canton and a shield with a horned white ram on green grass above a gold-sailed ship on blue and white waves", L, "navy")


@flag("1f1eb-1f1f4")  # Faroe Islands
def _():
    L = ncross(8 / 22, 18, "cobalt") + ncross(8 / 22, 9, "red")
    return ("a pearl-white field with an offset crimson Nordic cross edged in cobalt", L, "pearl")

@flag("1f1eb-1f1ef")  # Fiji
def _():
    L = ujack_canton()
    cx, cy = P(0.77, 0.52)
    sh = shield(cx, cy, 30, 37)
    L.append(poly(sh, "pearl", ("pearl", 1.4)))
    L += inside(sh, [(halfplane_rect(cx - 16, cy - 20, cx + 16, cy - 7), "red", None),
                     (halfplane_rect(cx - 1.6, cy - 7, cx + 1.6, cy + 20), "red", None),
                     (halfplane_rect(cx - 16, cy + 2.2, cx + 16, cy + 5.4), "red", None)])
    L += heraldry.lion_passant(cx + 0.2, cy - 12.5, 0.52, "gold")
    for dx in (-10.4, -7.4, -4.4):
        L.append(line([(cx + dx, cy + 0.4), (cx + dx + 0.6, cy - 5)], "green", 1.7))
    L.append(line([(cx + 7.4, cy + 0.6), (cx + 7.8, cy - 2.4)], "brown", 1.6))
    for a in (-172, -128, -52, -8):
        ar = math.radians(a)
        L.append((ell(cx + 7.8 + 2.7 * math.cos(ar), cy - 2.6 + 2.0 * math.sin(ar), 2.7, 1.0, a), "green", ("green", 0.3)))
    L.append(poly(sm([(cx - 10.4, cy + 8.6), (cx - 9, cy + 7.6), (cx - 7.4, cy + 9), (cx - 3, cy + 9.4), (cx - 5.4, cy + 11.4), (cx - 8, cy + 11.4), (cx - 9.4, cy + 9.8)], 4), "sky", ("sky", 0.4)))
    L.append(poly([(cx - 7.6, cy + 9.4), (cx - 6.4, cy + 6.4), (cx - 3.6, cy + 6.4), (cx - 5, cy + 9.6)], "sky", ("sky", 0.4)))
    for off in (0, 2.3, 4.6):
        L.append(line([(cx + 3.4 + off, cy + 7.4), (cx + 3.6 + off, cy + 9.6), (cx + 5.0 + off * 0.8, cy + 11.4 - off * 0.2)], "amber", 1.5, True))
    return ("a sky-blue ensign with a Union Flag canton and a pearl shield with a red cross, a gold lion on a crimson chief, sugar cane, a palm, a dove and bananas", L, "sky")


@flag("1f1eb-1f1ee")  # Finland
def _():
    L = ncross(6.5 / 18, 19.6, "cobalt")
    return ("a pearl-white field with an offset cobalt Nordic cross", L, "pearl")

@flag("1f1eb-1f1f7")  # France
def _():
    return ("cobalt, pearl-white and crimson-red vertical stripes", flaglib.france_flag(), "pearl")

@flag("1f1ec-1f1eb")  # French Guiana
def _():
    return ("cobalt, pearl-white and crimson-red vertical stripes", flaglib.france_flag(), "pearl")

@flag("1f1f5-1f1eb")  # French Polynesia
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "pearl", "red"], [1, 2, 1])
    R, hz = 16.0, cy + 2.6
    d = circ(cx, cy, R, 72)
    rays = []
    for k in range(9):
        a0, a1 = math.radians(180 + 20 * k + 2.6), math.radians(180 + 20 * k + 17.4)
        rays.append(([(cx + r * math.cos(a), hz + r * math.sin(a)) for r, a in ((6, a0), (30, a0), (30, a1), (6, a1))], "gold", None))
    waves = []
    xs = [cx - 17 + 0.5 * i for i in range(69)]
    for y0, y1 in ((cy + 4.0, cy + 6.4), (cy + 7.8, cy + 10.2), (cy + 11.6, cy + 17)):
        waves.append(([(x, y0 + 0.8 * math.cos(2 * math.pi * (x - cx) / 8)) for x in xs] + [(x, y1) for x in xs[::-1]], "cobalt", None))
    L += inside(d, rays + waves)
    hull = [[(cx + sg * 8.2, cy - 7.6), (cx + sg * 8.2, cy + 0.6), (cx + sg * 6.6, cy + 4.0), (cx + sg * 1.9, cy + 4.6)] for sg in (-1, 1)]
    sail = [(cx - 3.0, cy - 13.4), (cx - 1.4, cy - 14.6), (cx + 2.8, cy - 14.6), (cx + 1.2, cy - 13.4), (cx + 0.6, cy - 11.8), (cx + 1.2, cy - 10.2), (cx + 3, cy - 9.4),
            (cx + 3, cy - 0.6), (cx - 3.0, cy - 2)]
    deck = [(cx - 7, cy + 1.6), (cx + 7, cy + 1.6)]
    for key, grow in (("pearl", 2.2), ("red", 0)):
        L += [line(p, key, 2.4 + grow, True) for p in hull]
        if grow:
            L.append(line([(cx - 2, cy + 4.6), (cx + 2, cy + 4.6)], key, 2.4 + grow))
        L += [poly(sail, key, (key, 0.6 + grow)), line(deck, key, 1.4 + grow)]
    return ("crimson-red, wide pearl-white and crimson-red stripes with a crimson double canoe under sail before a gold sun of rays over blue waves", L, "pearl")

@flag("1f1f9-1f1eb")  # French Southern and Antarctic Lands
def _():
    cw, ch = W * 0.42, H * 0.47
    L = [(rect(0, 0, X0 + cw + 2.4, Y0 + ch + 2.4), "pearl", None),
         (rect(0, 0, X0 + cw / 3, Y0 + ch), "cobalt", None),
         (rect(X0 + cw / 3, 0, X0 + cw * 2 / 3, Y0 + ch), "pearl", None),
         (rect(X0 + cw * 2 / 3, 0, X0 + cw, Y0 + ch), "red", None)]
    cx, cy = P(0.75, 0.57)
    k = 0.33

    def at(pts, dx=0):
        return [(cx + (x + dx - 337.5) * k, cy + (y - 214) * k) for x, y in pts]
    tf = [(313.5, 160), (317, 169), (333, 169), (333, 222), (328, 229), (337.5, 252), (347, 229), (342, 222), (342, 185), (351.9, 185), (355.4, 176),
          (342, 176), (342, 169), (358, 169), (361.5, 160)]
    a_out = [(312, 223), (326, 223), (328, 229), (340, 229), (325, 190), (313, 190), (298, 229), (310, 229)]
    a_eye = [(314, 214), (319, 199), (324, 214)]
    L.append((at(tf), "pearl", None))
    L += [([at(a_out, dx), at(a_eye, dx)], "pearl", None, "multi", "evenodd") for dx in (0, 37)]
    for x, y in ((-13.6, -11), (13.6, -11), (-7.6, 11.2), (7.6, 11.2), (0, 18)):
        L.append(st(cx + x, cy + y, 2.7, "pearl", 0, 0.4))
    return ("a cobalt-indigo field with a white-bordered French tricolor canton, a white TAAF monogram and five white stars around its sides and foot", L, "navy")

@flag("1f1ec-1f1e6")  # Gabon
def _():
    return ("emerald, sunny gold and cobalt horizontal stripes", hstripes(["green", "gold", "cobalt"]), "gold")

@flag("1f1ec-1f1f2")  # Gambia
def _():
    L = hstripes(["red", "pearl", "cobalt", "pearl", "green"], [6, 1, 4, 1, 6])
    return ("crimson-red, cobalt and emerald horizontal stripes divided by thin pearl-white lines", L, "pearl")

@flag("1f1ec-1f1ea")  # Georgia
def _():
    L = ncross(0.5, H / 5, "red")
    side = [(1.8 + 0.73 * (t / 7.4) ** 2, -t) for t in (7.4, 6.2, 5, 3.8, 2.6, 1.86)]
    arm = [(-1.2, -7.6), (1.2, -7.6)] + side
    arm = [(-x, y) for x, y in side[:0:-1]] + [(-side[0][0], side[0][1])] + arm
    for x, y in [P(a, b) for b in (0.2, 0.8) for a in (0.2167, 0.7833)]:
        L.append(([q for rot in (0, 90, 180, 270) for q in xf(arm, x, y, 1.0, rot)], "red", ("red", 0.3)))
    return ("a pearl-white field with a large crimson cross and four small crimson crosses with flared arms in the quarters", L, "pearl")

@flag("1f1ec-1f1ed")  # Ghana
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "gold", "green"]) + [st(cx, cy + 0.5, 11.65, "ink", 0, 0.9)]
    return ("crimson-red, sunny gold and emerald horizontal stripes with a plum-ink star at the center", L, "gold")

@flag("1f1ec-1f1ee")  # Gibraltar
def _():
    cx, cy = P(0.5, 2 / 3)

    def wall(x0, x1, top, bottom, n):
        w = (x1 - x0) / (2 * n - 1)
        pts = [(x1, bottom), (x0, bottom)]
        for i in range(n):
            pts += [(x0 + 2 * i * w, top), (x0 + (2 * i + 1) * w, top)]
            if i < n - 1:
                pts += [(x0 + (2 * i + 1) * w, top + 2), (x0 + (2 * i + 2) * w, top + 2)]
        return poly([(cx + x, cy + y) for x, y in pts], "red", ("red", 0.3))

    def door(x, y, w, h):
        r = w / 2
        return poly([(cx + x - r, cy + y)] + [(cx + x - r * math.cos(math.radians(a)), cy + y - h + r - r * math.sin(math.radians(a))) for a in range(0, 181, 15)]
                    + [(cx + x + r, cy + y)], "ink")
    L = [HB(2 / 3, 1, "red")]
    L += as_one([wall(-17, 17, -15, 4, 8), poly([(cx - 14, cy - 15), (cx + 14, cy - 15), (cx + 14, cy - 10), (cx - 14, cy - 10)], "red", ("red", 0.3)),
                 wall(-14.6, -7, -27, -12, 3), wall(7, 14.6, -27, -12, 3), wall(-5, 5, -31, -12, 3),
                 door(0, -1, 6.4, 8.6), door(-11, -1, 4.4, 6.4), door(11, -1, 4.4, 6.4), door(0, -18, 3.6, 6), door(-10.8, -17, 2.8, 5), door(10.8, -17, 2.8, 5),
                 ring(cx, cy + 4.4, 2.6, "gold", 1.6, 24), line([(cx, cy + 7), (cx, cy + 18)], "gold", 1.8),
                 line([(cx, cy + 14.4), (cx - 3.6, cy + 14.4)], "gold", 1.6), line([(cx, cy + 18), (cx - 3.6, cy + 18)], "gold", 1.6)], (cx, cy - 12))
    return ("a pearl-white upper two thirds over a crimson-red band with a red three-towered castle with dark doorways and a gold key hanging from its gate", L, "pearl")

@flag("1f1ec-1f1f7")  # Greece
def _():
    n = 9
    L = [HB(i / n, (i + 1) / n, "cobalt") for i in range(0, n, 2)]
    cw = H * 5 / n
    L.append((rect(0, 0, X0 + cw, Y0 + cw), "cobalt", None))
    ccx, ccy = X0 + cw / 2, Y0 + cw / 2
    L.append((rect(0, ccy - 4.2, X0 + cw, ccy + 4.2, 2.0), "pearl", None))
    L.append((rect(ccx - 4.2, 0, ccx + 4.2, Y0 + cw + 1, 2.0), "pearl", None))
    return ("nine cobalt and pearl-white stripes with a cobalt canton holding a white cross", [(rect(0, 0, 130, 130), "pearl", None)] + L, "pearl")

@flag("1f1ec-1f1f1")  # Greenland
def _():
    cx, cy = P(7 / 18, 0.5)
    L = [HB(0.5, 1, "red")]
    # round after the wave, yet split exactly along the stripe edge
    c = emblem.rigid_pts(circ(cx, cy, H / 3, 72), (cx, cy))
    L += [(dens(clip(c, 0, 0, 130, cy), 1.4), "red", None), (dens(clip(c, 0, cy, 130, 130), 1.4), "pearl", None)]
    return ("a pearl-white upper half over a crimson-red lower half with an off-center disc of counterchanged red and white", L, "pearl")

@flag("1f1ec-1f1e9")  # Grenada
def _():
    cx, cy = P(0.5, 0.5)
    b = 8.0
    xl, xr, yt, yb = X0 + b, X0 + W - b, Y0 + b, Y0 + H - b
    L = [poly([(xl, yt), (xr, yt), (xr, yb), (xl, yb)], "green", None, 2.0),
         poly([(xl, yt), (xr, yt), (cx, cy)], "gold", None, 2.0), poly([(xl, yb), (xr, yb), (cx, cy)], "gold", None, 2.0)]
    L.append(disc(cx, cy, 9.0, "red", ("red", 0.5), 40))
    L.append(st(cx, cy, 6.6, "gold", 0, 0.7))
    for xfr in (0.22, 0.5, 0.78):
        L.append(st(X0 + W * xfr, Y0 + 3.6, 2.8, "gold", 0, 0.3))
        L.append(st(X0 + W * xfr, Y0 + H - 3.6, 2.8, "gold", 0, 0.3))
    L += heraldry.nutmeg(*P(0.165, 0.5), 0.86)
    return ("a crimson-red border with six gold stars around gold and emerald triangles and a red disc with a gold star and a split nutmeg pod showing red mace at the hoist", L, "red")

@flag("1f1ec-1f1f5")  # Guadeloupe
def _():
    return ("cobalt, pearl-white and crimson-red vertical stripes", flaglib.france_flag(), "pearl")

@flag("1f1ec-1f1fa")  # Guam
def _():
    cx, cy = P(0.5, 0.5)
    L = [poly([(X0 + 4, Y0 + 4), (X0 + W - 4, Y0 + 4), (X0 + W - 4, Y0 + H - 4), (X0 + 4, Y0 + H - 4)], "navy", None, 2.0)]
    h, w = 18.0, 11.6
    R = (h * h + w * w) / (2 * w)
    half = [(cx + math.sqrt(R * R - (h * k / 12) ** 2) - (R - w), cy + h * k / 12) for k in range(-12, 13)]
    e = half + mir(half[1:-1], cx)
    L.append(poly(e, "azure", ("red", 2.0)))
    L += inside(e, [(halfplane_rect(cx - 13, cy + 3.4, cx + 13, cy + 19), "cobalt", None),
                    ([(cx - 13, cy + 13), (cx - 4, cy + 10.6), (cx + 3, cy + 7.4), (cx + 13, cy + 6), (cx + 13, cy + 19), (cx - 13, cy + 19)], "gold", None)])
    L += palm(cx + 0.6, cy - 0.2, 0.88, "brown", "pine", 5)
    L.append(poly([(cx - 4.4, cy), (cx - 4.4, cy + 4.6), (cx - 7.2, cy + 4.6)], "pearl", ("pearl", 0.5)))
    L.append(poly([(cx - 7.8, cy + 6), (cx - 2.6, cy + 6), (cx - 3.8, cy + 7.8), (cx - 6.6, cy + 7.8)], "brown", ("brown", 0.4)))
    L.append(poly(e, None, ("red", 2.0)))
    return ("a cobalt-indigo field with a crimson border and a pointed oval seal at the center showing a palm tree on a gold beach and a white-sailed canoe on blue water", L, "red")

# ---- batch 5 ----
@flag("1f1ec-1f1f9")  # Guatemala
def _():
    L = vstripes(["azure", "pearl", "azure"]) + heraldry.quetzal_crest(*P(0.5, 0.5), 1.08)
    return ("sky-blue, pearl-white and sky-blue vertical stripes with a green laurel wreath, crossed rifles, a scroll and a red-breasted quetzal at the center", L, "pearl")

@flag("1f1ec-1f1ec")  # Guernsey
def _():
    cx, cy = P(0.5, 0.5)
    u = H / 24
    arm = [(-1, -1), (-1, -8), (-2, -9), (2, -9), (1, -8), (1, -1)]
    gold = [q for rot in (0, 90, 180, 270) for q in xf(arm, cx, cy, u, rot)]
    # Field: the gold cross stays on the wave with the red one
    L = ncross(0.5, 6 * u, "red") + [(flaglib.Field(dens(gold, 1.4)), "gold", None)]
    return ("a pearl-white field with a crimson cross carrying a shorter sunny gold cross with flared ends", L, "pearl")

@flag("1f1ec-1f1f3")  # Guinea
def _():
    return ("crimson-red, sunny gold and emerald vertical stripes", vstripes(["red", "gold", "green"]), "gold")

@flag("1f1ec-1f1fc")  # Guinea-Bissau
def _():
    L = [(rect(X0 + W * 0.33, 0, 130, Y0 + H * 0.5), "gold", None), (rect(X0 + W * 0.33, Y0 + H * 0.5, 130, 130), "green", None),
         VB(0, 0.33, "red")]
    L.append(st(*P(0.165, 0.5), 11.5, "ink", 0, 0.9))
    return ("a crimson-red hoist band with a plum-ink star and sunny gold over emerald fly stripes", L, "gold")

@flag("1f1ec-1f1fe")  # Guyana
def _():
    L = [hoist_tri(1.0, "gold", 0.5, ("pearl", 3.6)), hoist_tri(0.5, "ink")]
    L.append(([(x - 5, y) for x, y in L[1][0]], "red", None))
    return ("an emerald field with a pearl-edged gold arrowhead and a plum-edged crimson arrowhead", L, "green")

@flag("1f1ed-1f1f9")  # Haiti
def _():
    cx, cy = P(0.5, 0.5)
    L = [HB(0, 0.5, "cobalt")]
    # the panel is part of the cloth and keeps the wave; only the arms on it turn as one piece
    x0, x1, y0, y1 = cx - 21, cx + 21, cy - 18, cy + 18
    L.append((flaglib.Field(rect(x0, y0, x1, y1 - 1)), "pearl", None))
    L.append((flaglib.Field(dens([(x0, y1), (x0, y1 - 4)] + cr([(x0, y1 - 4), (cx - 9, y1 - 8.4), (cx, y1 - 9.4), (cx + 9, y1 - 8.4), (x1, y1 - 4)], 6) + [(x1, y1)], 1.5)), "green", None))
    L += heraldry.haiti_arms(cx, cy + 0.2, 1.0)
    return ("a cobalt upper half over a crimson-red lower half with a pearl-white panel holding a palm topped by a liberty cap, a fan of blue and red flags with gold spearheads, two gold cannons, a drum and a green mound", L, "red")


@flag("1f1ed-1f1f2")  # Heard Island & McDonald Islands
def _():
    return ("a cobalt-indigo cloth with a Union Flag canton, a large white Commonwealth Star and the Southern Cross", flaglib.australia_flag(), "navy")

@flag("1f1ed-1f1f3")  # Honduras
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["sky", "pearl", "sky"])
    for dx, dy in [(0, 0), (-13, -5.4), (13, -5.4), (-13, 5.4), (13, 5.4)]:
        L.append(st(cx + dx, cy + dy, 3.5, "sky", 0, 0.4))
    return ("turquoise sky-blue, pearl-white and turquoise sky-blue horizontal stripes with five sky-blue stars on the white band", L, "pearl")

@flag("1f1ed-1f1f0")  # Hong Kong SAR China
def _():
    return ("a crimson-red field with a pearl-white bauhinia flower whose five petals turn clockwise, each marked with a red star", heraldry.bauhinia(*P(0.5, 0.5), 1.05), "red")

@flag("1f1ed-1f1fa")  # Hungary
def _():
    return ("crimson-red, pearl-white and emerald horizontal stripes", hstripes(["red", "pearl", "green"]), "pearl")

@flag("1f1ee-1f1f8")  # Iceland
def _():
    L = ncross(9 / 25, 16, "pearl") + ncross(9 / 25, 8, "red")
    return ("a cobalt field with an offset pearl-edged crimson Nordic cross", L, "navy")

@flag("1f1ee-1f1e9")  # Indonesia
def _():
    return ("crimson-red and pearl-white horizontal halves", hstripes(["red", "pearl"]), "pearl")

@flag("1f1ee-1f1f6")  # Iraq
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "pearl", "ink"]) + [heraldry.arabic("takbir_r", cx + 13.8, cy - 0.8, 0.0146, "green"), heraldry.arabic("takbir_l", cx - 13.6, cy - 0.8, 0.0137, "green")]
    return ("crimson-red, pearl-white and plum-ink horizontal stripes with the takbir in green Kufic script on the white band", L, "red")

@flag("1f1ee-1f1ea")  # Ireland
def _():
    return ("emerald, pearl-white and saffron-orange vertical stripes", vstripes(["green", "pearl", "saffron"]), "pearl")

@flag("1f1ee-1f1f2")  # Isle of Man
def _():
    cx, cy = P(0.5, 0.5)
    # one leg of the official triskelion: hip, bent knee, shin, pointed foot
    leg = [(0, 0), (45, -41), (30, -84), (13, -123), (-4, -163), (-32, -189), (-62, -183), (-76, -164), (-122, -153), (-172, -130), (-218, -118),
           (-250, -152), (-278, -174), (-291, -165), (-272, -133), (-246, -100), (-238, -76), (-222, -70), (-190, -91), (-132, -93), (-66, -112),
           (-55, -100), (-50, -23)]
    L = []
    for rot in (0, 120, 240):
        L.append(poly(xf(sm(leg, 4), cx, cy, 0.077, rot), "pearl", ("pearl", 0.6)))
        sx, sy = xf([(-226, -54)], cx, cy, 0.077, rot)[0]
        L.append(st(sx, sy, 2.4, "gold", rot, 0.6, 0.5))
    return ("a crimson-red field with a pearl-white triskelion of three bent legs with gold spurs at the heels", L, "red")

@flag("1f1ee-1f1f9")  # Italy
def _():
    return ("emerald, pearl-white and crimson-red vertical stripes", vstripes(["green", "pearl", "red"]), "pearl")

@flag("1f1ef-1f1f2")  # Jamaica
def _():
    L = [poly([P(-0.15, -0.15), P(-0.15, 1.15), P(0.5, 0.5)], "ink", None, 2.0),
         poly([P(1.15, -0.15), P(1.15, 1.15), P(0.5, 0.5)], "ink", None, 2.0),
         (dens(band(*P(-0.1, -0.1), *P(1.1, 1.1), 4.6), 2.0), "gold", None),
         (dens(band(*P(-0.1, 1.1), *P(1.1, -0.1), 4.6), 2.0), "gold", None)]
    return ("a gold saltire dividing emerald top and bottom triangles from plum-ink hoist and fly triangles", L, "green")

@flag("1f1ef-1f1f5")  # Japan
def _():
    cx, cy = P(0.5, 0.5)
    return ("a pearl-white field with a crimson-red disc at the center", [disc(cx, cy, 21.35, "red", ("red", 0.5), 72)], "pearl")

@flag("1f1ef-1f1ea")  # Jersey
def _():
    cx, cy = P(0.5, 0.31)
    L = [(dens(band(*P(-0.1, -0.1), *P(1.1, 1.1), 4.4), 2.0), "red", None),
         (dens(band(*P(-0.1, 1.1), *P(1.1, -0.1), 4.4), 2.0), "red", None)]
    sy = cy - 5.8   # the shield tip has to clear the saltire crossing
    L.append(poly(shield(cx, sy, 15.2, 18.6), "red", ("gold", 1.1)))
    for dy, k in ((-5.2, 1.08), (0.2, 1.08), (5.4, 0.85)):
        L += heraldry.lion_small(cx, sy + dy, k, "gold")
    gy = sy - 11.2
    L.append(poly([(cx - 4.3, gy + 1.9), (cx - 4.6, gy - 1.9), (cx - 2.2, gy - 0.3), (cx, gy - 2.9), (cx + 2.2, gy - 0.3), (cx + 4.6, gy - 1.9), (cx + 4.3, gy + 1.9)], "gold", ("amber", 0.6)))
    return ("a pearl-white field with a crimson saltire and a red shield with three gold lions passant under a gold crown at the top", L, "pearl")


@flag("1f1ef-1f1f4")  # Jordan
def _():
    cx, cy = P(0.15, 0.5)
    L = hstripes(["ink", "pearl", "green"]) + [hoist_tri(0.5, "red")]
    # official radius 5.1; smaller than this the star fades into the red at 16px
    L.append((sun(cx, cy, 5.7, 7, 0.5, 0), "pearl", ("pearl", 0.5)))
    return ("plum-ink, pearl-white and emerald horizontal stripes with a crimson hoist triangle holding a white seven-pointed star", L, "pearl")

# ---- batch 6 ----
@flag("1f1f0-1f1ff")  # Kazakhstan
def _():
    cx, cy = P(0.5, 0.4)
    L = [(sun(cx, cy, 15.5, 24, 0.78, 0), "gold", ("gold", 0.6)), disc(cx, cy, 10.4, "sky"), disc(cx, cy, 8.8, "gold")]
    L += heraldry.steppe_eagle(cx, cy + 20, 0.98)
    x = X0 + 9
    for yf in (0.17, 0.335, 0.5, 0.665, 0.83):
        y = Y0 + H * yf
        diamond = dens([(x, y - 5.4), (x + 3.6, y), (x, y + 5.4), (x - 3.6, y)], 1.4)
        L.append((flaglib.Field(diamond), "gold", ("gold", 0.8)))   # Field: the strip stays parallel to the hoist
    return ("a sky-blue field with a sunny gold sun and soaring eagle and a gold ornament strip at the hoist", L, "sky")

@flag("1f1f0-1f1ea")  # Kenya
def _():
    cx, cy = P(0.5, 0.5)
    k = 0.42
    at = lambda pts: [(cx + x * k, cy + y * k) for x, y in pts]
    L = hstripes(["ink", "pearl", "red", "pearl", "green"], [6, 1, 6, 1, 6])
    for sg in (-1, 1):
        dx, dy = sg * 0.5, -0.866
        spot = lambda a, b: (cx + dx * a - dy * b, cy + dy * a + dx * b)
        L.append(line([spot(-25, 0), spot(20, 0)], "pearl", 2.0))
        L.append(poly(sm([spot(a, b) for a, b in ((18, 0), (22, 2.5), (31, 0), (22, -2.5))], 5), "pearl", ("pearl", 0.4)))
    side = [(0, -48), (9, -43), (19, -24), (24, 0), (19, 24), (9, 43)]
    L.append(poly(sm(at(side + [(-x, -y) for x, y in side]), 6), "red", ("red", 0.4)))
    for sg in (-1, 1):
        L.append(poly(cr(at([(sg * 19, -24), (sg * 24.4, 0), (sg * 19, 24)]), 8) + cr(at([(sg * 19, 24), (sg * 13.5, 0), (sg * 19, -24)]), 8), "ink"))
        L.append(poly(cr(at([(0, sg * 9), (6, sg * 27), (0, sg * 46)]), 8) + cr(at([(0, sg * 46), (-6, sg * 27), (0, sg * 9)]), 8), "pearl"))
        L.append(line(at([(0, sg * 9), (0, sg * 46)]), "red", 1.2))
    L.append((ell(cx, cy, 4.4 * k, 6 * k), "pearl", None))
    return ("plum-ink, crimson-red and emerald stripes edged in pearl white with a red, ink and white Maasai shield over two crossed white spears", L, "red")


@flag("1f1f0-1f1ee")  # Kiribati
def _():
    cx, cy = P(0.5, 0.5)
    L = [(sun(cx, cy + 1, 17, 32, 0.68, 0), "gold", ("gold", 0.5))]
    crest = lambda x: -1.6 * math.cos(2 * math.pi * (x - cx) / 36)
    xs = [-2 + 2 * i for i in range(67)]
    for i in range(6):
        y0, y1 = cy + 6 * i, cy + 6 * i + 6.8   # each band runs just under the next: a deeper stack would harden the cloth edge
        foot = [(x, y1 + crest(x)) for x in xs[::-1]] if i < 5 else [(130, 130), (-2, 130)]
        L.append(([(x, y0 + crest(x)) for x in xs] + foot, "cobalt" if i % 2 else "pearl", None))
    bird = [(-134, 34), (-130, 24), (-95, 23), (-75, 13), (-55, 14), (-35, 18), (-50, 4), (-95, -10), (-140, 4), (-188, -10), (-150, -26), (-95, -31), (-40, -24),
            (5, -1), (30, -36), (60, -54), (100, -59), (187, -49), (110, -26), (85, -6), (60, 10), (145, 11), (95, 17), (138, 24), (70, 32), (10, 50), (-40, 54), (-70, 42), (-100, 30)]
    bx, by = P(0.5, 0.15)
    L.append(poly([(bx + x * 0.09, by + y * 0.09) for x, y in bird], "gold", ("gold", 0.5), 1.0))
    return ("a crimson-red upper half with a gold frigatebird flying over a rising sun of seventeen rays, above three pearl-white and three cobalt wavy sea bands", L, "red")

@flag("1f1fd-1f1f0")  # Kosovo
def _():
    cx, cy = P(0.5, 0.62)
    L = [heraldry.geo(cx, cy + 3, heraldry.KOSOVO, 25, "gold", 0.8)]
    for a in (-50, -30, -10, 10, 30, 50):
        ar = math.radians(a)
        L.append(st(cx + 29 * math.sin(ar), cy - 29 * math.cos(ar) + 2, 3.8, "pearl", 0, 0.4))
    return ("a cobalt-indigo field with a sunny gold map of Kosovo under an arc of six upright white stars", L, "navy")

@flag("1f1f0-1f1fc")  # Kuwait
def _():
    L = hstripes(["green", "pearl", "red"])
    L.append(poly([P(-0.15, -0.2), P(0.25, 0.333), P(0.25, 0.667), P(-0.15, 1.2)], "ink", None, 2.0))
    return ("emerald, pearl-white and crimson-red horizontal stripes with a plum-ink trapezoid at the hoist", L, "pearl")

@flag("1f1f0-1f1ec")  # Kyrgyzstan
def _():
    cx, cy = P(0.5, 0.5)
    R = 11.4
    L = [(sun(cx, cy, 23.5, 40, 0.66, 0), "gold", ("gold", 0.4)), ring(cx, cy, R + 0.6, "red", 1.3)]
    for sg in (-1, 1):
        ox, oy = cx + sg * 1.15 * R, cy + 1.35 * R
        for r in (1.68 * R, 1.89 * R, 2.10 * R):
            arc = [(ox + r * math.cos(math.radians(a)), oy + r * math.sin(math.radians(a))) for a in range(0, 360)]
            arc = sorted((p for p in arc if math.dist(p, (cx, cy)) < R + 0.4), key=lambda p: p[1])
            L.append(line(arc, "red", 1.2))
    return ("a crimson-red field with a sunny gold forty-rayed sun whose center holds a tunduk roof ring of two crossing sets of three curved bars", L, "red")


@flag("1f1f1-1f1e6")  # Laos
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "cobalt", "red"], [1, 2, 1]) + [disc(cx, cy, 14, "pearl", ("pearl", 0.5), 56)]
    return ("crimson-red, cobalt and crimson-red horizontal stripes with a pearl-white disc at the center", L, "red")

@flag("1f1f1-1f1fb")  # Latvia
def _():
    return ("carmine, pearl-white and carmine horizontal stripes", hstripes(["wine", "pearl", "wine"], [2, 1, 2]), "wine")

@flag("1f1f1-1f1e7")  # Lebanon
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "pearl", "red"], [1, 2, 1]) + heraldry.cedar(cx, cy - 0.5, 0.88)
    return ("crimson-red, wide pearl-white and crimson-red stripes with a broad flat-layered green cedar tree reaching both red stripes", L, "pearl")


@flag("1f1f1-1f1f8")  # Lesotho
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["cobalt", "pearl", "green"], [3, 4, 3])
    k = "ink"
    up = lambda pts: [(cx + x * 1.12, cy + y * 1.12) for x, y in pts]
    loop = up(ell(0, -7.6, 2.5, 3.5, 0, 28))
    L.append((loop + [loop[0]], None, (k, 1.9), "o"))
    L.append(line(up([(0, -7.6), (0, -2)]), k, 1.5))
    cone = cr(up([(1.6, -4.4), (4.8, 1.2), (10.4, 7.2)]), 6)
    base = cr(up([(10.4, 7.2), (5.6, 9.4), (0, 10.2), (-5.6, 9.4), (-10.4, 7.2)]), 6)
    L.append(poly(cone + base + mir(cone, cx), k, (k, 1.0)))
    L.append(line(up([(-8.2, 5.6), (0, 7.8), (8.2, 5.6)]), "pearl", 1.2, True))
    return ("cobalt, pearl-white and emerald horizontal stripes with a plum-ink conical Basotho hat with a looped top and a pale line along its brim on the white band", L, "pearl")


@flag("1f1f1-1f1f7")  # Liberia
def _():
    L = [HB(i / 11.0, (i + 1) / 11.0, "pearl") for i in range(1, 11, 2)]
    cw = H * 5 / 11.0
    L.append((rect(0, 0, X0 + cw, Y0 + cw), "cobalt", None))
    L.append(st(X0 + cw / 2, Y0 + cw / 2, 10.5, "pearl", 0, 0.8))
    return ("eleven crimson and pearl-white stripes with a cobalt canton holding a white star", L, "red")

@flag("1f1f1-1f1fe")  # Libya
def _():
    cx, cy = P(0.5, 0.5)
    # ink ends just under its neighbours and the base is pearl: no dark line along the red and green edges (§12.10)
    L = [HB(0.23, 0.77, "ink"), HB(0, 0.25, "red"), HB(0.75, 1, "green")]
    L.append((dens(crescent((cx - 2.2, cy), 9.5, (cx + 1.2, cy), 8.0), 1.0), "pearl", ("pearl", 0.6)))
    L.append(st(cx + 5.6, cy, 5.6, "pearl", 72, 0.5))
    return ("crimson-red, plum-ink and emerald horizontal stripes with a pearl-white crescent and star on the black band", L, "pearl")

@flag("1f1f1-1f1ee")  # Liechtenstein
def _():
    cx, cy = P(0.195, 0.26)
    L = hstripes(["cobalt", "red"])
    dome = [(-8, 3), (-9.2, -0.6), (-7.4, -4), (-3.6, -4.8), (0, -3.4)]
    at = lambda pts: [(cx + x, cy + y) for x, y in pts]
    arch = cr(at(dome), 6)
    L.append(poly(arch + mir(arch, cx), "saffron"))
    L += [line(arch, "gold", 1.9), line(mir(arch, cx), "gold", 1.9), line(at([(0, -3.4), (0, 3)]), "gold", 1.7)]
    L.append(poly(at([(-7.4, 8), (-10.4, 2.2), (-6.6, 3), (-5, 1), (-2.4, 3), (0, 0.8), (2.4, 3), (5, 1), (6.6, 3), (10.4, 2.2), (7.4, 8)]), "gold", ("gold", 1.0)))
    L += [disc(cx, cy - 4.4, 1.7, "gold"), line(at([(0, -5), (0, -9.4)]), "gold", 1.4), line(at([(-1.9, -7.6), (1.9, -7.6)]), "gold", 1.4)]
    return ("a cobalt upper half over a crimson-red lower half with a sunny gold princely crown, arched and topped by a cross, in the upper hoist", L, "red")

# ==== END FLAGS ====

# ---------------------------------------------------------------- runner
def read_names():
    out = {}
    for ln in open(os.path.join(HERE, "lane_A.txt"), encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln: continue
        stem, nm = ln.split("\t")
        out[stem] = nm.replace("flag: ", "", 1)
    return out

def title_codes(stem):
    cps = []
    for part in stem.split("-"):
        cps.append("U+" + part.upper())
    return " ".join(cps)

def keys_used(layers, base):
    used = []
    for it in layers:
        for k in (it[1], it[2][0] if it[2] else None):
            if k and k not in used: used.append(k)
    if base != "pearl" and base not in used: used.append(base)
    return used

def run(filters):
    names = read_names()
    n = 0
    for stem, nm in names.items():
        if stem not in FLAGS: continue
        if filters and not any(f in stem or f.lower() in nm.lower() for f in filters): continue
        desc, layers, base = FLAGS[stem]()
        layers = emblem.settle(stem, layers)
        title = f"Flag: {nm} ({title_codes(stem)})"
        full = f"Sillymoji flag of {nm} emoji: a softly waving cloth with {desc}, with soft wave shading and periwinkle hem."
        full = full.replace("&", "and")
        title = title.replace("&", "and")
        flaglib.build(stem, title, full, layers, keys_used(layers, base), base=base)
        n += 1
    print("generated", n, "of", len(names), "listed;", len(FLAGS), "defined")

if __name__ == "__main__":
    run(sys.argv[1:])
