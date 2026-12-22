"""Lane A: resting poses, person symbols, merfolk, feeding scenes, couples and families
(everything that is composed of several actors or a custom body)."""
import math

from lib_lane_A import *


# -------------------------------------------------------------------- absolute-coordinate helpers (scene props)
def aradial(doc, name, ramp, x0, y0, x1, y1, grow=0.95):
    w, h = x1 - x0, y1 - y0
    return doc.radial(name, x0 + 0.42 * w, y0 + 0.40 * h, max(w, h) * grow, shirt_stops(ramp_of(ramp)), fx=x0 + 0.18 * w, fy=y0 + 0.08 * h)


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


def asheen(doc, d, color="#FFFFFF", w=1.6, op=0.5):
    return apath(d, "none", f' stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-opacity="{op}" filter="{doc.blur(0.9)}"')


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


def heart_abs(doc, name, x, y, r, ramp="red"):
    d = (f"M {x} {y + r * 0.95} C {x - r * 1.5} {y - r * 0.1} {x - r * 0.95} {y - r * 1.15} {x} {y - r * 0.42} "
         f"C {x + r * 0.95} {y - r * 1.15} {x + r * 1.5} {y - r * 0.1} {x} {y + r * 0.95} Z")
    out = ashadow(doc, d, 0.2, 1.0, 1.0)
    out += apath(d, aradial(doc, f"heart-{name}", ramp, x - r * 1.2, y - r, x + r * 1.2, y + r))
    out += aell(x - r * 0.5, y - r * 0.32, r * 0.24, r * 0.16, "#FFFFFF", ' fill-opacity="0.55"')
    return out


# -------------------------------------------------------------------- resting poses
def lotus(doc, skin, gender):
    d = {"man": dict(hair="dark", style="short", shirt="blue"), "woman": dict(hair="chestnut", style="bun", shirt="pink"),
         "person": dict(hair="dark", style="bob", shirt="green")}[gender]
    a = Actor(doc, cx=64, cy=42 if gender == "woman" else 39.5, s=0.88, skin=skin, gender=gender, eyes="closed", hw=24.0, bottom=96.0, **d)
    # Use the torso's exact shirt gradient and root the sleeves inside the shoulders (behind the torso outline)
    # so the sleeves grow seamlessly out of the shoulders with zero white gaps or floating shoulder caps (§15.7)
    sl = a.shirt_fill()
    near = aradial(doc, "legn", "purple", 14, 90, 100, 114)
    far = aradial(doc, "legf", {"highlight": "#B58CFF", "core": "#7A44E6", "falloff": "#5226B8", "deep": "#33176F"}, 30, 90, 116, 114)
    skg = lambda name, x, y: doc.radial(name, x, y, 9.5, skin_stops(skin), fx=x - 3, fy=y - 3)
    # arms grow seamlessly from inside the shoulders down to the knees
    for x0, x1 in ((52, 26), (76, 102)):
        a.parts["back"].append(abar(x0, 65, x1, 90, 10.6, sl))
        a.parts["back"].append(tube_abs(doc, x0, 65, x1, 90, 10.6, d["shirt"]))
    # far leg (right knee -> left foot), then its foot, then the near leg crossing on top
    a.add("front", abar(108, 96, 46, 109, 16.5, far))
    a.add("front", tube_abs(doc, 108, 96, 46, 109, 16.5, {"highlight": "#B58CFF", "core": "#7A44E6", "falloff": "#5226B8", "deep": "#33176F"}))
    a.add("front", aell(41.5, 110.2, 7.4, 4.6, skg("footl", 41.5, 110.2)))
    near_d = "M 20 91 L 82 106 L 78 114 L 16 99 Z"
    a.add("front", ashadow(doc, near_d, 0.3, 1.8, 1.8))
    a.add("front", abar(20, 96, 82, 109, 16.5, near))
    a.add("front", tube_abs(doc, 20, 96, 82, 109, 16.5, "purple"))
    a.add("front", aell(86.5, 110.4, 7.4, 4.6, skg("footr", 86.5, 110.4)))
    # forearms + hands resting cleanly on the knees
    a.add("front", hand_abs(doc, "l", skin, 24.5, 92.5, 5.2))
    a.add("front", hand_abs(doc, "r", skin, 103.5, 92.5, 5.2))
    return a


