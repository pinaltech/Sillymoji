"""Redrawn crest art shared by the flag lanes.  Each builder returns layer tuples in flat cloth coordinates around (cx, cy)."""
import math

from arabic_data import ARABIC
from flaglib import circ, cr, crescent, dens, ell, star, sun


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


def both(half):
    """Closed outline from a right half listed top to bottom."""
    return half + [(-x, y) for x, y in half[::-1]]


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
    half = [(0, -9.5), (1.6, -12), (2.4, -16), (4, -19.6), (7, -21.6), (10, -20.8), (11.4, -19), (15.4, -17.4), (11.2, -16.4), (8.8, -15), (7.8, -12),
            (9, -10.4), (13, -13), (18, -17), (22.4, -21), (22.8, -16.4), (26.4, -17), (24.4, -12), (28, -10.6), (24, -7), (27, -3.4), (22, -2.4),
            (24, 2.6), (18.6, 1.4), (18.6, 6.4), (13.4, 3.8), (12, 8), (8.2, 5.4), (7, 9), (10, 11.4), (14.6, 11.6), (14.2, 14), (16, 16.4), (12.4, 15.4),
            (11, 18), (9.2, 14.6), (5.6, 13), (8.6, 20), (5, 18.8), (4.4, 23.4), (1.8, 20), (0, 25)]
    L = [fill(cx, cy, both(half), "ink", s, 0.8)]
    for sg in (-1, 1):
        for a, b in (((11, -9), (21.4, -15)), ((11.4, -5.6), (22.4, -9.2)), ((11, -2), (20.6, -3.6)), ((10, 1.4), (16.6, 1.6))):
            L.append(pen(cx, cy, [(sg * a[0], a[1]), (sg * b[0], b[1])], "red", 0.95, s))
        L.append(dot(cx, cy, sg * 8, -18.4, 0.85, "red", s))
    return L


def samoa_eagle(cx, cy, s=1.0):
    return [
        pen(cx, cy, [(-15, 10.5), (10, 7)], "ink", 1.7, s),
        fill(cx, cy, [(-4, -2), (-9, -11), (-9, -18), (-5, -15.6), (-3.6, -19), (-0.6, -14.6), (2, -16.6), (3, -10), (5, -2)], "brown", s, 0.8),
        fill(cx, cy, [(-2, -1), (2, -12), (8, -20), (10, -16), (14, -18), (14, -13.4), (18, -13.6), (16.4, -9), (19.4, -7.4), (14.6, -4), (9, 2)], "amber", s, 0.8),
        fill(cx, cy, [(-12, -3.4), (-6, -5), (2, -3.6), (9, -0.4), (18, 2), (21, 5), (17.6, 5.6), (19, 9), (14, 8), (8, 6), (1, 6), (-6, 4), (-11, 1)], "amber", s, 0.8, smooth=4),
        pen(cx, cy, [(-2, 5), (-5, 9)], "gold", 1.6, s), pen(cx, cy, [(3, 5.6), (1.4, 8.4)], "gold", 1.6, s),
        fill(cx, cy, [(-15, -4.6), (-20, -2.4), (-19.4, -0.4), (-14.4, -1)], "gold", s, 0.8, "amber"),
        dot(cx, cy, -12.4, -2.8, 3.7, "pearl", s, 0) [:2] + (("amber", 1.0),),
        dot(cx, cy, -13.6, -3.4, 0.8, "ink", s)]


def bermuda_lion(cx, cy, s=1.0):
    return [
        pen(cx, cy, [(5, 6), (9, 4), (7.4, -1), (9, -4.4)], "red", 1.7, s),
        fill(cx, cy, [(-4.4, -3), (4.4, -3), (6.8, 3), (7.6, 9), (-7.6, 9), (-6.8, 3)], "red", s, 1.0),
        (sun(cx, cy - 6.6 * s, 7.4 * s, 11, 0.74, 180), "red", ("red", 0.8)), dot(cx, cy, 0, -6.2, 3.5, "gold", s),
        dot(cx, cy, -1.4, -7, 0.6, "ink", s), dot(cx, cy, 1.4, -7, 0.6, "ink", s), fill(cx, cy, [(-1, -5.6), (1, -5.6), (0, -4.4)], "ink", s, 0.4),
        fill(cx, cy, [(-3.6, 0), (3.6, 0), (3.6, 4), (0, 8), (-3.6, 4)], "cobalt", s, 0.9, "pearl")]


