"""Redrawn crest art shared by the flag lanes.  Each builder returns layer tuples in flat cloth coordinates around (cx, cy)."""
import json
import math
import os

from arabic_data import ARABIC
from flaglib import GRAD, Field, circ, clip, cr, crescent, dens, ell, fx, fy, hband, rect, shield_pts, star, sun


def fill(cx, cy, pts, key, s=1.0, w=0.6, stroke=None, smooth=0, mirror=False):
    P = [(cx + (-x if mirror else x) * s, cy + y * s) for x, y in pts]
    if smooth:
        P = cr(P[-1:] + P + P[:2], smooth)[smooth:-smooth]
    return (dens(P, 1.2), key, (stroke or key, w) if w else None)


def pen(cx, cy, pts, key, w, s=1.0, smooth=True):
    P = [(cx + x * s, cy + y * s) for x, y in pts]
    return (dens(cr(P, 8) if smooth and len(P) > 2 else P, 1.4, closed=False), None, (key, w * s), "o")


def dot(cx, cy, x, y, r, key, s=1.0, w=0):
    return (circ(cx + x * s, cy + y * s, r * s, 24), key, (key, w) if w else None)


HERE = os.path.dirname(os.path.abspath(__file__))
_tone = json.load(open(os.path.join(HERE, "..", "..", "tokens", "palette.json")))["skin"]["1f3fb"]
GRAD.update({
    "skin":  [_tone[k] for k in ("highlight", "core", "falloff")],
    "lime":  ["#B6F07A", "#7FDB5C", "#4DBB62"],
    "ochre": ["#FFCB3D", "#F5A81C", "#E0851F"],
    "rust":  ["#D9641F", "#B8481F", "#A03A2B"],
})

# outlines of the originals on Wikimedia Commons, simplified by trace_charge.py
CHARGES = json.load(open(os.path.join(HERE, "charges.json")))


def charge(name, part, cx, cy, key, s=1.0, w=0.3, stroke=None, mirror=False):
    m = -s if mirror else s
    return ([[(cx + x * m, cy + y * s) for x, y in ring] for ring in CHARGES[name][part]], key, (stroke or key, w) if w else None)


def both(half):
    """Closed outline from a right half listed top to bottom."""
    return half + [(-x, y) for x, y in half[::-1]]


def around(half):
    """both() for a half that starts and ends on the middle line, without the double points that leave a nub when smoothed."""
    return half + [(-x, y) for x, y in half[-2:0:-1]]


def clipc(subj, clp):
    """Clip a polygon to a convex shape, so crest contents cannot spill past their shield."""
    n = len(clp)
    sg = 1 if sum(clp[i][0] * clp[(i + 1) % n][1] - clp[(i + 1) % n][0] * clp[i][1] for i in range(n)) > 0 else -1
    out = list(subj)
    for i in range(n):
        a, b = clp[i], clp[(i + 1) % n]

        def side(p):
            return sg * ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]))
        inp, out = out, []
        for j in range(len(inp)):
            p, q = inp[j - 1], inp[j]
            sp, sq = side(p), side(q)
            if (sp < 0) != (sq < 0):
                t = sp / (sp - sq)
                out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
            if sq >= 0:
                out.append(q)
    return dens(out, 1.4) if len(out) > 2 else out


