"""Water & air transport, hotel items (25)."""
import math
from objlib import *
from reg import sym
from travel.ground import panels, stripe


def sea(g, y=100, h=18, x=6, w=116):
    s = w / 4
    crest = f"M {f(x)} {f(y + 4)} " + " ".join(
        f"Q {f(x + i * s + s / 4)} {f(y - 2)} {f(x + i * s + s / 2)} {f(y + 4)} Q {f(x + i * s + s * 3 / 4)} {f(y + 9)} {f(x + (i + 1) * s)} {f(y + 4)}"
        for i in range(4))
    # a shallow bowl under the swell, so the water never reads as a tray
    d = (crest + f" C {f(x + w)} {f(y + h * 0.8)} {f(x + w * 0.8)} {f(y + h)} {f(x + w / 2)} {f(y + h)}"
         f" C {f(x + w * 0.2)} {f(y + h)} {f(x)} {f(y + h * 0.8)} {f(x)} {f(y + 4)} Z")
    P(g, d, "blue", sh=False, bbox=(x, y, x + w, y + h), crown=0.3)
    I(g, crest, "#E6FCFF", w=2.4, op=0.85, clip=d)
    for i in range(3):
        I(g, f"M {f(x + w * (0.22 + i * 0.22))} {f(y + h * 0.66)} q 7 -4 14 0", "#E6FCFF", w=2.2, op=0.6)


def spray(g, d, bbox):
    P(g, d, "glass", sh=False, bbox=bbox, crown=0.4)


@sym("1f6d9", "lighthouse: a tapering red-and-pearl striped tower on a violet rock base with a door and a small window, a glass lantern room, a red cap and golden light beams")
def _(g):
    glow(g, 64, 34, 50, "#FFE03D", 0.25)
    for sgn in (-1, 1):
        g.k += 1
        gid, blur = g.i(f"beam{g.k}"), g.blur(1.6)
        g.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="64" y1="34" x2="{64 + sgn * 58}" y2="34">'
                      f'<stop offset="0%" stop-color="#FFE03D" stop-opacity="0.9" /><stop offset="50%" stop-color="#FFE03D" stop-opacity="0.55" />'
                      f'<stop offset="100%" stop-color="#FFE03D" stop-opacity="0" /></linearGradient>')
        g.layer(f"beam{g.k}", f'<path d="{poly_d([(64, 34), (64 + sgn * 58, 20), (64 + sgn * 58, 48)])}" fill="url(#{gid})" filter="url(#{blur})" />')
    tw = "M 46 104 L 53 42 H 75 L 82 104 Z"
    P(g, tw, "pearl", hem=True, bbox=(46, 42, 82, 104))
    for y0, y1 in ((44, 58), (72, 86)):
        P(g, poly_d([(40, y0), (88, y0), (88, y1), (40, y1)]), "red", sh=False, clip=tw, flat=True)
    P(g, rr(61.2, 61.5, 5.6, 7.5, 2.8), "navy", sh=False, flat=True)
    P(g, "M 59.5 104 V 93.5 Q 59.5 89 64 89 Q 68.5 89 68.5 93.5 V 104 Z", "wood", sh=False)
    P(g, rr(46, 40, 36, 5, 2), "slate", sh=True)
    P(g, rr(52, 24, 24, 17, 3), "glass", sh=False, crown=0.6)
    I(g, "M 60 24 V 39.3 M 68 24 V 39.3", "#5C678F", w=1.4, op=0.7)
    P(g, rpoly([(48, 26), (80, 26), (64, 8)], 3), "red", gloss=True)
    P(g, "M 18 118 C 24 98 40 96 52 100 H 82 C 98 96 108 104 112 118 Z", "rock", bbox=(18, 96, 112, 118))


