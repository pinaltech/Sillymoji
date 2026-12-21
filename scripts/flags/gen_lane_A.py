"""Lane A flag generator (Albania .. Liechtenstein). Writes src/10-flags/<stem>.svg via flaglib.build().

Usage: python3 gen_lane_A.py [stem-or-name-substring ...]   (no args = all 125)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flaglib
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
    return [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h * 0.06),
            (cx + w * 0.38, cy + h * 0.28), (cx + w * 0.16, cy + h * 0.45), (cx, cy + h / 2),
            (cx - w * 0.16, cy + h * 0.45), (cx - w * 0.38, cy + h * 0.28), (cx - w / 2, cy + h * 0.06)]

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

def lion(cx, cy, s, key):
    """Rampant lion silhouette facing left."""
    out = [(ell(cx, cy, 3.6 * s, 6.2 * s, 18), key, (key, 0.5)),
           (circ(cx - 2.2 * s, cy - 7.4 * s, 2.7 * s, 24), key, (key, 0.4)),
           (ell(cx - 5 * s, cy - 2.5 * s, 3.2 * s, 1.3 * s, -35), key, (key, 0.3)),
           (ell(cx - 3 * s, cy + 6.5 * s, 3.4 * s, 1.3 * s, 20), key, (key, 0.3)),
           line([(cx + 3 * s, cy + 4 * s), (cx + 7 * s, cy), (cx + 5 * s, cy - 6 * s)], key, 1.5 * s, True)]
    return out

def sine_band(yc, hw, amp=2.0, wl=24.0, ph=0.0):
    xs = [-10 + 3.0 * i for i in range(0, 48)]
    top = [(x, yc - hw + amp * math.sin(2 * math.pi * x / wl + ph)) for x in xs]
    bot = [(x, yc + hw + amp * math.sin(2 * math.pi * x / wl + ph)) for x in xs][::-1]
    return top + bot

def wave_line(yc, key, w, amp=2.0, wl=24.0, ph=0.0, x0=-10, x1=135):
    xs = [x0 + 3.0 * i for i in range(int((x1 - x0) / 3) + 1)]
    return (dens([(x, yc + amp * math.sin(2 * math.pi * x / wl + ph)) for x in xs], 3.0, closed=False), None, (key, w), "o")

def tower(x, yb, w, h, key, taper=0.35):
    return poly([(x - w / 2, yb), (x - w / 2, yb - h * 0.4), (x - w * taper / 2, yb - h * 0.85),
                 (x, yb - h), (x + w * taper / 2, yb - h * 0.85), (x + w / 2, yb - h * 0.4), (x + w / 2, yb)],
                key, (key, 0.6))

def ring_stars(cx, cy, r, n, R, key, rot0=0, ow=0.4):
    out = []
    for i in range(n):
        a = math.radians(rot0 + 360 * i / n)
        out.append(st(cx + r * math.sin(a), cy - r * math.cos(a), R, key, 360 * i / n + rot0, ow))
    return out

# ---------------------------------------------------------------- common flag bodies
def france_body():
    return vstripes(["cobalt", "pearl", "red"])

def netherlands_body():
    return hstripes(["red", "pearl", "cobalt"])

def australia_body():
    L = ujack_canton()
    L.append((sun(fx(0.25), fy(0.76), 11, 7, 0.5), "pearl", ("pearl", 0.6)))
    for x, y, R in [(0.76, 0.13, 5.4), (0.62, 0.44, 5.0), (0.90, 0.36, 5.0), (0.76, 0.85, 5.8)]:
        L.append((sun(fx(x), fy(y), R, 7, 0.5), "pearl", ("pearl", 0.5)))
    L.append((star(fx(0.83), fy(0.62), 2.7), "pearl", ("pearl", 0.4)))
    return L

def biot_body():
    L = []
    for i in range(7):
        L.append((dens(sine_band(Y0 + 3.2 + 12.0 * i, 3.4, 2.0, 24.0, 0.0), 2.0), "cobalt", None))
    L += ujack_canton()
    cx, cy = P(0.76, 0.58)
    L.append((ell(cx, cy, 10.5, 15.5), "pearl", ("pearl", 0.8)))
    L += palm(cx, cy + 2, 1.35, "brown", "pine")
    # small crown above the palm
    gx, gy = cx, cy - 17
    L.append(poly([(gx - 5, gy + 3), (gx - 5, gy - 2), (gx - 2.5, gy + 0.2), (gx, gy - 3), (gx + 2.5, gy + 0.2),
                   (gx + 5, gy - 2), (gx + 5, gy + 3)], "gold", ("gold", 0.6)))
    return L

# ================================================================ FLAGS (alphabetical)
# ---- batch 1 ----
@flag("1f1e6-1f1f1")  # Albania
def _():
    cx, cy = P(0.5, 0.53)
    ink = "ink"; k = 1.1
    L = []
    wing = [(3, -1), (9, -7), (15, -12), (21, -17), (24, -10), (20.5, -9), (24, -3), (19, -4), (20, 3), (14, 0), (12, 6), (7.5, 1.5), (3, 3.5)]
    for sgn in (1, -1):
        w = sm([(cx + sgn * x * k, cy + y * k) for x, y in wing][::sgn], 4)
        L.append(poly(w, ink, (ink, 1.0)))
        L.append(line([(cx + sgn * 2 * k, cy - 2 * k), (cx + sgn * 2.8 * k, cy - 7 * k), (cx + sgn * 4 * k, cy - 11 * k)], ink, 3.0, True))
        L.append(poly([(cx + sgn * 6.4 * k, cy - 14.6 * k), (cx + sgn * 12.4 * k, cy - 13.6 * k), (cx + sgn * 7.4 * k, cy - 11.2 * k)], ink, (ink, 0.5)))
        L.append((circ(cx + sgn * 4.4 * k, cy - 13.4 * k, 3.1 * k, 20), ink, (ink, 0.4)))
    L.append((ell(cx, cy + 1.5 * k, 5.2 * k, 9 * k), ink, (ink, 0.6)))
    L.append(poly(sm([(cx - 4 * k, cy + 8 * k), (cx + 4 * k, cy + 8 * k), (cx + 6.5 * k, cy + 16 * k), (cx, cy + 19 * k), (cx - 6.5 * k, cy + 16 * k)], 4), ink, (ink, 0.8)))
    for sgn in (1, -1):
        for fx_, fy_, tx_, ty_ in ((9, -9, 18, -11), (10, -4, 20, -5), (9.5, 1, 18, 2.5)):
            L.append(line([(cx + sgn * fx_ * k, cy + fy_ * k), (cx + sgn * tx_ * k, cy + ty_ * k)], "red", 1.0, True))
        for tx_ in (-3, 0, 3):
            L.append(line([(cx + sgn * (4 + tx_ * 0.4) * k, cy + 16 * k), (cx + sgn * (5 + tx_) * k, cy + 22 * k)], ink, 1.8, True))
        L.append(line([(cx + sgn * 4.4 * k, cy - 13.4 * k), (cx + sgn * 11 * k, cy - 12.4 * k)], "red", 0.9, True))
    L.append(line([(cx - 3 * k, cy + 10 * k), (cx, cy + 14 * k), (cx + 3 * k, cy + 10 * k)], "red", 1.0, True))
    return ("a crimson-red field with a plum-ink double-headed eagle at the center, with feathered spread wings, two hooked beaks and clawed talons", L, "red")

@flag("1f1e9-1f1ff")  # Algeria
def _():
    cx, cy = P(0.5, 0.5)
    L = [VB(0, 0.5, "green")]
    L.append((dens(crescent((cx - 2.2, cy), 16.5, (cx + 2.8, cy), 13.2), 1.2), "red", ("red", 0.8)))
    L.append(st(cx + 6.5, cy, 8.4, "red", 72, 0.8))
    return ("an emerald hoist half and a pearl-white fly half with a crimson crescent and five-pointed star at the center", L, "pearl")

@flag("1f1e6-1f1f8")  # American Samoa
def _():
    cx, cy = P(0.6, 0.5)
    L = [poly([P(0.0, 0.5), P(1.25, -0.125), P(1.25, 1.125)], "pearl", ("red", 3.6), 2.0)]
    a = "amber"; k = 1.2
    L.append(line([(cx - 13 * k, cy + 11 * k), (cx + 14 * k, cy - 10 * k)], "ink", 1.7))
    L.append((ell(cx + 1 * k, cy + 1.5 * k, 9 * k, 4.4 * k, -12), a, (a, 0.6)))
    L.append((ell(cx + 8 * k, cy - 5.5 * k, 8 * k, 3.0 * k, -48), a, (a, 0.5)))
    L.append((ell(cx - 1 * k, cy - 6 * k, 6.5 * k, 2.4 * k, 28), a, (a, 0.5)))
    L.append(poly([(cx + 9 * k, cy + 1.5 * k), (cx + 17 * k, cy + 5 * k), (cx + 9 * k, cy + 6 * k)], a, (a, 0.5)))
    L.append((circ(cx - 8 * k, cy - 1.4 * k, 3.3 * k, 20), "saffron", ("saffron", 0.4)))
    L.append(poly([(cx - 10.8 * k, cy - 2.6 * k), (cx - 15 * k, cy - 0.6 * k), (cx - 10.6 * k, cy + 0.5 * k)], "gold", ("gold", 0.5)))
    return ("a cobalt-indigo field with a crimson-edged pearl-white triangle pointing to the hoist and an amber eagle holding a staff", L, "navy")

@flag("1f1e6-1f1e9")  # Andorra
def _():
    cx, cy = P(0.5, 0.5)
    L = vstripes(["cobalt", "gold", "red"], [8, 11, 8])
    sh = shield(cx, cy, 17, 21)
    L.append(poly(sh, "gold", ("red", 1.5)))
    L += inside(sh, [
        (halfplane_rect(cx - 9, cy - 11, cx - 0.4, cy - 0.5), "red", None),
        (halfplane_rect(cx + 2.0, cy - 11, cx + 3.6, cy - 0.5), "red", None),
        (halfplane_rect(cx + 5.0, cy - 11, cx + 6.6, cy - 0.5), "red", None),
        (halfplane_rect(cx - 9, cy + 0.5, cx - 6, cy + 11), "red", None),
        (halfplane_rect(cx - 3.2, cy + 0.5, cx - 0.4, cy + 11), "red", None),
        (halfplane_rect(cx + 1.0, cy + 0.5, cx + 3.0, cy + 11), "red", None),
        (halfplane_rect(cx + 5.0, cy + 0.5, cx + 7, cy + 11), "red", None)])
    L.append(poly([(cx - 8.5, cy - 0.2), (cx + 8.5, cy - 0.2), (cx + 8.5, cy + 0.9), (cx - 8.5, cy + 0.9)], "red", None))
    return ("a vertical tricolor of cobalt, sunny gold and crimson with a simplified striped coat-of-arms shield at the center", L, "gold")

@flag("1f1e6-1f1f4")  # Angola
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "ink"])
    L.append((dens([(cx + 11.5 * math.cos(math.radians(a)), cy + 1 + 11.5 * math.sin(math.radians(a))) for a in range(20, 161, 10)], 2, False), None, ("gold", 3.4), "o"))
    for a in range(30, 151, 20):
        ar = math.radians(a)
        L.append(line([(cx + 11.5 * math.cos(ar), cy + 1 + 11.5 * math.sin(ar)), (cx + 15 * math.cos(ar), cy + 1 + 15 * math.sin(ar))], "gold", 2.4))
    L.append(line([(cx - 13, cy + 10), (cx - 3, cy + 4), (cx + 6, cy - 3), (cx + 14, cy - 11)], "gold", 2.6, True))
    L.append(st(cx - 2, cy - 4, 7.2, "gold", 0, 0.8))
    return ("a crimson-red upper band over a plum-ink lower band with a sunny gold half-cogwheel, machete and star emblem", L, "ink")

@flag("1f1e6-1f1ee")  # Anguilla
def _():
    L = ujack_canton()
    cx, cy = P(0.76, 0.5)
    disc_pts = circ(cx, cy, 13.5, 48)
    L.append(poly(disc_pts, "pearl", ("pearl", 0.8)))
    L += inside(disc_pts, [(halfplane_rect(cx - 15, cy + 5.5, cx + 15, cy + 15), "aqua", None)])
    L.append(wave_line(cy + 5.5, "aqua", 1.8, 1.0, 9.0, x0=cx - 14, x1=cx + 14))
    for ang in (90, 210, 330):
        ar = math.radians(ang)
        ex, ey = cx + 5.2 * math.cos(ar), cy - 1.5 + 5.2 * math.sin(ar)
        L.append(line([(ex - 3, ey + 1.4), (ex - 0.5, ey - 1.8), (ex + 3, ey - 0.4)], "saffron", 2.4, True))
    return ("a cobalt-indigo ensign with a Union Flag canton and a pearl disc badge of three saffron dolphins above aqua sea", L, "navy")

@flag("1f1e6-1f1f6")  # Antarctica
def _():
    cx, cy = P(0.52, 0.55)
    k = 0.92
    body = [(-22, -2), (-20, -12), (-12, -17), (-4, -15), (2, -19), (12, -17), (20, -12), (23, -4), (19, 3), (22, 9), (14, 15), (6, 12), (2, 18), (-6, 17), (-10, 12), (-18, 14), (-22, 8), (-24, 3)]
    pts = sm([(cx + x * k, cy + y * k * 0.95) for x, y in body], 6)
    pen = [(-20, -12), (-26, -18), (-31, -26), (-34, -33), (-31, -32), (-27, -24), (-23, -17), (-17, -10)]
    L = [poly(pts, "pearl", ("pearl", 1.2), 1.5)]
    L.append(poly(sm([(cx + x * k, cy + y * k) for x, y in pen], 4), "pearl", ("pearl", 1.0), 1.4))
    for x, y, r in ((-33, -22, 1.6), (-28, -30, 1.3), (-36, -28, 1.0)):
        L.append((circ(cx + x * k, cy + y * k, r, 14), "pearl", ("pearl", 0.4)))
    # shaded ice shelves and sea inlets
    L.append(poly(sm([(cx + x * k, cy + y * k) for x, y in ((2, 14), (6, 12), (14, 15), (12, 18), (6, 19))], 3), "cobalt", None, 1.4))
    L.append(poly(sm([(cx + x * k, cy + y * k) for x, y in ((-10, -14), (-4, -15), (-2, -9), (-8, -8))], 3), "cobalt", None, 1.4))
    for dx, dy, ex, ey in ((-14, -4, -4, 2), (2, -8, 12, -2), (8, 2, 16, 6), (-10, 6, -2, 10)):
        L.append(line([(cx + dx * k, cy + dy * k), (cx + ex * k, cy + ey * k)], "silver", 0.9, True))
    return ("a sky-cobalt field with a pearl-white silhouette of the Antarctic continent at the centre: a rounded mass with the long Antarctic Peninsula reaching up-left, two dark-blue ice-shelf inlets and fine ice-sheet ridge lines", L, "sky")

@flag("1f1e6-1f1ec")  # Antigua & Barbuda
def _():
    def vt(ya, yb):
        xl = lambda y: 0.5 * y; xr = lambda y: 1 - 0.5 * y
        return [P(xl(ya), ya), P(xr(ya), ya), P(xr(yb), yb), P(xl(yb), yb)]
    top = -0.16
    L = [poly(vt(top, 0.42), "ink", None, 2.0)]
    scx, scy = P(0.5, 0.42)
    L.append((sun(scx, scy, 21.5, 7, 0.48, 0), "gold", ("gold", 0.8)))
    L.append(poly(vt(0.42, 0.62), "cobalt", None, 2.0))
    L.append(poly([P(0.5 * 0.62, 0.62), P(1 - 0.5 * 0.62, 0.62), P(0.5, 1.0), P(0.5, 1.0)], "pearl", None, 2.0))
    L[-1] = poly([P(0.31, 0.62), P(0.69, 0.62), P(0.52, 1.04), P(0.48, 1.04)], "pearl", None, 2.0)
    return ("a crimson-red field with an inverted triangle of plum-ink, cobalt and pearl bands and a rising sunny gold sun", L, "red")

@flag("1f1e6-1f1f7")  # Argentina
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["azure", "pearl", "azure"])
    L.append((sun(cx, cy, 11.5, 16, 0.68, 0), "gold", ("gold", 0.6)))
    L.append(disc(cx, cy, 5.2, "saffron", ("saffron", 0.4), 24))
    return ("a sky-blue, pearl-white, sky-blue horizontal tricolor with a sunny gold Sun of May at the center", L, "azure")

@flag("1f1e6-1f1f2")  # Armenia
def _():
    return ("crimson-red, cobalt and saffron-orange horizontal stripes", hstripes(["red", "cobalt", "saffron"]), "red")

@flag("1f1e6-1f1fc")  # Aruba
def _():
    L = [HB(0.66, 0.77, "gold"), HB(0.83, 0.94, "gold")]
    x, y = P(0.15, 0.2)
    L.append(star4(x, y, 13.2, "pearl", 0, 0.34, 0.8))
    L.append(star4(x, y, 10.4, "red", 0, 0.34, 0.6))
    return ("a sky-blue field with two sunny gold stripes low on the cloth and a crimson four-pointed star with a pearl-white edge in the upper hoist corner", L, "sky")

@flag("1f1e6-1f1e8")  # Ascension Island
def _():
    L = ujack_canton()
    cx, cy = P(0.76, 0.52)
    sh = shield(cx, cy, 20, 25)
    L.append(poly(sh, "azure", ("pearl", 1.4)))
    L += inside(sh, [([(cx - 4, cy + 2), (cx + 3, cy - 9), (cx + 11, cy + 2)], "green", None),
                     (halfplane_rect(cx - 12, cy + 2, cx + 12, cy + 14), "cobalt", None)])
    L.append(wave_line(cy + 6.5, "pearl", 1.3, 0.9, 7.0, x0=cx - 8, x1=cx + 8))
    return ("a cobalt-indigo ensign with a Union Flag canton and a pearl-rimmed shield badge showing a green mountain over sea", L, "navy")

@flag("1f1e6-1f1f9")  # Austria
def _():
    return ("crimson-red, pearl-white and crimson-red horizontal stripes", hstripes(["red", "pearl", "red"]), "red")

# ---- batch 2 ----
@flag("1f1e6-1f1ff")  # Azerbaijan
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["cobalt", "red", "green"])
    L.append((dens(crescent((cx - 2.6, cy), 8.8, (cx + 0.3, cy), 7.2), 1.0), "pearl", ("pearl", 0.6)))
    L.append((sun(cx + 6.8, cy, 5.2, 8, 0.5, 0), "pearl", ("pearl", 0.5)))
    return ("cobalt, crimson-red and emerald horizontal stripes with a pearl-white crescent and eight-pointed star on the red band", L, "red")

@flag("1f1e7-1f1f8")  # Bahamas
def _():
    L = hstripes(["aqua", "gold", "aqua"])
    L.append(hoist_tri(0.42, "ink", 0.5, ("ink", 1.0)))
    return ("aquamarine, sunny gold and aquamarine horizontal stripes with a plum-ink triangle at the hoist", L, "gold")

@flag("1f1e7-1f1ed")  # Bahrain
def _():
    pts = [P(-0.2, -0.2)]
    tips = [0.1, 0.3, 0.5, 0.7, 0.9]
    xv, xt = 0.27, 0.44
    pts.append(P(xv, -0.2)); pts.append(P(xv, 0.0))
    for i, ty in enumerate(tips):
        pts.append(P(xt, ty)); pts.append(P(xv, ty + 0.1))
    pts.append(P(xv, 1.2)); pts.append(P(-0.2, 1.2))
    L = [poly(pts, "pearl", ("pearl", 0.8), 2.0)]
    return ("a crimson-red field with a pearl-white hoist band edged by five white triangular teeth", L, "red")

@flag("1f1e7-1f1e9")  # Bangladesh
def _():
    cx, cy = P(0.46, 0.5)
    L = [disc(cx, cy, 14, "red", ("red", 0.6), 60)]
    return ("a deep green field with a crimson-red disc set slightly toward the hoist", L, "pine")

@flag("1f1e7-1f1e7")  # Barbados
def _():
    cx, cy = P(0.5, 0.5)
    L = vstripes(["cobalt", "gold", "cobalt"])
    k = "ink"
    L.append(line([(cx - 7, cy - 9), (cx - 7.4, cy - 1), (cx - 4, cy + 4), (cx, cy + 5), (cx + 4, cy + 4), (cx + 7.4, cy - 1), (cx + 7, cy - 9)], k, 2.4, True))
    L.append(line([(cx, cy - 13), (cx, cy + 14)], k, 2.4))
    for dx in (-7, 0, 7):
        L.append(poly([(cx + dx - 3.4, cy - 7.5 - (4 if dx == 0 else 0)), (cx + dx, cy - 14.5 - (4 if dx == 0 else 0)), (cx + dx + 3.4, cy - 7.5 - (4 if dx == 0 else 0))], k, (k, 0.6)))
    return ("cobalt, sunny gold and cobalt vertical stripes with a plum-ink broken trident on the gold band", L, "gold")

@flag("1f1e7-1f1fe")  # Belarus
def _():
    L = [HB(0.66, 1, "green"), VB(0, 0.11, "pearl")]
    x = X0 + W * 0.055
    for yf in (0.1, 0.3, 0.5, 0.7, 0.9):
        y = Y0 + H * yf
        L.append(poly([(x, y - 6), (x + 4.4, y), (x, y + 6), (x - 4.4, y)], "red", ("red", 0.8)))
    return ("a crimson-red upper two thirds over a green lower third with a pearl-white hoist strip of red diamond ornaments", L, "red")

@flag("1f1e7-1f1ea")  # Belgium
def _():
    return ("plum-ink, sunny gold and crimson-red vertical stripes", vstripes(["ink", "gold", "red"]), "gold")

@flag("1f1e7-1f1ff")  # Belize
def _():
    cx, cy = P(0.5, 0.5)
    L = [HB(0, 0.11, "red"), HB(0.89, 1, "red"), disc(cx, cy, 17, "pearl", ("pearl", 0.6)),
         ring(cx, cy, 13.8, "green", 3.0)]
    sh = shield(cx, cy, 11, 13)
    L.append(poly(sh, "amber", ("amber", 0.8)))
    L += inside(sh, [(halfplane_rect(cx - 7, cy - 7, cx + 7, cy - 1), "cobalt", None)])
    return ("a cobalt field with crimson stripes top and bottom and a pearl-white disc holding a green wreath and a small shield", L, "navy")

@flag("1f1e7-1f1ef")  # Benin
def _():
    L = [(rect(X0 + W * 0.4, 0, 130, Y0 + H * 0.5), "gold", None), (rect(X0 + W * 0.4, Y0 + H * 0.5, 130, 130), "red", None),
         VB(0, 0.4, "green")]
    return ("an emerald hoist band with a sunny gold upper fly stripe and a crimson-red lower fly stripe", L, "gold")

@flag("1f1e7-1f1f2")  # Bermuda
def _():
    L = ujack_canton()
    cx, cy = P(0.77, 0.52)
    sh = shield(cx, cy, 21, 26)
    L.append(poly(sh, "pearl", ("pearl", 1.4)))
    L += inside(sh, [(halfplane_rect(cx - 12, cy + 7, cx + 12, cy + 14), "green", None)])
    L += lion(cx, cy - 1.5, 1.0, "red")
    return ("a crimson-red ensign with a Union Flag canton and a pearl shield holding a crimson lion above green ground", L, "red")

@flag("1f1e7-1f1f9")  # Bhutan
def _():
    L = [poly([P(-0.2, 1.2), P(1.2, -0.2), P(1.2, 1.2)], "saffron", None, 2.0)]
    A = P(0.12, 0.90); B = P(0.80, 0.22)
    dx, dy = B[0] - A[0], B[1] - A[1]; ln = math.hypot(dx, dy); nx, ny = -dy / ln, dx / ln
    wv = lambda t: (A[0] + dx * t + nx * 8 * math.sin(2 * math.pi * 1.5 * t), A[1] + dy * t + ny * 8 * math.sin(2 * math.pi * 1.5 * t))
    pts = [wv(i / 14) for i in range(15)]
    for kk, ww in (("amber", 1.4), ("pearl", 0)):
        L.append(line(pts[0:6], kk, 3.0 + ww, True)); L.append(line(pts[4:11], kk, 5.6 + ww, True)); L.append(line(pts[9:15], kk, 7.2 + ww, True))
    # spines along the back, claws and scales
    for t in (0.22, 0.34, 0.46, 0.58, 0.70):
        mx, my = wv(t)
        L.append(poly([(mx - 2.6, my - 4.8), (mx + 2.6, my - 5.6), (mx, my - 10)], "pearl", ("pearl", 0.4)))
    for t in (0.30, 0.62):
        mx, my = wv(t)
        for sg in (-1, 1):
            L.append(line([(mx + sg * 2, my + sg * 2), (mx + sg * 6, my + sg * 7), (mx + sg * 10, my + sg * 7)], "pearl", 2.0, True))
            for q in (-1, 0, 1):
                L.append(line([(mx + sg * 10, my + sg * 7), (mx + sg * (13 + q), my + sg * (8 + q * 2.4))], "pearl", 1.0, True))
    hx, hy = pts[-1]
    L.append(poly(sm([(hx - 7, hy - 3), (hx - 3, hy - 8), (hx + 5, hy - 8), (hx + 9, hy - 3), (hx + 8, hy + 3), (hx - 1, hy + 4), (hx - 8, hy + 3)], 4), "pearl", ("pearl", 0.8)))
    L.append(poly([(hx - 8, hy - 1), (hx - 15, hy - 2), (hx - 14, hy + 2), (hx - 7, hy + 3)], "pearl", ("pearl", 0.6)))
    L.append(poly([(hx - 2, hy - 8), (hx + 1, hy - 14), (hx + 4, hy - 8)], "pearl", ("pearl", 0.5)))
    L.append(poly([(hx + 4, hy - 8), (hx + 9, hy - 13), (hx + 8, hy - 6)], "pearl", ("pearl", 0.5)))
    L.append(line([(hx + 8, hy - 2), (hx + 15, hy - 5), (hx + 17, hy - 1)], "pearl", 1.4, True))
    L.append(line([(hx - 14, hy + 1), (hx - 22, hy + 4), (hx - 24, hy + 9)], "pearl", 1.2, True))
    L.append((circ(hx + 1, hy - 3, 1.5, 12), "saffron", None))
    L.append((circ(hx - 24, hy + 9, 1.7, 12), "pearl", ("pearl", 0.4)))
    return ("a sunny gold upper-hoist half and a saffron-orange lower-fly half divided on the diagonal with a pearl-white dragon with a horned head, open jaws, whiskers, spines and clawed feet", L, "gold")

@flag("1f1e7-1f1f4")  # Bolivia
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "gold", "green"])
    e = ell(cx, cy, 8.0, 9.4)
    L.append(poly(e, "amber", ("amber", 1.0)))
    L += inside(e, [(halfplane_rect(cx - 9, cy - 10, cx + 9, cy + 1), "azure", None),
                    (halfplane_rect(cx - 9, cy + 1, cx + 9, cy + 10), "green", None),
                    ([(cx - 5, cy + 1), (cx, cy - 6), (cx + 5, cy + 1)], "amber", None)])
    return ("crimson-red, sunny gold and emerald horizontal stripes with a small oval coat-of-arms at the center", L, "gold")

@flag("1f1e7-1f1e6")  # Bosnia & Herzegovina
def _():
    L = [poly([P(0.192, -0.15), P(0.79, -0.15), P(0.79, 1.03)], "gold", ("gold", 0.8), 2.0)]
    a = P(0.27, 0.0); b = P(0.79, 1.0)
    dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy); nx, ny = dy / ln, -dx / ln
    for i in range(9):
        t = i / 8.0 + 0.0
        L.append(st(a[0] + dx * t - nx * 5.2, a[1] + dy * t - ny * 5.2, 3.4, "pearl", 0, 0.4))
    return ("a cobalt-indigo field with a sunny gold right triangle whose diagonal edge carries a row of white stars", L, "navy")

@flag("1f1e7-1f1fc")  # Botswana
def _():
    L = [HB(0.34, 0.66, "pearl"), HB(0.385, 0.615, "ink")]
    return ("a sky-blue field with a central plum-ink stripe edged in pearl white", L, "azure")

@flag("1f1e7-1f1fb")  # Bouvet Island
def _():
    L = ncross(0.34, 13, "pearl") + ncross(0.34, 7, "cobalt")
    return ("a crimson-red field with an offset pearl-white Nordic cross containing a cobalt cross", L, "red")

@flag("1f1e7-1f1f7")  # Brazil
def _():
    cx, cy = P(0.5, 0.5)
    L = [poly([P(0.5, 0.07), P(0.91, 0.5), P(0.5, 0.93), P(0.09, 0.5)], "gold", ("gold", 1.0), 2.0),
         disc(cx, cy, 17, "cobalt", ("cobalt", 0.5), 60)]
    arc = [(cx + (i / 6 - 1) * 14.4, cy + 2.2 + 3.0 * (i / 6 - 1) - 5.2 * (1 - (i / 6 - 1) ** 2)) for i in range(13)]
    L.append(line(arc, "pearl", 2.8, True))
    for dx, dy in [(5.5, -9.0), (-8.0, 5.5), (-3.5, 9.5), (2.0, 6.5), (5.0, 10.5), (-1.0, 3.0), (9.5, 8.0)]:
        L.append(st(cx + dx, cy + dy, 1.4, "pearl", 0, 0.2))
    return ("an emerald field with a sunny gold rhombus holding a cobalt globe crossed by an upward-arching pearl-white banner", L, "green")

@flag("1f1ee-1f1f4")  # British Indian Ocean Territory
def _():
    return ("pearl-white and cobalt wavy stripes with a Union Flag canton and a green palm tree under a gold crown", biot_body(), "pearl")

@flag("1f1fb-1f1ec")  # British Virgin Islands
def _():
    L = ujack_canton()
    cx, cy = P(0.77, 0.52)
    sh = shield(cx, cy, 21, 26)
    L.append(poly(sh, "green", ("gold", 1.4)))
    L += inside(sh, [([(cx - 4, cy + 11), (cx - 2.2, cy - 1), (cx + 2.2, cy - 1), (cx + 4, cy + 11)], "pearl", None)])
    L.append(disc(cx, cy - 5, 2.6, "pearl", ("pearl", 0.3), 16))
    for dx, dy in [(-7, -6), (7, -6), (-7, 1), (7, 1), (-7, 8), (7, 8)]:
        L.append(disc(cx + dx, cy + dy, 1.3, "gold", None, 10))
    return ("a cobalt-indigo ensign with a Union Flag canton and a green shield with a pearl-white figure and gold lamps", L, "navy")

@flag("1f1e7-1f1f3")  # Brunei
def _():
    cx, cy = P(0.5, 0.5)
    ax, ay = P(-0.1, 0.0); bx, by = P(1.1, 0.7)
    dx, dy = bx - ax, by - ay; ln = math.hypot(dx, dy); nx, ny = -dy / ln, dx / ln
    # white band then black band on its lower side
    wb = band(ax, ay, bx, by, 6.5)
    kb = band(ax + nx * 9.5, ay + ny * 9.5, bx + nx * 9.5, by + ny * 9.5, 3.4)
    L = [(dens(wb, 2.0), "pearl", None), (dens(kb, 2.0), "ink", None)]
    L.append((dens(crescent((cx, cy + 7), 11.5, (cx, cy + 2.4), 9.6), 1.0), "red", ("red", 0.8)))
    L.append(line([(cx, cy - 8), (cx, cy + 4)], "red", 1.8))
    L.append(poly([(cx - 5.4, cy - 7.5), (cx - 3, cy - 12), (cx, cy - 13.5), (cx + 3, cy - 12), (cx + 5.4, cy - 7.5)], "red", ("red", 0.8)))
    L.append(line([(cx - 3, cy), (cx - 7.5, cy - 4), (cx - 9, cy - 9)], "red", 1.6, True))
    L.append(line([(cx + 3, cy), (cx + 7.5, cy - 4), (cx + 9, cy - 9)], "red", 1.6, True))
    return ("a sunny gold field with diagonal pearl-white and plum-ink bands and a crimson crescent, parasol and wings crest", L, "gold")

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
         disc(cx, cy, 13.5, "pearl", ("pearl", 0.6), 48)]
    for dx, dy in [(0, -5.6), (-6.2, 4.4), (6.2, 4.4)]:
        L.append(st(cx + dx, cy + dy, 4.6, "red", 0, 0.6))
        L[-1] = (L[-1][0], "red", ("green", 0.9))
    return ("emerald hoist and fly triangles, crimson-red top and bottom triangles, a pearl-white saltire and a white disc with three crimson stars", L, "green")

# ---- batch 3 ----
@flag("1f1f0-1f1ed")  # Cambodia
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["cobalt", "red", "cobalt"], [1, 2, 1])
    k = "pearl"
    L.append(poly([(cx - 16, cy + 7), (cx + 16, cy + 7), (cx + 16, cy + 11), (cx - 16, cy + 11)], k, (k, 0.6)))
    L.append(poly([(cx - 12.5, cy + 2.5), (cx + 12.5, cy + 2.5), (cx + 12.5, cy + 7), (cx - 12.5, cy + 7)], k, (k, 0.6)))
    L.append(tower(cx - 9.5, cy + 3, 7, 12, k)); L.append(tower(cx + 9.5, cy + 3, 7, 12, k))
    L.append(tower(cx, cy + 3, 9.5, 19, k))
    return ("cobalt, crimson-red and cobalt horizontal stripes with a pearl-white three-tower Angkor Wat temple at the center", L, "red")

@flag("1f1e8-1f1f2")  # Cameroon
def _():
    cx, cy = P(0.5, 0.5)
    L = vstripes(["green", "red", "gold"]) + [st(cx, cy, 13, "gold", 0, 0.9)]
    return ("emerald, crimson-red and sunny gold vertical stripes with a gold star on the red band", L, "red")

@flag("1f1ee-1f1e8")  # Canary Islands
def _():
    return ("pearl-white, cobalt and sunny gold vertical stripes", vstripes(["pearl", "cobalt", "gold"]), "pearl")

@flag("1f1e8-1f1fb")  # Cape Verde
def _():
    cx, cy = P(0.375, 0.64)
    L = [HB(0.50, 0.80, "pearl"), HB(0.58, 0.72, "red")]
    L += ring_stars(cx, cy, 15.5, 10, 3.3, "gold")
    return ("a cobalt field with a pearl-white and crimson stripe band low on the cloth and a ring of ten sunny gold stars near the hoist", L, "navy")

@flag("1f1e7-1f1f6")  # Caribbean Netherlands
def _():
    return ("crimson-red, pearl-white and cobalt horizontal stripes", netherlands_body(), "red")

@flag("1f1f0-1f1fe")  # Cayman Islands
def _():
    L = ujack_canton()
    cx, cy = P(0.77, 0.5)
    sh = shield(cx, cy, 22, 27)
    L.append(poly(sh, "pearl", ("pearl", 1.4)))
    L += inside(sh, [(halfplane_rect(cx - 12, cy - 14, cx + 12, cy - 3), "red", None)])
    L += lion(cx, cy - 8.2, 0.62, "gold")
    L.append(wave_line(cy + 3.5, "cobalt", 1.7, 1.0, 8.0, x0=cx - 10, x1=cx + 10))
    L.append(wave_line(cy + 8, "cobalt", 1.7, 1.0, 8.0, x0=cx - 10, x1=cx + 10))
    for dx, dy in [(-4.5, 0.2), (4.5, 0.2), (0, 5.8)]:
        L.append(st(cx + dx, cy + dy, 1.9, "green", 0, 0.3))
    return ("a cobalt-indigo ensign with a Union Flag canton and a pearl shield with a gold lion over crimson, green stars and blue waves", L, "navy")

@flag("1f1e8-1f1eb")  # Central African Republic
def _():
    L = [HB(0, 0.25, "cobalt"), HB(0.25, 0.5, "pearl"), HB(0.5, 0.75, "green"), HB(0.75, 1, "gold"), VB(0.42, 0.58, "red")]
    x, y = P(0.15, 0.12)
    L.append(st(x, y, 7.6, "gold", 0, 0.8))
    return ("cobalt, pearl-white, emerald and sunny gold horizontal stripes crossed by a crimson vertical band and a gold star at the hoist", L, "pearl")

@flag("1f1ea-1f1e6")  # Ceuta & Melilla
def _():
    L = hstripes(["red", "gold", "red"], [1, 2, 1])
    cx, cy = P(0.31, 0.5)
    # Match 1f1ea-1f1f8 (Spain) full coat of arms exactly
    w_, h_, cy_ = 18, 21, cy + 1.8
    x0, x1, y0, y1 = cx - w_ / 2, cx + w_ / 2, cy_ - h_ / 2, cy_ + h_ / 2
    ys = y0 + 0.50 * h_
    right = [((1 - t) ** 2 * x1 + 2 * (1 - t) * t * x1 + t * t * cx,
              (1 - t) ** 2 * ys + 2 * (1 - t) * t * (ys + 0.34 * h_) + t * t * y1)
             for t in (i / 7 for i in range(8))]
    left = [(2 * cx - x, y) for x, y in right[::-1]]
    sp = dens([(x0, y0), (x1, y0)] + right + left, 1.5)
    for sg in (-1, 1):
        L.append((rect(cx + sg * 13.4 - 1.9, cy - 10, cx + sg * 13.4 + 1.9, cy + 13, 1.5), "pearl", ("wine", 1.0)))
        L.append((rect(cx + sg * 13.4 - 2.9, cy - 12.4, cx + sg * 13.4 + 2.9, cy - 10, 1.5), "red", ("wine", 0.7)))
    L += [(dens(clip(sp, -1e4, -1e4, cx, cy_), 1.5), "red", None),
          (dens(clip(sp, cx, -1e4, 1e4, cy_), 1.5), "pearl", None),
          (dens(clip(sp, -1e4, cy_, cx, 1e4), 1.5), "gold", None),
          (dens(clip(sp, cx, cy_, 1e4, 1e4), 1.5), "red", None),
          line([(cx - 5.6, cy + 5), (cx - 5.6, cy + 11.5)], "red", 1.4),
          line([(cx - 2, cy + 5), (cx - 2, cy + 11.5)], "red", 1.4),
          disc(cx, cy_, 3.0, "cobalt", None, 16),
          (sp, None, ("wine", 1.4)),
          poly([(cx - 6.2, cy - 8), (cx - 6.6, cy - 14.6), (cx - 3.3, cy - 11.6), (cx, cy - 16),
                (cx + 3.3, cy - 11.6), (cx + 6.6, cy - 14.6), (cx + 6.2, cy - 8)], "amber", ("wine", 0.9), 1.5)]
    return ("crimson-red, double-width sunny gold and crimson-red horizontal stripes and a small crowned quartered shield between pillars toward the hoist", L, "gold")

@flag("1f1f9-1f1e9")  # Chad
def _():
    return ("deep indigo-navy, sunny gold and crimson-red vertical stripes", vstripes(["indigo", "gold", "red"]), "gold")

@flag("1f1e8-1f1f1")  # Chile
def _():
    L = [HB(0.5, 1, "red"), (rect(0, 0, X0 + H * 0.5, Y0 + H * 0.5), "cobalt", None)]
    L.append(st(X0 + H * 0.25, Y0 + H * 0.25, 11.5, "pearl", 0, 0.9))
    return ("a pearl-white upper half over a crimson-red lower half with a cobalt square canton holding a white star", L, "pearl")

@flag("1f1e8-1f1fd")  # Christmas Island
def _():
    cx, cy = P(0.5, 0.5)
    L = [poly([P(-0.15, -0.15), P(1.15, -0.15), P(-0.15, 1.15)], "cobalt", None, 2.0)]
    for x, y, R in [(0.20, 0.10, 3.6), (0.20, 0.42, 3.6), (0.09, 0.26, 3.2), (0.31, 0.21, 3.2), (0.26, 0.33, 2.2)]:
        L.append(st(*P(x, y), R, "pearl", 0, 0.4))
    L.append(disc(cx, cy, 12.5, "gold", ("gold", 0.6), 48))
    L.append((sm([(cx - 7, cy + 2), (cx - 4, cy - 4), (cx + 1, cy - 3), (cx + 6, cy - 6), (cx + 5, cy + 1), (cx + 2, cy + 5), (cx - 4, cy + 6)], 4), "green", ("green", 0.5)))
    bx, by = P(0.76, 0.76)
    L.append((ell(bx, by, 7, 2.8, -18), "gold", ("gold", 0.6)))
    L.append((ell(bx - 2, by - 3.5, 5.5, 1.8, -50), "gold", ("gold", 0.5)))
    L.append(line([(bx + 5, by + 2), (bx + 11, by + 6), (bx + 17, by + 7)], "gold", 1.2, True))
    return ("a green lower-fly triangle and cobalt upper-hoist triangle split on the diagonal with a white Southern Cross, a gold island disc and a gold bird", L, "green")

@flag("1f1e8-1f1f5")  # Clipperton Island
def _():
    return ("cobalt, pearl-white and crimson-red vertical stripes", france_body(), "pearl")

@flag("1f1e8-1f1e8")  # Cocos (Keeling) Islands
def _():
    dx, dy = P(0.2, 0.3)
    L = [disc(dx, dy, 10.5, "gold", ("gold", 0.6), 48)]
    L += palm(dx, dy, 0.95, "brown", "pine")
    cx, cy = P(0.2, 0.74)
    L.append((dens(crescent((cx, cy), 8.5, (cx + 2.6, cy - 2.4), 7.0), 1.0), "gold", ("gold", 0.6)))
    for x, y, R in [(0.78, 0.18, 3.8), (0.66, 0.5, 3.8), (0.9, 0.44, 3.8), (0.78, 0.84, 3.8), (0.86, 0.66, 2.4)]:
        L.append(st(*P(x, y), R, "gold", 0, 0.4))
    return ("an emerald field with a gold disc holding a palm tree, a gold crescent and the gold Southern Cross", L, "green")

@flag("1f1e8-1f1f4")  # Colombia
def _():
    return ("a sunny gold upper half over cobalt and crimson-red quarter bands", hstripes(["gold", "cobalt", "red"], [2, 1, 1]), "gold")

@flag("1f1f0-1f1f2")  # Comoros
def _():
    cx, cy = P(0.155, 0.5)
    L = hstripes(["gold", "pearl", "red", "cobalt"])
    L.append(hoist_tri(0.5, "green"))
    L.append((dens(crescent((cx - 2.5, cy), 12.5, (cx + 0.5, cy), 10.5), 1.0), "pearl", ("pearl", 0.6)))
    for i in range(4):
        L.append(st(cx + 2.5, cy - 7.5 + 5 * i, 2.5, "pearl", 0, 0.3))
    return ("gold, pearl-white, crimson-red and cobalt stripes with a green hoist triangle holding a white crescent and four stars", L, "gold")

@flag("1f1e8-1f1ec")  # Congo - Brazzaville
def _():
    L = [poly([P(-0.15, -0.15), P(0.77, -0.15), P(-0.15, 0.77)], "green", None, 2.0),
         poly([P(1.15, 1.15), P(0.23, 1.15), P(1.15, 0.23)], "red", None, 2.0)]
    return ("a diagonal tricolor of emerald, sunny gold and crimson-red bands", L, "gold")

@flag("1f1e8-1f1e9")  # Congo - Kinshasa
def _():
    L = [(dens(band(*P(-0.1, 1.1), *P(1.1, -0.1), 9.5), 2.0), "gold", None),
         (dens(band(*P(-0.1, 1.1), *P(1.1, -0.1), 6.6), 2.0), "red", None)]
    L.append(st(*P(0.16, 0.2), 9.0, "gold", 0, 0.8))
    return ("a sky-blue field with a crimson diagonal band edged in sunny gold and a gold star at the hoist", L, "azure")

@flag("1f1e8-1f1f0")  # Cook Islands
def _():
    L = ujack_canton()
    cx, cy = P(0.75, 0.55)
    L += ring_stars(cx, cy, 14.5, 15, 2.5, "pearl", 0, 0.3)
    return ("a cobalt-indigo ensign with a Union Flag canton and a ring of fifteen white stars", L, "navy")

@flag("1f1e8-1f1f7")  # Costa Rica
def _():
    return ("cobalt, pearl-white, a wide crimson-red band, pearl-white and cobalt horizontal stripes", hstripes(["cobalt", "pearl", "red", "pearl", "cobalt"], [1, 1, 2, 1, 1]), "red")

@flag("1f1ed-1f1f7")  # Croatia
def _():
    cx, cy = P(0.5, 0.52)
    L = hstripes(["red", "pearl", "cobalt"])
    sh = shield(cx, cy, 16, 19)
    L.append(poly(sh, "pearl", ("red", 1.4)))
    sq = []
    cs = 16 / 5.0
    for i in range(5):
        for j in range(5):
            if (i + j) % 2 == 0:
                x0 = cx - 8 + i * cs; y0 = cy - 9.5 + j * 3.8
                sq.append(([(x0, y0), (x0 + cs, y0), (x0 + cs, y0 + 3.8), (x0, y0 + 3.8)], "red", None))
    L += inside(sh, sq)
    ty = cy - 10.5
    L.append(poly([(cx - 7.5, ty), (cx - 7.5, ty - 4.5), (cx - 3.8, ty - 2), (cx, ty - 6), (cx + 3.8, ty - 2), (cx + 7.5, ty - 4.5), (cx + 7.5, ty)], "gold", ("gold", 0.7)))
    return ("crimson-red, pearl-white and cobalt horizontal stripes with a checkered crowned shield at the center", L, "pearl")

@flag("1f1e8-1f1fa")  # Cuba
def _():
    L = hstripes(["cobalt", "pearl", "cobalt", "pearl", "cobalt"])
    L.append(hoist_tri(0.43, "red"))
    L.append(st(*P(0.135, 0.5), 9.5, "pearl", 0, 0.8))
    return ("five cobalt and pearl-white stripes with a crimson hoist triangle holding a white star", L, "cobalt")

@flag("1f1e8-1f1fc")  # Curaçao
def _():
    L = [HB(0.62, 0.76, "gold")]
    L.append(st(*P(0.1, 0.12), 4.2, "pearl", 0, 0.4))
    L.append(st(*P(0.22, 0.27), 6.0, "pearl", 0, 0.5))
    return ("a cobalt-indigo field with a sunny gold stripe low on the cloth and two white stars at the hoist", L, "navy")

@flag("1f1e8-1f1fe")  # Cyprus
def _():
    cx, cy = P(0.5, 0.4)
    isl = [(-26, 2), (-23, -4), (-17, -8), (-9, -9), (-2, -7), (5, -8), (12, -11), (20, -14), (28, -17), (30, -14), (24, -10), (18, -5), (12, -1), (7, 4), (1, 7), (-8, 9), (-17, 9), (-23, 7)]
    L = [poly(sm([(cx + x * 1.12, cy + y * 1.12 + 2) for x, y in isl], 4), "amber", ("amber", 1.0), 1.5)]
    L.append(line([(cx - 19, cy + 17), (cx - 12, cy + 23), (cx, cy + 25.5), (cx + 12, cy + 23), (cx + 19, cy + 17)], "green", 2.8, True))
    for t in (-13, -6, 6, 13):
        yy = cy + 25 - abs(t) * 0.3
        L.append((ell(cx + t, yy - 3.4, 3.4, 1.4, (-35 if t < 0 else 35)), "green", ("green", 0.3)))
    return ("a pearl-white field with an amber island silhouette above two crossed green olive branches", L, "pearl")

@flag("1f1e8-1f1ff")  # Czechia
def _():
    L = [HB(0.5, 1, "red"), hoist_tri(0.5, "cobalt")]
    return ("a pearl-white upper half over a crimson-red lower half with a cobalt triangle at the hoist", L, "pearl")

@flag("1f1e8-1f1ee")  # Côte d'Ivoire
def _():
    return ("saffron-orange, pearl-white and emerald vertical stripes", vstripes(["saffron", "pearl", "green"]), "pearl")

@flag("1f1e9-1f1f0")  # Denmark
def _():
    L = ncross(0.34, 12, "pearl")
    return ("a crimson-red field with an offset pearl-white Nordic cross", L, "red")

@flag("1f1e9-1f1ec")  # Diego Garcia
def _():
    return ("pearl-white and cobalt wavy stripes with a Union Flag canton and a green palm tree under a gold crown", biot_body(), "pearl")

@flag("1f1e9-1f1ef")  # Djibouti
def _():
    L = [HB(0, 0.5, "azure"), HB(0.5, 1, "green"), hoist_tri(0.43, "pearl", 0.5, ("pearl", 1.0))]
    L.append(st(*P(0.13, 0.5), 8.0, "red", 0, 0.7))
    return ("a sky-blue upper half and an emerald lower half with a pearl-white hoist triangle holding a crimson star", L, "azure")

@flag("1f1e9-1f1f2")  # Dominica
def _():
    cx, cy = P(0.5, 0.5)
    L = []
    for i, k in enumerate(["gold", "ink", "pearl"]):
        o = (i - 1) * 4.2
        L.append((rect(0, cy + o - 2.1, 130, cy + o + 2.1), k, None))
        L.append((rect(cx + o - 2.1, 0, cx + o + 2.1, 130), k, None))
    L.append(disc(cx, cy, 16, "red", ("red", 0.5), 56))
    L += ring_stars(cx, cy, 12.6, 10, 2.0, "green", 0, 0.3)
    # parrot
    L.append((ell(cx + 0.5, cy + 2, 3.6, 5.8, 20), "violet", ("violet", 0.5)))
    L.append((circ(cx - 2.2, cy - 4.2, 2.7, 16), "violet", ("violet", 0.4)))
    L.append(poly([(cx - 4.4, cy - 4.8), (cx - 7.2, cy - 3.4), (cx - 4.4, cy - 2.2)], "gold", ("gold", 0.4)))
    L.append(line([(cx + 2.8, cy + 6.5), (cx + 4.8, cy + 10.5), (cx + 3.4, cy + 11.5)], "violet", 2.0, True))
    return ("an emerald field with a triple-striped gold, plum-ink and white cross, a crimson disc with a violet parrot and ten green stars", L, "pine")

@flag("1f1e9-1f1f4")  # Dominican Republic
def _():
    cx, cy = P(0.5, 0.5)
    L = [HB(0, 0.5, "cobalt"), (rect(X0 + W * 0.5, 0, 130, Y0 + H * 0.5), "red", None),
         (rect(0, Y0 + H * 0.5, X0 + W * 0.5, 130), "red", None)]
    L += [(rect(0, cy - 4, 130, cy + 4), "pearl", None), (rect(cx - 4, 0, cx + 4, 130), "pearl", None)]
    L.append(ring(cx, cy, 11.5, "green", 2.2))
    sh = shield(cx, cy, 13, 15)
    L.append(poly(sh, "pearl", ("pearl", 0.6)))
    L += inside(sh, [(halfplane_rect(cx - 8, cy - 8, cx - 0.8, cy - 0.8), "cobalt", None),
                     (halfplane_rect(cx + 0.8, cy - 8, cx + 8, cy - 0.8), "red", None),
                     (halfplane_rect(cx - 8, cy + 0.8, cx - 0.8, cy + 8), "red", None),
                     (halfplane_rect(cx + 0.8, cy + 0.8, cx + 8, cy + 8), "cobalt", None)])
    return ("cobalt and crimson-red quarters divided by a pearl-white cross with a small shield and green wreath at the center", L, "cobalt")

# ---- batch 4 ----
@flag("1f1ea-1f1e8")  # Ecuador
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["gold", "cobalt", "red"], [2, 1, 1])
    e = ell(cx, cy, 8.4, 10)
    L.append(poly(e, "amber", ("amber", 1.0)))
    L += inside(e, [(halfplane_rect(cx - 10, cy - 11, cx + 10, cy - 1), "azure", None),
                    (halfplane_rect(cx - 10, cy - 1, cx + 10, cy + 11), "green", None),
                    ([(cx - 6, cy + 1), (cx, cy - 6.5), (cx + 6, cy + 1)], "pearl", None)])
    return ("a sunny gold upper half with cobalt and crimson-red lower bands and a small oval coat-of-arms at the center", L, "gold")

@flag("1f1ea-1f1ec")  # Egypt
def _():
    cx, cy = P(0.5, 0.5)
    k = "gold"; z = 1.35
    L = hstripes(["red", "pearl", "ink"])
    wing = [(3.5, -4), (7.5, -7.5), (11, -5), (10, -1), (11.5, 3), (7, 3.5), (3.5, 2)]
    for sgn in (1, -1):
        w = [(cx + sgn * x * z, cy + y * z - 1) for x, y in wing][::sgn]
        L.append(poly(w, k, (k, 0.8)))
    L.append(poly([(cx - 4.5 * z, cy - 4 * z - 1), (cx + 4.5 * z, cy - 4 * z - 1), (cx + 4.5 * z, cy + 3.5 * z - 1), (cx, cy + 9.5 * z - 1), (cx - 4.5 * z, cy + 3.5 * z - 1)], k, (k, 0.8)))
    L.append((circ(cx - 0.6 * z, cy - 7.2 * z - 1, 2.7 * z, 16), k, (k, 0.4)))
    L.append(poly([(cx - 2.8 * z, cy - 8.6 * z - 1), (cx - 6.3 * z, cy - 6.6 * z - 1), (cx - 3 * z, cy - 5.6 * z - 1)], "saffron", ("saffron", 0.4)))
    L.append(poly([(cx - 4.2 * z, cy + 9.4 * z - 1), (cx + 4.2 * z, cy + 9.4 * z - 1), (cx + 4.2 * z, cy + 11.2 * z - 1), (cx - 4.2 * z, cy + 11.2 * z - 1)], "amber", ("amber", 0.6)))
    return ("crimson-red, pearl-white and plum-ink horizontal stripes with a gold Eagle of Saladin on the white band", L, "red")

@flag("1f1f8-1f1fb")  # El Salvador
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["cobalt", "pearl", "cobalt"])
    L.append(ring(cx, cy, 10.5, "green", 2.8))
    L.append(poly([(cx, cy - 6.5), (cx + 6.5, cy + 5), (cx - 6.5, cy + 5)], "azure", ("gold", 1.4)))
    L.append(disc(cx, cy + 0.5, 1.7, "gold", None, 12))
    return ("cobalt, pearl-white and cobalt horizontal stripes with a green wreath around a small triangle emblem", L, "pearl")

@flag("1f1ec-1f1f6")  # Equatorial Guinea
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["green", "pearl", "red"])
    L.append(hoist_tri(0.28, "cobalt"))
    sh = shield(cx, cy, 11, 13)
    L.append(poly(sh, "silver", ("silver", 0.8)))
    L.append(line([(cx, cy + 6), (cx, cy - 1)], "brown", 1.8))
    L.append(disc(cx, cy - 3, 3.6, "green", ("green", 0.3), 20))
    L.append(st(cx, cy - 10.5, 1.8, "gold", 0, 0.2))
    return ("emerald, pearl-white and crimson-red stripes with a cobalt hoist triangle and a small tree shield on the white band", L, "pearl")

@flag("1f1ea-1f1f7")  # Eritrea
def _():
    L = [poly([P(-0.15, -0.075), P(1.15, 0.575), P(1.15, -0.15), P(-0.15, -0.15)], "green", None, 2.0),
         poly([P(-0.15, 1.075), P(1.15, 0.425), P(1.15, 1.15), P(-0.15, 1.15)], "cobalt", None, 2.0)]
    cx, cy = P(0.15, 0.5)
    L.append(ring(cx, cy, 8.6, "gold", 2.0))
    L.append(line([(cx, cy + 8), (cx, cy - 6)], "gold", 1.6))
    for dy in (-3.5, 0, 3.5):
        L.append(line([(cx, cy + dy), (cx - 3.4, cy + dy - 2)], "gold", 1.4))
        L.append(line([(cx, cy + dy), (cx + 3.4, cy + dy - 2)], "gold", 1.4))
    return ("a crimson-red hoist triangle with a gold olive wreath between an emerald upper fly triangle and a cobalt lower fly triangle", L, "red")

@flag("1f1ea-1f1ea")  # Estonia
def _():
    return ("cobalt, plum-ink and pearl-white horizontal stripes", hstripes(["cobalt", "ink", "pearl"]), "ink")

@flag("1f1f8-1f1ff")  # Eswatini
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["cobalt", "gold", "red", "gold", "cobalt"], [3.2, 1, 7, 1, 3.2])
    L.append(line([(cx - 22, cy + 11), (cx + 22, cy - 11)], "ink", 1.6))
    L.append(line([(cx - 22, cy - 11), (cx + 22, cy + 11)], "ink", 1.6))
    L.append(line([(cx - 24, cy), (cx + 24, cy)], "pearl", 1.8))
    e = ell(cx, cy, 15, 7.4)
    L.append(poly(e, "ink", ("pearl", 1.0)))
    L += inside(e, [(halfplane_rect(cx, cy - 9, cx + 16, cy + 9), "pearl", None)])
    return ("cobalt, gold, a wide crimson-red band, gold and cobalt stripes with a plum-ink and pearl-white Nguni shield and spears", L, "red")

@flag("1f1ea-1f1f9")  # Ethiopia
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["green", "gold", "red"])
    L.append(disc(cx, cy, 16.0, "cobalt", ("cobalt", 0.5), 56))
    for i in range(5):
        a = math.radians(36 + 72 * i)
        L.append(line([(cx + 6.2 * math.sin(a), cy - 6.2 * math.cos(a)), (cx + 13.6 * math.sin(a), cy - 13.6 * math.cos(a))], "gold", 1.5))
    R = 12.2
    p = [(cx + R * math.sin(math.radians(144 * k)), cy - R * math.cos(math.radians(144 * k))) for k in range(5)]
    L.append((dens(p, 1.5), None, ("gold", 2.0)))
    return ("emerald, sunny gold and crimson-red horizontal stripes with a cobalt disc holding an open gold pentagram and radiating rays", L, "gold")

@flag("1f1ea-1f1fa")  # European Union
def _():
    cx, cy = P(0.5, 0.5)
    L = ring_stars(cx, cy, 19.5, 12, 4.0, "gold", 0, 0.5)
    return ("a cobalt-indigo field with a ring of twelve sunny gold stars", L, "navy")

@flag("1f1eb-1f1f0")  # Falkland Islands
def _():
    L = ujack_canton()
    cx, cy = P(0.77, 0.5)
    sh = shield(cx, cy, 22, 27)
    L.append(poly(sh, "green", ("pearl", 1.4)))
    L += inside(sh, [(halfplane_rect(cx - 12, cy - 14, cx + 12, cy - 1), "azure", None)])
    L.append(wave_line(cy - 2.5, "pearl", 1.4, 0.9, 7.0, x0=cx - 10, x1=cx + 10))
    L.append(poly([(cx - 5, cy - 4.5), (cx + 5, cy - 4.5), (cx + 3, cy - 1.8), (cx - 3, cy - 1.8)], "amber", ("amber", 0.4)))
    L.append(line([(cx, cy - 4.5), (cx, cy - 10)], "pearl", 1.3))
    L.append(poly([(cx + 0.8, cy - 10), (cx + 4.5, cy - 5.6), (cx + 0.8, cy - 5.6)], "pearl", ("pearl", 0.3)))
    L.append((ell(cx, cy + 6.5, 5.6, 3.4), "pearl", ("pearl", 0.5)))
    L.append((circ(cx - 5, cy + 4.4, 2.0, 14), "pearl", ("pearl", 0.3)))
    return ("a cobalt-indigo ensign with a Union Flag canton and a shield with a ship above a pearl-white ram on green", L, "navy")

@flag("1f1eb-1f1f4")  # Faroe Islands
def _():
    L = ncross(0.34, 14, "cobalt") + ncross(0.34, 8, "red")
    return ("a pearl-white field with an offset crimson Nordic cross edged in cobalt", L, "pearl")

@flag("1f1eb-1f1ef")  # Fiji
def _():
    L = ujack_canton()
    cx, cy = P(0.77, 0.5)
    sh = shield(cx, cy, 22, 27)
    L.append(poly(sh, "pearl", ("pearl", 1.4)))
    L += inside(sh, [(halfplane_rect(cx - 12, cy - 14, cx + 12, cy - 4), "red", None),
                     (halfplane_rect(cx - 1.8, cy - 4, cx + 1.8, cy + 14), "red", None),
                     (halfplane_rect(cx - 12, cy + 3.2, cx + 12, cy + 6.8), "red", None)])
    L += lion(cx, cy - 8.8, 0.6, "gold")
    L.append(disc(cx + 6, cy + 11 - 3, 1.7, "green", None, 12)); L.append(disc(cx - 6, cy + 0.5, 1.7, "green", None, 12))
    return ("a sky-blue ensign with a Union Flag canton and a pearl shield with a red cross and a gold lion on a crimson chief", L, "sky")

@flag("1f1eb-1f1ee")  # Finland
def _():
    L = ncross(0.36, 13, "cobalt")
    return ("a pearl-white field with an offset cobalt Nordic cross", L, "pearl")

@flag("1f1eb-1f1f7")  # France
def _():
    return ("cobalt, pearl-white and crimson-red vertical stripes", france_body(), "pearl")

@flag("1f1ec-1f1eb")  # French Guiana
def _():
    return ("cobalt, pearl-white and crimson-red vertical stripes", france_body(), "pearl")

@flag("1f1f5-1f1eb")  # French Polynesia
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "pearl", "red"], [1, 2, 1])
    d = circ(cx, cy, 15.5, 56)
    L.append(poly(d, "azure", ("gold", 1.2)))
    L += inside(d, [(halfplane_rect(cx - 17, cy - 17, cx + 17, cy + 1), "gold", None),
                    (halfplane_rect(cx - 17, cy + 1, cx + 17, cy + 17), "cobalt", None)])
    L.append(wave_line(cy + 6, "pearl", 1.2, 0.8, 6.0, x0=cx - 12, x1=cx + 12))
    L.append(wave_line(cy + 10, "pearl", 1.2, 0.8, 6.0, x0=cx - 10, x1=cx + 10))
    L.append(poly([(cx - 6, cy - 1.5), (cx + 6, cy - 1.5), (cx + 3.4, cy + 2.2), (cx - 3.4, cy + 2.2)], "red", ("red", 0.5)))
    L.append(line([(cx, cy - 1.5), (cx, cy - 9)], "red", 1.2))
    L.append(poly([(cx + 0.6, cy - 9), (cx + 4.8, cy - 3), (cx + 0.6, cy - 3)], "red", ("red", 0.3)))
    return ("crimson-red, wide pearl-white and crimson-red stripes with a disc of a gold sun over blue waves with a crimson canoe", L, "pearl")

@flag("1f1f9-1f1eb")  # French Southern and Antarctic Lands
def _():
    cw, ch = W * 0.42, H * 0.47
    L = [(rect(0, 0, X0 + cw + 2.4, Y0 + ch + 2.4), "pearl", None),
         (rect(0, 0, X0 + cw / 3, Y0 + ch), "cobalt", None),
         (rect(X0 + cw / 3, 0, X0 + cw * 2 / 3, Y0 + ch), "pearl", None),
         (rect(X0 + cw * 2 / 3, 0, X0 + cw, Y0 + ch), "red", None)]
    # Simplified white TAAF monogram centered in the fly above the five stars
    cx, cy = P(0.73, 0.41)
    L += [line([(cx - 11.5, cy - 11), (cx + 11.5, cy - 11)], "pearl", 2.6),
          line([(cx, cy - 11), (cx, cy + 9.5)], "pearl", 2.6),
          line([(cx, cy - 4.2), (cx + 7.2, cy - 4.2)], "pearl", 2.1),
          line([(cx - 12.2, cy + 8.5), (cx - 7.4, cy - 3.2), (cx - 2.8, cy + 8.5)], "pearl", 2.0),
          line([(cx - 10.4, cy + 4.0), (cx - 4.4, cy + 4.0)], "pearl", 1.8),
          line([(cx + 2.8, cy + 8.5), (cx + 7.4, cy - 3.2), (cx + 12.2, cy + 8.5)], "pearl", 2.0),
          line([(cx + 4.4, cy + 4.0), (cx + 10.4, cy + 4.0)], "pearl", 1.8)]
    for x, y, R in [(0.56, 0.65, 3.4), (0.63, 0.79, 3.4), (0.73, 0.85, 3.6), (0.83, 0.79, 3.4), (0.90, 0.65, 3.4)]:
        L.append(st(*P(x, y), R, "pearl", 0, 0.4))
    return ("a cobalt-indigo field with a white-bordered French tricolor canton, a white TAAF monogram and five white stars below it", L, "navy")

@flag("1f1ec-1f1e6")  # Gabon
def _():
    return ("emerald, sunny gold and cobalt horizontal stripes", hstripes(["green", "gold", "cobalt"]), "gold")

@flag("1f1ec-1f1f2")  # Gambia
def _():
    L = hstripes(["red", "pearl", "cobalt", "pearl", "green"], [6, 1, 4, 1, 6])
    return ("crimson-red, cobalt and emerald horizontal stripes divided by thin pearl-white lines", L, "pearl")

@flag("1f1ec-1f1ea")  # Georgia
def _():
    L = ncross(0.5, 9, "red")
    for xf_, yf_ in [(0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)]:
        x, y = P(xf_, yf_)
        L.append((rect(x - 5.2, y - 1.5, x + 5.2, y + 1.5, 1.5), "red", None))
        L.append((rect(x - 1.5, y - 5.2, x + 1.5, y + 5.2, 1.5), "red", None))
        for dx in (-5.2, 5.2): L.append((rect(x + dx - 0.9, y - 3, x + dx + 0.9, y + 3, 1.5), "red", None))
        for dy in (-5.2, 5.2): L.append((rect(x - 3, y + dy - 0.9, x + 3, y + dy + 0.9, 1.5), "red", None))
    return ("a pearl-white field with a large crimson cross and four small crimson crosses in the quarters", L, "pearl")

@flag("1f1ec-1f1ed")  # Ghana
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "gold", "green"]) + [st(cx, cy, 13.5, "ink", 0, 0.9)]
    return ("crimson-red, sunny gold and emerald horizontal stripes with a plum-ink star at the center", L, "gold")

@flag("1f1ec-1f1ee")  # Gibraltar
def _():
    cx, cy = P(0.5, 0.66)
    L = [HB(0.66, 1, "red")]
    k = "red"
    L.append(poly([(cx - 17, cy + 6), (cx - 17, cy - 3), (cx + 17, cy - 3), (cx + 17, cy + 6)], k, (k, 0.6)))
    for dx, h in [(-12.5, 10), (0, 15), (12.5, 10)]:
        L.append(poly([(cx + dx - 4.8, cy - 3), (cx + dx - 4.8, cy - 3 - h), (cx + dx + 4.8, cy - 3 - h), (cx + dx + 4.8, cy - 3)], k, (k, 0.6)))
        for m in (-3.2, 0, 3.2):
            L.append(poly([(cx + dx + m - 0.9, cy - 3 - h), (cx + dx + m - 0.9, cy - 5.2 - h), (cx + dx + m + 0.9, cy - 5.2 - h), (cx + dx + m + 0.9, cy - 3 - h)], k, (k, 0.4)))
    L.append(poly([(cx - 3, cy + 6), (cx - 3, cy), (cx - 1.5, cy - 2.4), (cx + 1.5, cy - 2.4), (cx + 3, cy), (cx + 3, cy + 6)], "pearl", None))
    L.append(ring(cx, cy + 10.5, 2.6, "gold", 1.6, 24))
    L.append(line([(cx, cy + 13), (cx, cy + 22)], "gold", 1.8))
    L.append(line([(cx, cy + 20), (cx + 3.6, cy + 20)], "gold", 1.6)); L.append(line([(cx, cy + 22), (cx + 3.6, cy + 22)], "gold", 1.6))
    return ("a pearl-white upper two thirds over a crimson-red band with a red castle and a hanging gold key", L, "pearl")

@flag("1f1ec-1f1f7")  # Greece
def _():
    n = 9
    L = [HB(i / n, (i + 1) / n, "cobalt") for i in range(0, n, 2)]
    cw = H * 5 / n
    L.append((rect(0, 0, X0 + cw, Y0 + cw), "cobalt", None))
    ccx, ccy = X0 + cw / 2, Y0 + cw / 2
    L.append((rect(0, ccy - 4.2, X0 + cw, ccy + 4.2, 2.0), "pearl", None))
    L.append((rect(ccx - 4.2, 0, ccx + 4.2, Y0 + cw, 2.0), "pearl", None))
    return ("nine cobalt and pearl-white stripes with a cobalt canton holding a white cross", [(rect(0, 0, 130, 130), "pearl", None)] + L, "pearl")

@flag("1f1ec-1f1f1")  # Greenland
def _():
    cx, cy = P(0.375, 0.5)
    L = [HB(0.5, 1, "red")]
    c = circ(cx, cy, 18, 60)
    L += inside(c, [(halfplane_rect(cx - 20, cy - 20, cx + 20, cy), "red", None),
                    (halfplane_rect(cx - 20, cy, cx + 20, cy + 20), "pearl", None)])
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
    nx_, ny_ = P(0.115, 0.5)
    L.append((ell(nx_, ny_, 3.0, 4.4, 20), "gold", ("red", 1.0)))
    return ("a crimson-red border with six gold stars around gold and emerald triangles and a red disc with a gold star", L, "red")

@flag("1f1ec-1f1f5")  # Guadeloupe
def _():
    return ("cobalt, pearl-white and crimson-red vertical stripes", france_body(), "pearl")

@flag("1f1ec-1f1fa")  # Guam
def _():
    cx, cy = P(0.5, 0.5)
    L = [poly([(X0 + 4, Y0 + 4), (X0 + W - 4, Y0 + 4), (X0 + W - 4, Y0 + H - 4), (X0 + 4, Y0 + H - 4)], "navy", None, 2.0)]
    e = ell(cx, cy, 11, 15.5)
    L.append(poly(e, "azure", ("red", 1.8)))
    L += inside(e, [(halfplane_rect(cx - 12, cy + 2, cx + 12, cy + 17), "aqua", None),
                    ([(cx - 12, cy + 7), (cx - 4, cy + 2.5), (cx + 12, cy + 2.5), (cx + 12, cy + 9)], "pearl", None)])
    L += palm(cx - 1.5, cy - 1.5, 0.9, "brown", "pine", 5)
    L.append(poly([(cx + 2, cy + 8), (cx + 9, cy + 8), (cx + 7, cy + 10.4), (cx + 4, cy + 10.4)], "amber", ("amber", 0.4)))
    return ("a cobalt-indigo field with a crimson border and a center seal showing a palm tree, beach and canoe", L, "red")

# ---- batch 5 ----
@flag("1f1ec-1f1f9")  # Guatemala
def _():
    cx, cy = P(0.5, 0.5)
    L = vstripes(["azure", "pearl", "azure"])
    L.append(ring(cx, cy, 11.6, "green", 3.0))
    L.append(line([(cx - 6, cy + 6), (cx + 6, cy - 6)], "brown", 1.4)); L.append(line([(cx - 6, cy - 6), (cx + 6, cy + 6)], "brown", 1.4))
    L.append((ell(cx, cy - 0.5, 3.4, 5.2, 0), "pine", ("pine", 0.5)))
    L.append(disc(cx, cy - 5.6, 2.4, "pine", ("pine", 0.3), 14))
    L.append(line([(cx, cy + 3), (cx - 1.5, cy + 8), (cx + 1.5, cy + 11)], "pine", 1.4, True))
    return ("sky-blue, pearl-white and sky-blue vertical stripes with a green wreath, crossed swords and a quetzal bird at the center", L, "pearl")

@flag("1f1ec-1f1ec")  # Guernsey
def _():
    L = ncross(0.5, 13, "red") + ncross(0.5, 6.2, "gold")
    return ("a pearl-white field with a crimson cross carrying a smaller sunny gold cross", L, "pearl")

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
    L = [hoist_tri(1.0, "gold", 0.5, ("pearl", 3.6)), hoist_tri(0.4, "red", 0.5, ("ink", 2.6))]
    return ("an emerald field with a pearl-edged gold arrowhead and a plum-edged crimson arrowhead", L, "green")

@flag("1f1ed-1f1f9")  # Haiti
def _():
    cx, cy = P(0.5, 0.5)
    L = [HB(0, 0.5, "cobalt")]
    L.append(poly([(cx - 14, cy - 10), (cx + 14, cy - 10), (cx + 14, cy + 10), (cx - 14, cy + 10)], "pearl", ("pearl", 0.8)))
    L += palm(cx, cy + 1, 1.0, "brown", "pine")
    L.append(poly([(cx - 12, cy + 6.5), (cx - 7, cy + 6.5), (cx - 7, cy + 2.5), (cx - 12, cy + 2.5)], "cobalt", None))
    L.append(poly([(cx + 7, cy + 6.5), (cx + 12, cy + 6.5), (cx + 12, cy + 2.5), (cx + 7, cy + 2.5)], "red", None))
    L.append(poly([(cx - 5, cy + 9.2), (cx + 5, cy + 9.2), (cx + 5, cy + 7.2), (cx - 5, cy + 7.2)], "amber", None))
    return ("a cobalt upper half over a crimson-red lower half with a pearl-white panel holding a green palm tree", L, "red")

@flag("1f1ed-1f1f2")  # Heard Island & McDonald Islands
def _():
    return ("a cobalt-indigo cloth with a Union Flag canton, a large white Commonwealth Star and the Southern Cross", australia_body(), "navy")

@flag("1f1ed-1f1f3")  # Honduras
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["sky", "pearl", "sky"])
    for dx, dy in [(0, 0), (-9.5, -6.2), (9.5, -6.2), (-9.5, 6.2), (9.5, 6.2)]:
        L.append(st(cx + dx, cy + dy, 3.8, "sky", 0, 0.4))
    return ("turquoise sky-blue, pearl-white and turquoise sky-blue horizontal stripes with five sky-blue stars on the white band", L, "pearl")

@flag("1f1ed-1f1f0")  # Hong Kong SAR China
def _():
    cx, cy = P(0.5, 0.5)
    L = []
    for i in range(5):
        a = 72 * i; ar = math.radians(a)
        px, py = cx + 10 * math.sin(ar), cy - 10 * math.cos(ar)
        L.append((ell(px, py, 5.6, 10.4, a), "pearl", ("pearl", 0.5)))
    for i in range(5):
        a = 72 * i; ar = math.radians(a)
        L.append(st(cx + 14.2 * math.sin(ar), cy - 14.2 * math.cos(ar), 3.0, "red", a, 0.2))
    return ("a crimson-red field with a pearl-white five-petal bauhinia flower, each petal marked with a red star", L, "red")

@flag("1f1ed-1f1fa")  # Hungary
def _():
    return ("crimson-red, pearl-white and emerald horizontal stripes", hstripes(["red", "pearl", "green"]), "pearl")

@flag("1f1ee-1f1f8")  # Iceland
def _():
    L = ncross(0.34, 14, "pearl") + ncross(0.34, 7.4, "red")
    return ("a cobalt field with an offset pearl-edged crimson Nordic cross", L, "navy")

@flag("1f1ee-1f1e9")  # Indonesia
def _():
    return ("crimson-red and pearl-white horizontal halves", hstripes(["red", "pearl"]), "pearl")

@flag("1f1ee-1f1f6")  # Iraq
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["red", "pearl", "ink"])
    L.append(line([(cx - 15, cy + 3), (cx - 9, cy - 2), (cx - 3, cy + 3), (cx + 3, cy - 2), (cx + 9, cy + 3), (cx + 15, cy - 1)], "green", 2.6, True))
    for dx in (-9, -1, 7):
        L.append(line([(cx + dx, cy - 9), (cx + dx, cy - 3)], "green", 2.4))
    L.append(line([(cx - 14, cy + 8.5), (cx, cy + 11), (cx + 14, cy + 8.5)], "green", 2.2, True))
    return ("crimson-red, pearl-white and plum-ink horizontal stripes with green calligraphy on the white band", L, "red")

@flag("1f1ee-1f1ea")  # Ireland
def _():
    return ("emerald, pearl-white and saffron-orange vertical stripes", vstripes(["green", "pearl", "saffron"]), "pearl")

@flag("1f1ee-1f1f2")  # Isle of Man
def _():
    cx, cy = P(0.5, 0.5)
    L = []
    for rot in (0, 120, 240):
        L.append((dens(xf([(0, 0), (9.5, -6), (12.5, 4.5)], cx, cy, 1.15, rot), 1.5, closed=False), None, ("pearl", 4.6), "o"))
        L.append(poly(xf([(10, 3), (20, 5.5), (11, 9)], cx, cy, 1.15, rot), "pearl", ("pearl", 1.0)))
        sx, sy = xf([(10.2, 8.6)], cx, cy, 1.15, rot)[0]
        L.append(disc(sx, sy, 1.8, "gold", None, 12))
    L.append(disc(cx, cy, 3.6, "pearl", None, 16))
    return ("a crimson-red field with a pearl-white three-legged triskelion with gold spurs", L, "red")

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
    return ("a pearl-white field with a crimson-red disc at the center", [disc(cx, cy, 20, "red", ("red", 0.5), 72)], "pearl")

@flag("1f1ef-1f1ea")  # Jersey
def _():
    cx, cy = P(0.5, 0.3)
    L = [(dens(band(*P(-0.1, -0.1), *P(1.1, 1.1), 4.4), 2.0), "red", None),
         (dens(band(*P(-0.1, 1.1), *P(1.1, -0.1), 4.4), 2.0), "red", None)]
    sh = shield(cx, cy, 11, 13)
    L.append(poly(sh, "red", ("gold", 1.2)))
    for dy in (-3.6, 0, 3.6):
        L.append(poly([(cx - 3.8, cy + dy - 0.9), (cx + 3.8, cy + dy - 0.9), (cx + 3.8, cy + dy + 0.9), (cx - 3.8, cy + dy + 0.9)], "gold", None))
    gy = cy - 10.5
    L.append(poly([(cx - 4.5, gy + 3), (cx - 4.5, gy - 1.5), (cx - 2.2, gy + 0.3), (cx, gy - 2.5), (cx + 2.2, gy + 0.3), (cx + 4.5, gy - 1.5), (cx + 4.5, gy + 3)], "gold", ("gold", 0.6)))
    return ("a pearl-white field with a crimson saltire and a small gold-edged shield with a gold crown at the top", L, "pearl")

@flag("1f1ef-1f1f4")  # Jordan
def _():
    cx, cy = P(0.15, 0.5)
    L = hstripes(["ink", "pearl", "green"]) + [hoist_tri(0.5, "red")]
    L.append((sun(cx, cy, 6.6, 7, 0.46, 0), "pearl", ("pearl", 0.5)))
    return ("plum-ink, pearl-white and emerald horizontal stripes with a crimson hoist triangle holding a white seven-pointed star", L, "pearl")

# ---- batch 6 ----
@flag("1f1f0-1f1ff")  # Kazakhstan
def _():
    cx, cy = P(0.52, 0.4)
    L = [(sun(cx, cy, 15.5, 16, 0.74, 0), "gold", ("gold", 0.6)), disc(cx, cy, 8.4, "saffron", ("saffron", 0.4), 32)]
    L.append(line([(cx - 17, cy + 17), (cx - 9, cy + 24), (cx, cy + 26.5), (cx + 9, cy + 24), (cx + 17, cy + 17)], "gold", 3.6, True))
    L.append(poly([(cx - 3, cy + 25), (cx + 3, cy + 25), (cx + 2, cy + 31), (cx - 2, cy + 31)], "gold", ("gold", 0.6)))
    L.append(disc(cx + 12, cy + 19.5, 2.6, "gold", None, 14))
    x = X0 + 7.5
    for yf in (0.1, 0.3, 0.5, 0.7, 0.9):
        y = Y0 + H * yf
        L.append(poly([(x, y - 5.4), (x + 3.6, y), (x, y + 5.4), (x - 3.6, y)], "gold", ("gold", 0.8)))
    return ("a sky-blue field with a sunny gold sun and soaring eagle and a gold ornament strip at the hoist", L, "sky")

@flag("1f1f0-1f1ea")  # Kenya
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["ink", "pearl", "red", "pearl", "green"], [6, 1, 6, 1, 6])
    L.append(line([(cx - 14, cy + 15), (cx + 14, cy - 15)], "ink", 1.6)); L.append(line([(cx - 14, cy - 15), (cx + 14, cy + 15)], "ink", 1.6))
    L.append((ell(cx, cy, 8.4, 14), "ink", ("ink", 0.5)))
    L.append((ell(cx, cy, 6.6, 12), "pearl", None))
    L.append((ell(cx, cy, 5.0, 10), "red", None))
    L.append((ell(cx, cy, 2.2, 8.4), "ink", None))
    L.append(line([(cx - 9, cy), (cx + 9, cy)], "pearl", 1.2))
    return ("plum-ink, crimson-red and emerald stripes edged in pearl white with a crimson and ink Maasai shield and crossed spears", L, "red")

@flag("1f1f0-1f1ee")  # Kiribati
def _():
    cx, cy = P(0.5, 0.5)
    L = [(sun(cx, cy, 14, 8, 0.55, 0), "gold", ("gold", 0.8)), HB(0.5, 1, "cobalt")]
    for i, yf in enumerate((0.62, 0.74, 0.86)):
        L.append(wave_line(Y0 + H * yf, "pearl", 2.4, 1.6, 20.0, ph=0.8 * i))
    bx, by = P(0.5, 0.15)
    wing = [(-14, 3), (-7, -3), (-3.5, -1), (0, -4), (3.5, -1), (7, -3), (14, 3), (7, 2), (3.5, 4), (0, 6), (-3.5, 4), (-7, 2)]
    L.append(poly(sm([(bx + x, by + y) for x, y in wing], 3), "gold", ("gold", 0.8)))
    L.append(poly([(bx - 1.4, by + 5), (bx + 1.4, by + 5), (bx + 3.4, by + 11.5), (bx, by + 8.5), (bx - 3.4, by + 11.5)], "gold", ("gold", 0.6)))
    return ("a crimson-red upper half with a gold rising sun and frigatebird over cobalt and white wavy sea stripes", L, "red")

@flag("1f1fd-1f1f0")  # Kosovo
def _():
    cx, cy = P(0.5, 0.62)
    mp = [(-14, -5), (-9, -11), (-2, -10), (4, -13), (10, -10), (15, -5), (13, 0), (15, 5), (9, 9), (4, 12), (-2, 10), (-9, 12), (-14, 8), (-12, 2)]
    L = [poly(sm([(cx + x, cy + y) for x, y in mp], 4), "gold", ("gold", 0.8), 1.5)]
    for a in (-50, -30, -10, 10, 30, 50):
        ar = math.radians(a)
        L.append(st(cx + 29 * math.sin(ar), cy - 29 * math.cos(ar) + 2, 3.6, "pearl", a, 0.4))
    return ("a cobalt-indigo field with a sunny gold map of Kosovo under an arc of six white stars", L, "navy")

@flag("1f1f0-1f1fc")  # Kuwait
def _():
    L = hstripes(["green", "pearl", "red"])
    L.append(poly([P(-0.15, -0.2), P(0.25, 0.333), P(0.25, 0.667), P(-0.15, 1.2)], "ink", None, 2.0))
    return ("emerald, pearl-white and crimson-red horizontal stripes with a plum-ink trapezoid at the hoist", L, "pearl")

@flag("1f1f0-1f1ec")  # Kyrgyzstan
def _():
    cx, cy = P(0.5, 0.5)
    L = [(sun(cx, cy, 21, 20, 0.84, 0), "gold", ("gold", 0.5)), disc(cx, cy, 13.5, "gold", None, 40), disc(cx, cy, 10, "red", ("red", 0.3), 40)]
    for a in (0, 60, 120):
        ar = math.radians(a)
        L.append(line([(cx - 10 * math.cos(ar), cy - 10 * math.sin(ar)), (cx + 10 * math.cos(ar), cy + 10 * math.sin(ar))], "gold", 1.4))
    return ("a crimson-red field with a sunny gold sun whose center holds a crimson tunduk roof ring", L, "red")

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
    L = hstripes(["red", "pearl", "red"], [1, 2, 1])
    g = "green"
    L.append(poly([(cx - 1.6, cy + 12), (cx + 1.6, cy + 12), (cx + 1.6, cy + 7), (cx - 1.6, cy + 7)], "brown", ("brown", 0.5)))
    L.append(poly([(cx, cy - 13), (cx + 6, cy - 5), (cx - 6, cy - 5)], g, (g, 1.2)))
    L.append(poly([(cx, cy - 8), (cx + 9, cy + 1), (cx - 9, cy + 1)], g, (g, 1.2)))
    L.append(poly([(cx, cy - 3), (cx + 12, cy + 8), (cx - 12, cy + 8)], g, (g, 1.2)))
    return ("crimson-red, wide pearl-white and crimson-red stripes with a green cedar tree at the center", L, "pearl")

@flag("1f1f1-1f1f8")  # Lesotho
def _():
    cx, cy = P(0.5, 0.5)
    L = hstripes(["cobalt", "pearl", "green"], [3, 4, 3])
    k = "ink"
    L.append(poly([(cx - 13, cy + 10), (cx - 4.4, cy - 7), (cx - 1.8, cy - 11), (cx - 1.8, cy - 14.5), (cx + 1.8, cy - 14.5), (cx + 1.8, cy - 11),
                   (cx + 4.4, cy - 7), (cx + 13, cy + 10)], k, (k, 1.6)))
    return ("cobalt, pearl-white and emerald horizontal stripes with a plum-ink Basotho hat on the white band", L, "pearl")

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
    L = hstripes(["red", "ink", "green"], [1, 2, 1])
    L.append((dens(crescent((cx - 2.2, cy), 9.5, (cx + 1.2, cy), 8.0), 1.0), "pearl", ("pearl", 0.6)))
    L.append(st(cx + 5.6, cy, 5.6, "pearl", 72, 0.5))
    return ("crimson-red, plum-ink and emerald horizontal stripes with a pearl-white crescent and star on the black band", L, "ink")

@flag("1f1f1-1f1ee")  # Liechtenstein
def _():
    cx, cy = P(0.17, 0.25)
    L = hstripes(["cobalt", "red"])
    k = "gold"
    L.append(poly([(cx - 9, cy + 6), (cx - 9, cy - 5), (cx - 4.5, cy - 1), (cx, cy - 8), (cx + 4.5, cy - 1), (cx + 9, cy - 5), (cx + 9, cy + 6)], k, (k, 0.9)))
    L.append(poly([(cx - 9.5, cy + 6), (cx + 9.5, cy + 6), (cx + 9.5, cy + 9.2), (cx - 9.5, cy + 9.2)], "saffron", (k, 0.9)))
    for dx in (-9, 0, 9):
        L.append(disc(cx + dx, cy - 5 - (3 if dx == 0 else 0), 1.4, "red", None, 10))
    return ("a cobalt upper half over a crimson-red lower half with a sunny gold crown in the upper hoist", L, "red")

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
        title = f"Flag: {nm} ({title_codes(stem)})"
        full = f"Sillymoji flag of {nm} emoji: a softly waving cloth with {desc}, with satin wave overlay and periwinkle hem."
        full = full.replace("&", "and")
        title = title.replace("&", "and")
        flaglib.build(stem, title, full, layers, keys_used(layers, base), base=base)
        n += 1
    print("generated", n, "of", len(names), "listed;", len(FLAGS), "defined")

if __name__ == "__main__":
    run(sys.argv[1:])