def crescent_open(cx, cy, r, shift, r2, ang):
    """Crescent opening toward `ang` (0 = fly, -90 = up). Built facing the fly, then turned, so its tips never join up."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return dens([(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in crescent((0, 0), r, (shift, 0), r2)], 1.0)


def arabic(name, cx, cy, sc, key, w=0.3):
    cs = ARABIC[name]
    xs, ys = [p[0] for c in cs for p in c], [p[1] for c in cs for p in c]
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    return ([[(cx + (x - mx) * sc, cy + (y - my) * sc) for x, y in c] for c in cs], key, (key, w))


# official outline of the Canadian flag's leaf, right half, centre stem at y = 2030
_LEAF = [(0, -2000), (332, -1348), (375, -1316), (423, -1321), (750, -1510), (546, -458), (567, -392), (657, -401), (1080, -855), (1185, -608),
         (1216, -575), (1258, -570), (1800, -685), (1614, -113), (1617, -66), (1648, -34), (1860, 65), (919, 827), (896, 862), (899, 900),
         (1015, 1220), (156, 1069), (80, 1090), (45, 1167), (90, 2030)]


def maple_leaf(cx, cy, s):
    return fill(cx, cy, [(x / 1000, y / 1000) for x, y in both(_LEAF)], "red", s, 0.7)


def geo(cx, cy, pts, sc, key, w):
    """Map outline from (lon, lat) pairs, equirectangular around its own centre; `sc` is px per degree of latitude."""
    lon = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2
    lat = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
    k = math.cos(math.radians(lat))
    return fill(cx, cy, [((x - lon) * k, lat - y) for x, y in pts], key, sc, w)


CYPRUS = [(32.27, 35.10), (32.42, 35.05), (32.55, 35.17), (32.68, 35.19), (32.84, 35.14), (32.94, 35.20), (32.92, 35.40), (33.10, 35.35), (33.32, 35.34),
          (33.65, 35.37), (33.92, 35.42), (34.15, 35.50), (34.40, 35.61), (34.59, 35.69), (34.56, 35.62), (34.35, 35.50), (34.15, 35.41), (33.97, 35.30),
          (33.90, 35.20), (33.96, 35.10), (34.08, 34.97), (33.88, 34.96), (33.70, 34.97), (33.63, 34.86), (33.50, 34.79), (33.30, 34.71), (33.10, 34.68),
          (33.03, 34.62), (33.01, 34.57), (32.93, 34.58), (32.92, 34.65), (32.70, 34.65), (32.45, 34.73), (32.32, 34.88)]
KOSOVO = [(20.762, 42.052), (20.717, 41.847), (20.59, 41.855), (20.523, 42.218), (20.284, 42.32), (20.071, 42.589), (20.258, 42.813), (20.497, 42.885),
          (20.635, 43.217), (20.814, 43.272), (20.957, 43.131), (21.143, 43.069), (21.274, 42.910), (21.439, 42.863), (21.633, 42.677), (21.775, 42.683),
          (21.663, 42.439), (21.543, 42.320), (21.577, 42.245), (21.353, 42.207)]


def olive_pair(cx, cy, s, key="green"):
    L = []
    for sg in (-1, 1):
        L.append(pen(cx, cy, [(sg * -3, 3), (sg * 4, 1.6), (sg * 12, -2.5), (sg * 17, -8.5)], key, 1.5, s))
        for x, y, a in ((5, 3.6, 10), (8.6, -2.4, -62), (11.4, 0.8, -12), (14.2, -7.6, -80), (16.6, -3.4, -34), (17.6, -10.6, -62)):
            L.append((ell(cx + sg * x * s, cy + y * s, 3.1 * s, 1.35 * s, sg * a), key, (key, 0.3)))
    return L


def albanian_eagle(cx, cy, s=1.0):
    return [charge("albania", "eagle", cx, cy, "ink", s)] + [(ell(cx + sg * 7.6 * s, cy - 22.2 * s, 1.15 * s, 0.8 * s, sg * 8), "red", None) for sg in (-1, 1)]


def samoa_eagle(cx, cy, s=1.0):
    head = [(-7.6, -4.6), (-10, -8), (-14.4, -8.6), (-17.6, -6), (-18, -1.6), (-15, 1.6), (-10, 3.4), (-6, 4.6), (-3.4, -0.4)]
    return [
        fill(cx, cy, [(-5, -3), (-6.4, -12), (-4, -21), (-1.2, -16.4), (0.6, -20.6), (3, -15.6), (6, -18), (7, -9), (6, -2)], "brown", s, 0.8),
        fill(cx, cy, [(-2, -1), (2.6, -11), (9, -19), (18.4, -23), (16.6, -18.6), (22, -18.6), (18.4, -14.4), (23, -13), (18, -10), (21, -7), (13, -4), (8, 1)], "amber", s, 0.9, "brown"),
        fill(cx, cy, [(9, 0), (18, 0.4), (23.4, 3.6), (19.6, 5), (22, 9), (16, 9), (10, 6.4)], "pearl", s, 1.0, "brown"),
        fill(cx, cy, [(-9, -3), (-1, -4.6), (8, -2), (14, 3), (11, 7.6), (3, 9), (-5, 7.4), (-10, 3)], "brown", s, 0.8, smooth=4),
        pen(cx, cy, [(-1, 7), (-3.4, 12.4)], "gold", 2.4, s), pen(cx, cy, [(5, 7), (4.4, 11.6)], "gold", 2.4, s),
        fill(cx, cy, head, "pearl", s, 1.0, "brown", smooth=4),
        fill(cx, cy, [(-16.4, -5.6), (-21, -5), (-23.6, -2), (-22.6, 2.4), (-20.6, -0.2), (-16.6, 0.2)], "gold", s, 0.9, "amber"),
        dot(cx, cy, -13.6, -4, 1.25, "ink", s), pen(cx, cy, [(-16, -6), (-11, -5.4)], "brown", 1.1, s),
        pen(cx, cy, [(-18, 14.4), (14, 11.4)], "amber", 2.6, s), dot(cx, cy, -18.4, 14.5, 3.0, "amber", s),
        pen(cx, cy, [(-12, 18), (-6, 15), (-1, 17.6), (5, 14.6), (10, 17), (15, 15)], "gold", 2.2, s),
        pen(cx, cy, [(-4.6, 11), (-2.2, 14.4)], "gold", 1.8, s), pen(cx, cy, [(2.8, 10.4), (6, 13.6)], "gold", 1.8, s)]


def bermuda_lion(cx, cy, s=1.0):
    L = [pen(cx, cy, [(5, 9.6), (9.4, 8), (10.2, 3.6), (8.8, 0.4), (10, -2.4)], "red", 1.7, s), dot(cx, cy, 10, -3.2, 1.7, "red", s),
         fill(cx, cy, [(-4, -4), (4, -4), (6.4, 3), (7, 9), (0, 11), (-7, 9), (-6.4, 3)], "red", s, 0.8, smooth=4)]
    for sg in (-1, 1):
        L.append((ell(cx + sg * 6.2 * s, cy + 10.4 * s, 3.0 * s, 1.9 * s), "red", ("wine", 0.8)))
    L.append((sun(cx, cy - 7.4 * s, 8.4 * s, 13, 0.82, 180), "wine", ("wine", 0.8)))
    L.append((sun(cx, cy - 7.4 * s, 6.2 * s, 11, 0.84, 196), "red", None))
    L += [fill(cx, cy, [(-3.4, -11.4), (0, -12.2), (3.4, -11.4), (3.8, -8), (3, -4), (0, -2.2), (-3, -4), (-3.8, -8)], "red", s, 0.8, "wine", smooth=4),
          fill(cx, cy, [(-3, -6.2), (0, -7.4), (3, -6.2), (2.4, -3.6), (0, -3), (-2.4, -3.6)], "saffron", s, 0.4, smooth=4),
          fill(cx, cy, [(-1.4, -6.8), (1.4, -6.8), (0, -5.2)], "ink", s, 0.5),
          pen(cx, cy, [(0, -5.2), (0, -4.4)], "ink", 0.6, s, False), pen(cx, cy, [(-1.4, -3.8), (0, -4.4), (1.4, -3.8)], "ink", 0.6, s)]
    L += [dot(cx, cy, sg * 1.9, -8.8, 0.85, "ink", s) for sg in (-1, 1)]
    L += [
          fill(cx, cy, [(-5.2, -0.4), (5.2, -0.4), (5.2, 4.8), (0, 10), (-5.2, 4.8)], "gold", s, 1.0, "wine"),
          fill(cx, cy, [(-4.2, 4.4), (4.2, 4.4), (0, 8.6)], "cobalt", s, 0.3),
          fill(cx, cy, [(-3.9, 2.4), (3, 3.6), (2.5, 5.8), (-2.5, 5)], "brown", s, 0.6),
          pen(cx, cy, [(-1.2, 2.8), (0.5, 0.4)], "brown", 1.2, s, False)]
    L += [dot(cx, cy, sg * 5.8, 0.6, 2.1, "red", s, 0.6) for sg in (-1, 1)]
    return L


def bosun_bird(cx, cy, s=1.0):
    return [
        pen(cx, cy, [(-3, 4), (-9, 9), (-17, 11), (-24, 8.6)], "gold", 2.2, s),
        fill(cx, cy, [(-1, -1), (-6, -8), (-6.6, -15), (-10, -20), (-2, -16.4), (2.6, -10), (5, -2)], "gold", s, 1.0),
        fill(cx, cy, [(-2, 0), (-9, -3.4), (-13, -8), (-20, -10.4), (-10.6, -11), (-4, -7.4), (2.6, -1)], "gold", s, 1.0),
        fill(cx, cy, [(-6, 4.4), (-3, 0), (3, -1.6), (7, -3.6), (10.6, -3), (10.4, 0.4), (6, 3.4), (1, 5.6)], "gold", s, 0.8, smooth=4),
        fill(cx, cy, [(10, -3), (15.6, -0.6), (10, 0.4)], "gold", s, 0.8),
        dot(cx, cy, 8.6, -1.8, 0.8, "ink", s)]


def saladin_eagle(cx, cy, s=1.0):
    half = [(0, -7), (2.8, -7), (5, -8.2), (7.8, -9.6), (9.6, -7.4), (10.2, -2), (9.8, 6.4), (8.4, 5), (7.8, 8.2), (6.4, 5.6), (5.6, 7), (4.8, 4), (4.4, 7.4), (2.8, 10.4), (0, 10.4)]
    L = [fill(cx, cy, both(half), "gold", s, 0.8, "amber"),
         fill(cx, cy, [(-2.6, -7), (-3, -11), (-1, -13.4), (1.6, -13), (3, -10.6), (2.8, -7)], "gold", s, 0.8, "amber"),
         fill(cx, cy, [(-2.6, -12.2), (-5.6, -11), (-5.2, -10), (-2.6, -10.2)], "amber", s, 0.5), dot(cx, cy, -0.8, -11.2, 0.8, "ink", s)]
    for sg in (-1, 1):
        L.append(pen(cx, cy, [(sg * 7, -5), (sg * 7, 3)], "amber", 1.2 / s, s))
    sh = [(-3.8, -4.6), (3.8, -4.6), (3.8, 2), (0, 6), (-3.8, 2)]
    for x0, x1, k in ((-3.8, -1.27, "red"), (-1.27, 1.27, "pearl"), (1.27, 3.8, "ink")):
        q = clipc([(x0, -5), (x1, -5), (x1, 7), (x0, 7)], sh)
        L.append((dens([(cx + x * s, cy + y * s) for x, y in q], 1.0), k, None))
    L.append(fill(cx, cy, [(-5.8, 10.4), (5.8, 10.4), (4.8, 13), (-4.8, 13)], "amber", s, 0.8))
    return L


def quetzal_crest(cx, cy, s=1.0):
    L = []
    for sg in (-1, 1):
        L.append(pen(cx, cy, [(sg * 1.5, 13), (sg * 9, 10), (sg * 12.6, 3), (sg * 12, -5), (sg * 8.4, -10.4)], "green", 1.5, s))
        for x, y, a in ((6, 13, 18), (11, 9.4, -30), (14.2, 3.6, -62), (14, -3, -86), (11.6, -9, -118), (9, 6.6, -58), (10.2, -1, -100)):
            L.append((ell(cx + sg * x * s, cy + y * s, 2.7 * s, 1.25 * s, sg * a), "green", ("green", 0.3)))
        L.append(pen(cx, cy, [(sg * 8, 9), (sg * -7.4, -4.6)], "brown", 1.3, s))
    return L + [
        fill(cx, cy, [(-7, 0), (7, 0), (7, 6.6), (-7, 6.6)], "pearl", s, 1.1, "amber"),
        pen(cx, cy, [(-4, 2.4), (4, 2.4)], "amber", 0.9, s), pen(cx, cy, [(-4, 4.4), (4, 4.4)], "amber", 0.9, s),
        pen(cx, cy, [(1.6, -2.4), (4.2, 3), (3.6, 9), (5.6, 13.4)], "pine", 1.9, s),
        fill(cx, cy, [(-3.4, -10.4), (-1, -12), (1.4, -10.4), (2, -7), (3.6, -3), (2.2, 0), (-0.8, -0.8), (-2.6, -4), (-2.4, -8)], "pine", s, 0.6, smooth=4),
        fill(cx, cy, [(-2.2, -6.4), (0.2, -4.4), (0.8, -0.9), (-1.4, -1.9), (-2.5, -4)], "red", s, 0.3),
        fill(cx, cy, [(-3.2, -10.4), (-5.6, -9.2), (-3, -8.6)], "gold", s, 0.5), dot(cx, cy, -1.5, -10, 0.6, "pearl", s)]


def steppe_eagle(cx, cy, s=1.0):
    half = [(0, 1), (2, 0.4), (3.6, 2.6), (9, 2.4), (15, -1), (20, -6.6), (22.6, -11.4), (23, -6), (21.4, -2.4), (22, 0.6), (18.8, 1.4), (18.6, 4.6), (15, 4.8), (13.8, 7.8),
            (10.2, 7), (8, 9.6), (4.4, 7.8), (3.2, 9.4), (5.6, 14), (2, 13), (0, 15)]
    return [fill(cx, cy, both(half), "gold", s, 0.8), dot(cx, cy, -0.4, 0.4, 2.7, "gold", s), fill(cx, cy, [(-2, -1.6), (-5.6, 0.6), (-2, 1.8)], "gold", s, 0.6)]


def ceylon_lion(cx, cy, s=1.0, key="gold", ground="wine"):
    """Lion passant facing the hoist, its raised forepaw round the grip of an upright sword."""
    body = [(-16.4, -6.4), (-15, -9.4), (-12.4, -10.4), (-11, -13.4), (-7, -14), (-3.4, -12), (-1.4, -8), (3, -6.2), (9, -6.6), (13, -5), (14.6, -1.4),
            (13.8, 2.6), (16, 6), (14.8, 10), (15.2, 13.4), (17.4, 14.6), (17.4, 16.4), (11.8, 16.4), (11.6, 10.6), (12, 7.4), (9.4, 4.4), (7.6, 8.4), (5.4, 11.4),
            (6, 14), (7.8, 14.8), (7.8, 16.4), (2.4, 16.4), (2.2, 11), (4, 6.6), (3.6, 3.6), (-1.6, 4), (-3.6, 7), (-4.6, 13.4), (-2.8, 14.8), (-2.8, 16.4), (-8, 16.4),
            (-7.6, 11), (-8.8, 5.4), (-10.6, 1.6), (-11.6, -1.4), (-14.6, -1.6), (-15.2, -3), (-12.6, -3.8), (-15.6, -4.4)]
    L = [fill(cx, cy, [(-21, 1.6), (-21.4, -12), (-20, -15.4), (-18.6, -12), (-19, 1.6)], key, s, 0.5), pen(cx, cy, [(-22.6, 1.6), (-17.4, 1.6)], key, 1.5, s, False),
         pen(cx, cy, [(-20, 1.6), (-20, 8.4)], key, 1.5, s, False), dot(cx, cy, -20, 8.8, 1.3, key, s),
         pen(cx, cy, [(-8.4, 2.6), (-14.4, 6.4), (-19.2, 4.7)], key, 3.8, s),
         pen(cx, cy, [(13.6, -4), (18.4, -5), (19, -9.6), (15.4, -12), (17, -15.6)], key, 1.9, s), dot(cx, cy, 17.4, -16.4, 1.9, key, s),
         fill(cx, cy, body, key, s, 0.8)]
    if ground:
        L += [pen(cx, cy, [(-9.6, -10.6), (-7, -7), (-6.6, -2.4), (-8.8, 1.6)], ground, 0.95, s), pen(cx, cy, [(-5.8, -11), (-3.2, -7), (-3, -2), (-5, 2.4)], ground, 0.95, s),
              dot(cx, cy, -13, -7.4, 0.8, ground, s)]
    return L


def spain_flag():
    cx, cy = fx(0.31), fy(0.5)
    sy = cy + 1.8
    sp = shield_pts(cx, sy, 18, 21)
    part = lambda x0, y0, x1, y1: dens(clip(sp, x0, y0, x1, y1), 1.5)
    L = [hband(0, "red", 4), hband(3, "red", 4)]
    for sg in (-1, 1):
        L.append((rect(cx + sg * 13.4 - 1.9, cy - 10, cx + sg * 13.4 + 1.9, cy + 13, 1.5), "pearl", ("wine", 1.0)))
        L.append((rect(cx + sg * 13.4 - 2.9, cy - 12.4, cx + sg * 13.4 + 2.9, cy - 10, 1.5), "red", ("wine", 0.7)))
    L += [(part(0, 0, cx, sy), "red", None), (part(cx, 0, 130, sy), "pearl", None), (part(0, sy, cx, 130), "gold", None), (part(cx, sy, 130, 130), "red", None),
          (part(cx - 6.8, sy, cx - 5.1, 130), "red", None), (part(cx - 3.4, sy, cx - 1.7, 130), "red", None),
          (circ(cx, sy, 3.0, 24), "cobalt", None), (sp, None, ("wine", 1.4))]
    crown = [(-6.2, -8), (-6.6, -14.6), (-3.3, -11.6), (0, -16), (3.3, -11.6), (6.6, -14.6), (6.2, -8)]
    L.append((dens([(cx + x, cy + y) for x, y in crown], 1.5), "amber", ("wine", 0.9)))
    return L


def mexican_eagle(cx, cy, s=1.0):
    L = []
    for sg in (-1, 1):
        L.append(pen(cx, cy, [(sg * 0.5, 14.4), (sg * 9, 11.6), (sg * 15, 5.4), (sg * 17, -1.4)], "green", 1.2, s))
        for x, y, a in ((3.8, 15.4, 6), (8.4, 13.8, -20), (12.6, 10.8, -38), (15.8, 6.4, -56), (17.6, 1.2, -74), (17.4, -4, -96), (6.6, 11.2, -28), (11, 7.8, -46), (14, 3, -62)):
            L.append((ell(cx + sg * x * s, cy + y * s, 2.6 * s, 1.15 * s, sg * a), "green", ("green", 0.2)))
    for x, y, rx, ry, a in ((-10.6, 1.8, 3, 1.9, 40), (-6.2, 4.4, 3.2, 2.0, 22), (-1, 5.6, 3.4, 2.1, 8), (8.8, 4.8, 3.2, 2, -24), (3.8, 6.4, 3.4, 2.5, 0)):
        L.append((ell(cx + x * s, cy + y * s, rx * s, ry * s, a), "pine", ("pearl", 0.35)))
    L += [dot(cx, cy, -12.2, -0.4, 1.2, "red", s), dot(cx, cy, 11, 3.2, 1.2, "red", s)]
    L += [charge("mexico", "eagle", cx, cy, "brown", s, 0.3), charge("mexico", "dark", cx, cy, "rust", s, 0),
          pen(cx, cy, [(-9.4, -13.8), (-8.8, -11.8), (-6.4, -10.8), (-7.4, -8.4), (-8.8, -6), (-8, -3.8), (-5.4, -2.4), (-7.6, -0.8), (-10, -2.4), (-11.4, -5), (-11, -7.2)], "green", 1.6, s), pen(cx, cy, [(-11, -7.4), (-11.6, -8.8)], "gold", 1.5, s, False),
          fill(cx, cy, [(-10.4, -14.6), (-8.8, -15.8), (-7.2, -15.4), (-7.8, -14), (-8.4, -12.6), (-10.2, -12.8)], "green", s, 0.3, smooth=4),
          fill(cx, cy, [(-6.4, -13), (-4, -12.6), (-3.6, -11.6), (-5.4, -11.2), (-6.2, -9.6), (-7.6, -11)], "gold", s, 0.4),
          pen(cx, cy, [(-3, -2), (-6.4, -2), (-6.8, -0.4)], "gold", 1.5, s), pen(cx, cy, [(1.6, 3.4), (3.8, 2.6), (6, 3.4)], "gold", 1.7, s),
          dot(cx, cy, -5.4, -13.8, 0.6, "ink", s)]
    return L


def moldovan_eagle(cx, cy, s=1.0):
    wing = [(3, -10.2), (6.4, -11.8), (8.2, -12.2), (8, -14.6), (11, -17.2), (14, -13.4), (14.2, 14), (12, 11.4), (10.6, 9.8), (8.2, 6), (3, 0)]
    L = []
    for sg in (-1, 1):
        L.append(fill(cx, cy, [(sg * x, y) for x, y in wing], "brown", s, 0.8, "rust"))
        for x, y1 in ((10, 9), (12.1, 11.4)):
            L.append(pen(cx, cy, [(sg * x, -9), (sg * x, y1)], "rust", 0.8, s, False))
        L.append(pen(cx, cy, [(sg * 8.4, -9.6), (sg * 9.2, -8.8), (sg * 11, -9.8), (sg * 12.8, -8.8), (sg * 14, -9.8)], "rust", 0.8, s, False))
        L.append(fill(cx, cy, [(sg * x, y) for x, y in ((1, 8), (3.4, 8), (7, 16), (4, 17.6), (1.6, 13))], "brown", s, 0.8, "rust"))
    L += [fill(cx, cy, around([(0, 8), (1.6, 9), (3.4, 18), (0, 20.8)]), "brown", s, 0.8, "rust"),
          fill(cx, cy, cr([(-4.6, -9.6), (-2.6, -12.4), (-2, -15.6), (-2.2, -18.2), (-0.6, -19.8), (1.6, -19.4), (3.2, -17.8), (2.2, -15.4), (2.6, -12.4), (4.6, -9.6)], 5), "brown", s, 0.8, "rust"),
          fill(cx, cy, cr([(-1.9, -18.9), (-3.8, -18.4), (-5, -17), (-4.9, -15.2)], 4) + cr([(-4.9, -15.2), (-3.8, -16.4), (-1.9, -16.4)], 4), "red", s, 0.4), dot(cx, cy, -0.6, -17.8, 0.7, "ink", s)]
    sh = around([(0, -10), (8.2, -10), (8.2, 5), (0, 9.4)])
    L += [fill(cx, cy, sh, "red", s, 0), fill(cx, cy, clipc([(-9, -1), (9, -1), (9, 10), (-9, 10)], sh), "cobalt", s, 0), fill(cx, cy, sh, None, s, 1.2, "gold")]
    for sg in (-1, 1):
        L.append(fill(cx, cy, [(sg * x, y) for x, y in cr([(2.6, -8.6), (5, -7), (5.4, -4), (3.8, -1.8), (0.4, -1.2)], 5) + cr([(0.4, -3), (2.8, -3.4), (3.8, -5), (3.4, -7), (2.6, -8.6)], 5)], "gold", s, 0.2))
    head = around([(0, -3), (2.2, -2.6), (4.4, -1.6), (4, -0.4), (2, 0), (1.4, 3), (2.2, 4.6), (1.6, 6), (0, 6.6)])
    return L + [fill(cx, cy, head, "gold", s, 0.2)] + [dot(cx, cy, sg * 1.2, 0.6, 0.5, "ink", s) for sg in (-1, 1)]


def paradise_bird(cx, cy, s=1.0):
    return [charge("papua", "bird", cx, cy, "gold", s)]


def fish_eagle(cx, cy, s=1.0):
    L = [charge("zambia", "eagle", cx, cy, "saffron", s, 0.4)]
    for pts in ([(-3.8, -3.2), (-3.4, -0.8), (-5, 0.4)], [(0.2, -3), (1.6, -1.6), (2, 0.4)], [(-4.4, -2.6), (-11, -4), (-18.6, -6.4)], [(-4.4, -1.2), (-10, -2), (-16.4, -2.4)], [(2.4, -2), (9, -3), (17.6, -6.2)], [(2.6, -0.6), (10, -1.2), (18, -3.4)]):
        L.append(pen(cx, cy, pts, "rust", 0.8, s))
    return L + [dot(cx, cy, -1, -5.5, 0.6, "ink", s)]


def zimbabwe_bird(cx, cy, s=1.0):
    body = [(-2.2, -6), (1.4, -5), (3, -2), (8, 2), (9.4, 5), (5, 4), (2, 3), (1, 5), (-3, 5), (-3.4, 0), (-3, -3.6)]
    return [fill(cx, cy, [(-7, 11), (7, 11), (7, 8), (4.6, 8), (4.6, 5), (-4.6, 5), (-4.6, 8), (-7, 8)], "gold", s, 1.0, "amber"),
            fill(cx, cy, body, "gold", s, 1.0, "amber"),
            dot(cx, cy, -1.6, -7.4, 3.0, "gold", s, 0.5),
            fill(cx, cy, [(-3.6, -9.6), (-7.2, -8), (-7.6, -4.6), (-5.6, -6.2), (-3.4, -5.6)], "gold", s, 0.8, "amber"),
            pen(cx, cy, [(-1.4, -2.6), (2.4, 0.2), (7.4, 3.6)], "amber", 1.2, s),
            dot(cx, cy, -2.4, -7.8, 0.75, "ink", s),
            pen(cx, cy, [(-7, 9.6), (7, 9.6)], "amber", 0.9, s, False)]


def bauhinia(cx, cy, s=1.0):
    petal = [(-0.6, -0.8), (-4.4, -3), (-7.4, -7.4), (-7.6, -13), (-4.6, -18.2), (0, -21), (5.2, -21.6), (4, -19), (4.4, -15.6), (6, -12), (5.4, -8), (2.4, -4.4), (0.8, -2)]
    L = [dot(cx, cy, 0, 0, 1.6, "pearl", s)]
    for i in range(5):
        ca, sa = math.cos(math.radians(72 * i)), math.sin(math.radians(72 * i))

        def t(pts):
            return [(x * ca - y * sa, x * sa + y * ca) for x, y in pts]
        L.append(fill(cx, cy, t(petal), "pearl", s, 0.3, smooth=4))
        L.append(pen(cx, cy, t([(-0.4, -3), (-3.2, -6.6), (-2.6, -11)]), "red", 0.8, s))
        sx, sy = t([(-1.0, -13.4)])[0]
        L.append((star(cx + sx * s, cy + sy * s, 2.5 * s, 72 * i), "red", ("red", 0.2)))
    return L


def afghan_emblem(cx, cy, s=1.0):
    L = []
    for sg in (-1, 1):
        arc = [(sg * 17.6 * math.sin(math.radians(a)), 17.6 * math.cos(math.radians(a))) for a in range(8, 151, 14)]
        L.append(pen(cx, cy, arc, "pearl", 1.4, s))
        for a in range(30, 151, 17):
            for off, turn in ((1.9, 22), (-1.9, -22)):
                t = math.radians(a)
                x, y = sg * (17.6 + off) * math.sin(t), (17.6 + off) * math.cos(t)
                heading = math.degrees(math.atan2(-math.sin(t), sg * math.cos(t)))
                L.append((ell(cx + x * s, cy + y * s, 3.0 * s, 1.35 * s, heading - sg * turn), "pearl", ("pearl", 0.3)))
    dome = [(0, -12.4), (1.6, -10.2), (4.8, -8.4), (6.4, -5.4), (6, -2.6), (4.8, -1), (-4.8, -1), (-6, -2.6), (-6.4, -5.4), (-4.8, -8.4), (-1.6, -10.2)]
    L.append(fill(cx, cy, dome, "pearl", s, 0.6))
    for sg in (-1, 1):
        L.append(fill(cx, cy, [(sg * 8.4, -6), (sg * 11.6, -6), (sg * 11.6, 10), (sg * 8.4, 10)], "pearl", s, 0.6))
        L.append(dot(cx, cy, sg * 10, -7.4, 2.1, "pearl", s))
    L.append(fill(cx, cy, [(-9, 0), (9, 0), (9, 11.4), (-9, 11.4)], "pearl", s, 0.6))
    L.append(fill(cx, cy, [(-4.4, 10), (-4.4, 5), (-3, 2.8), (0, 1.4), (3, 2.8), (4.4, 5), (4.4, 10)], "red", s, 0))
    L.append(fill(cx, cy, [(-13, 11), (13, 11), (13, 14), (-13, 14)], "pearl", s, 1.0))
    return L


_DOLPHIN = [(9.4, 1.8), (6.4, 0.6), (4.6, -1.6), (1.4, -2.9), (-0.6, -5.4), (-1.8, -2.6), (-4.6, -1.6), (-6.6, 0.2), (-9.6, -1.4), (-8.4, 1.4), (-9.4, 4.2),
            (-6.4, 2.4), (-4.2, 0.9), (-1.2, 0), (2, 0.7), (4.4, 2.6), (6.8, 2.6)]


def dolphin_ring(cx, cy, s=1.0, key="saffron"):
    L = []
    for turn in (0, 120, 240):
        ca, sa = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        pts = [(x * ca - (y * 1.5 - 12.8) * sa, x * sa + (y * 1.5 - 12.8) * ca) for x, y in _DOLPHIN]
        L.append(fill(cx, cy, pts, key, s, 0.2))
    return L


def bolivian_arms(cx, cy, s=1.0):
    L = []
    a = math.radians(-24)
    for sg in (-1, 1):
        def at(r, off=0.0):
            return (sg * (4 + r * math.cos(a) - off * math.sin(a)), r * math.sin(a) + off * math.cos(a) + 6)
        L.append(pen(cx, cy, [at(0), at(16)], "brown", 1.6, s, False))
        L.append(fill(cx, cy, [at(3, 0.8), at(15, 0.8), at(13, 4.2), at(15, 7.6), at(3, 7.6)], "red", s, 0.8, "wine"))
        L.append(dot(cx, cy, *at(16.6), 1.3, "amber", s))
    oval = ell(cx, cy + 6 * s, 7.2 * s, 7.6 * s)
    L.append((oval, "azure", ("brown", 1.4 * s)))
    L.append(fill(cx, cy, [(-6.4, 9.4), (0, 2), (6.4, 9.4)], "brown", s, 0.4))
    L.append(fill(cx, cy, [(-6, 9), (6, 9), (3.4, 12.2), (0, 13.2), (-3.4, 12.2)], "green", s, 0.4))
    L.append((oval, None, ("brown", 1.4 * s)))
    for sg in (-1, 1):
        wing = [(1.6, -6), (5, -10), (9, -12.6), (19, -13.4), (14.6, -11.2), (18, -10), (13.6, -8.8), (16, -7), (11, -6.6), (6, -4.6), (2, -2.6)]
        L.append(fill(cx, cy, [(sg * x, y) for x, y in wing], "ink", s, 0.5))
    L.append(fill(cx, cy, [(-1.6, -2.4), (1.6, -2.4), (2.8, 0.4), (0, -0.2), (-2.8, 0.4)], "ink", s, 0.5))
    L.append(fill(cx, cy, [(0, -8.6), (2.8, -6.4), (3, -3.4), (0, -1), (-3, -3.4), (-2.8, -6.4)], "ink", s, 0.6, smooth=4))
    L.append(pen(cx, cy, [(0, -6.4), (-0.6, -11.4)], "ink", 2.4, s, False))
    L.append(dot(cx, cy, -0.8, -12.4, 2.7, "ink", s))
    L.append(fill(cx, cy, [(-2.6, -14), (-6, -12.8), (-6, -9.8), (-4.6, -11.4), (-2.6, -11)], "saffron", s, 0.5))
    L.append(pen(cx, cy, [(-2.6, -9.2), (-0.4, -8.4), (1.8, -9.4)], "pearl", 1.5, s))
    L.append(dot(cx, cy, -1.4, -13, 0.75, "pearl", s))
    return L


def lion_passant(cx, cy, s, key, eye="ink", mirror=False):
    """Lion passant facing the hoist: maned profile head, raised forepaw, tail curled over the back."""
    def f(pts, w=0.5, smooth=0):
        return fill(cx, cy, pts, key, s, w, smooth=smooth, mirror=mirror)

    def leg(pts, w=2.9):
        return pen(cx, cy, [(-x if mirror else x, y) for x, y in pts], key, w, s)
    mane = [(-13.4, -6.4), (-11, -9.8), (-9, -8.4), (-6.4, -9.6), (-5.6, -6.6), (-2.6, -5.6), (-4.4, -3), (-2.8, -0.6), (-6, 0.2), (-7, 3), (-9.6, 0.8), (-12.6, -0.6)]
    return [
        leg([(10.6, -1.6), (14.6, -3), (15.6, -7), (12.6, -9.6), (8.6, -9)], 1.7), leg([(8.6, -9), (7, -7.8)], 3.0),
        leg([(-6, 1), (-10.6, 3.6), (-14.6, 2.6)]), leg([(-4, 1), (-4.6, 7.6), (-7, 8.2)]),
        leg([(6.4, 0), (4.6, 4.4), (5.8, 8), (3.6, 8.4)]), leg([(10, 0), (12.4, 4.4), (10.8, 8), (8.8, 8.4)], 3.2),
        f([(-7, -3), (0, -4), (6, -3.4), (10.6, -4), (12.6, -1), (10.6, 2.4), (5, 2), (-1, 3), (-7, 2.6)], 0.6, 4),
        fill(cx, cy, mane, key, s, 1.0, "amber", mirror=mirror),
        f([(-11, -7), (-14.6, -5.6), (-15.8, -3.2), (-14.6, -1.4), (-11, -1.2)], 0.6),
        dot(cx, cy, 11.6 if mirror else -11.6, -5, 0.8, eye, s)]


def lion_small(cx, cy, s, key):
    """Lion passant for charges a few pixels high, where lion_passant's mane and four legs fill in."""
    def leg(a, b):
        return pen(cx, cy, [a, b], key, 0.9, s, False)
    return [fill(cx, cy, [(-2.4, -0.9), (0, -0.5), (2.4, -0.9), (2.8, 0.4), (2, 0.9), (-0.4, 0.5), (-2.4, 1)], key, s, 0.4, smooth=3),
            (sun(cx - 3.3 * s, cy - 0.8 * s, 2.2 * s, 9, 0.78, 180), key, (key, 0.3 * s)),
            dot(cx, cy, -3.9, -1, 0.45, "red", s),
            leg((-2.2, 0.4), (-4.8, 1.2)), leg((-1.2, 0.6), (-1.8, 2.2)), leg((1.2, 0.6), (0.6, 2.2)), leg((2.2, 0.4), (3.2, 2.2)),
            pen(cx, cy, [(2.6, -0.4), (4.4, -0.6), (4.5, -2.2), (3, -2.4)], key, 0.8, s)]