@sym("2693", "anchor: a slate-steel anchor with a ring at the top, a stock bar, a long shaft and curved arms flowing into two pointed flukes")
def _(g):
    iron = dict(highlight="#C9D4F2", core="#8391BC", falloff="#5C6896", deep="#3C4266", bounce="#9CA8FF")
    L(g, circle_d(64, 21, 9), 6, iron, sh=False, bbox=(52, 9, 76, 33))
    body = Shape().stroke("M 64 36 V 104", 11).stroke("M 43 47 H 85", 9).stroke("M 22 76 Q 26 108 64 108 Q 102 108 106 76", 11)
    body.fill("M 21 54 C 26 64 32 71 37 81 C 30 77 25 78 22 86 C 18 79 13 78 7 82 C 10 71 17 65 21 54 Z", 2)
    body.fill("M 107 54 C 111 65 118 71 121 82 C 115 78 110 79 106 86 C 103 78 98 77 91 81 C 96 71 102 64 107 54 Z", 2)
    P(g, body, iron, sh=True, bbox=(6, 32, 122, 114))


@sym("1f6df", "ring buoy: a red lifebuoy ring with four pearl quarters and short rope loops, floating on a blue wave")
def _(g):
    cx, cy, r0, r1 = 64, 58, 22, 48
    def sector(a0, a1):
        p0 = arc_pt(cx, cy, r1, a0)
        p2 = arc_pt(cx, cy, r0, a1)
        return (f"M {f(p0[0])} {f(p0[1])} " + arc(cx, cy, r1, a0, a1, move=False) +
                f" L {f(p2[0])} {f(p2[1])} " + arc(cx, cy, r0, a1, a0, move=False) + " Z")
    for a0, ramp in ((-45, "red"), (45, "pearl"), (135, "red"), (225, "pearl")):
        P(g, sector(a0, a0 + 90), ramp, sh=(ramp == "red"), hem=(ramp == "pearl"), bbox=(cx - r1, cy - r1, cx + r1, cy + r1), gloss=(ramp == "red"))
    # Warm sand grab-rope looping gracefully outside each quadrant and tucked under 4 seam straps
    for a in (0, 90, 180, 270):
        p0 = arc_pt(cx, cy, r1 + 1, a - 45)
        pm = arc_pt(cx, cy, r1 + 10, a)
        p1 = arc_pt(cx, cy, r1 + 1, a + 45)
        L(g, f"M {f(p0[0])} {f(p0[1])} Q {f(pm[0])} {f(pm[1])} {f(p1[0])} {f(p1[1])}", 3.6, "sand", sh=False, flat=True)
    for a in (45, 135, 225, 315):
        pa = arc_pt(cx, cy, r0 - 1, a)
        pb = arc_pt(cx, cy, r1 + 2, a)
        L(g, f"M {f(pa[0])} {f(pa[1])} L {f(pb[0])} {f(pb[1])}", 4.2, "storm", hem=True, sh=False, flat=True)
    sea(g, 97, 19, x=6, w=116)


@sym("26f5", "sailboat: a red hull with two pearl sails with cloth seams set on a wooden mast, a little yellow pennant and a blue sea")
def _(g):
    cloth = dict(highlight="#FFFFFF", core="#E8ECFA", falloff="#B7C2E8", deep="#7F8FC4", bounce="#9CA8FF")
    main, jib = "M 66 16 C 82 34 100 60 114 86 Q 90 91 66 88 Z", "M 62 30 Q 46 64 15 85 Q 38 91 62 88 Z"
    P(g, main, cloth, hem=True, sh=True, bbox=(65, 16, 114, 90))
    I(g, "M 60 42 Q 80 45 100 41 M 60 65 Q 84 69 112 63", cloth["deep"], w=1.3, op=0.5, clip=main)
    P(g, jib, cloth, hem=True, sh=True, bbox=(14, 30, 62, 90))
    I(g, "M 34 52 Q 52 57 66 55 M 24 69 Q 46 74 66 71.5", cloth["deep"], w=1.3, op=0.5, clip=jib)
    P(g, rr(60.5, 10, 6, 86, 2), "wood", sh=True, shadow=PAPER_SHADE)
    L(g, "M 19 88 H 110", 4, "wood", sh=False)
    P(g, rpoly([(65, 6), (82, 11), (65, 16)], 1.5), "yellow", sh=False, flat=True)
    P(g, "M 12 92 H 116 Q 110 111 92 111 H 36 Q 18 111 12 92 Z", "red", gloss=True)
    sea(g, 100, 20)


