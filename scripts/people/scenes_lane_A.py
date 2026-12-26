"""Lane A: resting poses, person symbols, merfolk, feeding scenes, couples and families
(everything that is composed of several actors or a custom body)."""
import math

from lib_lane_A import *


# -------------------------------------------------------------------- absolute-coordinate helpers (scene props)
def aradial(doc, name, ramp, x0, y0, x1, y1, grow=0.95):
    w, h = x1 - x0, y1 - y0
    return doc.radial(name, x0 + 0.42 * w, y0 + 0.40 * h, max(w, h) * grow, shirt_stops(ramp_of(ramp)), fx=x0 + 0.18 * w, fy=y0 + 0.08 * h, shine=shines(ramp))


def alinear(doc, name, ramp, x0, y0, x1, y1):
    return doc.linear(name, x0, y0, x1, y1, shirt_stops(ramp_of(ramp)))


def apath(d, fill, extra=""):
    return f'<path d="{d}" fill="{fill}"{extra} />'


def aell(x, y, rx, ry, fill, extra=""):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{extra} />'


def abar(x1, y1, x2, y2, w, fill, extra=""):
    ang = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
    d = f"M {f(x1 + nx)} {f(y1 + ny)} L {f(x2 + nx)} {f(y2 + ny)} L {f(x2 - nx)} {f(y2 - ny)} L {f(x1 - nx)} {f(y1 - ny)} Z"
    return apath(d, fill, extra) + aell(x1, y1, w / 2, w / 2, fill, extra) + aell(x2, y2, w / 2, w / 2, fill, extra)


def ashadow(doc, d, op=0.22, dy=1.6, std=1.6, color="#2D1236"):
    sd = map_path(d, lambda x, y: (x + 0.6, y + dy))
    return f'<path d="{sd}" fill="{color}" fill-opacity="{op}" filter="{doc.blur(std)}" />'


def hand_abs(doc, name, skin, x, y, r=5.0):
    g = doc.radial(f"hand-{name}", x - r * 0.3, y - r * 0.4, r * 1.7, skin_stops(skin), fx=x - r * 0.6, fy=y - r * 0.9)
    return aell(x, y, r, r * 1.08, g)


def finger_row(doc, name, skin, x, y, dx, dy, ln, w=4.2):
    """Three fingers held together, reaching from (x, y) along the unit direction (dx, dy); the middle one is longest."""
    g = doc.radial(f"hand-{name}", x + dx * ln * 0.6, y + dy * ln * 0.6 - 2, 13, skin_stops(skin), fx=x + dx * ln * 0.6 - 3, fy=y + dy * ln * 0.6 - 5)
    out = ""
    for k, m in ((-1, 0.88), (0, 1.0), (1, 0.88)):
        x0, y0 = x - dy * k * w * 0.8, y + dx * k * w * 0.8
        x1, y1 = x0 + dx * ln * m, y0 + dy * ln * m
        out += abar(x0, y0, x1, y1, w, g) + tube_abs(doc, x0, y0, x1, y1, w, ("skin", skin))
    return out


def head_shape(a):
    """White silhouette of an actor's hair, face and ears, for a mask that keeps a shadow off the background."""
    ex, ey, erx, ery = a.g["ear"]
    hair = [HAIR_PATHS[k] for k in ({"long": "back_long", "bob": "back_bob"}.get(a.style), "cap_short" if a.style == "short" else "cap_part") if k]
    ears = [] if a.hide_ears else [a.ell(sg * ex, ey, erx, ery, "#FFFFFF", head=True) for sg in (-1, 1)]
    return "".join([apath(a.h(d), "#FFFFFF") for d in hair] + ears + [a.ell(0, 0, 17, 21, "#FFFFFF", head=True)])


def heart_abs(doc, name, x, y, r, actors, ramp="red"):
    d = (f"M {x} {y + r * 0.95} C {x - r * 1.5} {y - r * 0.1} {x - r * 0.95} {y - r * 1.15} {x} {y - r * 0.42} "
         f"C {x + r * 0.95} {y - r * 1.15} {x + r * 1.5} {y - r * 0.1} {x} {y + r * 0.95} Z")
    out = f'<g mask="{doc.mask(f"on-heads-{name}", "".join(map(head_shape, actors)))}">{ashadow(doc, d, 0.2, 1.0, 1.0)}</g>'
    out += apath(d, aradial(doc, f"heart-{name}", ramp, x - r * 1.2, y - r, x + r * 1.2, y + r))
    return out


# -------------------------------------------------------------------- resting poses
def lotus(doc, skin, gender):
    d = {"man": dict(hair="dark", style="short", shirt="blue"), "woman": dict(hair="chestnut", style="bun", shirt="pink"),
         "person": dict(hair="dark", style="bob", shirt="green")}[gender]
    a = Actor(doc, cx=64, cy=42 if gender == "woman" else 39.5, s=0.88, skin=skin, gender=gender, eyes="closed", hw=23.0, bottom=96.0, **d)
    sl = a.shirt_fill()
    skg = lambda name, x, y, r=10: doc.radial(name, x, y, r, skin_stops(skin), fx=x - 3, fy=y - 3)
    pants = aradial(doc, "legs", "purple", 10, 84, 118, 118)
    deep = ramp_of("purple")["deep"]
    for sg in (-1, 1):
        arm = f"M {64 + sg * 14} 68 C {64 + sg * 27} 72 {64 + sg * 31} 82 {64 + sg * 39} 93"
        a.parts["back"].append(f'<path d="{arm}" fill="none" stroke="{sl}" stroke-width="10.4" stroke-linecap="round" />')
    far = aradial(doc, "legf", {"highlight": "#B58CFF", "core": "#7A44E6", "falloff": "#5226B8", "deep": "#33176F"}, 10, 84, 118, 118)

    # hips and thighs are one shape behind the torso, so the shirt hem covers their roots
    lap = ("M 48 84 L 80 84 C 87 93 99 96 110 98 C 119 100 119 111 110 113 C 97 114 83 110 64 110 C 45 110 31 114 18 113 "
           "C 9 111 9 100 18 98 C 29 96 41 93 48 84 Z")
    a.parts["back"].append(apath(lap, pants))
    # the lap below the shirt hem, as a path of its own: the font build ignores a clip on a mask leaf, and the shadow spread to the shirt
    below_hem = ("M 29 96 L 99.5 96 C 103 96.8 106.6 97.4 110 98 C 119 100 119 111 110 113 C 97 114 83 110 64 110 C 45 110 31 114 18 113 "
                 "C 9 111 9 100 18 98 C 21.6 97.3 25.4 96.7 29 96 Z")
    trousers = [f'<path d="{below_hem}" fill="#FFFFFF" />']

    def limb(path, fill, key):
        on = doc.mask(key, "".join(trousers))
        a.add("front", f'<g mask="{on}"><path d="{path}" transform="translate(0.4 -1.0)" fill="none" stroke="#2D1236" stroke-opacity="0.5" stroke-width="18.6" stroke-linecap="round" filter="{doc.blur(1.4)}" /></g>')
        a.add("front", f'<path d="{path}" fill="none" stroke="{fill}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" />')
        trousers.append(f'<path d="{path}" fill="none" stroke="#FFFFFF" stroke-width="15" stroke-linecap="round" />')
    # each shin folds back from its knee across to the other side
    shins = ("M 108 108 C 92 116 66 108 46 98", "M 20 108 C 36 116 62 108 82 98")
    for n, path in enumerate(shins):
        limb(path, far if n == 0 else pants, f"on-legs{n}")
    # each foot rests sole up on the opposite thigh, heel outside. No toes: at this size five read as beads and seams make a fist
    for n, sg in enumerate((-1, 1)):
        q = lambda x, y: (64 + sg * (22.4 - x * 0.94 - y * 0.2), 98.4 + y - x * 0.13)
        sole = map_path("M -10 -0.6 C -10 -5.4 -5 -6 -1 -4.9 C 3 -4 6.4 -6.6 10.4 -6.4 C 15 -6.2 16.4 -1.8 14.8 2 C 13.2 5.6 10.4 6.8 7.4 6.2 C 5 5.8 3 4.8 -1 5 C -6 5.6 -10 4.4 -10 -0.6 Z", q)
        on = doc.mask(f"under-foot{n}", "".join(trousers))
        a.add("front", f'<g mask="{on}">{ashadow(doc, sole, 0.4, 1.8, 1.2)}</g>' + apath(sole, skg(f"foot{n}", 64 + sg * 20, 97, 14)))
    # hands lie over the knees, fingers hanging forward and the thumb turned in
    for n, sg in enumerate((-1, 1)):
        x = 64 + sg * 42
        g = skg(f"knee{n}", x, 95, 12)
        for k in (-1, 0, 1):
            a.add("front", abar(x + k * 3.4, 96, x + k * 4.0 + sg * 1.0, 104 - abs(k) * 1.2, 3.8, g))
        a.add("front", abar(x - sg * 3, 95, x - sg * 8.6, 99, 4.0, g))
        a.add("front", aell(x, 95, 6.4, 5.4, g))
    return a