def parrot(cx, cy, s=1.0):
    return [
        pen(cx, cy, [(-7.6, 8.4), (7.6, 8.4)], "brown", 1.8, s, False),
        fill(cx, cy, [(0.6, 5), (6.4, 11.6), (3.2, 12.8), (-0.8, 7)], "pine", s, 0.6),
        fill(cx, cy, [(-4, -4), (1, -6), (4.4, -1), (4.6, 4), (2, 8), (-2.4, 6.6), (-4.6, 2)], "violet", s, 0.8, smooth=4),
        fill(cx, cy, [(-0.4, -3), (4.2, -0.4), (5.6, 4.6), (5, 10), (2, 6.6), (0, 2.4)], "green", s, 0.7),
        dot(cx, cy, -1.6, -5.8, 4.0, "violet", s),
        fill(cx, cy, [(-4.4, -8), (-7.6, -6.8), (-7.8, -3.6), (-6, -2), (-6, -4.6), (-3.8, -4.4)], "gold", s, 0.6),
        dot(cx, cy, -2.6, -6.6, 1.3, "pearl", s), dot(cx, cy, -2.8, -6.6, 0.7, "ink", s),
        pen(cx, cy, [(-2, 7), (-2, 8.6)], "gold", 1.6, s, False), pen(cx, cy, [(1.4, 7.4), (1.4, 8.8)], "gold", 1.6, s, False)]


