"""Fruit (20)."""
from food.kit import *
from reg import sym

RAMPS["gapple"] = dict(highlight="#F4FFA8", core="#A8E83E", falloff="#5CC24A", deep="#1F8A5A", bounce="#5CEAD4")
RAMPS["pear"] = dict(highlight="#F8FFB0", core="#CDEA4A", falloff="#92C93C", deep="#4E8F3A", bounce="#7CE0A8")
RAMPS["peach"] = dict(highlight="#FFF0C8", core="#FFB884", falloff="#FF7F6E", deep="#D63F6A", bounce="#FF8FB0")
RAMPS["mango"] = dict(highlight="#FFF4A0", core="#FFD23A", falloff="#FF9A2E", deep="#D4403A", bounce="#FF7388")
RAMPS["grape"] = dict(highlight="#E6BAFF", core="#9E5CFF", falloff="#6A32D9", deep="#401C8C", bounce="#DE6BFF")
RAMPS["grape2"] = dict(highlight="#C99AF5", core="#7E44E0", falloff="#5226B0", deep="#2E1270", bounce="#B04EE8")
RAMPS["limed"] = dict(highlight="#C8F07A", core="#4FB83A", falloff="#23873A", deep="#0F5A3A", bounce="#3FC8A0")
RAMPS["limepulp"] = dict(highlight="#F4FFC0", core="#C8F06A", falloff="#98D84A", deep="#5EAF3A", bounce="#9CF0B0")
RAMPS["pinedark"] = dict(highlight="#E8A040", core="#C26A22", falloff="#94461C", deep="#5E2A1A", bounce="#C9604E")
RAMPS["leafd2"] = dict(highlight="#6CC86A", core="#1E9A50", falloff="#0C6E58", deep="#084450", bounce="#3AB8A8")
RAMPS["cherry"] = dict(highlight="#FF8A9A", core="#D81E42", falloff="#A40E3A", deep="#5E0A2E", bounce="#FF5E8A")
RAMPS["kcore"] = dict(highlight="#FFFFFF", core="#FBFFE2", falloff="#EEF8B8", deep="#C8E07A", bounce="#E8FFC0")
RAMPS["banana"] = dict(highlight="#FFFDD0", core="#FFE24A", falloff="#FFBE1F", deep="#D88A1E", bounce="#FF9E6B")
RAMPS["orange"] = dict(highlight="#FFE082", core="#FF9A2A", falloff="#F0602A", deep="#B82E42", bounce="#FF7388")
RAMPS["strawb"] = dict(highlight="#FFB0A0", core="#FF4A55", falloff="#D4223F", deep="#8F1245", bounce="#FF78A8")
RAMPS["pine"] = dict(highlight="#FFF09A", core="#FFCF38", falloff="#F0922A", deep="#B8561E", bounce="#FF9E6B")
RAMPS["kiwi"] = dict(highlight="#E8FF9A", core="#8CE03A", falloff="#4DB848", deep="#1F8A5A", bounce="#5CEAD4")
RAMPS["olive"] = dict(highlight="#E0F59A", core="#9CC447", falloff="#6A9A3E", deep="#3A6A3A", bounce="#6CC8A0")
RAMPS["olivef"] = dict(highlight="#D8EE8E", core="#8DB33E", falloff="#5E8A34", deep="#344F2A", bounce="#6CB890")
RAMPS["olivecut"] = dict(highlight="#FAFFD8", core="#E6F0A8", falloff="#C8D880", deep="#9AB060", bounce="#E0F0B0")
RAMPS["cocoshell"] = dict(highlight="#D2A074", core="#9A6240", falloff="#6A3A2C", deep="#3E1E28", bounce="#B8606E")


def cap_star(g, cx, cy, r=14, n=5, ramp="leaf", rot=-90):
    P(g, star_d(cx, cy, r, 0.42, n, 2.5, rot), ramp, sh=False, flat=True, gloss=False)


@sym("1f347", "grapes: a hanging bunch of glossy purple grapes in a triangular cluster with a small brown stem and a green leaf on top")
def _(g):
    # stem starts inside the top row (no floating gap); leaf springs from the stem base
    stalk(g, "M 64 46 C 64 32 68 22 78 14", 5.5)
    leaf2(g, 63, 34, 28, 20, 10)
    # back rows darker (grape2), front rows lighter: tonal separation that survives 16px
    rows = [("grape2", [(31, 49, 13), (55, 46, 14), (79, 47, 13.5), (101, 52, 12.5)]),
            ("grape2", [(43, 69, 14), (67, 67, 14.5), (90, 70, 13.5)]),
            ("grape", [(54, 90, 14), (79, 89, 14)]),
            ("grape", [(66, 109, 13.5)])]
    for ramp, r_ in rows:
        for x, y, r in r_:
            ball(g, x, y, r, ramp, crown=0.55)
            dot_spec(g, x - r * 0.38, y - r * 0.44, 2.6, 0.9)