@sym("1f6f6", "canoe: a long low red canoe with pointed upturned ends on a strip of blue water, with a flat-bladed wooden paddle laid across it")
def _(g):
    hull = "M 6 65 C 20 77 40 81 64 81 C 88 81 108 77 122 65 C 115 87 100 102 80 103 H 48 C 28 102 13 87 6 65 Z"
    P(g, hull, "red", bbox=(5, 62, 123, 103), gloss=True)
    P(g, "M 12 68 C 28 78 44 83 64 83 C 84 83 100 78 116 68 C 100 71 84 72 64 72 C 44 72 28 71 12 68 Z", "plum", sh=False, flat=True)
    L(g, "M 7 65 C 22 80 42 83 64 83 C 86 83 106 80 121 65", 4.5, "wood", sh=False)
    I(g, "M 5 71 C 22 88 42 91.5 64 91.5 C 86 91.5 106 88 123 71", RAMPS["red"]["deep"], w=1.4, op=0.4, clip=hull)
    ang = math.degrees(math.atan2(-80, 76))
    g.xf = mm(T(26, 96), R(ang, 0, 0))
    L(g, "M 44 0 H 111", 6.5, "wood", sh=True)
    L(g, "M 111 -9 V 9", 7, "wood", sh=False)
    P(g, "M -1 0 C -1 -10 12 -11 28 -9 C 38 -7 42 -3 52 -3 V 3 C 42 3 38 7 28 9 C 12 11 -1 10 -1 0 Z", "cream", sh=True, bbox=(-1, -11, 52, 11))
    I(g, "M 9 0 H 46", "#C98A55", w=2.2)
    g.xf = None
    sea(g, 93, 24)


@sym("1f6a4", "speedboat: a red planing hull with a sharp raked bow lifted to the left, a low glass windscreen, an outboard motor and a spray wake thrown up from the blue sea")
def _(g):
    spray(g, "M 96 102 C 100 88 104 70 122 60 Q 117 68 119 73 Q 123 74 123 79 Q 117 80 119 86 Q 122 89 121 95 L 110 102 Z", (96, 60, 123, 102))
    for x, y, r_ in ((112, 50, 4), (120, 42, 3), (102, 56, 2.6)):
        P(g, circ(x, y, r_), "glass", sh=False)
    P(g, rr(98, 56, 16, 34, 6), "slate", sh=True)
    P(g, "M 52 62 L 68 40 Q 70 37 74 37 H 88 Q 92 37 91 41 L 86 64 Z", "steel", sh=True)
    P(g, "M 59 60 L 72 43 H 85 L 81 61 Z", "glass", sh=False, crown=0.8)
    hull = "M 5 42 C 38 52 68 58 102 60 Q 109 60.5 108 67 L 104 92 Q 103 100 94 100 H 56 C 34 94 16 72 5 42 Z"
    P(g, hull, "red", bbox=(5, 42, 109, 100), gloss=True, shadow=RAMPS["slate"]["deep"])
    P(g, "M 0 48 C 36 64 72 70 116 72 V 80 C 72 78 34 72 0 56 Z", "pearl", sh=False, clip=hull, flat=True)
    I(g, "M 0 65 C 34 81 72 87 116 89", RAMPS["red"]["deep"], w=1.4, op=0.4, clip=hull)
    sea(g, 90, 28)


@sym("1f6f3", "passenger ship: a big navy hull with two tiers of white decks, rows of glass windows, a red stripe and portholes, a red funnel and a blue sea")
def _(g):
    P(g, rr(46, 18, 22, 24, 4), "red", sh=True)
    P(g, rr(46, 24, 22, 5, 1), "pearl", sh=False)
    P(g, rr(24, 40, 78, 18, 4), "pearl", hem=True, sh=True)
    P(g, rr(14, 56, 100, 20, 4), "pearl", hem=True, sh=True)
    windows(g, grid(31.5, 45, 6, 1, 8, 7, 11, 0) + grid(21.5, 61, 8, 1, 8, 8, 11, 0))
    hull = "M 4 76 H 124 L 110 104 Q 106 110 98 110 H 30 Q 22 110 18 104 Z"
    P(g, hull, "navy", gloss=True, bbox=(4, 76, 124, 110))
    stripe(g, hull, 82, 4, "red", 14, 100)
    windows(g, [(x - 2, 90, 4, 4) for x in range(28, 101, 12)], r=2)
    sea(g, 100, 20)