def thunder_dragon(cx, cy, s=1.0):
    """Scales would close up below 200px: the belly plates, the mane, the jaw and the jewels carry the drawing."""
    L = [charge("bhutan", "dragon", cx, cy, "pearl", s, 1.4, "amber"), charge("bhutan", "dragon", cx, cy, "pearl", s, 0)]
    for pts in ([(10.4, -14.6), (11.4, -10.8), (13.8, -6), (14.6, -1), (13, 3.8)], [(12.9, 4), (8, 3), (0.4, 1), (-5, -0.2), (-9, 0.8), (-11.4, 4), (-11, 8)],
                [(15, -16.8), (10.6, -16.8), (7.6, -15.2), (3.6, -14.4)], [(-14.8, 12.6), (-15, 10.6), (-16.6, 10), (-20, 12.8)]):
        L.append(pen(cx, cy, pts, "amber", 0.8, s))
    for x, y, r in ((30.3, -9.9, 3.0), (23.9, 13.7, 3.8), (-4.4, 11.4, 3.1), (-10.5, 25.4, 3.5)):
        L.append((circ(cx + x * s, cy + y * s, r * s, 32), "pearl", ("amber", 0.9)))
    return L + [dot(cx, cy, 22.4, -20.6, 1.25, "ink", s), dot(cx, cy, 27.4, -19, 0.6, "amber", s)]