def bath(doc, skin):
    k = SKIN[skin]
    bare = dict(highlight=k["highlight"], core=k["core"], falloff=k["falloff"], deep=k["edge"])
    a = Actor(doc, cx=64, cy=47, s=1.0, skin=skin, gender="person", hair="chestnut", style="bun", shirt=bare, collar="none", bottom=92.0,
              hw=26.0)
    a.add("neck", a.neck())
    tub_ramp = {"highlight": "#FAF9FF", "core": "#E4E9F8", "falloff": "#BAC5E6", "deep": "#92A0D0"}
    tub = aradial(doc, "tub", tub_ramp, 6, 80, 122, 116)
    d_tub = "M 11 86 L 117 86 C 117 106 108 114 94 114 L 34 114 C 20 114 11 106 11 86 Z"
    # claw feet are drawn first so they come out from under the tub
    for x in (30, 98):
        a.add("front", apath(f"M {x - 5} 108 L {x + 5} 108 C {x + 6} 113 {x + 8} 115 {x + 7} 118 C {x + 5} 120.6 {x - 5} 120.6 {x - 7} 118 C {x - 8} 115 {x - 6} 113 {x - 5} 108 Z",
                             aradial(doc, f"foot{x}", "gold", x - 7, 110, x + 7, 121)))
    a.add("front", apath(d_tub, tub))
    tclip = doc.clip("clip-tub", f'<path d="{d_tub}" />')
    a.add("front", f'<g clip-path="{tclip}">' +
          apath("M 11 86 L 117 86 C 117 98 110 104 104 106 L 24 106 C 18 104 11 98 11 86 Z", "#9CA8FF", ' fill-opacity="0.18"') +
          apath(d_tub, "none", ' stroke="#7E8EC4" stroke-opacity="0.48" stroke-width="2.4"') + "</g>")
    d_rim = "M 10 82 L 118 82 C 121 82 121 90 118 90 L 10 90 C 7 90 7 82 10 82 Z"
    rclip = doc.clip("clip-tubrim", f'<path d="{d_rim}" />')
    a.add("front", apath(d_rim, aradial(doc, "rim", tub_ramp, 8, 80, 120, 92)))
    a.add("front", f'<g clip-path="{rclip}">' + apath(d_rim, "none", ' stroke="#7E8EC4" stroke-opacity="0.48" stroke-width="2.2"') + "</g>")
    bub = aradial(doc, "bubble", "white", 0, 0, 20, 20)
    for (x, y, r) in [(26, 78, 7.4), (38, 74, 6), (50, 80, 7), (80, 79, 7.4), (92, 73, 6.6), (103, 79, 7), (66, 82, 6), (116, 82, 5)]:
        a.add("front", aell(x, y, r, r, doc.radial(f"b{int(x)}", x - r * 0.2, y - r * 0.3, r * 1.4, [(0, "#FFFFFF"), (60, "#E6FBFF"), (100, "#B0F3FF")])))
        a.add("front", aell(x - r * 0.3, y - r * 0.35, r * 0.28, r * 0.2, "#FFFFFF", ' fill-opacity="0.95"'))
    for x in (30, 98):
        for dx in (-2.4, 2.4):
            a.add("front", f'<path d="M {x + dx * 1.25} 118.6 L {x + dx} 115" fill="none" stroke="{WARDROBE["gold"]["deep"]}" stroke-opacity="0.55" stroke-width="1.2" stroke-linecap="round" />')
    # rubber duck
    duck = doc.radial("duck", 99, 76, 22, [(0, "#FFF29A"), (50, "#FFE03D"), (100, "#FF9F2E")])
    a.add("front", aell(98, 84.6, 11, 7.6, duck))
    a.add("front", apath("M 90.6 81.6 C 95 79.8 101 81 102.6 85 C 99 88.6 92.4 87.8 90.6 81.6 Z", "#FF9F2E", ' fill-opacity="0.6"'))
    a.add("front", aell(104, 72.2, 6.4, 6.4, duck))
    a.add("front", apath("M 109.6 72 C 114 70.6 116 72 116 73.6 C 114 75.4 111 75.2 109.6 74.4 Z", "#FF7E3B"))
    a.add("front", aell(105.2, 70.2, 1.1, 1.3, PLUM))
    return a