@sym("26f4", "ferry: a wide red hull with portholes under an open car deck with a yellow, a teal and an orange car, one white passenger deck with glass windows, a blue funnel with a white stripe and a blue sea")
def _(g):
    P(g, rr(76, 16, 18, 24, 4), "blue", sh=True)
    P(g, rr(76, 22, 18, 5, 0.2), "pearl", sh=False)
    P(g, rr(26, 36, 80, 21, 4), "pearl", hem=True, sh=True)
    windows(g, grid(32, 42, 6, 1, 8, 9, 12.3, 0))
    P(g, rr(10, 54, 108, 30, 4), "pearl", hem=True, sh=True)
    I(g, rr(18, 60, 92, 24, 3), "#43283D")
    for x, ramp in ((22, "yellow"), (51, "teal"), (80, "orange")):
        P(g, Shape().fill(f"M {x + 5} 74 L {x + 8} 66.5 Q {x + 8.6} 65 {x + 10.5} 65 H {x + 16.5} Q {x + 18} 65 {x + 19} 66.5 L {x + 21.5} 74 Z").fill(rr(x, 71.5, 26, 14, 3.5)), ramp, sh=False)
        I(g, f"M {x + 8.4} 71.5 L {x + 10} 67.5 H {x + 16.4} L {x + 18.4} 71.5 Z", "#C8F3FF")
    P(g, "M 6 80 H 122 L 115 104 Q 112 110 105 110 H 23 Q 16 110 13 104 Z", "red", gloss=True, bbox=(6, 80, 122, 110), shadow=RAMPS["plum"]["deep"])
    windows(g, [(x - 2, 88, 4, 4) for x in range(22, 107, 14)], r=2)
    sea(g, 100, 20)


@sym("1f6e5", "motor boat: a sleek white yacht in left-facing side view with a teal band and three portholes, a pearl cabin with two glass windows, a small flag and a wake curling off the stern")
def _(g):
    hull = "M 6 64 H 90 Q 118 64 120 80 L 112 96 Q 108 104 100 104 H 34 Q 11 103 6 64 Z"
    P(g, hull, "pearl", hem=True, gloss=True, bbox=(6, 64, 120, 100))
    P(g, rr(0, 82, 128, 20, 0), "teal", sh=False, flat=True, clip=hull, bbox=(12, 82, 114, 96))
    windows(g, [(x - 2.4, 71, 4.8, 4.8) for x in (24, 36, 48)], r=2.4)
    P(g, rr(36, 40, 56, 26, 8), "pearl", hem=True, sh=True)
    P(g, Shape().fill(rr(42, 46, 18, 14, 4)).fill(rr(64, 46, 20, 14, 4)), "glass", sh=False)
    I(g, "M 98 64 V 34", "#5C678F", w=2.4)
    P(g, rpoly([(98, 34), (112, 38), (98, 43)], 1.5), "red", sh=False, flat=True)
    spray(g, "M 98 102 C 106 98 106 86 120 84 Q 115 89 117 93 Q 121 92 123 95 Q 118 97 121 102 Z", (98, 84, 123, 102))
    sea(g, 94, 24)


@sym("1f6a2", "a cargo vessel with a red hull, a pearl bridge and funnel at the stern and stacks of ribbed coloured containers on deck, on a blue sea")
def _(g):
    cols = ("orange", "blue", "green", "yellow", "purple", "red")
    for i in range(3):
        for j in range(2):
            x, y, ramp = 14 + i * 24, 57 - j * 14, cols[(i + j * 2) % 6]
            P(g, rr(x, y, 22, 15, 2), ramp, sh=True, flat=True, shadow=RAMPS[cols[i]]["deep"])
            I(g, " ".join(f"M {f(x + q)} {y} V {y + 15}" for q in (5.5, 11, 16.5)), RAMPS[ramp]["deep"], w=1.2, op=0.25, clip=rr(x, y, 22, 15, 2))
    P(g, rr(88, 38, 28, 34, 3), "pearl", hem=True, sh=True)
    P(g, rr(92, 24, 20, 16, 3), "pearl", hem=True, sh=True)
    P(g, rr(96, 14, 12, 12, 2), "red", sh=False)
    windows(g, [(95, 28, 14, 8), (92, 46, 8, 7), (104, 46, 8, 7)])
    hull = "M 4 70 H 122 L 108 100 Q 105 106 97 106 H 28 Q 20 106 16 100 Z"
    P(g, hull, "red", gloss=True, bbox=(4, 70, 122, 106))
    stripe(g, hull, 76, 5, "pearl", 10, 108)
    sea(g, 97, 23)