@sym("1f348", "melon: a whole round pale-green honeydew melon with a fine pale netting of curved lines and a short brown stem with a small leaf")
def _(g):
    stalk(g, "M 64 26 C 64 18 68 14 74 11", 5)
    leaf2(g, 66, 22, 94, 13, 8)
    ball(g, 64, 70, 50, "melon", crown=0.7)
    cl = circle_d(64, 70, 50)
    # netting: an irregular web projected onto the sphere (jittered lat/long net, camera tilted 15 deg down)
    import random
    rnd = random.Random(348)
    t = math.radians(15)
    lats = [-66 + 16.5 * i for i in range(9)]
    lons = [-96 + 16 * j for j in range(13)]
    grid = [[(la + rnd.uniform(-5, 5), lo + rnd.uniform(-6, 6)) for lo in lons] for la in lats]

    def proj(la, lo):
        la, lo = math.radians(la), math.radians(lo)
        X, Y, Z = 50 * math.cos(la) * math.sin(lo), 50 * math.sin(la), 50 * math.cos(la) * math.cos(lo)
        return (64 + X, 70 - Y * math.cos(t) + Z * math.sin(t)), Z * math.cos(t) + Y * math.sin(t)

    def runs(pts):  # split a polyline into visible (front-hemisphere) runs
        out, cur = [], []
        for la, lo in pts:
            q, z = proj(la, lo)
            if z > -4:
                cur.append(q)
            elif cur:
                out.append(cur); cur = []
        if cur:
            out.append(cur)
        return [r for r in out if len(r) > 1]
    web = Shape()
    for row in grid:
        for r in runs(row):
            web = web + Shape().stroke(catmull(r), 2.2)
    for j in range(len(lons)):
        for r in runs([row[j] for row in grid]):
            web = web + Shape().stroke(catmull(r), 2.2)
    I(g, web, "#F6FFD2", op=0.62, clip=cl)
    I(g, "M 22 76 C 26 100 44 118 64 118", "#4E8F3A", w=0.01, op=0.0)


@sym("1f349", "watermelon: a tilted slice with a red juicy flesh, a white inner rind and a green outer rind, dotted with plum seeds and a glossy highlight")
def _(g):
    # half-disc slice, flat cut edge on top; tilted -16 deg and centred on the canvas (spans y ~28..104)
    g.xf = mm(T(6, 13), mm(S(.9, .9, 64, 64), R(-16, 64, 60)))

    def hd(rx, ry, cy):
        return f"M {f(64 - rx)} {f(cy)} C {f(64 - rx)} {f(cy + ry * .56)} {f(64 - rx * .56)} {f(cy + ry)} 64 {f(cy + ry)} C {f(64 + rx * .56)} {f(cy + ry)} {f(64 + rx)} {f(cy + ry * .56)} {f(64 + rx)} {f(cy)} Z"
    P(g, hd(58, 70, 26), "green", bbox=(6, 26, 122, 96), gloss=True, crown=0.7)
    # dark rind stripes, clipped to the outer rind
    stripes = Shape()
    for a_ in (200, 222, 244, 266, 288, 310, 332):
        x0, y0 = 64 + 70 * math.cos(math.radians(a_ - 180)), 26 + 80 * math.sin(math.radians(a_ - 180))
        stripes = stripes + Shape().stroke(f"M 64 26 L {f(x0)} {f(y0)}", 6)
    I(g, stripes, "#0F7A4A", op=0.5, clip=hd(58, 70, 26))
    P(g, hd(52, 63, 26), "pearl", sh=False, flat=True, bbox=(10, 26, 118, 89))
    P(g, hd(47, 58, 26), "tomato", sh=False, bbox=(16, 26, 112, 84), gloss=True, crown=0.7)
    # juicy cut edge: crisp wet highlight along the flat top of the flesh
    I(g, "M 26 30.5 L 98 30.5", "#FFFFFF", w=2.2, op=0.7)
    # teardrop seeds pointing toward the slice centre, all well inside the flesh
    for x, y in ((38, 44), (64, 48), (90, 44), (50, 62), (78, 62), (64, 74), (28, 36), (100, 36)):
        ang = math.degrees(math.atan2(y - 26, x - 64)) - 90
        sd = f"M {f(x)} {f(y - 4.6)} C {f(x + 3.4)} {f(y - 1)} {f(x + 3)} {f(y + 4)} {f(x)} {f(y + 4)} C {f(x - 3)} {f(y + 4)} {f(x - 3.4)} {f(y - 1)} {f(x)} {f(y - 4.6)} Z"
        I(g, Shape().fill(sd).tf(R(ang, x, y)), "#3B1A2E")
        I(g, Shape().disc(x - 1, y - 1, 0.9).tf(R(ang, x, y)), "#FFFFFF", op=0.6)
    g.xf = None