def bed(doc, skin):
    a = Actor(doc, cx=64, cy=60, s=0.84, skin=skin, gender="person", hair="chestnut", style="bob", shirt="white", eyes="closed", bottom=100.0, hw=15.0, tilt=0.0)
    a.parts["back"].append(apath("M 12 100 L 12 22 C 12 12 24 10 64 10 C 104 10 116 12 116 22 L 116 100 Z", aradial(doc, "headb", "brown", 12, 10, 116, 70)))
    a.parts["back"].append(apath("M 20 70 L 20 26 C 20 20 30 18 64 18 C 98 18 108 20 108 26 L 108 70 Z", "#FFFFFF", ' fill-opacity="0.12"'))
    wood = WARDROBE["brown"]["deep"]
    line = lambda d, c, w, op: f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="{w}" stroke-linecap="round" />'
    a.parts["back"].append(line("M 42 18.6 L 42 60 M 86 18.6 L 86 60", wood, 1.2, 0.35))
    pillow = aradial(doc, "pillow", "white", 14, 52, 114, 96)
    pillow_d = "M 20 60 C 20 50 40 46 64 46 C 88 46 108 50 108 60 L 110 80 C 110 90 90 94 64 94 C 38 94 18 90 18 80 Z"
    a.parts["back"].append(apath(pillow_d, pillow))
    a.parts["back"].append(line("M 21.4 80 L 23 61 C 23.4 53.4 42 49.4 64 49.4 C 86 49.4 104.6 53.4 105 61 L 106.6 80", WARDROBE["white"]["deep"], 1.1, 0.8))
    quilt = aradial(doc, "quilt", "blue", 8, 78, 120, 116)
    qd = "M 10 90 C 19 76 34 80 46 84 C 56 87 72 87 82 84 C 94 80 108 76 118 90 L 118 112 L 10 112 Z"
    a.add("front", f'<g clip-path="{doc.clip("clip-pillow", apath(pillow_d, "#FFFFFF"))}">' + ashadow(doc, qd, 0.22, -1.6, 2.0) + "</g>")
    a.add("front", apath(qd, quilt))
    qc = doc.clip("clip-quilt", f'<path d="{qd}" />')
    stripes = "".join(apath(f"M {x + 0.6} 74 L {x + 6} 74 L {x - 5} 118 L {x - 10.4} 118 Z", "#FFD4E6", ' fill-opacity="0.35"') for x in (24, 44, 64, 84, 104))
    hem = line("M 10 95 C 19 81 34 85 46 89 C 56 92 72 92 82 89 C 94 85 108 81 118 95", WARDROBE["blue"]["deep"], 1.2, 0.45)
    a.add("front", f'<g clip-path="{qc}">{stripes}{hem}</g>')
    a.add("front", apath("M 10 106 L 118 106 L 118 114 C 118 117 116 118 113 118 L 15 118 C 12 118 10 117 10 114 Z", aradial(doc, "foot", "brown", 10, 106, 118, 118)))
    a.add("front", line("M 13 109.6 L 115 109.6", wood, 1.2, 0.35))
    return a


# -------------------------------------------------------------------- person symbols
# lavender-aubergine silhouette ramp (never neutral grey; reads on both light and dark UI)
SILHOUETTE = {"highlight": "#D9CCF2", "core": "#9E8BCB", "falloff": "#6A55A3", "deep": "#43307A"}

def silhouette(doc, name, cx, cy, s, ramp=SILHOUETTE, in_front=""):
    """Head+shoulders silhouette in the slate/aubergine ramp (never grey), smoothly rounded bottom.
    `in_front`: outline of the figure standing before this one, whose shadow falls on it.  Returns (xml, outline)."""
    hx, hy, hrx, hry = cx, cy, 20 * s, 24 * s
    top, w = cy + 22 * s, 42 * s
    rb = min(13.0 * s, w * 0.38)
    yb = 117.0
    body = (f"M {f(cx - w)} {f(yb - rb)} L {f(cx - w)} {f(top + 26 * s)} C {f(cx - w)} {f(top + 6 * s)} {f(cx - 20 * s)} {f(top - 2 * s)} {f(cx)} {f(top - 2 * s)} "
            f"C {f(cx + 20 * s)} {f(top - 2 * s)} {f(cx + w)} {f(top + 6 * s)} {f(cx + w)} {f(top + 26 * s)} L {f(cx + w)} {f(yb - rb)} "
            f"Q {f(cx + w)} {f(yb)} {f(cx + w - rb)} {f(yb)} Q {f(cx)} {f(yb + 1.8)} {f(cx - w + rb)} {f(yb)} Q {f(cx - w)} {f(yb)} {f(cx - w)} {f(yb - rb)} Z")
    gb = aradial(doc, f"sil-b-{name}", ramp, cx - w, top - 4, cx + w, yb + 2, 0.9)
    gh = aradial(doc, f"sil-h-{name}", ramp, hx - hrx, hy - hry, hx + hrx, hy + hry, 0.95)
    out = apath(body, gb) + aell(hx, hy, hrx, hry, gh)
    if in_front:
        on = doc.mask(f"on-{name}", apath(body, "#FFFFFF") + aell(hx, hy, hrx, hry, "#FFFFFF"))
        out += f'<g mask="{on}">{ashadow(doc, in_front, 0.26, 1.0, 2.2)}</g>'
    return out, body + " " + ellipse_path(hx, hy, hrx, hry)


def sound_waves(doc, cx, cy, radii, ang=34, direction=1):
    """Three crisp sound wave arcs radiating right (direction=1) or left (direction=-1)."""
    out = []
    ramp = [("#858FFF", 0.96), ("#2EA6FF", 0.96), ("#29D4E8", 0.96)]
    base = 0 if direction >= 0 else 180
    for (r, (col, op)) in zip(radii, ramp):
        a0, a1 = math.radians(base - ang), math.radians(base + ang)
        d = f"M {f(cx + r * math.cos(a0))} {f(cy + r * math.sin(a0))} A {r} {r} 0 0 1 {f(cx + r * math.cos(a1))} {f(cy + r * math.sin(a1))}"
        out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5.2" stroke-linecap="round" stroke-opacity="{op}" />')
    return "".join(out)


def footprint_d(cx, cy, deg, mirror=1.0, sc=1.0):
    sole = ("M 0 -16 C 8 -16 11 -9 10 -1 C 9 6 5 8 4.4 14 C 4 20 -3.4 20 -4.2 14 C -5 8 -9 6 -10 -1 C -11 -9 -8 -16 0 -16 Z")
    toes = [(-7.4, -21, 3.2), (-2.6, -23.6, 2.7), (2.4, -23.4, 2.5), (6.2, -20.8, 2.3), (9.0, -17, 2.0)]

    def tf(x, y):
        x *= mirror * sc
        y *= sc
        t = math.radians(deg)
        return cx + x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t)
    return map_path(sole, tf, sc, sc), [(*tf(x, y), r * sc) for x, y, r in toes]


# -------------------------------------------------------------------- merfolk
def taper(pts, n=10):
    """Outline of a limb or tail that swells and tapers along a curve: pts = (x, y, half-width), sampled as a Catmull-Rom spline
    with a round cap at both ends.  Returns the path and the sampled centre line."""
    c = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        for k in range(n):
            t = k / n
            c.append(tuple(0.5 * (2 * b + (e - a) * t + (2 * a - 5 * b + 4 * e - g) * t * t + (-a + 3 * b - 3 * e + g) * t ** 3) for a, b, e, g in zip(p0, p1, p2, p3)))
    c.append(pts[-1])
    up, dn, ang = [], [], []
    for i, (x, y, r) in enumerate(c):
        (x0, y0, _), (x1, y1, _) = c[max(0, i - 1)], c[min(len(c) - 1, i + 1)]
        a = math.atan2(y1 - y0, x1 - x0)
        ang.append(a)
        up.append((x + math.sin(a) * r, y - math.cos(a) * r))
        dn.append((x - math.sin(a) * r, y + math.cos(a) * r))
    cap = lambda i, a: [(c[i][0] + math.cos(a + math.radians(t)) * c[i][2], c[i][1] + math.sin(a + math.radians(t)) * c[i][2]) for t in range(-75, 76, 15)]
    ring = up + cap(-1, ang[-1]) + dn[::-1] + cap(0, ang[0] + math.pi)
    return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in ring) + " Z", c