# ----------------------------------------------------------------- air
@sym("1fa82", "parachute: a canopy dome of five red and pearl panels over a tiny skydiver in a blue suit holding the white cords with raised arms")
def _(g):
    tips = [8 + i * 22.4 for i in range(6)]  # five panels; the seams end on the scallop tips, where the cords attach
    ends = [10.2, *tips[1:5], 117.8]
    for hx, tops in ((50, ends[:3]), (78, ends[3:])):
        for x in tops:
            I(g, f"M {f(x)} 60.4 L {hx} 86", "#6E7AA8", w=2.0, op=0.95)
    scallops = " ".join(f"Q {f(b - 11.2)} 54 {f(a)} 64" for a, b in zip(tips[-2::-1], tips[:0:-1]))
    dome = f"M 8 64 C 8 22 34 8 64 8 C 94 8 120 22 120 64 {scallops} Z"
    P(g, dome, "red", bbox=(8, 8, 120, 64), gloss=True)

    def meridian(x, y=64):
        k = (x - 64) / 56
        return f"{f(64 + 56 * k)} {y} C {f(64 + 56 * k)} 22 {f(64 + 30 * k)} 8 64 8"
    for x0, x1 in ((tips[1], tips[2]), (tips[4], tips[3])):
        k = (x1 - 64) / 56
        P(g, f"M {meridian(x0)} C {f(64 + 30 * k)} 8 {f(x1)} 22 {f(x1)} 64 Z", "pearl", sh=False, clip=dome, flat=True)
    for sg in (-1, 1):
        L(g, f"M {64 + sg * 3.4} 108 L {64 + sg * 5} 118", 5.6, "blue", sh=False)
        L(g, f"M {64 + sg * 5} 98 L {64 + sg * 14} 87", 5.2, "blue", sh=False)
        P(g, circ(64 + sg * 14, 86, 2.9), "skin", sh=False)
    P(g, rr(56.5, 94, 15, 17, 6), "blue", sh=True)
    I(g, "M 60 95.5 L 67 109 M 68 95.5 L 61 109", "#FFB326", w=2.0)
    P(g, circ(64, 88, 7), "skin", sh=True, shadow=RAMPS["blue"]["deep"])


@sym("1f4ba", "seat: a blue airline seat in side view facing left, with a reclined back, a pearl headrest pad, a thick lighter cushion, a steel armrest and two legs on a floor rail")
def _(g):
    P(g, rr(26, 112, 82, 7, 3.5), "steel", sh=True)
    for leg in (((46, 90), (59, 90), (54, 115), (41, 115)), ((80, 90), (93, 90), (98, 115), (85, 115))):
        P(g, rpoly(leg, 2), "steel", sh=False)
    back = "M 68 92 C 64 70 69 44 76 21 C 79 11 87 8 95 9 C 106 11 110 19 108 30 C 104 50 103 72 103 86 Q 103 100 90 100 H 78 Q 70 100 68 92 Z"
    P(g, Shape().fill(rr(67, 15, 17, 29, 8)).tf(R(15, 76, 29)), "pearl", sh=False, hem=True)
    P(g, back, "blue", sh=True, gloss=True, bbox=(66, 8, 109, 100), shadow=PAPER_SHADE)
    I(g, "M 60 49 Q 86 55 114 51 M 60 64 Q 86 70 114 66", "#2D32A6", w=1.6, op=0.35, clip=back)
    cushion = dict(highlight="#8FD0FF", core="#4FAAFF", falloff="#2F7BF2", deep="#2D32A6", bounce="#858FFF")
    P(g, rr(16, 74, 78, 24, 11), cushion, sh=True, bbox=(16, 74, 94, 98))
    P(g, rr(66, 60, 10, 26, 3), "navy", sh=True)
    P(g, rr(42, 53, 54, 11, 5.5), "steel", sh=True, shadow=RAMPS["navy"]["deep"])