@sym("1f34a", "tangerine: a slightly squashed orange citrus fruit with a fine dotted peel, a green star-shaped calyx with a tiny stem and one green leaf")
def _(g):
    oval(g, 64, 74, 52, 46, "orange", crown=0.7)
    # peel pores: golden-angle spiral inside the fruit, kept off the rim
    pores = Shape()
    for i in range(1, 44):
        rr_, a = math.sqrt(i / 44) * 0.86, i * 137.5
        x, y = 64 + 52 * rr_ * math.cos(math.radians(a)), 74 + 46 * rr_ * math.sin(math.radians(a))
        if math.hypot(x - 64, y - 34) > 16:
            pores.disc(x, y, 1.05)
    I(g, pores, "#C8452E", op=0.38)
    # stem dimple: soft darker cup the calyx sits in
    soft(g, ell(64, 34, 18, 6), "#B82E42", op=0.35, blur=2.0, clip=ell(64, 74, 52, 46))
    leaf2(g, 66, 32, 98, 18, 9)
    cap_star(g, 64, 33, 13, 5, "leaf")
    stalk(g, "M 64 34 C 64 30 65 27 67.5 25", 4.2, "brown")
    spec(g, 38, 52, 7, 3.4, -35, 0.85)


@sym("1f34b", "lemon: a bright yellow lemon with pointed nipple tips at both ends and a dimpled peel, tilted, with a green leaf on a short stem")
def _(g):
    cx, cy, rx, ry, rot = 62, 70, 46, 35, -28
    g.xf = R(rot, cx, cy)
    P(g, lemon_body(cx, cy, rx, ry), "lemonpeel", bbox=(cx - rx - 9, cy - ry, cx + rx + 9, cy + ry), gloss=True, crown=0.7)
    pores = Shape()
    for i in range(1, 40):
        k, a = math.sqrt(i / 40) * 0.84, i * 137.5
        pores.disc(cx + rx * k * math.cos(math.radians(a)), cy + ry * k * math.sin(math.radians(a)), 1.1)
    I(g, pores, "#E0901E", op=0.42)
    g.xf = None
    # short stem from the upper-right nipple, leaf springing from it
    tx, ty = apply(R(rot, cx, cy), cx + rx + 8, cy)
    stalk(g, f"M {f(tx - 2)} {f(ty + 1)} C {f(tx + 2)} {f(ty - 2)} {f(tx + 4)} {f(ty - 5)} {f(tx + 5)} {f(ty - 9)}", 4, "brown")
    leaf2(g, tx + 4, ty - 7, tx - 22, ty - 20, 8)
    spec(g, 40, 64, 7, 3.2, -48, 0.85)


def lemon_body(cx, cy, rx, ry, tip=8, neck=4.5):
    """Smooth lemon outline: an ellipse whose two ends swell into small rounded nipples (one Catmull path)."""
    pts = []
    for a in range(0, 360, 15):
        if a % 180 == 0:
            sgn = 1 if a == 0 else -1
            pts += [(cx + sgn * (rx + 1.5), cy - sgn * neck), (cx + sgn * (rx + tip), cy), (cx + sgn * (rx + 1.5), cy + sgn * neck)] if sgn == 1 else \
                   [(cx - (rx + 1.5), cy + neck), (cx - (rx + tip), cy), (cx - (rx + 1.5), cy - neck)]
        else:
            pts.append((cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))))
    return catmull(pts, closed=True)


@sym("1f34b-200d-1f7e9", "lime: a whole dark green lime with a leaf beside a cut lime slice showing pale green juicy segments around a white centre")
def _(g):
    # whole lime: rounder than a lemon, tiny nipple, deep green
    cx, cy, rx, ry, rot = 46, 54, 36, 29, -24
    g.xf = R(rot, cx, cy)
    P(g, lemon_body(cx, cy, rx, ry, tip=4.5, neck=3.5), "limed", bbox=(cx - rx - 5, cy - ry, cx + rx + 5, cy + ry), gloss=True, crown=0.7)
    pores = Shape()
    for i in range(1, 26):
        k, a_ = math.sqrt(i / 26) * 0.8, i * 137.5
        pores.disc(cx + rx * k * math.cos(math.radians(a_)), cy + ry * k * math.sin(math.radians(a_)), 1.0)
    I(g, pores, "#0F5A3A", op=0.35)
    g.xf = None
    tx, ty = apply(R(rot, cx, cy), cx + rx + 4, cy)
    leaf2(g, tx - 1, ty, tx + 20, ty - 18, 7)
    spec(g, 30, 50, 6, 2.8, -40, 0.8)
    # cut wheel: dark rind, pale pith, eight juicy wedges separated by pale membranes
    wx, wy = 80, 84
    ball(g, wx, wy, 36, "limed", crown=0.5, gloss=False)
    P(g, circ(wx, wy, 31.5), "pearl", sh=False, flat=True, bbox=(wx - 32, wy - 32, wx + 32, wy + 32))
    wedges = Shape()
    for i in range(8):
        a0, a1 = i * 45 + 3.2, i * 45 + 45 - 3.2
        p0 = arc_pt(wx, wy, 4.5, (a0 + a1) / 2)
        d = f"M {f(p0[0])} {f(p0[1])} L {f(arc_pt(wx, wy, 27.5, a0)[0])} {f(arc_pt(wx, wy, 27.5, a0)[1])} " + arc(wx, wy, 27.5, a0, a1, move=False) + " Z"
        wedges = wedges + Shape().fill(d)
    P(g, wedges, "limepulp", sh=False, bbox=(wx - 28, wy - 28, wx + 28, wy + 28), gloss=False, crown=0.6)
    # juice vesicles: small pale teardrops on each wedge
    ves = Shape()
    for i in range(8):
        for rr_, da in ((13, -8), (20, 6), (16, 9)):
            ves.disc(*arc_pt(wx, wy, rr_, i * 45 + 22.5 + da), 1.5)
    I(g, ves, "#F4FFD0", op=0.75)
    I(g, Shape().disc(wx, wy, 3.6), "#F4FFD0")
    spec(g, 66, 70, 5, 2.4, -40, 0.85)