def merperson(doc, skin, gender):
    """Merfolk: a bare torso that narrows to a waist, one hand on the hip and the other arm waving, and a scaled tail that starts in a
    scalloped edge at the hips, sweeps to the right in one S-curve and ends in a wide two-lobed fluke."""
    hair = {"man": ("dark", "short"), "woman": ("red", "long"), "person": ("chestnut", "bob")}[gender]
    k = SKIN[skin]
    skin_ramp = dict(highlight=k["highlight"], core=k["core"], falloff=k["falloff"], deep=k["edge"])
    cx = 50.0
    a = Actor(doc, cx=cx, cy=35, s=0.9, skin=skin, gender=gender, hair=hair[0], style=hair[1], shirt=skin_ramp, collar="none", bottom=92.0, hw=24.0)
    sh = {"man": 22.0, "woman": 20.5, "person": 21.0}[gender]
    body = (f"M {cx} 53.6 C {cx + 9} 53.6 {cx + sh} 56 {cx + sh} 64.4 C {cx + sh} 72 {cx + 11.2} 71 {cx + 10.9} 78 L {cx + 11.2} 84 L {cx + 9} 90 "
            f"L {cx - 10} 90 L {cx - 11} 84 L {cx - 10.9} 78 C {cx - 11.2} 71 {cx - sh} 72 {cx - sh} 64.4 C {cx - sh} 56 {cx - 9} 53.6 {cx} 53.6 Z")
    skg = doc.radial("torso", cx + 2, 62, 62, skin_stops(skin), fx=cx - 16, fy=50)
    # tail: its upper end lies on the waist of the torso, so both share one outline
    spine = [(cx, 77, 10.9), (cx + 0.5, 85, 11.0), (cx + 4.0, 94.4, 11.8), (cx + 14, 102.8, 12.0), (cx + 28.6, 105.8, 10.0), (cx + 43, 100.6, 6.2), (cx + 50.6, 90, 3.0)]
    tail, line = taper(spine)
    # the hips' edge: scallops that dip in the middle
    n = 5
    edge = [(cx - 12.6 + 26 * i / n, 83.6 + 4.0 * math.sin(math.pi * i / n)) for i in range(n + 1)]
    scal = "".join(f" Q {f((x0 + x1) / 2)} {f((y0 + y1) / 2 - 3.6)} {f(x1)} {f(y1)}" for (x0, y0), (x1, y1) in zip(edge, edge[1:]))
    below = f"M {f(edge[0][0])} {f(edge[0][1])}{scal} L 128 {f(edge[-1][1])} L 128 128 L 0 128 L 0 {f(edge[0][1])} Z"
    tg = aradial(doc, "tail", "teal", cx - 14, 82, cx + 54, 120, 0.8)
    deep = WARDROBE["teal"]["deep"]
    fin_d = (f"M {cx + 51} 97 C {cx + 42} 92.6 {cx + 34} 85 {cx + 35} 74.6 C {cx + 41} 75 {cx + 48.4} 77 {cx + 52.4} 82.6 C {cx + 55} 73 {cx + 61} 66 {cx + 69} 62 "
             f"C {cx + 73} 75 {cx + 66} 91 {cx + 53} 97 C {cx + 52.4} 97.3 {cx + 51.6} 97.3 {cx + 51} 97 Z")
    fin = apath(fin_d, aradial(doc, "fin", "pink", cx + 31, 62, cx + 73, 98, 0.9))
    fc = doc.clip("clip-fin", f'<path d="{fin_d}" />')
    rays = "".join(f'<path d="{d}" fill="none" stroke="{WARDROBE["pink"]["deep"]}" stroke-opacity="0.4" stroke-width="1.3" stroke-linecap="round" />' for d in (
        f"M {cx + 50} 95 C {cx + 44} 91 {cx + 38.4} 85 {cx + 37.6} 78", f"M {cx + 51} 93 C {cx + 48.6} 88 {cx + 46} 84 {cx + 43.4} 80.6",
        f"M {cx + 54} 95 C {cx + 62} 88 {cx + 67} 77 {cx + 67.6} 68", f"M {cx + 53} 93 C {cx + 57} 86 {cx + 60} 79 {cx + 61.6} 73"))
    # rows of scales across the tail, square to its centre line
    scales = ""
    for row, i in enumerate((18, 24, 30, 36, 42, 48, 53)):
        x, y, r = line[i]
        tx, ty = line[i + 1][0] - line[i - 1][0], line[i + 1][1] - line[i - 1][1]
        L = math.hypot(tx, ty)
        tx, ty = tx / L, ty / L
        w = max(6.0, r * 0.72)
        at = lambda q, v: f"{f(x - ty * q + tx * v)} {f(y + tx * q + ty * v)}"
        for j in range(-2, 3):
            u = (j + (0.5 if row % 2 else 0)) * w
            scales += f"M {at(u - w * 0.44, -2.2)} C {at(u - w * 0.44, 3.2)} {at(u + w * 0.44, 3.2)} {at(u + w * 0.44, -2.2)} "
    tc = doc.clip("clip-tail", f'<path d="{tail}" />')
    limb = lambda *pts: taper([(cx + x, y, r) for x, y, r in pts])[0]
    wave = limb((sh - 7, 63.4, 6.0), (sh + 0.5, 65.6, 5.6), (sh + 9, 66, 5.0), (sh + 17, 52, 4.4), (sh + 18, 43, 4.0))
    hiparm = limb((-sh + 7, 63.6, 6.0), (-sh - 4.4, 70.4, 5.0), (-sh - 7.6, 76, 4.8), (-sh - 3.4, 80.6, 4.6), (-13, 85.4, 4.1))
    fingers = [taper([(cx + sh + 18.2, 42, 3.4), (cx + sh + 18.2 + dx, 42 - ln, 1.9)], 2)[0] for dx, ln in ((-5.6, 8.6), (-1.6, 11.4), (2.6, 11.0), (6.2, 8.2))]
    thumb = taper([(cx + sh + 16, 43, 2.8), (cx + sh + 9.4, 38.4, 2.0)], 2)[0]
    palm = aell(cx + sh + 18.4, 40.4, 5.2, 5.4, skg)
    fist = [taper([(cx - 14.6, 85 + d, 2.6), (cx - 7.4, 86.6 + d, 2.2)], 2)[0] for d in (-2.6, 0.4, 3.2)]
    draw = [f'<path d="{hiparm}" fill="{skg}" />', "".join(apath(d, skg) for d in fingers + [thumb]) + palm, f'<path d="{wave}" fill="{skg}" />']
    whole = doc.clip("clip-below", apath(below, "#FFFFFF"))
    draw += [apath(body, skg), f'<g clip-path="{whole}">{apath(tail, tg)}</g>',
             f'<g clip-path="{tc}"><path d="{scales.strip()}" fill="none" stroke="{deep}" stroke-opacity="0.32" stroke-width="1.5" stroke-linecap="round" />'
             f'<path d="M {f(edge[0][0])} {f(edge[0][1])}{scal}" fill="none" stroke="{deep}" stroke-opacity="0.5" stroke-width="1.5" stroke-linejoin="round" /></g>',
             fin, f'<g clip-path="{fc}">{rays}</g>']
    a.add("neck", a.neck())
    hand_shade = f'<g clip-path="{tc}"><path d="{" ".join(fist)}" transform="translate(0.8 1.6)" fill="{deep}" fill-opacity="0.4" filter="{doc.blur(1.1)}" /></g>'
    a.add("front", hand_shade + "".join(apath(d, skg) for d in fist))
    if gender == "woman":
        for sg in (-1, 1):
            x, y = cx + sg * 8.2, 66.4
            shell = f"M {x - 7.4} {y + 5} C {x - 8.6} {y - 6} {x + 8.6} {y - 6} {x + 7.4} {y + 5} C {x + 4} {y + 8} {x - 4} {y + 8} {x - 7.4} {y + 5} Z"
            a.add("outfit", apath(shell, aradial(doc, f"shell{sg}", "pink", x - 9, y - 6, x + 9, y + 9)))
            # ribs fan from the hinge to the rim, like the rays of the tail fin
            ribs = "".join(apath(f"M {x} {y + 7.4} L {x + dx} {y - 6}", "none", f' stroke="{WARDROBE["pink"]["deep"]}" stroke-opacity="0.4" stroke-width="1.1"') for dx in (-7.4, 0, 7.4))
            a.add("outfit", f'<g clip-path="{doc.clip(f"clip-shell{sg}", apath(shell, "#FFFFFF"))}">{ribs}</g>')
    elif gender == "person":
        for i in range(9):
            t = math.pi * (0.13 + 0.74 * i / 8)
            a.add("outfit", aell(cx + 10.4 * math.cos(t), 57 + 6.2 * math.sin(t), 1.45, 1.45, "#FFFFFF"))
    a.build()
    a.parts["torso"] = draw
    return a