def bosun_bird(cx, cy, s=1.0):
    return [fill(cx, cy, [(-11, -1), (-7.4, -3.4), (-3.6, -2.6), (-1.6, -8), (3.6, -13), (4.4, -8), (3.6, -2), (8, 0.6), (22, 8.4), (8, 3.8), (3.4, 3.6),
                          (3, 8), (-1.8, 11.6), (-2.6, 6), (-3.8, 2.4), (-7.4, 0.6)], "gold", s, 0.9)]


def saladin_eagle(cx, cy, s=1.0):
    half = [(0, -7), (3, -7), (5.6, -9.4), (9, -10.4), (11.6, -7.6), (12.4, -2), (11.8, 6.4), (10, 5), (9.4, 8.2), (7.8, 5.6), (6.8, 7), (5.6, 4), (5, 7.4), (3, 10.4), (0, 10.4)]
    L = [fill(cx, cy, both(half), "gold", s, 0.8, "amber"),
         fill(cx, cy, [(-2.6, -7), (-3, -11), (-1, -13.4), (1.6, -13), (3, -10.6), (2.8, -7)], "gold", s, 0.8, "amber"),
         fill(cx, cy, [(-2.6, -12), (-6, -10.4), (-5.4, -9.2), (-2.6, -9.8)], "amber", s, 0.5), dot(cx, cy, -0.8, -11.2, 0.7, "ink", s)]
    for sg in (-1, 1):
        for x in (7.4, 9.8):
            L.append(pen(cx, cy, [(sg * x, -5), (sg * x, 3.4)], "amber", 0.9, s))
    sh = [(-3.8, -4.6), (3.8, -4.6), (3.8, 2), (0, 6), (-3.8, 2)]
    for x0, x1, k in ((-3.8, -1.27, "red"), (-1.27, 1.27, "pearl"), (1.27, 3.8, "ink")):
        q = clipc([(x0, -5), (x1, -5), (x1, 7), (x0, 7)], sh)
        L.append((dens([(cx + x * s, cy + y * s) for x, y in q], 1.0), k, None))
    L.append(fill(cx, cy, [(-7, 10.4), (7, 10.4), (6, 13), (-6, 13)], "amber", s, 0.9))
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


def ceylon_lion(cx, cy, s=1.0, key="gold", ground="wine", sword=True):
    """Lion passant facing the hoist with a raised forepaw, holding a sword upright for Sri Lanka."""
    body = [(-16.4, -6.4), (-15, -9.4), (-12.4, -10.4), (-11, -13.4), (-7, -14), (-3.4, -12), (-1.4, -8), (3, -6.2), (9, -6.6), (13, -5), (14.6, -1.4),
            (13.8, 2.6), (16, 6), (14.8, 10), (15.2, 13.4), (17.4, 14.6), (17.4, 16.4), (11.8, 16.4), (11.6, 10.6), (12, 7.4), (9.4, 4.4), (7.6, 8.4), (5.4, 11.4),
            (6, 14), (7.8, 14.8), (7.8, 16.4), (2.4, 16.4), (2.2, 11), (4, 6.6), (3.6, 3.6), (-1.6, 4), (-3.6, 7), (-4.6, 13.4), (-2.8, 14.8), (-2.8, 16.4), (-8, 16.4),
            (-7.6, 11), (-8.4, 6.4), (-10, 3.4), (-13, 3.4), (-17.4, 1.6), (-18.6, -1.4), (-16.4, -2.8), (-13, -0.8), (-12.6, -3.4), (-15.4, -4)]
    L = []
    if sword:
        L += [fill(cx, cy, [(-19, -2), (-19.4, -15), (-18, -18.4), (-16.6, -15), (-17, -2)], key, s, 0.5), pen(cx, cy, [(-20.6, -2.6), (-15.4, -2.6)], key, 1.5, s, False)]
    L += [pen(cx, cy, [(13.6, -4), (18.4, -5), (19, -9.6), (15.4, -12), (17, -15.6)], key, 1.9, s), dot(cx, cy, 17.4, -16.4, 1.9, key, s),
          fill(cx, cy, body, key, s, 0.8)]
    if ground:
        L += [pen(cx, cy, [(-9.6, -10.6), (-7, -7), (-6.6, -2.4), (-8.8, 1.6)], ground, 0.95, s), pen(cx, cy, [(-5.8, -11), (-3.2, -7), (-3, -2), (-5, 2.4)], ground, 0.95, s),
              dot(cx, cy, -13, -7.4, 0.8, ground, s)]
    return L