def ecuador_arms(cx, cy, s=1.0):
    L = []
    for sg in (-1, 1):
        for ang, key in ((26, "gold"), (-10, "red")):
            a = math.radians(ang)

            def at(r, off=0.0):
                return (sg * (6 + r * math.cos(a) - off * math.sin(a)), r * math.sin(a) + off * math.cos(a) + 2)
            L.append(pen(cx, cy, [at(0), at(19)], "brown", 1.5, s, False))
            L.append(fill(cx, cy, [at(6, 0.6), at(18.6, 0.6), at(16.4, 3.6), at(18.6, 7), at(6, 7)], key, s, 0.9, "amber" if key == "gold" else "pearl"))
    oval = ell(cx, cy + 2.4 * s, 9.6 * s, 12 * s)
    L.append((oval, "azure", ("amber", 2.4 * s)))
    L.append(dot(cx, cy, 0, -4.4, 2.6, "gold", s))
    L.append(fill(cx, cy, [(-9, 7), (-2, -2), (0.6, 1), (3, -0.6), (9, 7)], "brown", s, 0.4))
    L.append(fill(cx, cy, [(-4.4, 1.2), (-2, -2), (0.6, 1), (3, -0.6), (5, 2.2), (2, 1.6), (0.4, 3), (-2, 1)], "pearl", s, 0.4))
    L.append(fill(cx, cy, [(-9.2, 6.4), (9.2, 6.4), (7.4, 11), (4, 13.4), (0, 14.2), (-4, 13.4), (-7.4, 11)], "green", s, 0.4))
    L.append(pen(cx, cy, [(-1, 7), (1.6, 9), (-1.4, 11), (1, 13.4)], "azure", 2.2, s))
    L.append((oval, None, ("amber", 2.4 * s)))
    wing = [(0, -13), (4, -13.6), (8, -18.6), (14, -21), (21, -20), (18.6, -18), (21, -15.6), (17, -15.4), (18, -12), (13.6, -13), (13.6, -9.6), (9, -10.6), (4, -8.4), (0, -8)]
    L.append(fill(cx, cy, both(wing), "ink", s, 1.4, "pearl"))
    L.append(fill(cx, cy, both(wing), "ink", s, 0.3))
    L.append(dot(cx, cy, 0, -16, 2.6, "ink", s, 0.8))
    L.append(pen(cx, cy, [(-2.6, -12.8), (2.6, -12.8)], "pearl", 1.7, s, False))
    L.append(fill(cx, cy, [(-1.8, -17.2), (-5, -15.6), (-1.8, -14.4)], "amber", s, 0.4))
    return L


def ram(cx, cy, s=1.0):
    L = [pen(cx, cy, [(x, 2), (x - 0.6, 8.4)], "pearl", 2.0, s, False) for x in (-4.4, -0.8, 4, 7)]
    for x, y, r in ((-3, 0, 4.4), (2, -0.8, 4.8), (6, 0.6, 4.0), (1, 2, 4.4)):
        L.append(dot(cx, cy, x, y, r, "pearl", s))
    return L + [
        fill(cx, cy, [(-5, -3), (-8.6, -7), (-11.6, -6), (-12.4, -1.4), (-10, -0.4), (-6, 0.6)], "pearl", s, 1.0, smooth=4),
        pen(cx, cy, [(-7.4, -6.4), (-5.4, -6.6), (-4.4, -4), (-6.2, -2.4), (-8, -3.8)], "amber", 1.9, s),
        dot(cx, cy, -9.8, -4.2, 0.85, "ink", s)]