@sym("1f681", "helicopter: a red helicopter in left-facing side view with a glass bubble canopy, a cabin door, a long tail boom, a spinning rotor on top and steel skids")
def _(g):
    L(g, "M 26 98 H 84 M 40 82 V 98 M 66 80 V 98", 5, "steel", sh=True)
    L(g, "M 12 22 H 116", 5, "steel", sh=False)
    I(g, "M 64 22 V 50", "#5C678F", w=4)
    P(g, "M 62 52 Q 94 56 116 54 L 118 66 Q 94 72 62 82 Z", "red", sh=False)
    P(g, ell(46, 66, 36, 24), "red", bbox=(10, 42, 82, 90), gloss=True, shadow=RAMPS["steel"]["deep"])
    P(g, rpoly([(110, 38), (122, 38), (120, 68), (112, 62)], 3), "red", sh=False)
    L(g, "M 116 36 V 68", 3.5, "steel", sh=False)
    P(g, Shape().fill(ell(30, 64, 18, 15)).tf(R(-8, 30, 64)), "glass", sh=False)
    I(g, rr(53, 53, 15, 28, 4) + " M 56.5 68 H 60", RAMPS["red"]["deep"], w=1.4, op=0.42)


@sym("1f69f", "suspension railway: a train car with a pearl upper half, glass windows and a purple lower half, hanging on two slate-blue arms from a slate-blue overhead beam")
def _(g):
    g.xf = T(0, 11)
    beam = dict(highlight="#8D9ACB", core="#66749F", falloff="#4C5785", deep="#363F68", bounce="#7A6CC0")
    P(g, rr(6, 8, 116, 13, 3), beam, sh=True)
    for x in (34, 94):
        P(g, rr(x - 4, 16, 8, 32, 2), beam, sh=False)
        P(g, circ(x, 14.5, 5), "steel", sh=False)
    body = rr(8, 44, 112, 52, 18)
    P(g, body, "pearl", hem=True, gloss=True, shadow=beam["deep"])
    panels(g, body, 49)
    stripe(g, body, 73, 30, "purple", 10, 108)
    panels(g, body, None, (36, 64, 92), 73.6, 96, RAMPS["purple"]["deep"], 0.45)
    P(g, sum((Shape().fill(rr(18.5 + i * 19, 52.5, 15, 16, 4)) for i in range(5)), Shape()), "glass", sh=False)
    g.xf = None


def cabin(g, ramp, x, y, w=40, h=30):
    P(g, rr(x - w / 2, y, w, h, 8), ramp, sh=True, gloss=True, shadow=RAMPS["rock"]["deep"])
    I(g, f"M {x} {y + 0.7} V {y + h - 0.7}", RAMPS[ramp]["deep"], w=1.4, op=0.45)
    P(g, Shape().fill(rr(x - w / 2 + 5, y + 6, (w - 14) / 2, h - 14, 3)).fill(rr(x + 2, y + 6, (w - 14) / 2, h - 14, 3)), "glass", sh=False)


def carriage(g, x, y, deg, w, wheels):
    """Dark wheel carriage riding on a cable that leans by `deg`."""
    g.xf = mm(T(x, y), R(deg, 0, 0))
    P(g, rr(-w / 2, -6, w, 10, 5), "slate", sh=True)
    for wx in wheels:
        P(g, circ(wx, -5, 5), "steel", sh=False)
    g.xf = None


@sym("1f6a0", "mountain cableway: a red gondola cabin with glass windows hanging from a wheel carriage on a steel cable that climbs diagonally past a tall violet mountain with a broad snow cap")
def _(g):
    mountain = rpoly([(4, 118), (38, 73), (54, 89), (88, 27), (124, 118)], [3, 6, 4, 5, 3])
    P(g, mountain, "rock", sh=True, bbox=(4, 30, 124, 118))
    P(g, rpoly([(70.7, 58.6), (88, 27), (102, 62.4), (97, 70), (88, 57), (79, 67)], [0.8, 5, 0.8, 0.8, 0.8, 0.8]), "pearl", hem="#8E9CD6", sh=False)
    I(g, "M 6 41 L 122 9", "#5C678F", w=4)
    L(g, "M 36 32.7 V 62", 6, "steel", sh=True)
    carriage(g, 36, 32.7, -15.4, 28, (-8.5, 8.5))
    cabin(g, "red", 36, 57, 46, 40)