def mexican_eagle(cx, cy, s=1.0):
    L = []
    for sg in (-1, 1):
        L.append(pen(cx, cy, [(sg * 0.5, 15.6), (sg * 8, 13.6), (sg * 13.4, 7.4), (sg * 14.8, 0.4)], "green", 1.4, s))
        for x, y, a in ((4, 16.8, 8), (8.6, 14.8, -24), (12.4, 11, -44), (15, 6, -64), (16, 0, -84), (5.6, 13, -10), (10, 10, -36), (12.6, 4.4, -60)):
            L.append((ell(cx + sg * x * s, cy + y * s, 2.6 * s, 1.2 * s, sg * a), "green", ("green", 0.3)))
    for x, y, rx, ry, a in ((0, 11, 3.4, 2.3, 90), (-4.4, 8, 3.2, 2, -35), (4.4, 8, 3.2, 2, 35)):
        L.append((ell(cx + x * s, cy + y * s, rx * s, ry * s, a), "pine", ("pine", 0.4)))
    L += [dot(cx, cy, -6.8, 5.8, 1.1, "red", s), dot(cx, cy, 6.8, 5.8, 1.1, "red", s)]
    L += [
        fill(cx, cy, [(-2, -4), (-6.4, -12), (-5.6, -17), (-2.6, -14.6), (-0.6, -17.4), (1.4, -13), (3, -5)], "brown", s, 0.7),
        fill(cx, cy, [(-4.6, -9.6), (-2.6, -10.8), (-0.4, -9), (1.4, -5), (5, -1.6), (10.4, 3), (13, 7), (9, 6.4), (5, 5.4), (0.6, 5.6), (-3, 3.4), (-4.8, -1), (-4.6, -5.4)], "amber", s, 0.7),
        fill(cx, cy, [(0, -3), (2.4, -11), (6.4, -17.6), (8, -13.8), (11.4, -15.4), (11.2, -11), (14.4, -11), (12.8, -7), (15, -5), (11, -2.4), (7, 0.6), (2.6, 1.4)], "amber", s, 0.8, "brown"),
        pen(cx, cy, [(4, -4), (8, -11.4)], "brown", 0.9, s), pen(cx, cy, [(5.4, -2.6), (11, -7.6)], "brown", 0.9, s),
        fill(cx, cy, [(-4.4, -9.4), (-8, -8), (-7.2, -5.8), (-4.6, -6.8)], "gold", s, 0.6),
        dot(cx, cy, -3.4, -8.6, 0.75, "ink", s),
        pen(cx, cy, [(-1, 5), (-2, 8.4)], "gold", 1.6, s), pen(cx, cy, [(2.6, 5.2), (2.4, 8.2)], "gold", 1.6, s),
        pen(cx, cy, [(-6.4, -9.4), (-8.4, -5.4), (-11, -3.4), (-8, -0.4), (-11, 2.4), (-8.4, 5)], "green", 1.8, s)]
    return L