def nutmeg(cx, cy, s=1.0):
    pod = [(-4, -10), (1.4, -6.6), (5.6, -1.4), (6, 3.6), (3.4, 7.6), (-1, 8.8), (-5, 6.6), (-6.4, 2), (-5.8, -3.6)]
    mace = [(0.4, -4.4), (3.8, -0.6), (4.6, 3.4), (2.6, 6.4), (-0.8, 6.8), (1, 3.6), (1.2, 0)]
    return [fill(cx, cy, pod, "gold", s, 1.2, "amber", smooth=4), fill(cx, cy, mace, "red", s, 1.0, "red", smooth=4)]


def haiti_arms(cx, cy, s=1.0):
    L = []
    for sg in (-1, 1):
        L.append(fill(cx, cy, [(sg * x, y) for x, y in ((0, 8), (7.6, -5.6), (9.2, -1.8), (11.6, -3), (12.4, 1.4), (14, 0.6), (13.4, 5), (11, 8.6))], "cobalt", s, 0.6))
        L.append(fill(cx, cy, [(sg * x, y) for x, y in ((0, 8), (3.8, -0.4), (5.2, 3), (5.4, 8))], "red", s, 0.4))
        for x, y in ((7.8, -6), (11.8, -3.4), (14.2, 0)):
            q = math.hypot(x, y - 8)
            ux, uy = x / q, (y - 8) / q
            L.append(pen(cx, cy, [(sg * 1.2, 7), (sg * x, y)], "gold", 0.7, s, False))
            L.append(fill(cx, cy, [(sg * (x - uy * 0.8), y + ux * 0.8), (sg * (x + ux * 3.2), y + uy * 3.2), (sg * (x + uy * 0.8), y - ux * 0.8)], "amber", s, 0.4))
    L.append(pen(cx, cy, [(0, 8), (0.2, -8)], "brown", 1.8, s, False))
    for sg in (-1, 1):
        L.append(fill(cx, cy, [(sg * x, y) for x, y in ((14.2, 4.8), (14.2, 7.4), (3.6, 9.4), (3.4, 7.8))], "amber", s, 0.6))
        L.append((circ(cx + sg * 9 * s, cy + 9 * s, 2.7 * s, 28), "gold", ("amber", 1.2 * s)))
        L += [pen(cx, cy, [(sg * 9 - 2.4 * a, 9 - 2.4 * b), (sg * 9 + 2.4 * a, 9 + 2.4 * b)], "amber", 0.7, s, False) for a, b in ((1, 0), (0, 1))]
    L += [fill(cx, cy, [(-1.9, 7.8), (1.9, 7.8), (1.9, 12), (-1.9, 12)], "red", s, 0.4), pen(cx, cy, [(-1.9, 7.8), (1.9, 7.8)], "gold", 1.0, s, False), pen(cx, cy, [(-1.9, 12), (1.9, 12)], "gold", 1.0, s, False),
          charge("haiti_palm", "palm", cx, cy - 10.2 * s, "green", s, 0.3),
          fill(cx, cy, [(-1.4, -13.6), (-1.6, -15.6), (-0.4, -17), (1.2, -16.6), (1.8, -15), (1.4, -13.6)], "cobalt", s, 0.2, smooth=4), pen(cx, cy, [(-1.2, -13.6), (1.2, -13.6)], "red", 1.1, s, False)]
    return L


def brunei_crest(cx, cy, s=1.0):
    return [charge("brunei", "crest", cx, cy, "red", s, 0.2)]


def omani_khanjar(cx, cy, s=1.0):
    """Two crossed sabres; the dagger with its J-shaped sheath and the belt lie over them inside a red gap."""
    L = []
    for sg in (-1, 1):
        hilt, grip, blade = (-8.4, -11.4), (-5.6, -5.4), [(-3.8, -2.6), (0, 2.6), (4.8, 7), (11.6, 10.8)]
        L.append(pen(cx, cy, [(sg * hilt[0], hilt[1]), (sg * grip[0], grip[1]), (sg * -3.6, -2.2)], "pearl", 1.7, s))
        L.append(fill(cx, cy, [(sg * x, y) for x, y in cr(blade, 6) + cr([(11.6, 10.8), (7.2, 11), (1.4, 7), (-3, 1.8), (-5.4, -1.8)], 6)], "pearl", s, 0.4))
    dagger = cr([(-2.6, -10.6), (-1.2, -11.2), (0, -12), (1.2, -11.2), (2.6, -10.6)], 4) + cr([(2.4, -9.4), (0.9, -8.8), (0.8, -7), (2, -5.2)], 4) + cr([(2, 0.6), (1.6, 3.6), (-0.4, 5.6), (-3.4, 6), (-6, 5.5), (-7.3, 4.6), (-7.5, 3.6), (-6.6, 2.7)], 5)
    dagger += cr([(-6.6, 2.7), (-5.4, 2.8), (-4, 2.8), (-2.4, 1.8), (-2, 0)], 4) + cr([(-2, -5.2), (-0.8, -7), (-0.9, -8.8), (-2.4, -9.4)], 4)
    belt = [[(sg * x, y) for x, y in ((3.6, -2.2), (8.4, -2.2), (8.4, 0.8), (3.6, 0.8))] for sg in (-1, 1)]
    L += [fill(cx, cy, pts, "red", s, 2.4) for pts in belt + [dagger]]
    L += [fill(cx, cy, pts, "pearl", s, 0.3) for pts in belt]
    L.append(pen(cx, cy, [(-4, -0.7), (4, -0.7)], "pearl", 1.0, s, False))
    return L + [fill(cx, cy, dagger, "red", s, 1.6), fill(cx, cy, dagger, "pearl", s, 0.3), pen(cx, cy, [(-1.4, 1.2), (1.4, 0)], "red", 0.8, s, False)]


def montserrat_lady(cx, cy, s=1.0):
    L = [charge("montserrat", "cross", cx, cy, "ink", s)]
    L += [pen(cx, cy, [(x, y0), (x, y1)], "gold", 0.55, s, False) for x, y0, y1 in ((-5, 3.4, 6.6), (-3.6, 2.4, 8.4), (-2.2, 1, 10))]
    return L + [charge("montserrat", "harp", cx, cy, "gold", s, 0.3), charge("montserrat", "dress", cx, cy, "green", s), charge("montserrat", "skin", cx, cy, "skin", s, 0.4),
                charge("montserrat", "hair", cx, cy, "gold", s)]


def iran_emblem(cx, cy, s=1.0):
    # outlines follow the official construction: two crescents a side, the inner pair crossing the foot of the sword
    k = 12 * s

    def crescent_pair(sg, back, front):
        pts = [cr([(cx + sg * x * k, cy + y * k) for x, y in edge], 8) for edge in (back, front)]
        return (dens(pts[0] + pts[1], 1.2), "red", ("red", 0.3))
    L = [fill(cx, cy, [(0, -9.8), (1.45, -8.5), (1.45, -1), (1, 10.6), (0, 12), (-1, 10.6), (-1.45, -1), (-1.45, -8.5)], "red", s, 0.3)]
    for sg in (-1, 1):
        L.append(crescent_pair(sg, [(0.4, -0.775), (0.82, -0.54), (1.015, -0.02), (0.9, 0.4), (0.6, 0.67)], [(0.6, 0.67), (0.77, 0.32), (0.79, -0.15), (0.67, -0.52), (0.4, -0.775)]))
        L.append(crescent_pair(sg, [(0.334, -0.75), (0.58, -0.45), (0.656, -0.05), (0.55, 0.4), (0.25, 0.75), (-0.1, 0.91), (-0.55, 0.84)],
                               [(-0.55, 0.84), (-0.1, 0.77), (0.25, 0.53), (0.44, 0.2), (0.49, -0.12), (0.45, -0.45), (0.334, -0.75)]))
    L.append(pen(cx, cy, [(-2.7, -12.2), (-1.5, -10.8), (0, -11.8), (1.5, -10.8), (2.7, -12.2)], "red", 1.2, s))
    return L


def cedar(cx, cy, s=1.0):
    half = [(0, -18.6), (5.4, -14.6), (3, -13.2), (12.6, -10), (13.6, -8.2), (6, -7.6), (18.6, -3.6), (19.6, -1.6), (8.6, -1.2), (23, 3.6), (24, 5.8), (10.4, 5.6),
            (22, 10), (22.6, 12), (5, 11.4), (3, 12.6), (4.2, 16.4), (7, 18.6), (0, 18.6)]
    return [fill(cx, cy, both(half), "green", s, 1.0)]