def bath(doc, skin):
    a = Actor(doc, cx=64, cy=47, s=1.0, skin=skin, gender="person", hair="chestnut", style="bun", shirt="white", bottom=92.0, hw=26.0)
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
    # rubber duck
    duck = doc.radial("duck", 99, 76, 22, [(0, "#FFF587"), (50, "#FFE03D"), (100, "#FF832B")])
    a.add("front", aell(98, 84.6, 11, 7.6, duck))
    a.add("front", aell(104, 72.2, 6.4, 6.4, duck))
    a.add("front", apath("M 109.6 72 C 114 70.6 116 72 116 73.6 C 114 75.4 111 75.2 109.6 74.4 Z", "#FF6EA6"))
    a.add("front", aell(105.2, 70.2, 1.1, 1.3, PLUM))
    return a


def bed(doc, skin):
    a = Actor(doc, cx=64, cy=60, s=0.84, skin=skin, gender="person", hair="chestnut", style="bob", shirt="white", eyes="closed", bottom=100.0, hw=15.0, tilt=0.0)
    a.parts["back"].append(apath("M 12 70 L 12 22 C 12 12 24 10 64 10 C 104 10 116 12 116 22 L 116 70 Z", aradial(doc, "headb", "brown", 12, 10, 116, 70)))
    a.parts["back"].append(apath("M 20 70 L 20 26 C 20 20 30 18 64 18 C 98 18 108 20 108 26 L 108 70 Z", "#FFFFFF", ' fill-opacity="0.12"'))
    pillow = aradial(doc, "pillow", "white", 14, 52, 114, 96)
    pillow_d = "M 20 60 C 20 50 40 46 64 46 C 88 46 108 50 108 60 L 110 80 C 110 90 90 94 64 94 C 38 94 18 90 18 80 Z"
    a.parts["back"].append(apath(pillow_d, pillow))
    quilt = aradial(doc, "quilt", "blue", 8, 78, 120, 116)
    qd = "M 10 90 C 19 76 34 80 46 84 C 56 87 72 87 82 84 C 94 80 108 76 118 90 L 118 112 L 10 112 Z"
    a.add("front", f'<g clip-path="{doc.clip("clip-pillow", apath(pillow_d, "#FFFFFF"))}">' + ashadow(doc, qd, 0.22, 2.0, -1.6) + "</g>")
    a.add("front", apath(qd, quilt))
    qc = doc.clip("clip-quilt", f'<path d="{qd}" />')
    stripes = "".join(abar(x, 82, x - 8, 116, 5.4, "#FFD4E6", ' fill-opacity="0.35"') for x in (24, 44, 64, 84, 104))
    a.add("front", f'<g clip-path="{qc}">{stripes}</g>')
    a.add("front", asheen(doc, "M 16 92 C 25 82 34 82 44 85", "#FFFFFF", 1.8, 0.5))
    a.add("front", apath("M 10 106 L 118 106 L 118 114 C 118 117 116 118 113 118 L 15 118 C 12 118 10 117 10 114 Z", aradial(doc, "foot", "brown", 10, 106, 118, 118)))
    return a


# -------------------------------------------------------------------- person symbols
# lavender-aubergine silhouette ramp (never neutral grey; reads on both light and dark UI)
SILHOUETTE = {"highlight": "#D9CCF2", "core": "#9E8BCB", "falloff": "#6A55A3", "deep": "#43307A"}