# -------------------------------------------------------------------- feeding scenes
def cradled_baby(doc, skin, cx, cy, r, turn):
    """Head of a swaddled newborn in profile: big round cranium, full cheek, button nose, closed eye, small ear and one curl.
    Drawn facing left with the crown up, then turned clockwise by `turn` degrees about (cx, cy)."""
    a_ = math.radians(turn)
    ca, sa = math.cos(a_), math.sin(a_)

    def at(x, y):
        x, y = x * r, y * r
        return cx + x * ca - y * sa, cy + x * sa + y * ca

    def path(d):
        return map_path(d, lambda x, y: at(x, y))
    k = SKIN[skin]
    hx, hy = cx - r * 0.35, cy - r * 0.4
    g = doc.radial("baby-skin", cx - r * 0.1, cy - r * 0.1, r * 1.5, skin_stops(skin), fx=hx, fy=hy)
    head = "M -0.62 -0.72 C -0.3 -1.08 0.3 -1.12 0.7 -0.78 C 1.12 -0.42 1.12 0.28 0.78 0.66 C 0.5 0.96 0 1.0 -0.36 0.92 C -0.66 0.86 -0.8 0.66 -0.84 0.46 C -1.06 0.42 -1.08 0.14 -0.92 0.06 C -0.98 -0.22 -0.86 -0.5 -0.62 -0.72 Z"
    curl = "M -0.3 -0.84 C -0.36 -1.16 -0.16 -1.42 0.14 -1.42 C 0.24 -1.42 0.26 -1.32 0.18 -1.28 C 0.06 -1.2 0.1 -1.02 0.26 -0.84 Z"
    down = "M -0.5 -1.3 C -0.42 -0.78 -0.1 -0.56 0.26 -0.52 C 0.62 -0.46 0.72 -0.2 0.84 0.14 L 1.4 0.1 L 1.2 -1.3 Z"
    ear, blush = at(0.3, 0.16), at(-0.42, 0.42)
    hg = doc.radial("baby-hair", *at(0.1, -1.2), r * 1.5, hair_stops("dark"))
    clip = doc.clip("clip-baby", f'<path d="{path(head)}" />')
    ink = f'fill="none" stroke="{PLUM}" stroke-linecap="round"'
    return (f'<path d="{path(head)}" fill="{g}" />'
            f'<g clip-path="{clip}"><circle cx="{f(blush[0])}" cy="{f(blush[1])}" r="{f(r * 0.34)}" fill="{"#FF5E8A" if skin == "yellow" else k["rimBounce"]}" fill-opacity="0.34" filter="{doc.blur(1.3)}" /></g>'
            f'<g clip-path="{clip}"><path d="{path(down)}" fill="{hg}" /></g><path d="{path(curl)}" fill="{hg}" />'
            f'<circle cx="{f(ear[0])}" cy="{f(ear[1])}" r="{f(r * 0.21)}" fill="{mix(k["falloff"], k["edge"], 0.35)}" fill-opacity="0.75" />'
            f'<path d="{path("M -0.68 -0.02 C -0.58 0.12 -0.38 0.12 -0.28 -0.02")}" {ink} stroke-width="{f(r * 0.15)}" />')