def montenegrin_eagle(cx, cy, s=1.0):
    shield = both([(0, -5.1), (3, -4.8), (5.3, -5), (7.2, -3), (6.8, -0.5), (6.9, 5.8), (5.6, 8.6), (3, 10.4), (0, 11.8)])
    L = [charge("montenegro", "eagle", cx, cy, "gold", s, 1.6, "amber"), charge("montenegro", "eagle", cx, cy, "gold", s, 0)]
    for sg in (-1, 1):
        for pts in ([(16, -14.6), (14.4, -9.4), (17, -4.4), (14, 0.8), (10, 5.4)], [(14.5, -9), (19.4, -15)], [(16.3, -6.4), (21.8, -9.8)], [(16.7, -3.6), (22.6, -3.6)], [(14.6, 0), (20.8, 1.8)], [(12.2, 3), (17.4, 6.4)],
                    [(3, 14.4), (3.6, 19), (6.4, 21)]):
            L.append(pen(cx, cy, [(sg * x, y) for x, y in pts], "amber", 0.9, s))
        L.append(dot(cx, cy, sg * 8.2, -14.6, 0.65, "ink", s))
    L += [pen(cx, cy, [(0, 15.4), (0, 23.6)], "amber", 0.9, s, False), pen(cx, cy, [(-4.4, -17), (0, -16.4), (4.4, -17)], "amber", 0.9, s)]
    L += [fill(cx, cy, shield, "cobalt", s, 1.0, "amber"), fill(cx, cy, around([(0, 6), (6.8, 6), (5.6, 8.6), (3, 10.4), (0, 11.8)]), "green", s, 0)]
    return L + [charge("montenegro_lion", "lion", cx + 0.1 * s, cy + 0.9 * s, "gold", s, 0.2)]


def peru_arms(cx, cy, s=1.0):
    """Vicuna, cinchona tree and cornucopia, placed in the three fields of the shield."""
    L = [pen(cx, cy, [(x, -5), (x - 0.4, -1.8)], "brown", 1.3, s, False) for x in (-9, -7, -4.4, -2.6)]
    L += [(ell(cx - 5.8 * s, cy - 6.4 * s, 4.6 * s, 2.5 * s), "brown", ("brown", 0.5)),
          pen(cx, cy, [(-8.6, -7), (-9.6, -12.4)], "brown", 2.2, s, False),
          fill(cx, cy, [(-12.6, -12), (-10.6, -14.2), (-9.6, -15.8), (-8.6, -14), (-8, -11.8), (-9.6, -11)], "brown", s, 0.5),
          pen(cx, cy, [(6.4, -7), (6.4, -2.6)], "brown", 1.8, s, False)]
    L += [dot(cx, cy, x, y, r, "green", s) for x, y, r in ((4, -9, 2.8), (8.8, -9, 2.8), (6.4, -12, 3.2))]
    horn = [(-9, 4.6), (-4, 3.4), (1, 4.4), (6, 7), (8.6, 5.4), (7, 3.6), (5.6, 5), (5, 3), (7.6, 1.8), (10.4, 4), (10, 8), (6.4, 10.6), (1, 10), (-4, 8.6), (-8, 10.4)]
    L.append(fill(cx, cy, horn, "gold", s, 0.6, smooth=3))
    L += [dot(cx, cy, x, y, 1.7, "gold", s) for x, y in ((-10.6, 6.2), (-10, 9.4), (-7.6, 12.2), (-4.6, 11.6))]
    L.append(pen(cx, cy, [(-8.6, 4.8), (-7.6, 7.4), (-8, 10.2)], "amber", 1.2, s))
    return L


def rifle_hoe_and_book(cx, cy, s=1.0):
    page = [(0, -1.8), (3.2, -2.6), (6.4, -1.8), (8.8, 7), (4.6, 6.4), (1.6, 6.8), (0, 7.8)]
    return [fill(cx - 0.4 * s, cy, around(page), "pearl", s, 0.6, "stone"), pen(cx - 0.4 * s, cy, [(0, -1.8), (0, 7.4)], "stone", 0.8, s, False), charge("mozambique", "ink", cx, cy, "ink", s, 0)]


def salvador_arms(cx, cy, s=1.0):
    L = []
    for sg in (-1, 1):
        def at(a, r):
            return (sg * r * math.sin(math.radians(a)), r * math.cos(math.radians(a)))
        L.append(pen(cx, cy, [at(a, 8.7) for a in range(8, 145, 17)], "green", 1.2 / s, s))
        for a in range(22, 150, 25):
            x, y = at(a + 4, 9.6)
            L.append((ell(cx + x * s, cy + y * s, 2.0 * s, 0.9 * s, sg * (-a - 40)), "green", ("green", 0.3)))
    tri = [(0, -6.8), (5.8, 3.9), (-5.8, 3.9)]
    L.append(fill(cx, cy, tri, "pearl", s, 0))
    L.append(fill(cx, cy, [(-4.4, 1.4), (-2.6, -0.8), (-1.4, 0.6), (0, -1.1), (1.4, 0.6), (2.6, -0.8), (4.4, 1.4), (4.6, 2), (-4.6, 2)], "green", s, 0))
    L.append(fill(cx, cy, [(-4.7, 1.9), (4.7, 1.9), (5.8, 3.9), (-5.8, 3.9)], "cobalt", s, 0))
    L.append(fill(cx, cy, [(-1.1, -1.8), (-0.9, -3.2), (0.1, -4), (1.1, -3.1), (1.1, -1.8)], "red", s, 0.3))
    L.append(fill(cx, cy, tri, None, s, 1.3, "gold"))
    return L


def swazi_shield(cx, cy, s=1.0):
    """Shafts and spearheads span the cloth and ride its wave; the shield and the tassels keep their shape."""
    def wavy(it):
        return (Field(it[0]),) + tuple(it[1:])

    def tassel(x, y):
        plume = [(-1.3, -5), (1.3, -5), (2.8, -1.8), (4, 3), (2.6, 4.6), (1.3, 3.4), (0, 5.4), (-1.3, 3.4), (-2.6, 4.6), (-4, 3), (-2.8, -1.8)]
        return [fill(cx + x * s, cy + y * s, plume, "sky", s, 0.9)]
    L = []
    for y, x0, x1 in ((-7.6, -33, 33), (-3.4, -37, 28.6)):
        L.append(wavy(pen(cx, cy, [(x0, y), (x1, y)], "gold", 1.7, s, False)))
        L.append(wavy(fill(cx, cy, [(x1 - 0.6, y - 0.6), (x1 + 1.8, y - 1.7), (x1 + 4, y - 1.7), (x1 + 10, y), (x1 + 4, y + 1.7), (x1 + 1.8, y + 1.7), (x1 - 0.6, y + 0.6)], "pearl", s, 0.4)))
    L.append(wavy(pen(cx, cy, [(-43, 1.4), (43, 1.4)], "gold", 2.4, s, False)))
    L += tassel(-38, 6.4) + tassel(38, 6.4)
    top = [(-26.4, 0), (-20, -5.4), (-13.6, -10.4), (-7.4, -14), (0, -15.6), (7.4, -14), (13.6, -10.4), (20, -5.4), (26.4, 0)]
    lens = cr(top, 6) + [(x, -y) for x, y in cr(top, 6)[::-1]][1:-1]
    seam = cr([(1, -16), (-1.8, -12.4), (-0.4, -9), (2, -6.4), (2.2, -2.4), (4.2, 0), (2.4, 2.6), (0.6, 6), (3.6, 9), (-0.6, 11), (2.4, 13), (4, 16)], 5)
    L.append(fill(cx, cy, lens, "pearl", s, 0.8, "ink"))
    L.append(fill(cx, cy, clipc(seam + [(-30, 16), (-30, -16)], lens), "ink", s, 0.8))
    for x in (-16, -12.4, -8.8, -5.2, 6.6, 10.2, 13.8, 17.4):
        for y0, y1 in ((-5.8, -1.6), (1.6, 5.8)):
            L.append(fill(cx, cy, [(x - 0.95, y0), (x + 0.95, y0), (x + 0.95, y1), (x - 0.95, y1)], "pearl" if x < 0 else "ink", s, 0))
    return L + tassel(-9, -9.6)


def conch_lobster_cactus(cx, cy, s=1.0):
    def lob(x, y):
        return 6.9 + x, -8.6 + y
    L = [charge("conch", "all", cx - 7.4 * s, cy - 8.8 * s, "orange", s, 0.6, "rust"), charge("conch", "pink", cx - 7.4 * s, cy - 8.8 * s, "pink", s, 0.4)]
    for sg in (-1, 1):
        L.append(pen(cx, cy, [lob(sg * 0.9, -4), lob(sg * 1.8, -6.4), lob(sg * 4, -6.8), lob(sg * 6, -4.4), lob(sg * 6.2, 0.6)], "rust", 0.9, s))
        for y, dy in ((-2.8, -1.4), (-1, -0.2), (0.8, 1.4)):
            L.append(pen(cx, cy, [lob(sg * 1.4, y), lob(sg * 3.4, y + dy * 0.6), lob(sg * 4.6, y + 1.9)], "rust", 0.9, s))
    body = around([(0, -4.6), (1.6, -4.2), (2.3, -2.4), (2.2, 1), (1.4, 5)])
    L += [fill(cx, cy, [lob(*p) for p in ((-1.2, 4.6), (1.2, 4.6), (3.2, 7.6), (1.6, 8.6), (0, 8.2), (-1.6, 8.6), (-3.2, 7.6))], "rust", s, 0.6),
          fill(cx, cy, [lob(*p) for p in body], "rust", s, 0.6, smooth=4)]
    L += [pen(cx, cy, [lob(-w, y), lob(0, y + 0.5), lob(w, y)], "saffron", 0.7, s) for y, w in ((-0.6, 2.2), (1.4, 1.9), (3.2, 1.5))]
    ribs = [[(sg * 0.9, 1.6), (sg * 1.3, 8), (sg * 1.5, 13.6)] for sg in (-1, 1)] + [[(sg * 2.4, 2.4), (sg * 3.6, 7.4), (sg * 4.1, 11.8)] for sg in (-1, 1)]
    L += [fill(cx, cy, around([(0, 0), (2.4, 0.8), (4.2, 4.4), (5.3, 8.6), (5.4, 12), (3.8, 13.6), (0, 14)]), "green", s, 0.6, smooth=4)]
    L += [pen(cx, cy, r, "lime", 0.7, s) for r in ribs]
    return L + [fill(cx, cy, around([(0, -4.6), (1.8, -3.8), (2.5, -1.6), (2.6, 0.4), (3.2, 1), (3, 2), (0, 2.4)]), "red", s, 0.4, smooth=4)]