@sym("1f34c", "banana: a thick curved banana peeled part of the way down, the pale fruit showing at the top and three strips of yellow peel folding outward over the lower part")
def _(g):
    g.xf = R(14, 64, 64)
    fruit = "M 47 26 C 47 12 56 5 65 6 C 75 7 81 15 81 27 C 81 40 82 52 82 66 L 44 66 C 45 52 47 40 47 26 Z"
    for d, bb in (("M 48 56 C 34 44 18 46 8 60 C 6 64 9 67 13 65 C 24 61 36 68 46 82 Z", (6, 44, 50, 82)), ("M 80 56 C 94 46 110 50 119 64 C 121 68 118 71 114 69 C 103 64 91 70 82 84 Z", (78, 46, 121, 84))):
        P(g, d, "flesh", sh=False, bbox=bb, gloss=False)
    P(g, fruit, "flesh", bbox=(44, 6, 82, 66), gloss=False, crown=0.8)
    I(g, "M 57 18 C 56 34 55 46 54 58 M 71 16 C 72 32 72 46 72 58", "#E8A030", w=1.8, op=0.4)
    peel = "M 43 60 C 41 84 44 104 58 118 C 62 122 70 122 72 117 C 82 104 86 84 84 60 C 76 70 52 70 43 60 Z"
    P(g, peel, "banana", bbox=(40, 58, 88, 122), gloss=False, crown=0.6)
    I(g, "M 55 78 C 54 94 57 106 63 115 M 74 78 C 74 92 72 104 67 114", "#D88A1E", w=2, op=0.5)
    # outer strips fold over and hang; their pale lining shows along the upper edge
    P(g, "M 45 58 C 32 52 18 54 9 63 C 6 68 9 71 14 70 C 26 68 38 76 46 90 L 54 78 Z", "banana", bbox=(6, 52, 46, 94), gloss=True, crown=0.7)
    P(g, "M 83 58 C 96 54 110 57 118 67 C 121 72 118 75 113 74 C 101 71 90 78 82 91 L 74 78 Z", "banana", bbox=(83, 54, 121, 96), gloss=False, crown=0.5)
    P(g, "M 51 62 C 58 66 70 66 77 62 C 78 78 74 92 65 101 C 55 92 50 78 51 62 Z", "banana", bbox=(50, 60, 78, 101), gloss=True, crown=0.8)
    P(g, ell(65, 119, 5, 3.2), "brown", sh=False, flat=True)
    g.xf = None


@sym("1f34d", "pineapple: an oval golden pineapple with a diamond lattice of ridged scales and brown eyes, topped by a crown of spiky green leaves")
def _(g):
    # crown: back layer (darker, wider spread) then front layer (lighter, upright)
    for ang, ln, ramp in ((-58, 30, "leafd2"), (58, 30, "leafd2"), (-34, 42, "leafd2"), (34, 42, "leafd2"),
                          (-16, 46, "leafd"), (16, 44, "leafd"), (0, 52, "leafd")):
        g.xf = R(ang, 64, 50)
        P(g, leaf_d(64, 52, 64, 52 - ln, 7.5), ramp, sh=True, bbox=(56, 52 - ln, 72, 52), gloss=False)
        g.xf = None
    cx, cy, rx, ry = 64, 83, 33, 39
    body = ell(cx, cy, rx, ry)
    P(g, body, "pinedark", bbox=(cx - rx, cy - ry, cx + rx, cy + ry), gloss=False, crown=0.4)
    # diamond scales on a staggered grid, foreshortened toward the rim (wrap the oval)
    scales, eyes, ticks = Shape(), Shape(), Shape()
    step, hh = 7.2, 6.6
    for j in range(12):
        yy = 46 + j * step
        half = rx * math.sqrt(max(0.0, 1 - ((yy - cy) / ry) ** 2))
        if half < 5:
            continue
        for i in range(-5, 6):
            th = (i + (0.5 if j % 2 else 0)) * 0.36
            if abs(th) > 1.5:
                continue
            x = cx + half * math.sin(th)
            hw = 0.5 * half * 0.36 * math.cos(th) * 0.8 + 0.4
            scales = scales + Shape().fill(rpoly([(x, yy - hh), (x + hw, yy), (x, yy + hh), (x - hw, yy)], 1.6))
            eyes.disc(x, yy + 1.0, 1.25 * max(0.45, math.cos(th)))
            ticks = ticks + Shape().stroke(f"M {f(x - hw * 0.4)} {f(yy - 3.6)} L {f(x)} {f(yy - 5.2)}", 1.0)
    P(g, scales, "pine", sh=False, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), gloss=True, crown=0.6, clip=body)
    I(g, eyes, "#7A3A22", op=0.6, clip=body)
    I(g, ticks, "#FFF4B0", op=0.6, clip=body)