def feeding(doc, T, gender, bottle):
    """The baby lies along the parent's forearm, swaddled, its face turned up to the breast (1f931) or to a bottle held in the other hand."""
    skin = T[0]
    d = {"man": dict(hair="dark", style="short", shirt="blue"), "woman": dict(hair="chestnut", style="long", shirt="pink"),
         "person": dict(hair="dark", style="bob", shirt="green")}[gender]
    a = Actor(doc, cx=62, cy=38, s=1.03, skin=skin, gender=gender, bottom=118.0, hw=35.0, eyes=False, smile=False, tilt=7, **d)
    from rig_lane_B import face_xml
    a.add("face", face_xml(a, 0.35, "smile", "down"))   # looking down at the baby
    w = ramp_of(d["shirt"])
    sleeve = a.shirt_fill()
    on_adult = lambda xml: f'<g clip-path="{a.torso_clip()}">{xml}</g>'
    stroke = lambda p, wd, fill, extra="": f'<path d="{p}" fill="none" stroke="{fill}" stroke-width="{wd}" stroke-linecap="round" stroke-linejoin="round"{extra} />'
    if not bottle:
        # the shirt is drawn aside: a scooped opening shows the breast the baby is latched to
        opening = "M 63 66 C 74 64 86 69 89 78 C 89 90 78 95 69 91 C 61 87 59 75 63 66 Z"
        breast = "M 62 66 C 74 64 86 69 87.5 79 C 87 89 78 92.5 71 89.5 C 63 85.5 60 75 62 66 Z"
        bg_ = doc.radial("breast", 70, 75, 19, skin_stops(skin), fx=67, fy=70)
        a.add("outfit", on_adult(f'<path d="{opening}" transform="translate(0.8 2)" fill="{w["deep"]}" fill-opacity="0.55" filter="{doc.blur(1.0)}" />'
                                 f'<path d="{breast}" fill="{bg_}" />'))
        a.add("outfit", on_adult(stroke("M 61.5 65.5 C 59.5 76 62.5 87 71 91.5", 4.2, w["core"]) + stroke("M 71 65 C 80 66 87 70 90 77", 4.0, w["core"])))
    body = "M 98 82 C 106 88 107 100 98 106 C 84 114 60 119 44 117 C 34 115.5 31 106 38 101 C 52 95 66 97 78 88 C 84 83 91 79 98 82 Z"
    bg = aradial(doc, "blanket", "teal", 32, 80, 106, 119)
    clip = doc.clip("clip-blanket", f'<path d="{body}" />')
    # one garment, one outline (spec 15.7): the upper arm leaves the shoulder behind the baby and turns at the elbow into the forearm
    upper = "M 97 80 C 103 83 106.4 88 106.4 95 C 106.4 108.5 101 118 88 118 L 84 108 Z"
    a.add("front", f'<path d="{upper}" fill="{sleeve}" />')
    a.add("front", on_adult(ashadow(doc, body, 0.34, 2.0, 1.8)))
    a.add("front", apath(body, bg))
    teal = WARDROBE["teal"]
    a.add("front", f'<g clip-path="{clip}">' + stroke("M 76 90 C 74 102 64 110 50 112", 2.6, teal["deep"], f' stroke-opacity="0.4" filter="{doc.blur(0.9)}"')
          + stroke("M 88 84 C 88 98 80 108 66 114", 2.6, teal["deep"], f' stroke-opacity="0.34" filter="{doc.blur(0.9)}"') + "</g>")
    bx, by = (93, 84) if bottle else (91.5, 83.5)
    under = doc.mask("under-baby", "".join(f'<path d="{d_}" fill="#FFFFFF" />' for d_ in (a.p(a.torso_d()), upper, body)))
    a.add("front", f'<g mask="{under}">' + (f'<circle cx="{bx - 1.5}" cy="{by + 1}" r="15.5" fill="{mix(SKIN[skin]["edge"], "#2D1236", 0.35)}" fill-opacity="0.55" filter="{doc.blur(1.8)}" /></g>'))
    a.add("front", cradled_baby(doc, skin, bx, by, 14.5, 14 if bottle else 8))
    on_sleeve = lambda path, xml, key: f'<g mask="{doc.mask(key, stroke(path, 11.5, "#FFFFFF"))}">{xml}</g>'
    cuff = lambda d: stroke(d, 1.3, w["deep"], ' stroke-opacity="0.5"')
    # fold of the blanket round the neck, then the near arm under the bundle with the hand round the legs
    a.add("front", stroke("M 80 92 C 88 98 98 98 104 91", 7.0, bg))
    a.add("front", stroke("M 80 93.6 C 88 99.4 98 99.6 104.6 92.6", 1.0, teal["deep"], ' stroke-opacity="0.45"'))
    arm = "M 88.9 110.1 C 82.5 112.1 73 113.3 60 113.5"
    elbow = "M 60 107.75 C 82 107.6 97 104.5 106.4 93.5 C 107.2 109.5 102 118.2 89 118.7 C 78 119.2 69 119.25 60 119.25 Z"
    hg = doc.radial("cradle", 44, 108, 14, skin_stops(skin), fx=40, fy=103)
    a.add("front", f'<g clip-path="{clip}">' + stroke(arm, 13, "#2D1236", f' stroke-opacity="0.34" transform="translate(0 -2)" filter="{doc.blur(1.8)}"') + "</g>")
    for dy, ln in ((-4.6, 12.5), (-0.4, 14.5), (3.6, 12.5)):
        a.add("front", abar(56, 112 + dy * 0.8, 56 - ln, 109.4 + dy, 4.6, hg) + tube_abs(doc, 56, 112 + dy * 0.8, 56 - ln, 109.4 + dy, 4.6, ("skin", skin)))
    a.add("front", aell(56, 111.8, 6.2, 6.0, hg))
    a.add("front", stroke("M 72 113.3 L 60 113.5", 11.5, sleeve) + f'<path d="{elbow}" fill="{sleeve}" />' + on_sleeve(arm, cuff("M 61.5 106 Q 58.8 113.5 61.5 121"), "cradle-sleeve"))
    if bottle:
        # teat in the baby's mouth, the bottle tilted down to it, the other hand round its base
        ux, uy = -0.95, -0.31
        mx, my = bx - 14.2, by + 4.6
        at = lambda t: (mx + ux * t, my + uy * t)
        a.add("front", on_adult(stroke(f"M {f(at(4)[0])} {f(at(4)[1] + 3)} L {f(at(26)[0])} {f(at(26)[1] + 3)}", 11, "#2D1236", f' stroke-opacity="0.3" filter="{doc.blur(1.6)}"')))
        a.add("front", abar(*at(-0.5), *at(4), 4.0, "#D98A5E"))
        a.add("front", abar(*at(12.5), *at(25), 11.4, aradial(doc, "bot", "white", at(28)[0] - 4, at(28)[1] - 4, at(8)[0] + 4, at(8)[1] + 4)))
        a.add("front", stroke(f"M {f(at(12)[0])} {f(at(12)[1] + 1)} L {f(at(22)[0])} {f(at(22)[1] + 1)}", 6.4, "#FFF3D6", ' stroke-opacity="0.95"'))
        a.add("front", abar(*at(3.6), *at(5.4), 6.6, "#D98A5E"))
        # screw collar: a flat ring across the neck of the bottle (a round one reads as an orange ball)
        a.add("front", abar(at(8.6)[0] - uy * 3.4, at(8.6)[1] + ux * 3.4, at(8.6)[0] + uy * 3.4, at(8.6)[1] - ux * 3.4, 4.6,
                            aradial(doc, "botcap", "orange", at(12)[0], at(12)[1] - 4, at(5)[0] + 2, at(5)[1] + 5)))
        hx, hy = at(23)
        hb = doc.radial("bottlehand", hx, hy, 12, skin_stops(skin), fx=hx - 4, fy=hy - 5)
        a.add("front", on_adult(stroke("M 36.5 93 Q 42 95 51 89", 13, "#2D1236", f' stroke-opacity="0.28" transform="translate(1 2)" filter="{doc.blur(1.8)}"')))
        a.add("front", aell(hx - 2.0, hy + 5.0, 6.0, 5.8, hb))
        for t_, ln in ((-1, 8.5), (0, 9.5), (1, 8.5)):
            px, py = hx + t_ * -ux * 4.0, hy + t_ * -uy * 4.0
            q = (px - 1.0, py + 4.0, px - 1.0 + 0.3 * ln, py + 4.0 - 0.95 * ln)
            a.add("front", abar(*q, 4.2, hb) + tube_abs(doc, *q, 4.2, ("skin", skin)))
        # one garment, one gradient (spec 15.7): the shoulder dissolves into the shirt, only the forearm casts a shadow
        a.add("front", on_adult(stroke("M 32 82 Q 33 100 50.5 88.5", 11.5, sleeve))
              + on_sleeve("M 32 82 Q 33 100 50.5 88.5", cuff("M 43.6 84.6 Q 49.2 89 50.4 97"), "bottle-sleeve"))
    doc.desc = doc.desc.rstrip(".") + "; looking down at a swaddled baby that is " + ("fed from a bottle." if bottle else "breast-feeding in the crook of the arm.")
    return a


# -------------------------------------------------------------------- couples / pairs / families
def pair_actors(doc, T, g1, g2, cx1, cx2, cy, s=1.0, tilt=0.0, **kw):
    sty = {"man": dict(hair="dark", style="short", shirt="blue"), "woman": dict(hair="chestnut", style="long", shirt="purple"),
           "person": dict(hair="dark", style="bob", shirt="teal")}
    sty2 = {"man": dict(hair="chestnut", style="short", shirt="green"), "woman": dict(hair="dark", style="long", shirt="pink"),
            "person": dict(hair="red", style="bob", shirt="orange")}
    A = Actor(doc, cx=cx1, cy=cy, s=s, skin=T[0], gender=g1, bottom=116.0, hw=27.25 if g1 == "man" else 25.5, tilt=tilt, **sty[g1], **kw)
    B = Actor(doc, cx=cx2, cy=cy, s=s, skin=T[-1], gender=g2, bottom=116.0, hw=27.25 if g2 == "man" else 25.5, tilt=-tilt, **sty2[g2], **kw)
    return A, B