def crowned_crane(cx, cy, s=1.0):
    L = [pen(cx, cy, [(0.6, 6), (1.4, 10.6), (0.4, 14.4)], "ink", 1.4, s), pen(cx, cy, [(3.4, 6), (5.6, 9.4), (3.6, 11)], "ink", 1.4, s),
         pen(cx, cy, [(-2.4, 14.6), (3.4, 14.6)], "ink", 1.3, s, False),
         fill(cx, cy, [(6, -1), (11, 1.4), (13, 6), (11.6, 10.4), (9, 6.6), (5, 5.6)], "red", s, 0.6),
         fill(cx, cy, [(-4, 0), (0, -2.4), (6, -1.4), (10, 2.4), (6, 6.4), (0, 7), (-3.6, 4.4)], "ink", s, 0.8, smooth=4),
         fill(cx, cy, [(0, 0), (6, 0.4), (10, 3), (5, 4.4), (1, 3.4)], "pearl", s, 0.8, "stone"),
         pen(cx, cy, [(-1.6, 1.6), (-5, -2.6), (-3.2, -6), (-4.6, -9)], "ink", 2.8, s),
         dot(cx, cy, -4.8, -9.6, 2.9, "ink", s), dot(cx, cy, -4.6, -9.2, 1.2, "pearl", s),
         fill(cx, cy, [(-7, -10.6), (-11.4, -8.8), (-7, -8.2)], "stone", s, 0.6),
         fill(cx, cy, [(-6, -7.2), (-7.4, -3.8), (-4.4, -5.6)], "red", s, 0.8)]
    for a in (-148, -119, -90, -61, -32):
        ex, ey = -4.2 + 5.6 * math.cos(math.radians(a)), -11.6 + 5.6 * math.sin(math.radians(a))
        L.append(pen(cx, cy, [(-4.2, -11.4), (ex, ey)], "amber", 1.2, s, False))
        L.append(dot(cx, cy, ex, ey, 0.9, "amber", s))
    return L


def un_emblem(cx, cy, s=1.0):
    L = []
    for r in (4.2, 8.4, 12.8):
        pts = circ(cx, cy - 3 * s, r * s, 48)
        L.append((pts + [pts[0]], None, ("pearl", 1.3 * s), "o"))
    for a in range(0, 360, 45):
        L.append(pen(cx, cy, [(0, -3), (12.8 * math.cos(math.radians(a)), -3 + 12.8 * math.sin(math.radians(a)))], "pearl", 1.0, s, False))
    for land in ([(-8, -6), (-4, -9.6), (-1, -7), (-2.6, -4), (-5.4, -3.4), (-4.4, 0), (-7, 1.4), (-9.4, -2)], [(1, -8), (6, -10.4), (9.6, -6), (7, -3), (3, -4.4)],
                 [(0.6, 0), (4.6, -0.6), (6.4, 2.6), (3.6, 6.4), (1.4, 4)]):
        L.append(fill(cx, cy, land, "pearl", s, 0.4))
    for sg in (-1, 1):
        def at(deg, r):
            return (sg * r * math.sin(math.radians(deg)), r * math.cos(math.radians(deg)))
        L.append(pen(cx, cy, [at(a, 18.6) for a in range(-6, 137, 13)], "pearl", 1.3, s))
        for a in range(22, 143, 20):
            for r, turn in ((22.2, -1), (15.8, 1)):
                base, tip = at(a - 6, 18.6), at(a + 9, r)
                dx, dy = tip[0] - base[0], tip[1] - base[1]
                mid = ((base[0] + tip[0]) / 2, (base[1] + tip[1]) / 2)
                leaf = [base, (mid[0] - dy * 0.24, mid[1] + dx * 0.24), tip, (mid[0] + dy * 0.24, mid[1] - dx * 0.24)]
                L.append(fill(cx, cy, leaf, "pearl", s, 0.3))
    return L


def virgin_figure(cx, cy, s=1.0):
    def lamp(x, y):
        """Oil lamp seen from the side: spout with its flame to the left, bowl on a foot, ring handle."""
        x, y, k = cx + x * s, cy + y * s, 0.84 * s
        return [(circ(x + 2.7 * k, y - 0.3 * k, 0.9 * k, 16), None, ("gold", 0.7)),
                fill(x, y, cr([(-3.4, -1.5), (-1.6, -0.6), (0, -1), (1.8, -0.6)], 4) + cr([(2.2, 0), (1.4, 1.4), (0, 1.9), (-1.6, 1.4), (-2.9, 0), (-3.6, -0.9)], 4), "gold", k, 0.4),
                fill(x, y, [(-0.5, 1.6), (0.5, 1.6), (1.2, 2.8), (-1.2, 2.8)], "gold", k, 0.4),
                fill(x, y, [(a - 3.2, b - 3.2) for a, b in cr([(0.2, -1.8), (1, 0), (0, 1.1), (-1, 0), (0.2, -1.8)], 4)], "saffron", k, 0.4)]
    L = [it for x, y in ((-8.8, -9.6), (-8.8, -2.2), (10, -9.6), (10, -2), (9.6, 5.6)) for it in lamp(x, y)]
    L += lamp(-6.8, 5.8)
    L += [charge("virgin", "all", cx, cy, "pearl", s), charge("virgin", "skin", cx, cy, "skin", s, 0.3), charge("virgin", "hair", cx, cy, "brown", s, 0.3)]
    return L + [pen(cx, cy, pts, "silver", 0.8, s) for pts in ([(-2.4, 0), (0.4, 0.4), (3, 0)], [(-0.4, 1.4), (-1.2, 13)], [(1.8, 3), (2.6, 13)])]


def andorran_charges(cx, cy):
    L = [charge("mitre", "gold", cx - 6.4, cy - 7.2, "gold", 0.96), charge("mitre", "white", cx - 6.4, cy - 7.2, "pearl", 0.96, 0)]
    # the Commons cow, one instead of two: at half the size a pair reads as cats
    x, y = cx + 6.8, cy + 7.2
    return L + [pen(x, y, [(-4, -2.8), (-5.2, -3.8), (-4.6, -5.2)], "cobalt", 0.8), pen(x, y, [(-3.4, -2.8), (-2.2, -3.8), (-2.8, -5.2)], "cobalt", 0.8),
                charge("cow", "cow", x, y, "red", 1.02, 0.2)]


def tajik_crown(cx, cy, s=1.0):
    """The official crown with a taller body: at its true height it reads as a boat."""
    body = cr([(1, -7.4), (1.2, -3.4), (3.4, -0.4), (6.6, -3.4)], 5) + cr([(6.6, -3.4), (8.6, -0.8), (12.6, -2.4)], 5) + [(9.8, 8.6)] + cr([(9.8, 8.6), (5, 7.7), (0, 7.4)], 4)
    band = cr([(-9, 5.4), (0, 4.2), (9, 5.4)], 6)
    return [fill(cx, cy, body + [(-x, y) for x, y in body[-2::-1]], "ochre", s, 0.8), pen(cx, cy, band, "gold", 1.3, s, False),
            fill(cx, cy, around([(0, -10.6), (2.4, -9.8), (3.4, -7), (1, -7), (0, -5)]), "ochre", s, 0.8, smooth=3)]


def tristan_lobster(cx, cy, s, sg):
    """Supporter on the side `sg` of the shield, its legs on the shield's edge."""
    def p(pts):
        return [(sg * x, y) for x, y in pts]
    L = [pen(cx, cy, p([(5.4, -11.6), (9, -12.2), (11.4, -7), (11.4, 1)]), "saffron", 1.2, s), charge("tristan", "lobster", cx, cy, "saffron", s, 0.3, mirror=sg < 0)]
    for pts in ([(6.8, -3.4), (4.6, -2.9), (2.4, -3.6)], [(6.9, 0.1), (5, 0.5), (2.6, 0)], [(6.8, 3.7), (5, 4), (2.8, 3.4)], [(5.9, 7.3), (4.6, 7), (3, 6)], [(2.4, 11.2), (2, 10.2), (1.4, 9)]):
        L.append(pen(cx, cy, p(pts), "rust", 0.8, s))
    return L + [dot(cx, cy, sg * 4.6, -8, 0.9, "ink", s)]