def silhouette(doc, name, cx, cy, s, ramp, op=1.0, back=False):
    """Head+shoulders silhouette in the slate/aubergine ramp (never grey), smoothly rounded bottom."""
    hx, hy, hrx, hry = cx, cy, 20 * s, 24 * s
    top, w = cy + 22 * s, 42 * s
    rb = min(13.0 * s, w * 0.38)
    yb = 117.0
    body = (f"M {f(cx - w)} {f(yb - rb)} L {f(cx - w)} {f(top + 26 * s)} C {f(cx - w)} {f(top + 6 * s)} {f(cx - 20 * s)} {f(top - 2 * s)} {f(cx)} {f(top - 2 * s)} "
            f"C {f(cx + 20 * s)} {f(top - 2 * s)} {f(cx + w)} {f(top + 6 * s)} {f(cx + w)} {f(top + 26 * s)} L {f(cx + w)} {f(yb - rb)} "
            f"Q {f(cx + w)} {f(yb)} {f(cx + w - rb)} {f(yb)} Q {f(cx)} {f(yb + 1.8)} {f(cx - w + rb)} {f(yb)} Q {f(cx - w)} {f(yb)} {f(cx - w)} {f(yb - rb)} Z")
    gb = aradial(doc, f"sil-b-{name}", SILHOUETTE, cx - w, top - 4, cx + w, yb + 2, 0.9)
    gh = aradial(doc, f"sil-h-{name}", SILHOUETTE, hx - hrx, hy - hry, hx + hrx, hy + hry, 0.95)
    return apath(body, gb, f' fill-opacity="{op}"') + aell(hx, hy, hrx, hry, gh, f' fill-opacity="{op}"')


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
def merperson(doc, skin, gender):
    hair = {"man": ("dark", "short"), "woman": ("red", "long"), "person": ("chestnut", "bob")}[gender]
    k = SKIN[skin]
    skin_ramp = dict(highlight=k["highlight"], core=k["core"], falloff=k["falloff"], deep=k["edge"])
    cx = 54.0
    a = Actor(doc, cx=cx, cy=35.5, s=0.92, skin=skin, gender=gender, hair=hair[0], style=hair[1], shirt=skin_ramp, collar="crew", bottom=80.0, hw=27.0)
    dx = cx - 50.0
    sh = lambda d: map_path(d, lambda x, y: (x + dx, y))
    tail = sh("M 26 72 L 74 72 C 78 90 88 98 99 94 C 101 86 99 80 104 74 C 112 82 114 96 110 106 C 106 114 98 117 90 114 "
              "C 78 110 64 116 50 111 C 33 105 24 92 26 72 Z")
    tg = aradial(doc, "tail", "teal", 22 + dx, 72, 114 + dx, 118, 0.95)
    a.parts["back"].append(apath(tail, tg))
    tc = doc.clip("clip-tail", f'<path d="{tail}" />')
    sc = ""
    for r_ in range(4):
        for c_ in range(4):
            x, y = 36 + dx + c_ * 12 + (6 if r_ % 2 else 0), 84 + r_ * 8.5
            sc += f'<path d="M {x - 5} {y - 2} C {x - 5} {y + 4} {x + 5} {y + 4} {x + 5} {y - 2}" fill="none" stroke="#1D4BB8" stroke-opacity="0.25" stroke-width="1.5" stroke-linecap="round" />'
    a.parts["back"].append(f'<g clip-path="{tc}">{sc}</g>')
    fin = aradial(doc, "fin", "pink", 94 + dx, 70, 114 + dx, 116, 0.9)
    a.parts["back"].append(apath(sh("M 99 94 C 93 84 93 72 100 66 C 104 72 107 76 110 78 C 111 72 114 69 117 69 C 118 80 113 92 102 97 Z"), fin, ' fill-opacity="0.95"'))
    # waistline wrap where torso meets tail
    a.add("outfit", apath(sh("M 27 74 C 38 79 62 79 73 74 L 73 82 C 62 86 38 86 27 82 Z"), aradial(doc, "waist", "pink" if gender == "woman" else "teal", 26 + dx, 72, 74 + dx, 86), ' fill-opacity="0.0"'))
    # arms: grow seamlessly from inside the bare shoulders (using torso's shared skin gradient, drawn behind torso so
    # there are zero pasted-on shoulder bumps, §15.7) down to hands resting at the hips/tail
    armg = a.shirt_fill()
    for sg in (-1, 1):
        shx, shy = cx + sg * 18.0, 62.5
        elx, ely = cx + sg * 27.0, 71.5
        wrx, wry = cx + sg * 23.5, 81.0
        a.parts["back"].append(abar(shx, shy, elx, ely, 8.2, armg))
        a.parts["back"].append(tube_abs(doc, shx, shy, elx, ely, 8.2, ("skin", skin)))
        a.add("front", abar(elx, ely, wrx, wry, 7.0, armg))
        a.add("front", tube_abs(doc, elx, ely, wrx, wry, 7.0, ("skin", skin)))
        a.add("front", hand_abs(doc, f"mer{sg}", skin, wrx - sg * 0.8, wry + 1.8, 4.4))
    # chest: shell top for mermaid, pearls for neutral merperson, clean bare torso with subtle pecs for merman
    if gender == "woman":
        for sg in (-1, 1):
            x, y = cx + sg * 9.6, 63
            a.add("outfit", apath(f"M {x - 8} {y + 6} C {x - 9} {y - 6} {x + 9} {y - 6} {x + 8} {y + 6} C {x + 4} {y + 9} {x - 4} {y + 9} {x - 8} {y + 6} Z", aradial(doc, f"shell{sg}", "pink", x - 9, y - 6, x + 9, y + 9)))
            a.add("outfit", apath(f"M {x} {y + 6.6} L {x} {y - 3.4} M {x - 3.8} {y + 6} L {x - 4.2} {y - 1.8} M {x + 3.8} {y + 6} L {x + 4.2} {y - 1.8}", "none", ' stroke="#FFD4E6" stroke-width="0.9" stroke-opacity="0.6" stroke-linecap="round"'))
    elif gender == "person":
        for i in range(7):
            x = cx - 9 + i * 3.0
            a.add("outfit", aell(x, 56 + 2.2 * (1 - ((x - cx) / 9) ** 2), 1.2, 1.2, "#FFFFFF"))
    else:
        a.add("outfit", apath(f"M {cx - 14} 60 C {cx - 8} 66 {cx - 2} 66 {cx} 62 C {cx + 2} 66 {cx + 8} 66 {cx + 14} 60 C {cx + 8} 70 {cx - 8} 70 {cx - 14} 60 Z", k["falloff"], ' fill-opacity="0.22"'))
    for (x, y, r) in [(14, 66, 3.4), (10, 84, 2.4)]:
        a.parts["front"].append(aell(x, y, r, r, doc.radial(f"bubble{x}", x - r * 0.3, y - r * 0.3, r * 1.4, [(0, "#FFFFFF", 0.9), (70, "#C4FFFF", 0.5), (100, "#70B8FF", 0.4)])))
    return a