@sym("1f6a1", "aerial tramway: a big blue cabin with wide glass windows, a sliding double door and a pearl stripe, hanging free from a dark four-wheel carriage on a steel cable")
def _(g):
    I(g, "M 7 30.8 L 121 17.2", "#5C678F", w=4)
    L(g, "M 64 26 V 52", 7, "steel", sh=True)
    carriage(g, 64, 24, -6.8, 56, (-20, -6.7, 6.7, 20))
    P(g, rr(42, 42, 44, 8, 4), "steel", sh=True)
    body = rr(14, 47, 100, 62, 15)
    P(g, body, "blue", sh=True, gloss=True)
    I(g, "M 51 110 V 52 H 77 V 110 M 64 52 V 110", RAMPS["blue"]["deep"], w=1.4, op=0.45, clip=body)
    P(g, Shape().fill(rr(22, 56, 24, 25, 4)).fill(rr(53.5, 56, 8, 25, 3)).fill(rr(66.5, 56, 8, 25, 3)).fill(rr(82, 56, 24, 25, 4)), "glass", sh=False)
    stripe(g, body, 90, 6, "pearl", 14, 100)


@sym("1f6f0", "satellite: a gold body with a steel dish and two blue solar-panel wings with white grid lines, tilted diagonally")
def _(g):
    g.xf = R(-35, 64, 64)
    for sgn in (-1, 1):
        x = 64 + sgn * 38
        P(g, rr(x - 22, 44, 44, 40, 3), "blue", sh=True, bbox=(x - 22, 44, x + 22, 84))
        I(g, f"M {x - 7} 44 V 84 M {x + 7} 44 V 84 M {x - 22} 57 H {x + 22} M {x - 22} 71 H {x + 22}", "#E6FCFF", w=1.4, op=0.8)
    P(g, rr(40, 62, 48, 5, 2), "steel", sh=False)
    P(g, rr(46, 48, 36, 32, 8), "gold", sh=True, gloss=True, shadow=RAMPS["blue"]["deep"])
    P(g, Shape().fill("M 50 79 Q 64 113 78 79 Z"), "steel", sh=True)
    L(g, "M 64 96 V 108", 4, "steel", sh=False)
    P(g, circ(64, 110, 4), "red", sh=False, flat=True)
    L(g, "M 64 48 V 30", 3.5, "steel", sh=False)
    P(g, circ(64, 28, 4), "red", sh=False, flat=True)
    g.xf = None


@sym("1f680", "rocket: a pearl rocket with a red nose cone and fins and a round glass porthole, blasting off diagonally up and to the right on a fiery flame")
def _(g):
    g.xf = mm(R(45, 64, 64), S(0.9, 0.9, 64, 64))
    glow(g, 64, 112, 40, "#FF832B", 0.4)
    P(g, "M 64 124 C 54 112 52 100 56 92 H 72 C 76 100 74 112 64 124 Z", "flame", sh=False, flat=True)
    P(g, "M 64 116 C 58 108 58 100 60 94 H 68 C 70 100 70 108 64 116 Z", "fire", sh=False, flat=True)
    P(g, "M 46 100 C 38 96 34 84 34 70 L 50 78 Z", "red", sh=True)
    P(g, "M 82 100 C 90 96 94 84 94 70 L 78 78 Z", "red", sh=True)
    P(g, rr(52, 94, 24, 11, 3), "steel", sh=False)
    hull = "M 64 4 C 86 20 86 60 82 100 H 46 C 42 60 42 20 64 4 Z"
    P(g, hull, "pearl", hem=True, gloss=True, bbox=(42, 4, 86, 100), shadow=RAMPS["red"]["deep"])
    P(g, "M 64 4 C 74 12 80 22 82 32 H 46 C 48 22 54 12 64 4 Z", "red", sh=False)
    P(g, circ(64, 54, 11), "steel", sh=False)
    P(g, circ(64, 54, 8), "glass", sh=False, crown=0.8)
    I(g, "M 30 74 H 98 M 30 90 H 98", "#8F9CCB", w=1.4, op=0.45, clip=hull)
    g.xf = None