def paradise_bird(cx, cy, s=1.0):
    L = [pen(cx, cy, [(2, 1), (9, 3), (15, 8), (17, 14)], "gold", 1.1, s), pen(cx, cy, [(1, 2), (5, 8), (6, 14), (11, 18)], "gold", 1.1, s)]
    for p in ([(1, 0), (8, 0), (14, 4)], [(1, 1), (7, 4), (11.4, 9)], [(0, 1), (4, 6), (6, 12)]):
        L.append(pen(cx, cy, p, "gold", 3.0, s))
    return L + [
        fill(cx, cy, [(-4, -2), (-3, -9), (1, -15), (3.6, -12.4), (6.6, -13.4), (6.4, -9.6), (9.4, -9), (6, -4), (2, 1)], "gold", s, 0.7),
        fill(cx, cy, [(-4, -1), (-9.4, 1), (-14, 6), (-10.4, 6.4), (-9, 9.4), (-5.6, 7), (-2.6, 8), (0, 3)], "gold", s, 0.7),
        fill(cx, cy, [(-9, -7), (-6, -8), (-3.4, -5.6), (0.4, -2.4), (3, 1.4), (0, 3), (-4.6, 0.4), (-7.4, -3)], "gold", s, 0.7, smooth=4),
        dot(cx, cy, -7.4, -6, 2.4, "gold", s), fill(cx, cy, [(-9, -7), (-14, -6), (-9, -4.6)], "gold", s, 0.5)]


def zimbabwe_bird(cx, cy, s=1.0):
    return [fill(cx, cy, [(-4, -6), (-2.2, -8.2), (0.4, -8.4), (1.8, -6.6), (1.4, -4), (3.4, -1.4), (3.4, 2.4), (4.8, 6.2), (2, 5.2), (1.4, 7), (3, 7), (3, 9), (-3, 9),
                         (-3, 7), (-1.4, 7), (-1.8, 4), (-2.4, 0), (-1.6, -3.4), (-1.6, -5.2)], "gold", s, 0.7)]


def bauhinia(cx, cy, s=1.0):
    petal = [(-1, -1), (-5.4, -6), (-8, -11), (-7.4, -16.4), (-3.6, -20), (0.4, -21.4), (1.8, -19), (5, -16.6), (5.4, -11.4), (3, -6), (1, -1)]
    L = []
    for i in range(5):
        ca, sa = math.cos(math.radians(72 * i)), math.sin(math.radians(72 * i))

        def t(pts):
            return [(x * ca - y * sa, x * sa + y * ca) for x, y in pts]
        L.append(fill(cx, cy, t(petal), "pearl", s, 0.5, smooth=4))
        L.append(pen(cx, cy, t([(0, -2), (-3, -6), (-3, -11)]), "red", 0.9, s))
        sx, sy = t([(-1.4, -13.6)])[0]
        L.append((star(cx + sx * s, cy + sy * s, 2.8 * s, 72 * i), "red", ("red", 0.2)))
    return L


def khanjar(cx, cy, s=1.0):
    L = []
    for sg in (-1, 1):
        L += [pen(cx, cy, [(sg * -10, -8.6), (sg * -3, -5), (sg * 4, 0), (sg * 9.6, 5.4)], "pearl", 1.6, s), pen(cx, cy, [(sg * 5, 4.6), (sg * 8.4, 0.8)], "pearl", 1.5, s, False)]
    sheath = [(-2.6, -2), (2.6, -2), (2.4, 3.4), (3, 7.4), (5.8, 8.4), (6.4, 11), (3.4, 12.4), (0, 11), (-2, 6.6)]
    hilt = [(-3.2, -11.6), (3.2, -11.6), (2.8, -9.4), (1.5, -8.6), (1.7, -5.4), (3.2, -4), (3.2, -2.4), (-3.2, -2.4), (-3.2, -4), (-1.7, -5.4), (-1.5, -8.6), (-2.8, -9.4)]
    for k, w in (("red", 2.6), ("pearl", 0.4)):   # red halo keeps the dagger apart from the swords behind it
        L += [fill(cx, cy, sheath, k, s, w), fill(cx, cy, hilt, k, s, w)]
    return L + [pen(cx, cy, [(-2.2, -0.4), (2.2, -0.4)], "red", 0.9, s, False)]