# -------------------------------------------------------------------- feeding scenes
def feeding(doc, T, gender, bottle):
    skin = T[0]
    d = {"man": dict(hair="dark", style="short", shirt="blue"), "woman": dict(hair="chestnut", style="long", shirt="pink"),
         "person": dict(hair="dark", style="bob", shirt="green")}[gender]
    a = Actor(doc, cx=48, cy=40, s=1.08, skin=skin, gender=gender, bottom=116.0, hw=29.0, **d)
    bx = 88 if bottle else 82
    baby = Actor(doc, cx=bx, cy=78, s=0.8, kind="baby", skin=skin, hair="dark", style="tuft", shirt="white", bottom=112.0, hw=20.0,
                 smile=not bottle)
    k = bx - 88
    blanket_d = (f"M {63 + k} 104 C {63 + k} 93 {74 + k} 89 {80 + k} 92 C {84 + k} 94 {87 + k} 95.5 {89 + k} 96 "
                 f"C {92 + k} 95 {95 + k} 93.5 {98 + k} 92 C {106 + k} 89 {114 + k} 95 {114 + k} 104 "
                 f"C {114 + k} 114 {106 + k} 119 {96 + k} 119 L {80 + k} 119 C {70 + k} 119 {63 + k} 113 {63 + k} 104 Z")
    sleeve = a.shirt_fill()
    on_adult = lambda xml: f'<g clip-path="{a.torso_clip()}">{xml}</g>'
    a.add("front", baby.render())
    bg = aradial(doc, "blanket", "teal", 62, 88, 116, 121)
    a.add("front", on_adult(ashadow(doc, blanket_d, 0.24, 1.6, 0.6)))
    a.add("front", apath(blanket_d, bg))
    a.add("front", asheen(doc, f"M {69 + k} 98 C {73 + k} 94.5 {78 + k} 95 {82 + k} 97", "#FFFFFF", 1.6, 0.5))
    # the near arm runs shoulder -> elbow -> hand in the adult's own sleeve; the hand cups the bundle from the front
    ex, ey, wx, wy = 31.0, 99.0, 70.0 + k, 108.0
    bclip = doc.clip("clip-blanket", apath(blanket_d, "#FFFFFF"))
    arm_shadow = ashadow(doc, f"M {ex + 8} {ey - 4} L {wx + 9} {wy - 5} L {wx + 9} {wy + 4.6} L {ex + 8} {ey + 7} Z", 0.42, 2.4, 1.8)
    a.add("front", on_adult(arm_shadow) + f'<g clip-path="{bclip}">{arm_shadow}</g>')
    hg = doc.radial("cradle", wx + 5, wy - 2, 13, skin_stops(skin), fx=wx + 2, fy=wy - 5)
    for dy, ln in ((-3.3, 10.5), (0.0, 12.0), (3.3, 10.5)):
        a.add("front", abar(wx + 2, wy + dy, wx + ln, wy + dy + 0.4, 4.2, hg))
        a.add("front", tube_abs(doc, wx + 2, wy + dy, wx + ln, wy + dy + 0.4, 4.2, ("skin", skin)))
    a.add("front", aell(wx + 2.5, wy, 5.4, 5.4, hg))
    a.add("front", abar(ex, ey, wx - 1, wy, 11.0, sleeve))
    a.add("front", tube_abs(doc, ex, ey, wx - 1, wy, 11.0, d["shirt"]))
    if bottle:
        # teat at the baby's mouth, bottle angled down to the hand that holds it
        a.add("front", abar(88.6, 87.6, 91.5, 90.4, 3.6, "#C97A5A"))
        a.add("front", abar(97.0, 96.2, 106.4, 106.8, 9.6, aradial(doc, "bot", "white", 92, 90, 112, 112)))
        a.add("front", abar(92.6, 91.4, 95.0, 94.0, 7.6, aradial(doc, "botcap", "orange", 88, 88, 100, 100)))
        hb = doc.radial("bottlehand", 107, 106, 9.5, skin_stops(skin), fx=104, fy=102)
        for t_ in (-1, 0, 1):
            px, py = 105.4 + t_ * 2.0, 106.0 + t_ * 2.3
            a.add("front", abar(px - 3.0, py + 2.6, px + 4.0, py - 3.3, 3.2, hb))
            a.add("front", tube_abs(doc, px + 4.0, py - 3.3, px - 3.0, py + 2.6, 3.2, ("skin", skin)))
    # breast-feeding: no shirt "drape" over the baby's face (it read as an arm across the face); the baby is held
    # high against the chest instead (cx/cy below) and the cradling arm runs under the blanket (v1.3.7)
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
    A, B = pair_actors(doc, [T[0], T[-1]], g1, g2, 39.0, 89.0, 47.0, 1.0, 7.0)
    return [A, B, heart_abs(doc, "c", 64, 40, 8.6)]