@sym("1f96d", "mango: a plump kidney-shaped mango with a concave lower left, blushing from green-yellow at the stem through gold into orange-red on the lower right, with a dark stem scar, a short stem, a green leaf and a hard white highlight")
def _(g):
    # oblong kidney drawn lying flat (stem end left, concave belly lower left), then tipped 38 deg
    rot = R(38, 64, 66)
    g.xf = rot
    d = "M 12 62 C 12 38 38 28 66 30 C 98 32 118 48 118 68 C 118 90 98 102 72 102 C 54 102 46 92 34 90 C 20 88 12 78 12 62 Z"
    P(g, d, "mango", bbox=(12, 30, 118, 102), gloss=True, crown=0.7)
    soft(g, ell(30, 52, 20, 16), "#9CD83A", 0.6, 9, clip=d)
    soft(g, ell(106, 76, 24, 26), "#E8402E", 0.6, 11, clip=d)
    I(g, "M 36 84 C 48 90 60 94 74 94", "#FFFFFF", w=2.6, op=0.45)
    g.xf = None
    sx, sy = apply(rot, 15, 56)
    I(g, Shape().fill(ell(sx, sy, 5.4, 3)).tf(R(-30, sx, sy)), "#854434", op=0.85)
    stalk(g, f"M {f(sx)} {f(sy)} C {f(sx)} {f(sy - 8)} {f(sx + 4)} {f(sy - 14)} {f(sx + 12)} {f(sy - 16)}", 4.6)
    leaf2(g, sx + 10, sy - 15, sx + 44, sy - 22, 8)
    spec(g, 46, 44, 6, 3.2, -52, 0.95)


APPLE = ("M 64 36 C 52 26 22 28 16 62 C 12 92 36 120 54 117.5 C 60 116.5 62 115.5 64 115.5 C 66 115.5 68 116.5 74 117.5 C 92 120 116 92 112 62 C 106 28 76 26 64 36 Z")


def apple(g, ramp, shine=True, leaf="leaf", flecks=False):
    P(g, APPLE, ramp, bbox=(12, 26, 116, 120), gloss=True, crown=0.7)
    # stem cavity: soft darker cup the stem rises out of
    soft(g, ell(64, 38, 15, 5.5), RAMPS[ramp]["deep"], op=0.4, blur=2.4, clip=APPLE)
    I(g, "M 64 39 C 62 28 64 18 70 12", "#6E3A26", w=5.6)
    leaf2(g, 66, 24, 100, 13, 10, ramp=leaf)
    if flecks:
        fl = Shape()
        for i in range(3, 30):
            k, a = math.sqrt(i / 30) * 0.8, i * 137.5
            fl.disc(64 + 46 * k * math.cos(math.radians(a)), 76 + 38 * k * math.sin(math.radians(a)), 0.95)
        I(g, fl, "#F4FFC8", op=0.55)
    if shine:
        I(g, "M 28 58 C 30 48 36 42 44 40", "#FFFFFF", w=4, op=0.75)
        dot_spec(g, 28, 70, 2.2, 0.75)


@sym("1f34e", "red apple: a glossy red apple with a dipped top, a brown stem, a green leaf and a curved white highlight on the upper left")
def _(g):
    apple(g, "tomato")


@sym("1f34f", "green apple: a glossy lime-green apple with a dipped top, a brown stem, a leaf and a curved white highlight on the upper left")
def _(g):
    apple(g, "gapple", leaf="leafd2", flecks=True)