def holding_hands(doc, T, g1, g2):
    A, B = pair_actors(doc, [T[0], T[-1]], g1, g2, 37.0, 91.0, 46.0, 1.0, 3.0)
    sk1, sk2 = T[0], T[-1]
    sh1, sh2 = A.shirt, B.shirt
    ar1 = aradial(doc, "arm1", sh1, 14, 60, 70, 118)
    ar2 = aradial(doc, "arm2", sh2, 58, 60, 114, 118)
    items = [A, B]
    items.append(abar(60, 82, 62, 104, 9.6, ar1) + tube_abs(doc, 60, 82, 62, 104, 9.6, sh1))
    items.append(abar(68, 82, 66, 104, 9.6, ar2) + tube_abs(doc, 68, 82, 66, 104, 9.6, sh2))
    items.append(hand_abs(doc, "p1", sk2, 66.4, 106.6, 5.6))
    items.append(hand_abs(doc, "p2", sk1, 62.0, 107.4, 5.6))
    return items


def couple_heart(doc, T, g1, g2):
    A, B = pair_actors(doc, [T[0], T[-1]], g1, g2, 38.5, 89.5, 53.0, 1.0, 7.0)
    return [A, B, heart_abs(doc, "c", 64, 25, 12.4, (A, B))]


def kiss(doc, T, g1, g2):
    """Two heads turned to each other and tilted in, puckered lips touching, a heart above."""
    looks = {"man": (dict(hair="dark", style="short", shirt="blue"), dict(hair="chestnut", style="short", shirt="green")),
             "woman": (dict(hair="chestnut", style="long", shirt="pink"), dict(hair="dark", style="long", shirt="purple")),
             "person": (dict(hair="chestnut", style="bob", shirt="teal"), dict(hair="dark", style="bob", shirt="orange"))}
    actors = []
    for sg, g, sk, st in ((1, g1, T[0], looks[g1][0]), (-1, g2, T[-1], looks[g2][1])):
        a = Actor(doc, cx=64 - sg * 22.6, cy=55, s=1.12, skin=sk, gender=g, eyes=False, smile=False, bottom=117.0, hw=23.5,
                  tilt=sg * 9.0, **st)
        a.hide_ears = True
        for x in (1.0, 11.0):
            arc = f"M {sg * (x - 2.6)} 0.4 Q {sg * x} 3.6 {sg * (x + 2.6)} 0.4"
            a.add("face", f'<path d="{a.h(arc)}" fill="none" stroke="{PLUM}" stroke-width="{f(1.9 * a.s)}" stroke-linecap="round" />')
        a.build()
        a.add("hair", a.ell(-sg * 14.6, 3.4, 3.2, 4.4, a._ear_fill(), head=True))
        a.add("hair", a.ell(sg * 16.6, 4.4, 2.6, 2.3, a.skin_fill(), head=True))
        lips = aradial(doc, f"lips-{a.u}", {"highlight": "#FF8DA8", "core": "#FF4D6A", "falloff": "#D41F5C", "deep": "#8E1048"},
                       54, 58, 74, 76)
        for x, y, rx, ry in ((16.8, 9.8, 3.8, 2.2), (16.4, 13.8, 3.4, 2.1)):
            a.add("front", a.ell(sg * x, y, rx, ry, lips, head=True))
        actors.append(a)
    # long hair of the second person hangs behind both faces, or it would cover the first one's eye and lips
    hair, actors[1].parts["back"] = "".join(actors[1].parts["back"]), []
    return [hair or None, *actors, heart_abs(doc, "k", 64, 23, 11.0, actors)]


def hug(doc, T):
    """Two people leaning cheek to cheek, each with an arm round the other's back: the arm runs behind the partner and only
    its cuff and hand come round the partner's far shoulder."""
    A = Actor(doc, cx=46, cy=47, s=1.08, skin=T[0], gender="person", hair="dark", style="bob", shirt="teal", eyes="closed",
              bottom=117.0, hw=27.0, tilt=10.0)
    B = Actor(doc, cx=81, cy=50, s=1.08, skin=T[-1], gender="person", hair="red", style="bob", shirt="orange", eyes="closed",
              bottom=117.0, hw=27.0, tilt=-10.0)
    items = [A, B]
    for n, (owner, d, hx, hy, dx, dy) in enumerate((
            (A, "M 118 100 L 101 91", 98.0, 89.6, -0.92, -0.39),
            (B, "M 9 100 L 26 91", 29.0, 89.4, 0.92, -0.39))):
        other = B if owner is A else A
        cl = doc.clip(f"clip-hug{n}", apath(other.p(other.torso_d()), "#FFFFFF"))
        items.append(f'<g clip-path="{cl}"><path d="{d}" transform="translate(0 -1.2)" fill="none" stroke="#2D1236" stroke-opacity="0.4" '
                     f'stroke-width="15" stroke-linecap="round" filter="{doc.blur(1.6)}" />'
                     f'<path d="{d}" fill="none" stroke="{owner.shirt_fill()}" stroke-width="12.4" stroke-linecap="round" /></g>')
        items.append(finger_row(doc, f"hug{n}", owner.skin, hx, hy, dx, dy, 11.0, 4.6))
        items.append(aell(hx - dx * 0.6, hy - dy * 0.6, 4.6, 5.2, doc.radial(f"hugpalm{n}", hx - 1.5, hy - 2, 9, skin_stops(owner.skin), fx=hx - 3, fy=hy - 4)))
    return items


KIDS = {"boy": dict(g="man", hair="dark", style="short", shirt="green"), "girl": dict(g="woman", hair="chestnut", style="pigtails", shirt="pink"),
        "child": dict(g="person", hair="dark", style="bob", shirt="orange")}
PARENTS = [{"man": dict(hair="dark", style="short", shirt="blue"), "woman": dict(hair="chestnut", style="long", shirt="purple"),
            "person": dict(hair="dark", style="bob", shirt="teal")},
           {"man": dict(hair="chestnut", style="short", shirt="teal"), "woman": dict(hair="dark", style="long", shirt="orange"),
            "person": dict(hair="red", style="bob", shirt="purple")}]


def family(doc, parents, kids):
    """parents/kids: lists of 'man'|'woman'|'person' / 'boy'|'girl'|'child'; layout mirrors the approved family anchor."""
    np_, nk = len(parents), len(kids)
    pcx = {1: {1: [47.0], 2: [64.0]}, 2: {1: [38.5, 89.5], 2: [38.5, 89.5]}}[np_] if np_ in (1, 2) else None
    if np_ == 1:
        pos = [47.0] if nk == 1 else [64.0]
        kpos = [85.0] if nk == 1 else [38.0, 90.0]
    else:
        pos = [38.5, 89.5]
        kpos = [64.0] if nk == 1 else [40.0, 88.0]
    actors = []
    back = []
    for i, (g, cx) in enumerate(zip(parents, pos)):
        st = PARENTS[1 if (i == 1 and g == parents[0]) else 0][g]
        back.append(Actor(doc, cx=cx, cy=38.5, s=1.0, kind="adult", skin="yellow", gender=g, bottom=110.0, hw=27.25 if g != "woman" else 26.0, **st))
    kid_actors = []
    for k, cx in zip(kids, kpos):
        kd = KIDS[k]
        kid_actors.append(Actor(doc, cx=cx, cy=84.0, s=1.0, kind="child", skin="yellow", gender=kd["g"], bottom=120.0, hw=23.4,
                                hair=kd["hair"], style=kd["style"], shirt=kd["shirt"]))
    items = list(back)
    # row separation: shadows of the child heads on the back-row torsos
    clip_d = " ".join(b.p(b.torso_d()) for b in back)
    ell = [(k.cx, 85.5, 17.5, 20.0) for k in kid_actors]
    items.append(row_separation(doc, clip_d, ell))
    items += kid_actors
    return items