def kiss(doc, T, g1, g2):
    A, B = pair_actors(doc, [T[0], T[-1]], g1, g2, 45.0, 83.0, 50.0, 1.0, 11.0, eyes="closed", smile=True)
    return [A, B, heart_abs(doc, "k", 64, 28, 8.6)]


def hug(doc, T):
    A, B = pair_actors(doc, [T[0], T[-1]], "person", "person", 45.0, 81.0, 46.0, 1.0, 11.0)
    sk1, sk2 = T[0], T[-1]
    ar2 = B.shirt_fill()
    items = [A]
    # the crossing arm's shadow goes under B, so it lands on A's shirt only
    cl = doc.clip("clip-hugged", apath(A.p(A.torso_d()), "#FFFFFF"))
    items.append(f'<g clip-path="{cl}"><path d="M 72 98 C 62 100 52 99 42 91" fill="none" stroke="#2D1236" stroke-opacity="0.32" stroke-width="10" '
                 f'stroke-linecap="round" filter="{doc.blur(1.6)}" /></g>')
    items.append(B)
    # A's arm goes round B's back: only the fingertips come round the far shoulder
    items.append(finger_row(doc, "h1", sk1, 105.2, 91.5, -0.97, -0.24, 5.5, 3.8))
    # B's arm crosses A's chest as one curved sleeve in B's own torso gradient; its root sits inside B's silhouette
    arm = "M 84 91 C 68 99 52 98 41 88.5"
    items.append(finger_row(doc, "h2", sk2, 41, 88.5, -0.76, -0.65, 11.5))
    items.append(f'<path d="{arm}" fill="none" stroke="{ar2}" stroke-width="11" stroke-linecap="round" />')
    hl, sh = tube_cols(B.shirt)
    items.append(f'<path d="M 70 98.6 C 60 99.4 50 97 43 91.6" fill="none" stroke="{sh}" stroke-opacity="0.3" stroke-width="3.6" stroke-linecap="round" filter="{doc.blur(1.3)}" />'
                 f'<path d="M 68 93.4 C 58 94.6 50 91.4 44 86.8" fill="none" stroke="{hl}" stroke-opacity="0.34" stroke-width="2.3" stroke-linecap="round" filter="{doc.blur(0.9)}" />')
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
            "M 82 14 "
            "C 101 14 113 27 113 46 "
            "C 113 58 107 67 101 74 "
            "C 109 80 117 89 117 104 "
            "L 117 108 Q 117 118 107 118 "
            "Q 83 120 59 118 Q 49 118 49 108 "
            "C 49 97 56 89 65 82 "
            "L 65 76 "
            "C 58 76 53 74 52 70 "
            "C 51.5 68 53 66 56 65 "
            "L 63 62.5 L 54 58.5 "
            "C 51.5 57.5 51.5 55.5 53 54.5 "
            "C 48 54 44.5 51.5 45.5 48.5 "
            "C 47 45 52 41 54.5 36 "
            "C 56 22 67 14 82 14 Z"
        )
        g = aradial(doc, "speak-sil", SILHOUETTE, 44, 14, 118, 120, 0.92)
        sc = doc.clip("clip-speak", f'<path d="{profile}" />')
        crown = doc.radial("speak-crown", 74, 26, 26, [(0, "#FFFFFF", 0.34), (60, "#E6DBFF", 0.12), (100, "#9E8BCB", 0)])
        bounce = doc.radial("speak-bounce", 84, 120, 42, [(0, "#B89EFF", 0.45), (55, "#8E73D8", 0.16), (100, "#43307A", 0)])
        sil = (apath(profile, g) +
               f'<g clip-path="{sc}">'
               f'<ellipse cx="76" cy="24" rx="26" ry="14" transform="rotate(-12 76 24)" fill="{crown}" />'
               f'<ellipse cx="84" cy="118" rx="42" ry="18" fill="{bounce}" />'
               f'</g>')
        return [sil, sound_waves(doc, 46, 62, (12, 23, 34), 31, direction=-1)]
    REG["1f5e3"] = speaking

    def bust1(doc, T):
        return [silhouette(doc, "a", 64, 42, 1.0, "slate")]
    REG["1f464"] = bust1

    def bust2(doc, T):
        return [silhouette(doc, "b", 80, 36, 0.78, "slate", 0.9), silhouette(doc, "a", 46, 46, 0.96, "slate")]
    REG["1f465"] = bust2

    def feet(doc, T):
        out = []
        for i, (cx, cy, deg, m) in enumerate([(46, 82, -14, 1.0), (84, 50, 12, -1.0)]):
            sole, toes = footprint_d(cx, cy, deg, m, 1.5)
            g = aradial(doc, f"foot{i}", "brown", cx - 18, cy - 36, cx + 18, cy + 30)
            out.append(apath(sole, g))
            for (x, y, r) in toes:
                out.append(aell(x, y, r, r * 1.08, g))
        return out
    REG["1f463"] = feet

    def finger(doc, T):
        g = doc.linear("fp", 24, 12, 104, 118, [(0, "#E6BAFF"), (35, "#9E5CFF"), (75, "#6A32D9"), (100, "#401C8C")])
        cx, cy = 64.0, 66.0
        out = [f'<ellipse cx="{cx}" cy="{cy - 2}" rx="3.2" ry="5.4" fill="{g}" />']
        # concentric loop/whorl ridges: every ring is open (a break), the break migrates round the print
        gaps = [(120, 28), (62, 30), (150, 28), (28, 30), (118, 30), (58, 30)]
        for i, (gc, gw) in enumerate(gaps, start=1):
            rx, ry = 3.2 + i * 6.1, 5.4 + i * 7.4
            a0, a1 = math.radians(gc + gw / 2), math.radians(gc - gw / 2 + 360)
            p0 = (cx + rx * math.cos(a0), cy + ry * math.sin(a0))
            p1 = (cx + rx * math.cos(a1), cy + ry * math.sin(a1))
            out.append(f'<path d="M {f(p0[0])} {f(p0[1])} A {f(rx)} {f(ry)} 0 1 1 {f(p1[0])} {f(p1[1])}" fill="none" stroke="{g}" '
                       f'stroke-width="4.2" stroke-linecap="round" />')
        return out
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