@sym("1f350", "pear: a green-yellow pear with a narrow top and a wide rounded base, a brown stem, a green leaf and a few small speckles")
def _(g):
    # smooth neck flowing into round shoulders, leaning 8 deg
    rot = R(8, 64, 72)
    g.xf = rot
    body = "M 62 22 C 74 21 80 30 81 42 C 82 58 108 64 108 90 C 108 110 88 121 64 121 C 40 121 20 110 20 90 C 20 64 44 58 46 44 C 47 32 51 23 62 22 Z"
    P(g, body, "pear", bbox=(20, 22, 108, 121), gloss=True, crown=0.6)
    soft(g, ell(96, 94, 14, 22), "#FFC23A", 0.42, 10, clip=body)
    lent = Shape()
    for i in range(4, 34):
        k, a = math.sqrt(i / 34) * 0.78, i * 137.5
        lent.disc(64 + 40 * k * math.cos(math.radians(a)), 92 + 26 * k * math.sin(math.radians(a)), 1.0)
    I(g, lent, "#8A6A2A", op=0.4)
    I(g, "M 32 84 C 32 76 36 70 42 68", "#FFFFFF", w=4, op=0.7)
    g.xf = None
    tx, ty = apply(rot, 63, 24)
    I(g, f"M {f(tx)} {f(ty)} C {f(tx - 2)} {f(ty - 8)} {f(tx)} {f(ty - 12)} {f(tx + 4)} {f(ty - 16)}", "#6E3A26", w=5)
    leaf2(g, tx + 2, ty - 8, tx + 32, ty - 18, 9, ramp="leafd")


@sym("1f351", "peach: a round pink-orange peach with a soft vertical cleft down the middle, a brown stem and one green leaf")
def _(g):
    P(g, "M 64 30 C 80 18 114 26 114 66 C 114 96 90 118 64 118 C 38 118 14 96 14 66 C 14 26 48 18 64 30 Z", "peach", bbox=(12, 18, 116, 118), gloss=True, crown=0.7)
    body = "M 64 30 C 80 18 114 26 114 66 C 114 96 90 118 64 118 C 38 118 14 96 14 66 C 14 26 48 18 64 30 Z"
    soft(g, "M 84 52 C 108 58 112 92 94 108 C 82 116 70 110 72 92 Z", "#FF4E6A", 0.45, 6, clip=body)
    # soft cleft: blurred crease shadow with a pale ridge just left of it
    soft(g, Shape().stroke("M 64 32 C 54 52 58 86 76 108", 5), "#C23A62", 0.45, 2.2, clip=body)
    soft(g, Shape().stroke("M 59 36 C 50 56 53 86 69 106", 2.6), "#FFFFFF", 0.35, 1.6, clip=body)
    I(g, "M 64 30 C 62 22 62 18 66 14", "#6E3A26", w=5)
    leaf2(g, 66, 26, 100, 12, 10, ramp="leafd")
    I(g, "M 28 60 C 30 48 36 40 46 36", "#FFFFFF", w=4, op=0.7)


@sym("1f352", "cherries: two glossy dark-red cherries joined by curved green stems at the top with a small green leaf, each with a white highlight")
def _(g):
    stalk(g, "M 40 74 C 42 52 58 32 82 18", 4.4, "green")
    stalk(g, "M 86 80 C 88 58 86 36 82 18", 4.4, "green")
    leaf2(g, 82, 20, 116, 12, 9, ramp="leafd")
    P(g, ell(82, 18, 4, 3.4), "brown", sh=False, flat=True, bbox=(78, 14, 86, 22))
    # back cherry left, front cherry right and a little lower (overlap = depth)
    for x, y in ((40, 92), (86, 98)):
        oval(g, x, y, 25.5, 23.5, "cherry", crown=0.6)
        soft(g, ell(x, y - 21, 6, 2.6), "#5A0C2E", 0.6, 1.2, clip=ell(x, y, 25.5, 23.5))
        I(g, f"M {x - 15} {y - 4} C {x - 15} {y - 12} {x - 11} {y - 16} {x - 5} {y - 18}", "#FFFFFF", w=3.6, op=0.85)