@sym("1f6f8", "flying saucer: a steel disc with a glass dome, a ring of yellow rim lights and a soft lime-green tractor beam beaming down")
def _(g):
    soft(g, poly_d([(44, 70), (84, 70), (106, 118), (22, 118)]), "#B6EB3F", 0.55, 3)
    P(g, "M 38 54 C 38 22 90 22 90 54 Z", "glass", bbox=(38, 26, 90, 54), crown=0.7, sh=True)
    P(g, ell(64, 62, 58, 17), "steel", bbox=(6, 45, 122, 79), gloss=True)
    P(g, ell(64, 70, 36, 7), "slate", sh=False, flat=True)
    for x in (24, 40, 56, 72, 88, 104):  # on an arc around the hatch
        I(g, Shape().disc(x, 71 - 15 * math.sqrt(1 - ((x - 64) / 52) ** 2), 3.3), "#FFE03D")
    glow(g, 64, 62, 56, "#FFE03D", 0.12)


@sym("1f6ce", "a polished gold reception desk bell with a push button on top, standing on a dark round base with a wide steel foot, two ring marks beside it")
def _(g):
    # foot and base, each a short cylinder seen from slightly above, wider than the dome so it reads as a desk bell
    P(g, "M 8 100 C 8 92 32 88 64 88 C 96 88 120 92 120 100 L 120 106 C 120 114 96 120 64 120 C 32 120 8 114 8 106 Z", "slate", bbox=(8, 88, 120, 120), gloss=False, crown=0.6)
    P(g, ell(64, 100, 56, 12), "slate", sh=False, bbox=(8, 88, 120, 112), gloss=False, crown=0.9)
    P(g, "M 20 92 C 20 86 40 82 64 82 C 88 82 108 86 108 92 L 108 97 C 108 103 88 107 64 107 C 40 107 20 103 20 97 Z", "steel", bbox=(20, 82, 108, 107), gloss=False, crown=0.7, shadow=RAMPS["slate"]["deep"])
    P(g, rr(58, 26, 12, 16, 3), "steel", sh=False)
    P(g, rr(50, 17, 28, 11, 5.5), "gold", bbox=(50, 17, 78, 28), gloss=True)
    dome = "M 22 90 C 20 56 38 37 64 37 C 90 37 108 56 106 90 C 106 95 88 99 64 99 C 40 99 22 95 22 90 Z"
    P(g, dome, "gold", bbox=(22, 37, 106, 99), gloss=False, crown=0.9, shadow=RAMPS["steel"]["deep"])
    I(g, "M 23 87 C 32 93 48 95 64 95 C 80 95 96 93 105 87", "#A64E29", w=2.4, op=0.55, clip=dome)
    HL(g, "M 33 78 C 34 62 41 52 53 47", 6, 0.85)
    I(g, "M 16 50 C 18 42 22 35 28 30 M 112 50 C 110 42 106 35 100 30", "#FF9F1C", w=4.4)


@sym("1f9f3", "luggage: a brown suitcase with dark leather corner caps, a gold latch, two wooden-tan straps, a dark carry handle and small wheels")
def _(g):
    L(g, "M 46 40 V 26 Q 46 18 54 18 H 74 Q 82 18 82 26 V 40", 6, "slate", sh=True, flat=True)
    for x in (34, 94):
        P(g, circ(x, 113, 6.5), "slate", sh=False)
    case = rr(18, 36, 92, 74, 12)
    P(g, case, "brown", gloss=True, bbox=(18, 36, 110, 110))
    for x, y in ((18, 36), (110, 36), (18, 110), (110, 110)):
        I(g, circ(x, y, 15), RAMPS["brown"]["deep"], op=0.5, clip=case)
    for x in (36, 84):
        P(g, rr(x, 36, 8, 74, 2), "wood", sh=False, flat=True)
    P(g, rr(56, 58, 16, 12, 3), "gold", sh=True)
    I(g, Shape().disc(64, 64, 2), "#A64E29")