# -------------------------------------------------------------------- registry
def register(REG, bust):
    def simple(fn):
        return fn

    for g, suf in (("person", ""), ("man", "-200d-2642"), ("woman", "-200d-2640")):
        REG["1f9d8" + suf] = lambda doc, T, g=g: [lotus(doc, T[0], g)]
        REG["1f9dc" + suf] = lambda doc, T, g=g: [merperson(doc, T[0], g)]
    REG["1f6c0"] = lambda doc, T: [bath(doc, T[0])]
    REG["1f6cc"] = lambda doc, T: [bed(doc, T[0])]

    # feeding (1f931 breast-feeding; 1f469/1f468/1f9d1 + 200d + 1f37c)
    REG["1f931"] = lambda doc, T: [feeding(doc, T, "woman", False)]
    REG["1f469-200d-1f37c"] = lambda doc, T: [feeding(doc, T, "woman", True)]
    REG["1f468-200d-1f37c"] = lambda doc, T: [feeding(doc, T, "man", True)]
    REG["1f9d1-200d-1f37c"] = lambda doc, T: [feeding(doc, T, "person", True)]

    # symbols
    def speaking(doc, T):
        # Clean left-facing lavender-aubergine profile silhouette with 3 crisp sound waves (§15.4)
        doc.desc = ("Lineless Sillymoji speaking head emoji: a clean left-facing lavender-aubergine head-and-shoulders profile "
                    "silhouette with an open speaking mouth and three crisp periwinkle-to-cyan sound wave arcs radiating to the left.")
        profile = (
            "M 82 14 C 101 14 114 28 114 47 C 114 60 108 70 102 76 C 101 86 117 89 117 104 L 117 108 Q 117 118 107 118 "
            "L 57 118 Q 47 118 47 108 C 47 96 62 93 69 87 C 71.6 84.6 72 81 70 78 C 60 79 51.4 76 52 68.6 C 52.2 66.6 52.8 65.6 54 64.8 "
            "L 65.4 61.4 Q 69 59.8 65.4 58.2 L 54 54.4 C 52.4 53.6 52.4 52 53.6 51 C 48 51 43.6 49 45.4 45.8 "
            "C 48 41.6 53 38 54.6 33 C 57 21 68 14 82 14 Z"
        )
        g = aradial(doc, "speak-sil", SILHOUETTE, 44, 14, 118, 120, 0.92)
        sil = apath(profile, g)
        return [sil, sound_waves(doc, 46, 62, (12, 23, 34), 31, direction=-1)]
    REG["1f5e3"] = speaking

    def bust1(doc, T):
        return [silhouette(doc, "a", 64, 42, 1.0)[0]]
    REG["1f464"] = bust1

    def bust2(doc, T):
        front, outline = silhouette(doc, "a", 46, 46, 0.96)
        pale = {k: mix(c, "#FFFFFF", 0.1) for k, c in SILHOUETTE.items()}
        return [silhouette(doc, "b", 80, 36, 0.78, pale, outline)[0], front]
    REG["1f465"] = bust2

    def feet(doc, T):
        out = []
        for i, (cx, cy, deg, m) in enumerate([(46, 82, -14, -1.0), (84, 50, 12, 1.0)]):
            sole, toes = footprint_d(cx, cy, deg, m, 1.5)
            g = aradial(doc, f"foot{i}", "brown", cx - 18, cy - 36, cx + 18, cy + 30)
            out.append(apath(sole, g))
            for (x, y, r) in toes:
                out.append(aell(x, y, r, r * 1.08, g))
        return out
    REG["1f463"] = feet

    def finger(doc, T):
        g = doc.linear("fp", 24, 12, 104, 118, [(0, "#C98CFF"), (45, "#9E5CFF"), (100, "#7A44E6")])
        # an off-centre loop inside arching ridges, over flatter ridges at the base; two breaks and a short fork keep them uneven
        ridges = ("M 60 97 C 67 88 69 79 67 69",
                  "M 46 92 C 53 82 50 74 51 68 C 53 53 78 51 82 67 C 85 80 82 92 76 103",
                  "M 33 83 C 36 76 34 70 35 63 C 39 38 74 32 90 48",
                  "M 97 61 C 101 76 99 89 94 101",
                  "M 20 71 C 16 46 34 19 62 18 C 73 17.6 83 20.6 91 26",
                  "M 101 36 C 111 48 115 62 113 78",
                  "M 28 100 C 32 98 35 96 38 93",
                  "M 42 110 C 47 108 50 106 53 104")
        return [f'<path d="{d}" fill="none" stroke="{g}" stroke-width="7.6" stroke-linecap="round" />' for d in ridges]
    REG["1fac6"] = finger

    REG["1fac2"] = lambda doc, T: hug(doc, ["yellow", "yellow"])

    # families
    def fam(parents, kids):
        return lambda doc, T: family(doc, parents, kids)
    REG["1f46a"] = fam(["man", "woman"], ["boy"])
    REG["1f9d1-200d-1f9d1-200d-1f9d2"] = fam(["person", "person"], ["child"])
    REG["1f9d1-200d-1f9d1-200d-1f9d2-200d-1f9d2"] = fam(["person", "person"], ["child", "child"])
    REG["1f9d1-200d-1f9d2"] = fam(["person"], ["child"])
    REG["1f9d1-200d-1f9d2-200d-1f9d2"] = fam(["person"], ["child", "child"])
    cp = {"1f468": "man", "1f469": "woman"}
    kp = {"1f466": "boy", "1f467": "girl"}
    import itertools
    for np_ in (1, 2):
        for ps in itertools.product(cp, repeat=np_):
            for nk in (1, 2, 3):
                if nk > 2 and not (np_ == 1):
                    pass
                for ks in itertools.product(kp, repeat=nk):
                    if nk > 2:
                        continue
                    key = "-200d-".join(list(ps) + list(ks))
                    if np_ == 1 and ps[0] == "1f468" and len(ks) == 1 and False:
                        pass
                    REG[key] = fam([cp[p] for p in ps], [kp[k] for k in ks])

    # pairs
    def pair(fn, g1, g2):
        return lambda doc, T: fn(doc, T, g1, g2)
    # holding-hands pairs (1f46b 1f46c 1f46d, 1f91d) are full-body figures built in lane B (pose_hold_hands, spec 15.6)
    REG["1f48f"] = pair(kiss, "woman", "man")
    REG["1f491"] = pair(couple_heart, "woman", "man")
    REG["1f9d1-200d-2764-200d-1f48b-200d-1f9d1"] = pair(kiss, "person", "person")
    REG["1f469-200d-2764-200d-1f48b-200d-1f468"] = pair(kiss, "woman", "man")
    REG["1f468-200d-2764-200d-1f48b-200d-1f468"] = pair(kiss, "man", "man")
    REG["1f469-200d-2764-200d-1f48b-200d-1f469"] = pair(kiss, "woman", "woman")
    REG["1f9d1-200d-2764-200d-1f9d1"] = pair(couple_heart, "person", "person")
    REG["1f469-200d-2764-200d-1f468"] = pair(couple_heart, "woman", "man")
    REG["1f468-200d-2764-200d-1f468"] = pair(couple_heart, "man", "man")
    REG["1f469-200d-2764-200d-1f469"] = pair(couple_heart, "woman", "woman")