@sym("1f353", "strawberry: a plump softly rounded red strawberry dotted with small yellow seeds and a green leafy star-shaped crown with a tiny stem")
def _(g):
    # Soft plump berry contour with gentler cheeks and a rounded bottom nose (horizontal tangents at apex)
    body = "M 64 116 C 48 116 26 98 20 74 C 15 54 24 35 48 35 C 55 35 60 36 64 36 C 68 36 73 35 80 35 C 104 35 113 54 108 74 C 102 98 80 116 64 116 Z"
    P(g, body, "strawb", bbox=(18, 35, 110, 116), gloss=True, crown=0.7)
    # seeds in shaded dimples on a staggered lattice, slightly jittered so no row reads as ruled
    import random
    rnd = random.Random(353)
    dim, sd = Shape(), Shape()
    for j, y0 in enumerate(range(50, 112, 10)):
        t = (y0 - 35) / 81.0
        half = 45 * (1 - t ** 2.6) - 5
        for i in range(-4, 5):
            x, y = 64 + (i + (0.5 if j % 2 else 0)) * 12.5 + rnd.uniform(-1, 1), y0 + rnd.uniform(-1, 1)
            if abs(x - 64) > half or math.hypot(x - 64, y - 38) < 25:
                continue
            dim = dim + Shape().fill(ell(x, y + 0.8, 2.6, 3.2))
            sd = sd + Shape().fill(f"M {f(x)} {f(y - 2.6)} C {f(x + 1.9)} {f(y - 0.6)} {f(x + 1.6)} {f(y + 2.4)} {f(x)} {f(y + 2.4)} C {f(x - 1.6)} {f(y + 2.4)} {f(x - 1.9)} {f(y - 0.6)} {f(x)} {f(y - 2.6)} Z")
    I(g, dim, "#8F1245", op=0.32, clip=body)
    I(g, sd, "#FFE866", clip=body)
    # calyx: wide leaves lying over the shoulders, then a thin curved stem
    for i in range(7):
        g.xf = R(-90 + i * 360 / 7, 64, 38)
        P(g, leaf_d(64, 38, 64, 12, 7.5), "leaf" if i % 2 else "leafd", sh=False, bbox=(56, 12, 72, 38), gloss=False, flat=True)
        g.xf = None
    P(g, circ(64, 37, 6), "leafd", sh=False, flat=True)
    stalk(g, "M 64 37 C 64 30 66 24 70 18", 3.6, "leafd")
    I(g, "M 28 58 C 28 50 32 46 38 44", "#FFFFFF", w=3.4, op=0.7)


@sym("1fad0", "blueberries: a cluster of three round glossy blue blueberries with star-shaped crowns, a powdery lighter bloom and white highlights, with a small green leaf")
def _(g):
    leaf2(g, 56, 40, 96, 22, 9)
    for cx, cy, r in ((38, 82, 28), (86, 84, 26), (62, 50, 25)):
        ball(g, cx, cy, r, "berry", crown=0.7)
        soft(g, circ(cx - r * .2, cy - r * .3, r * .75), "#D4DCFF", 0.32, 4, clip=circ(cx, cy, r))
        # crown: soft five-point rim around a sunken centre (not a spiky star)
        kx, ky = cx + r * .12, cy - r * .12
        P(g, star_d(kx, ky, r * .24, 0.66, 5, 1.6, -90), "nori", sh=False, flat=True, gloss=False, op=0.85)
        I(g, Shape().disc(kx, ky, r * .1), "#150F2E", op=0.8)
        I(g, Shape().stroke(arc(kx, ky, r * .26, 200, 300), 1.2), "#C9D4FF", op=0.5)
        spec(g, cx - r * .45, cy - r * .45, r * .17, r * .1, -35, 0.9)


@sym("1f95d", "kiwi fruit: a halved kiwi showing a bright green flesh with a pale core, radiating lighter streaks and a ring of small plum seeds inside a fuzzy brown skin")
def _(g):
    ball(g, 64, 66, 52, "cocoshell", crown=0.5, gloss=False)
    P(g, circ(64, 66, 46), "kiwi", sh=False, bbox=(18, 20, 110, 112), gloss=False, crown=0.5)
    import random
    rnd = random.Random(95)
    # irregular pale streaks radiating from the core (varied length / angle)
    st = Shape()
    for i in range(30):
        a = math.radians(i * 12 + rnd.uniform(-4, 4))
        r0, r1 = 14 + rnd.uniform(0, 3), 32 + rnd.uniform(0, 10)
        st = st + Shape().stroke(f"M {f(64 + r0 * math.cos(a))} {f(66 + r0 * 1.1 * math.sin(a))} L {f(64 + r1 * math.cos(a))} {f(66 + r1 * math.sin(a))}", 1.5)
    I(g, st, "#E8FF9A", op=0.55)
    # small creamy core
    P(g, ell(64, 66, 11, 13), "kcore", sh=False, flat=False, gloss=False, bbox=(53, 53, 75, 79), crown=0.5)
    # dense double ring of radial teardrop seeds hugging the core
    sd = Shape()
    for i in range(34):
        a = i * 360 / 34 + rnd.uniform(-3, 3)
        rr_ = (17.5 if i % 2 else 22) + rnd.uniform(-1, 1)
        x, y = 64 + rr_ * math.cos(math.radians(a)), 66 + rr_ * 1.08 * math.sin(math.radians(a))
        sd = sd + Shape().fill(ell(x, y, 1.5, 2.7)).tf(R(a + 90, x, y))
    I(g, sd, "#2A1A2E")
    spec(g, 40, 40, 8, 3, -45, 0.35)


@sym("1f345", "tomato: a plump red tomato with a slightly flattened round shape, a green star-shaped calyx with a short curled stem and a white highlight")
def _(g):
    body = "M 64 34 C 78 22 120 30 116 74 C 112 106 90 118 64 118 C 38 118 16 106 12 74 C 8 30 50 22 64 34 Z"
    P(g, body, "tomato", bbox=(10, 24, 118, 118), gloss=True, crown=0.7)
    # soft lobe creases running down from the calyx
    for d in ("M 60 40 C 44 54 36 80 40 112", "M 68 40 C 84 54 92 80 88 112", "M 64 44 C 64 70 64 92 64 116"):
        soft(g, Shape().stroke(d, 4.5), "#8F1245", 0.22, 3, clip=body)
    for i in range(6):
        g.xf = R(-90 + i * 60 + 30, 64, 38)
        P(g, leaf_d(64, 38, 64, 12, 7), "leaf", sh=False, bbox=(56, 12, 72, 38), gloss=False, flat=True)
        g.xf = None
    P(g, circ(64, 38, 6), "leafd", sh=False, flat=True)
    stalk(g, "M 64 37 C 64 28 67 22 74 19", 4, "leafd")
    I(g, "M 26 64 C 26 52 32 44 42 40", "#FFFFFF", w=4.2, op=0.75)


@sym("1fad2", "olive: a green olive with a red pimento centre showing at the cut end, a glossy highlight and a short branch with a leaf")
def _(g):
    rot = R(-35, 62, 76)
    tx, ty = apply(rot, 101, 76)          # far (stem) tip of the olive
    stalk(g, f"M {f(tx - 3)} {f(ty + 2)} C {f(tx + 4)} {f(ty - 4)} {f(tx + 10)} {f(ty - 8)} {f(tx + 16)} {f(ty - 10)}", 4, "olivef")
    leaf2(g, tx + 14, ty - 9, tx + 34, ty - 30, 8, ramp="leafd")
    g.xf = rot
    P(g, ell(62, 76, 40, 30), "olivef", bbox=(22, 46, 102, 106), gloss=True, crown=0.7)
    # cut end: pale flesh ring with the pimento recessed inside it (all inside the silhouette)
    P(g, ell(31, 76, 8, 14.5), "olivecut", sh=False, flat=True, bbox=(23, 61, 39, 91))
    P(g, ell(32, 76, 5, 10), "tomato", sh=False, bbox=(27, 66, 37, 86), gloss=True, crown=0.5)
    I(g, Shape().fill(ell(31, 72, 2, 4)), "#FFB0B8", op=0.7)
    g.xf = None
    spec(g, 56, 62, 9, 3.2, -35, 0.9)


@sym("1f965", "coconut: a halved coconut with a hairy brown shell, a white rim of flesh and a hollow filled with glossy coconut water, with the shell behind showing three dark pores in a triangle")
def _(g):
    import random
    rnd = random.Random(965)

    def fibres(cx, cy, rx, ry, n, clip, ang=-60):
        fb = Shape()
        for _ in range(n):
            x, y = cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry)
            ln, a = rnd.uniform(4, 7), math.radians(ang + rnd.uniform(-12, 12))
            fb = fb + Shape().stroke(f"M {f(x)} {f(y)} l {f(ln * math.cos(a))} {f(ln * math.sin(a))}", 1.1)
        I(g, fb, "#3E1E28", op=0.4, clip=clip)
        fb2 = Shape()
        for _ in range(n // 2):
            x, y = cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry)
            ln, a = rnd.uniform(3, 6), math.radians(ang + rnd.uniform(-12, 12))
            fb2 = fb2 + Shape().stroke(f"M {f(x)} {f(y)} l {f(ln * math.cos(a))} {f(ln * math.sin(a))}", 0.9)
        I(g, fb2, "#D2A074", op=0.35, clip=clip)
    ball(g, 80, 50, 34, "cocoshell", crown=0.5, gloss=False)
    fibres(80, 50, 34, 34, 60, circ(80, 50, 34))
    dots(g, [(96, 30), (103, 36), (95, 39)], 2.4, "#2A1A2E", 0.85)  # small pore cluster off-centre: a big 2-over-1 triangle read as a face
    body = "M 10 66 C 10 104 36 122 64 122 C 92 122 118 104 118 66 Z"
    P(g, body, "cocoshell", bbox=(10, 54, 118, 122), gloss=True, crown=0.6)
    fibres(64, 96, 54, 28, 90, body)
    # cut face: thick white flesh rim, then the shaded cream hollow (darker toward the back wall)
    P(g, ell(64, 66, 54, 20), "pearl", sh=False, hem=False, bbox=(10, 46, 118, 86), crown=0.4)
    P(g, ell(64, 68, 44, 14), "milk", sh=False, bbox=(20, 54, 108, 82), crown=0.2, gloss=False)
    soft(g, ell(64, 60, 40, 7), "#B8AED6", 0.55, 2.5, clip=ell(64, 68, 44, 14))
    I(g, Shape().stroke(ell(64, 66, 53, 19.2), 1.6), "#E8D2B8", op=0.8)
    I(g, "M 30 74 C 44 80 66 82 86 78", "#FFFFFF", w=2.6, op=0.7)
