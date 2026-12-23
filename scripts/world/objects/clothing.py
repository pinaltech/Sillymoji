"""Clothing, accessories and jewellery (47)."""
import math
from objlib import *
from reg import sym

RAMPS["olive"] = dict(highlight="#D7E88A", core="#8FB94A", falloff="#5A8A3A", deep="#2E5A3A", bounce="#5CEAD4")


def pair(d, r=0):
    s = Shape().fill(d, r)
    return s + Shape().fill(d, r).tf(S(-1, 1, 64, 0))


def lens_pair(g, ramp_frame="plum", glass="glass"):
    for cx in (36, 92):
        P(g, circ(cx, 66, 23), glass, sh=False, crown=0.6)
    for cx in (36, 92):
        L(g, circle_d(cx, 66, 23), 7, ramp_frame, sh=True, flat=True)
    L(g, "M 59 62 Q 64 54 69 62", 6, ramp_frame, sh=False, flat=True)
    L(g, "M 14 56 L 6 46 M 114 56 L 122 46", 6, ramp_frame, sh=False, flat=True)
    for cx in (36, 92):
        HL(g, arc(cx, 66, 15, 200, 250), 3.2, 0.8)


sym("1f453", "round glasses: two sky-glass lenses in dark plum round frames joined by a bridge, with short temple arms")(lambda g: lens_pair(g))


RAMPS["tomato_d"] = dict(highlight="#C9304E", core="#A3183F", falloff="#7E1038", deep="#560A2C", bounce="#C9486E")   # inside of a red garment


@sym("1f576", "sunglasses: two glossy dark indigo lenses with soft highlights in a plum frame joined by a bridge, with temple arms")
def _(g):
    lens = pair("M 10 52 H 56 V 70 Q 56 92 33 92 Q 10 92 10 70 Z", 5)
    P(g, lens, "navy", bbox=(8, 50, 120, 94), crown=0.8, gloss=True)
    dark_rim(g, lens, op=0.5)
    L(g, "M 56 60 Q 64 52 72 60", 6, "plum", sh=False, flat=True)
    P(g, rr(7, 46, 114, 10, 5), "plum", sh=True, flat=True)
    for x in (22, 86):
        HL(g, f"M {x} 66 Q {x + 2} 60 {x + 10} 58", 3.4, 0.7)


@sym("1f97d", "goggles: an orange frame with an upward nose-bridge cutout, a wide sky-glass lens window, a center bridge band and a blue elastic strap behind")
def _(g):
    P(g, rr(6, 52, 116, 22, 8), "blue", sh=False)
    frame = ("M 16 58 Q 16 38 36 38 H 92 Q 112 38 112 58 V 70 Q 112 90 92 90 "
             "H 80 Q 72 90 68 78 Q 64 72 60 78 Q 56 90 48 90 H 36 Q 16 90 16 70 Z")
    P(g, frame, "orange", bbox=(16, 38, 112, 90), gloss=True)
    lens = ("M 25 58 Q 25 46 37 46 H 91 Q 103 46 103 58 V 68 Q 103 81 91 81 "
            "H 81 Q 74 81 70 72 Q 64 64 58 72 Q 54 81 47 81 H 37 Q 25 81 25 68 Z")
    P(g, lens, "glass", sh=False, crown=0.7)
    I(g, "M 64 46 V 69", "#E8693F", w=4.2)
    HL(g, "M 34 56 Q 40 50 52 50", 3.4, 0.8)


@sym("1f97c", "lab coat: a white coat with lapels, two front pockets, buttons and a blue pen in the pocket")
def _(g):
    body = "M 46 12 L 64 40 L 82 12 L 112 28 L 120 98 L 100 102 L 94 54 L 94 120 H 34 L 34 54 L 28 102 L 8 98 L 16 28 Z"
    P(g, body, "pearl", hem=True, bbox=(8, 12, 120, 120), crown=0.6)
    P(g, "M 46 12 H 82 L 64 46 Z", "blue", sh=False, flat=True)
    I(g, "M 64 46 V 118", "#A7B2DB", w=2.4)
    I(g, "M 40 78 H 54 V 94 H 40 Z M 74 78 H 88 V 94 H 74 Z", "#92A0C4", w=2.2)
    for y in (68, 84, 100):
        I(g, Shape().disc(69, y, 2.6), "#5C678F")
    P(g, rr(79, 70, 4, 16, 2), "blue", sh=False, flat=True)
    for s in (-1, 1):
        x = lambda v: 64 + s * v
        lapel = [(x(19), 12), (x(0), 46), (x(9), 66), (x(24), 45), (x(17), 40), (x(28), 34), (x(27), 17)]
        P(g, rpoly(lapel, 2), "storm", hem=True, sh=True)

@sym("1f9ba", "safety vest: an open orange high-visibility vest with broad shoulders and cut-in armholes, a V neck showing the dark inside of the back, yellow-edged silver reflective bands round the waist and over both shoulders, and a front zip")
def _(g):
    P(g, "M 44 12 C 54 18 74 18 84 12 L 80 52 L 48 52 Z", "brick", sh=False, bbox=(44, 10, 84, 52), flat=True)
    I(g, "M 46 15 C 56 21 72 21 82 15 L 81 22 C 72 27 56 27 47 22 Z", "#54222D", op=0.55)
    for s in (-1, 1):
        x = lambda v: 64 + s * v
        half = (f"M {x(22)} 9 C {x(27)} 8 {x(33)} 10 {x(38)} 14 C {x(41)} 16 {x(41)} 19 {x(39)} 22 C {x(32)} 34 {x(33)} 50 {x(45)} 58 "
                f"C {x(47)} 60 {x(48)} 62 {x(48)} 65 L {x(46)} 114 C {x(46)} 118 {x(43)} 120 {x(39)} 120 L {x(1)} 120 L {x(1)} 54 C {x(8)} 44 {x(16)} 26 {x(22)} 9 Z")
        P(g, half, "orange", bbox=(16, 8, 112, 120), gloss=False, crown=0.8)
        for d, w in ((f"M {x(30)} 4 C {x(22)} 26 {x(20)} 44 {x(20)} 76", 11), (f"M {x(-2)} 78 H {x(52)}", 12), (f"M {x(-2)} 99 H {x(52)}", 12)):
            I(g, d, "#FFE03D", w=w + 4.4, clip=half)
        for d, w in ((f"M {x(30)} 4 C {x(22)} 26 {x(20)} 44 {x(20)} 76", 11), (f"M {x(-2)} 78 H {x(52)}", 12), (f"M {x(-2)} 99 H {x(52)}", 12)):
            P(g, Shape().stroke(d, w), "steel", sh=False, bbox=(16, 8, 112, 120), clip=half, crown=0.2)
        I(g, f"M {x(39)} 22 C {x(32)} 34 {x(33)} 50 {x(45)} 58", "#A8321E", w=3, op=0.5, clip=half)
    I(g, "M 64 55 V 120", "#8A2A2A", w=2.4, op=0.9)
    P(g, rr(61.2, 56, 5.6, 10, 2.4), "steel", sh=True)


@sym("1f454", "necktie: a blue-and-pearl striped tie with a knot, tucked inside a crisp white shirt collar")
def _(g):
    # Subtle recessed storm inner collar band behind the tie knot for crisp white-background contrast
    P(g, "M 22 24 Q 64 19 106 24 L 64 46 Z", "storm", hem=True, sh=False)
    P(g, "M 20 24 L 58 44 L 64 62 L 34 42 Z", "pearl", hem=True, sh=True)
    P(g, "M 108 24 L 70 44 L 64 62 L 94 42 Z", "pearl", hem=True, sh=True)
    blade = "M 54 52 L 74 52 L 86 108 L 64 122 L 42 108 Z"
    P(g, blade, "blue", bbox=(42, 52, 86, 122), gloss=True)
    for k in range(3):
        P(g, poly_d([(40, 66 + k * 16), (90, 62 + k * 16), (90, 68 + k * 16), (40, 72 + k * 16)]), "pearl", sh=False, clip=blade, flat=True)
    P(g, rpoly([(52, 38), (76, 38), (72, 58), (56, 58)], 4), "blue", sh=True)


@sym("1f455", "t-shirt: a teal short-sleeved shirt with a round collar band and shaded sleeves")
def _(g):
    body = "M 40 14 Q 64 30 88 14 L 120 34 L 108 62 L 94 54 V 114 H 34 V 54 L 20 62 L 8 34 Z"
    P(g, body, "teal", bbox=(8, 14, 120, 114), gloss=True)
    I(g, Shape().stroke("M 42 15 Q 64 32 86 15", 4), "#178CE0", op=0.8)
    I(g, "M 34 54 L 22 60 M 94 54 L 106 60", "#1D4BB8", w=2, op=0.4)


@sym("1f456", "jeans: blue denim trousers with a dark waistband, belt loops, a fly seam, curved pockets and two legs")
def _(g):
    P(g, "M 30 10 H 98 L 106 118 H 70 L 64 54 L 58 118 H 22 Z", "blue", bbox=(22, 10, 106, 118), gloss=True)
    P(g, rr(30, 10, 68, 13, 4), "navy", sh=False)
    I(g, "M 64 23 V 54", "#2D32A6", w=1.8, op=0.8)
    I(g, "M 38 28 Q 46 44 56 30 M 90 28 Q 82 44 72 30", "#FFE03D", w=1.8, op=0.8)
    for x in (40, 88):
        I(g, rr(x, 10.5, 3.4, 12, 1.2), "#14164F", op=0.8)
    I(g, "M 28 110 H 56 M 72 110 H 100", "#FFE03D", w=1.4, op=0.7)


@sym("1f9e3", "scarf: a red knitted scarf wound round the neck in a thick soft loop, crossed over at the front so that two striped ends hang down, each with a pearl fringe")
def _(g):
    def tail(x, y, w, h, rot):
        g.xf = R(rot, x + w / 2, y)
        n = 6
        for k in range(n):
            xx = x + 3 + k * (w - 6) / (n - 1)
            L(g, f"M {f(xx)} {y + h - 4} L {f(xx + (k % 2) * 1.2 - 0.6)} {y + h + 10}", 3.6, "pearl", hem=True, sh=False)
        d = f"M {x + 3} {y} C {x} {y + h * 0.4} {x - 1} {y + h * 0.7} {x} {y + h} L {x + w} {y + h} C {x + w + 1} {y + h * 0.7} {x + w} {y + h * 0.4} {x + w - 3} {y} Z"
        P(g, d, "red", bbox=(x, y, x + w, y + h), gloss=False, crown=0.5)
        for k in (0.56, 0.78):
            P(g, rr(x - 3, y + h * k, w + 6, 7, 0), "pearl", sh=False, clip=d, flat=True)
        for xx in (x + w * 0.27, x + w * 0.5, x + w * 0.73):
            I(g, f"M {f(xx)} {y + 6} V {y + h - 2}", "#8F1245", w=1.5, op=0.3, clip=d)
        g.xf = None
    # inside of the loop behind the neck, the far end, the front roll, then the near end coming over it
    P(g, "M 14 34 C 14 21 40 17 64 17 C 88 17 114 21 114 34 C 112 44 90 48 64 48 C 38 48 16 44 14 34 Z", "tomato_d", sh=False, bbox=(14, 8, 114, 48), gloss=False, crown=0.2)
    tail(61, 50, 29, 51, -15)
    roll = "M 9 32 C 6 54 30 70 64 70 C 98 70 122 54 119 32 C 118 24 110 24 106 30 C 100 40 84 44 64 44 C 44 44 28 40 22 30 C 18 24 10 24 9 32 Z"
    P(g, roll, "red", bbox=(8, 24, 120, 70), gloss=True, crown=0.8)
    for x0, x1, x2 in ((17, 14, 22), (32, 30, 37), (90, 93, 85), (107, 111, 101)):
        P(g, Shape().stroke(f"M {x0} 26 Q {x1} 48 {x2} 74", 7), "pearl", sh=False, clip=roll, flat=True)
    I(g, "M 14 44 C 24 56 44 60 64 60 C 84 60 104 56 114 44", "#8F1245", w=2, op=0.35, clip=roll)
    tail(42, 42, 31, 64, 9)
    knot = "M 38 46 C 38 38 48 36 60 37 C 72 38 80 44 78 56 C 77 68 68 73 56 72 C 44 71 38 58 38 46 Z"
    P(g, knot, "red", bbox=(38, 36, 80, 73), gloss=True, crown=0.8)
    for d in ("M 47 42 C 46 52 49 62 55 69", "M 58 40 C 58 50 61 60 66 67"):
        I(g, d, "#8F1245", w=1.8, op=0.35, clip=knot)


@sym("1f9e4", "gloves: a pair of blue knitted gloves with rounded fingers, thumbs and pearl ribbed cuffs, tilted toward each other")
def _(g):
    def glove(ramp, rim=False):
        bb = (18, 12, 92, 104)
        hand = Shape().fill(rr(36, 44, 54, 54, 14))
        for x, y in ((36, 21), (50, 13), (64, 14), (78, 24)):
            hand.fill(rr(x, y, 12, 40, 6))
        hand.stroke("M 47 82 C 38 78 32 68 26 56", 14)
        P(g, hand, ramp, gloss=True, bbox=bb)
        if rim:
            dark_rim(g, hand, op=0.5)
        P(g, rr(36, 90, 54, 22, 5), "pearl", hem=True, sh=True)
        for x in range(44, 90, 8):
            I(g, f"M {x} 93 V 109", "#A7B2DB", w=1.8)
    g.xf = mm(R(14, 64, 64), mm(T(17, -5), mm(S(0.84, 0.84, 64, 64), S(-1, 1, 64, 64))))
    glove("navy", rim=True)
    g.xf = mm(R(-12, 64, 64), mm(T(-14, 6), S(0.86, 0.86, 64, 64)))
    glove("blue")
    g.xf = None


def sock(g, ramp, ox=0, rot=0):
    g.xf = mm(R(rot, 64 + ox, 64), T(ox, 0))
    body = "M 30 14 H 62 V 70 C 76 74 100 84 100 102 C 100 112 92 116 84 116 H 46 C 34 116 30 106 30 96 Z"
    P(g, body, ramp, gloss=True, bbox=(30, 14, 100, 116))
    P(g, rr(28, 10, 36, 18, 5), "pearl", hem=True, sh=False)
    P(g, "M 70 106 C 72 98 92 98 98 106 V 110 C 98 114 94 116 88 116 H 76 C 70 116 70 110 70 106 Z", "pearl", sh=False, clip=body, flat=True)
    g.xf = None


@sym("1f9e6", "socks: a pair of socks, one red and one blue, with pearl cuffs and toe patches, overlapping and tilted")
def _(g):
    sock(g, "blue", -14, -8)
    sock(g, "red", 16, 8)


@sym("1f457", "dress: a pink sleeveless dress with thin straps, a fitted bodice, a red waist ribbon and a flared skirt")
def _(g):
    P(g, "M 44 8 H 52 L 64 30 L 76 8 H 84 L 88 44 L 120 116 H 8 L 40 44 Z", "pink", bbox=(8, 8, 120, 116), gloss=True)
    P(g, rr(40, 44, 48, 9, 3), "red", sh=False)
    I(g, "M 20 108 Q 64 100 108 108", "#9C1E63", w=2, op=0.4)
    for x in (30, 48, 64, 80, 98):
        I(g, f"M {64 + (x - 64) * 0.2} 56 L {x} 112", "#9C1E63", w=1.4, op=0.3)


@sym("1f458", "kimono: a red robe with wide long sleeves, a white crossed collar, a golden obi belt tied in a bow and a flowing hem")
def _(g):
    robe = rpoly([(50, 12), (78, 12), (116, 26), (121, 78), (94, 82), (89, 56), (95, 118), (33, 118), (39, 56), (34, 82), (7, 78), (12, 26)],
                 [2, 2, 9, 5, 5, 3, 4, 4, 3, 5, 5, 9])
    P(g, robe, "red", bbox=(7, 12, 121, 118), gloss=True)
    for a, b in (((4, 71), (35.5, 75)), ((124, 71), (92.5, 75))):
        P(g, poly_d([a, b, (b[0], b[1] + 14), (a[0], a[1] + 14)]), "pearl", sh=False, clip=robe, flat=True)
    I(g, "M 39 56 L 41 40 M 89 56 L 87 40", "#9A1240", w=2.2, op=0.45)
    P(g, poly_d([(50, 11), (78, 11), (64, 38)]), "brick", sh=False, clip=robe, flat=True)
    L(g, "M 49 11 L 64 37", 7, "pearl", hem=True, sh=False, clip=robe)
    L(g, "M 79 11 L 47 68", 7, "pearl", hem=True, sh=False, clip=robe)
    I(g, "M 54 84 L 50 117", "#9A1240", w=2.4, op=0.45)
    P(g, rr(36, 64, 56, 18, 4), "gold", sh=True)
    P(g, Shape().fill(rpoly([(64, 70), (80, 62), (80, 84), (64, 76)], 3)).fill(rpoly([(64, 70), (48, 62), (48, 84), (64, 76)], 3)), "yellow", sh=True)
    P(g, rr(59, 67, 10, 12, 4), "gold", sh=False)


@sym("1fa73", "shorts: teal shorts with a pearl waistband, a drawstring bow and two short legs")
def _(g):
    g.place = T(0, 9)
    P(g, "M 24 20 H 104 L 112 96 H 72 L 64 62 L 56 96 H 16 Z", "teal", bbox=(16, 20, 112, 96), gloss=True)
    P(g, rr(22, 14, 84, 14, 5), "pearl", hem=True, sh=False)
    I(g, "M 58 28 Q 54 44 50 52 M 70 28 Q 74 44 78 52", "#FFFFFF", w=2.4)
    I(g, Shape().disc(50, 54, 2.6) + Shape().disc(78, 54, 2.6), "#FFFFFF")


@sym("1f459", "bikini: a pink two-piece swimsuit with two soft triangle cups joined by a short centre band, a halter strap, and briefs with tie ends at the hips")
def _(g):
    I(g, "M 38 28 C 40 10 52 7 64 7 C 76 7 88 10 90 28", "#DE3885", w=4.6)
    P(g, rr(52, 52, 24, 8, 3), "rose", sh=False, flat=True)
    for s in (-1, 1):
        x = lambda v: 64 + s * v
        I(g, f"M {x(42)} 82 Q {x(52)} 80 {x(54)} 70 M {x(42)} 82 Q {x(52)} 86 {x(52)} 97", "#DE3885", w=4.4)
        cup = rpoly([(x(26), 21), (x(49), 63), (x(5), 63)], 9)
        P(g, cup, "pink", sh=True, bbox=(min(x(5), x(49)), 21, max(x(5), x(49)), 63))
        I(g, f"M {x(2)} 59.5 H {x(52)}", "#DE3885", w=6, clip=cup)
    briefs = "M 20 76 Q 64 88 108 76 Q 110 88 104 92 C 90 95 78 104 74 116 Q 64 123 54 116 C 50 104 38 95 24 92 Q 18 88 20 76 Z"
    P(g, briefs, "pink", sh=True, bbox=(20, 76, 108, 121))
    I(g, "M 18 78 Q 64 90 110 78", "#DE3885", w=6, clip=briefs)

@sym("1faad", "folding hand fan: an open pink paper fan with red rib lines and gold edge sticks fanning out from a single pivot")
def _(g):
    d = "M 64 108 L 6 50 A 80 80 0 0 1 122 50 Z"
    pts = arc(64, 108, 82, 225, 315)
    d = f"M 64 108 L {f(arc_pt(64,108,82,225)[0])} {f(arc_pt(64,108,82,225)[1])} " + arc(64, 108, 82, 225, 315, move=False) + " Z"
    P(g, d, "pink", bbox=(6, 26, 122, 108), gloss=True)
    for a in range(231, 315, 12):
        x, y = arc_pt(64, 108, 80, a)
        I(g, f"M 64 108 L {f(x)} {f(y)}", "#DE3885", w=1.6, op=0.6)
    I(g, Shape().stroke(arc(64, 108, 70, 226, 314), 3), "#FFCF38", op=0.9)
    for a in (225, 315):
        x, y = arc_pt(64, 108, 84, a)
        L(g, f"M 64 108 L {f(x)} {f(y)}", 6, "gold", sh=True)
    P(g, circ(64, 108, 6), "gold", sh=False)


@sym("1f45b", "purse: a red rounded pouch with a gold clasp frame and a small gold ball catch, with a visible gold chain strap")
def _(g):
    L(g, "M 34 42 C 34 10 94 10 94 42", 4.4, "gold", hem=True, sh=False, flat=False)
    P(g, "M 22 52 C 22 38 106 38 106 52 L 110 90 C 110 112 18 112 18 90 Z", "red", bbox=(18, 40, 110, 108), gloss=True)
    P(g, rr(28, 40, 72, 13, 6), "gold", sh=True)
    P(g, circ(64, 52, 6), "gold", sh=False)


@sym("1f45c", "handbag: a red trapezoid handbag with a rounded carry handle, a gold clasp")
def _(g):
    bag = rpoly([(18, 50), (110, 50), (118, 114), (10, 114)], [5, 5, 10, 10])
    L(g, "M 38 58 V 40 C 38 6 90 6 90 40 V 58", 7, "wood", sh=True)
    P(g, bag, "red", bbox=(10, 50, 118, 114), gloss=True)
    P(g, "M 14 50 H 114 V 66 H 14 Z", "red", sh=False, clip=bag)
    P(g, rr(54, 58, 20, 14, 4), "gold", sh=True)
    I(g, Shape().disc(64, 66, 2.2), "#A64E29")


@sym("1f45d", "clutch bag: a purple rectangular clutch with a folded flap, a gold clasp and a thin wrist strap")
def _(g):
    L(g, "M 104 54 C 122 50 124 92 104 88", 4.5, "gold", sh=False, flat=True)  # wrist strap loop clear of the bag edge
    P(g, rr(10, 40, 100, 62, 10), "purple", gloss=True)
    P(g, "M 10 50 Q 10 40 20 40 H 100 Q 110 40 110 50 V 62 Q 60 84 10 62 Z", "purple", sh=False, gloss=True, crown=0.8)
    I(g, "M 12 62 Q 60 86 108 62", "#401C8C", w=2, op=0.5)
    P(g, circ(60, 74, 6.5), "gold", sh=True)


@sym("1f6cd", "shopping bags: a pink and a blue paper shopping bag with rope handles and small pearl labels, overlapping")
def _(g):
    L(g, "M 72 34 C 72 12 100 12 100 34", 4, "sand", sh=False, flat=True)
    P(g, rr(58, 32, 54, 82, 5), "blue", gloss=True, bbox=(58, 32, 112, 114))
    P(g, rr(72, 52, 26, 18, 4), "pearl", sh=False, hem=True)
    L(g, "M 22 42 C 22 18 50 18 50 42", 4, "sand", sh=False, flat=True)
    P(g, rr(8, 40, 54, 76, 5), "pink", gloss=True, bbox=(8, 40, 62, 116))
    P(g, rr(18, 58, 26, 18, 4), "pearl", sh=False, hem=True)
    P(g, heart_d(31, 67, 5), "red", sh=False, flat=True)


@sym("1f392", "backpack: a teal rounded school backpack with a top handle, a zipped front pocket, side pockets and padded straps")
def _(g):
    L(g, "M 50 22 C 50 6 78 6 78 22", 6, "slate", sh=False, flat=True)
    P(g, rr(24, 18, 80, 98, 24), "teal", bbox=(24, 18, 104, 116), gloss=True)
    P(g, rr(34, 66, 60, 42, 12), "blue", sh=True)
    P(g, rr(40, 44, 48, 8, 4), "pearl", sh=False)
    I(g, "M 40 78 H 88", "#E6FCFF", w=2, op=0.8)
    P(g, rr(14, 70, 12, 32, 6), "blue", sh=True)
    P(g, rr(102, 70, 12, 32, 6), "blue", sh=True)
    I(g, Shape().disc(64, 78, 2.6), "#E6FCFF")


@sym("1fa74", "thong sandal: a blue flip-flop sole in footprint shape seen from above with an orange Y-strap")
def _(g):
    P(g, "M 64 6 C 90 6 100 26 98 52 C 96 72 102 90 94 108 C 88 120 70 122 60 118 C 46 112 36 92 36 66 C 34 38 40 6 64 6 Z", "blue", bbox=(34, 6, 102, 122), gloss=True)
    L(g, "M 66 40 L 46 84 M 66 40 L 90 82", 9, "orange", sh=True, flat=True)
    P(g, circ(66, 38, 6.5), "orange", sh=False)


def shoe_sole(g, d, ramp="plum"):
    P(g, d, ramp, sh=True, flat=True)


@sym("1f45f", "running shoe: a blue athletic shoe in left-facing side view with a thick pearl sole, a white swoosh stripe, laces and a pull tab")
def _(g):
    P(g, rr(97, 25, 10, 18, 4), "red", sh=True, flat=True)
    P(g, "M 10 88 C 10 74 26 70 38 66 L 58 57 Q 64 54 66 47 C 69 37 76 32 86 32 H 98 C 104 32 106 36 106 42 C 105 56 111 64 110 78 V 88 Z", "blue", bbox=(8, 32, 110, 90), gloss=True, crown=0.7)
    P(g, rr(6, 82, 108, 18, 8), "pearl", hem=True, sh=True)
    I(g, "M 30 78 Q 66 77 94 54", "#FFFFFF", w=5, op=0.95)
    for x, y in ((62, 59), (68.5, 51), (73, 42.5)):
        I(g, f"M {x} {y} L {x + 8} {y + 5}", "#E6FCFF", w=3)


@sym("1f97e", "hiking boot: a tall tan-brown leather boot in left-facing side view with a chunky dark lugged sole, red laces and a padded ankle collar")
def _(g):
    lugs = Shape()
    for x in range(10, 104, 16):
        lugs.fill(rr(x, 96, 11, 14, 2.5))
    sole = rr(4, 90, 109, 14, 6)
    P(g, lugs, "slate", sh=True, flat=True)
    P(g, "M 8 94 C 8 78 24 74 38 70 L 46 65 Q 54 60 54 50 V 16 H 104 C 102 36 103 52 107 64 C 110 73 110 84 109 94 Z", "wood", bbox=(8, 16, 110, 94), gloss=True)
    P(g, rr(50, 12, 58, 14, 6), "brown", sh=False)
    P(g, sole, "plum", sh=True, flat=True)
    dark_rim(g, sole, op=0.5, k=(2, 2.4))
    for y in (34, 46, 58):
        I(g, f"M 62 {y} H 88", "#FF4545", w=3.2)
        I(g, Shape().disc(62, y, 2.4) + Shape().disc(88, y, 2.4), "#FFE3C7")


@sym("1f462", "woman's boot: a tall brown leather boot in left-facing side view with a shaft that narrows to the ankle, a curved instep, an almond toe, a raised arch on a slim dark sole, a tall tapered heel and a buckled ankle strap")
def _(g):
    boot = ("M 54 12 C 56 34 62 48 61 62 C 60 78 46 86 30 92 C 17 97 9 102 9 109 C 9 113 12 114 17 114 H 40 "
            "C 56 114 62 101 78 97 C 87 95 95 97 101 99 C 106 88 97 78 97 64 C 97 46 105 32 106 12 Z")
    P(g, "M 77 92 L 103 94 C 102 104 99 111 99 116 Q 99 118 97 118 H 89 Q 87 118 87 116 C 87 107 83 101 77 98 Z", "plum", sh=True, flat=True)
    P(g, boot, "brown", bbox=(9, 12, 106, 114), gloss=True)
    sole = Shape().stroke("M 5 114 H 40 C 57 114 63 101 78 97.5 C 87 95.5 94 97 105 100", 10)
    P(g, sole, "plum", sh=False, flat=True, clip=boot)
    I(g, "M 92 24 C 90 40 85 50 85 62", "#54222D", w=2.2, op=0.45)
    P(g, "M 58 60 C 72 68 86 68 100 62 V 71 C 86 77 72 77 58 70 Z", "wood", sh=False, clip=boot)
    P(g, rr(69, 61, 13, 15, 3), "gold", sh=True)
    P(g, rr(73, 65, 5, 7, 1.5), "brown", sh=False, flat=True)
    P(g, rr(50, 7, 60, 12, 5), "wood", sh=True)


@sym("1faae", "hair pick: a red-orange afro comb with a sculpted curved handle above the teeth bar and five long parallel teeth")
def _(g):
    sh_ = Shape().fill("M 36 42 C 36 16 48 8 64 8 C 80 8 92 16 92 42 Z").fill(rr(14, 36, 100, 16, 8))
    for x in (24, 44, 64, 84, 104):
        sh_.fill(rr(x - 4.5, 46, 9, 72, 4.5))
    P(g, sh_, "orange", bbox=(14, 8, 114, 118), gloss=True)
    # Subtle grip contour lines on handle and stroked tooth ridge details
    I(g, "M 46 26 H 82 M 44 33 H 84", "#B82E42", w=2.0, op=0.4)
    for x in (24, 44, 64, 84, 104):
        I(g, f"M {x} 54 v 54", "#B82E42", w=1.6, op=0.45)


@sym("1f451", "crown: a glossy gold crown with five rounded points topped by pearls, a band set with a red ruby and two blue gems")
def _(g):
    P(g, "M 12 100 L 6 38 L 34 62 L 50 22 L 64 56 L 78 22 L 94 62 L 122 38 L 116 100 Z", "gold", bbox=(6, 22, 122, 100), gloss=True, crown=0.7)
    P(g, rr(10, 92, 108, 16, 6), "gold", sh=True)
    for x, y in ((6, 36), (50, 20), (78, 20), (122, 36), (64, 54)):
        P(g, circ(x, y, 6), "pearl", sh=False, hem=True)
    P(g, circ(64, 100, 8), "red", sh=False)
    for x in (32, 96):
        P(g, circ(x, 100, 6), "blue", sh=False)
    I(g, "M 12 92 H 116", "#E38D1E", w=1.6, op=0.6)


@sym("1f452", "woman's hat: a wide straw sun hat with a round crown, a broad woven brim and a red ribbon band tied in a bow")
def _(g):
    P(g, ell(64, 78, 56, 23), "sand", bbox=(8, 55, 120, 101), gloss=True)
    for dx, y, cy in ((48, 82, 94), (38, 87, 98), (26, 92, 100)):
        I(g, f"M {64 - dx} {y} Q 64 {cy} {64 + dx} {y}", "#A8702E", w=1.8, op=0.45)
    P(g, "M 30 76 C 30 30 98 30 98 76 Z", "sand", bbox=(30, 34, 98, 76), gloss=True)
    P(g, "M 30 66 C 50 74 80 74 98 66 V 76 C 80 84 50 84 30 76 Z", "red", sh=False, flat=True)
    P(g, Shape().fill(rpoly([(78, 75), (66, 96), (77, 98)], 3)).fill(rpoly([(82, 75), (94, 96), (83, 98)], 3)), "red", sh=True, flat=True)
    P(g, Shape().fill(rpoly([(80, 75), (60, 64), (61, 87)], 6)).fill(rpoly([(80, 75), (100, 64), (99, 87)], 6)), "red", sh=True, flat=True)
    P(g, circ(80, 75, 6), "red", sh=True)


@sym("1f3a9", "top hat: a tall plum-black hat with a wide flat brim and a red band")
def _(g):
    P(g, ell(64, 94, 58, 16), "plum", bbox=(6, 78, 122, 110), sh=True)
    P(g, rr(30, 12, 68, 84, 10), "plum", bbox=(30, 12, 98, 96), gloss=True, crown=0.8)
    P(g, rr(30, 70, 68, 14, 0), "red", sh=False, flat=True)


@sym("1f393", "graduation cap: a flat plum mortarboard diamond on a rounded cap base with a gold tassel hanging from the centre button")
def _(g):
    P(g, "M 30 50 V 88 C 30 100 98 100 98 88 V 50 Z", "plum", bbox=(30, 62, 98, 100), sh=True)
    I(g, "M 30 57 L 64 74 L 98 57 V 66 L 64 83 L 30 66 Z", "#26111F", op=0.7, clip="M 30 50 V 88 C 30 100 98 100 98 88 V 50 Z")
    P(g, rpoly([(64, 22), (122, 48), (64, 74), (6, 48)], 4), "slate", bbox=(6, 22, 122, 74), gloss=True)
    L(g, "M 64 48 L 108 54 V 90", 3, "gold", sh=False, flat=True)
    P(g, rr(103, 86, 10, 22, 4), "gold", sh=True)
    P(g, circ(64, 48, 4.5), "gold", sh=False)


@sym("1f9e2", "billed cap: a blue baseball cap in left-facing side view with panel seams, a top button, a darker visor to the left and a pearl logo patch")
def _(g):
    P(g, "M 26 84 C 22 40 52 22 82 30 C 104 36 110 62 108 84 Z", "blue", bbox=(22, 24, 110, 84), gloss=True, crown=0.7)
    I(g, "M 64 28 C 56 46 52 66 54 84 M 82 30 C 82 50 92 70 100 86", "#2D32A6", w=1.8, op=0.7)
    P(g, "M 4 80 C 14 70 40 74 108 84 V 92 C 60 98 14 96 6 90 Z", "navy", sh=True, bbox=(4, 70, 108, 98))
    P(g, circ(60, 30, 4.5), "blue", sh=False)
    P(g, circ(36, 68, 7), "pearl", sh=False, hem=True)

@sym("1fa96", "military helmet: an olive-green steel helmet with a rounded dome, a short rim, a camouflage net band with leaf tabs and an anchored chin strap")
def _(g):
    L(g, "M 26 88 C 30 116 98 116 102 88", 4.5, "wood", sh=False, flat=True)
    P(g, "M 12 82 C 10 36 40 14 66 14 C 94 14 118 36 116 82 Z", "olive", bbox=(10, 14, 118, 82), gloss=True, crown=0.7)
    P(g, rr(8, 78, 112, 14, 6), "olive", sh=True)
    P(g, rr(14, 56, 100, 8, 4), "wood", sh=False, flat=True)
    for x in (30, 52, 76, 98):
        I(g, rpoly([(x, 52), (x + 6, 62), (x - 6, 62)], 2), "#2E5A3A")


@sym("26d1", "rescue worker's helmet: a white hard hat with a raised centre ridge, a short visor, a red cross badge and an anchored chin strap")
def _(g):
    L(g, "M 26 90 C 30 116 98 116 102 90", 4.2, "red", sh=False, flat=True)
    P(g, "M 14 86 C 12 40 40 18 64 18 C 88 18 116 40 114 86 Z", "pearl", hem=True, bbox=(12, 18, 116, 86), gloss=True)
    P(g, rr(8, 80, 112, 14, 7), "pearl", hem=True, sh=True)
    P(g, rr(56, 12, 16, 70, 6), "pearl", hem=True, sh=False)
    P(g, cross_d_h(64, 52, 12, 4.5), "red", sh=False, gloss=True)


def cross_d_h(cx, cy, a, b):
    pts = [(cx - b, cy - a), (cx + b, cy - a), (cx + b, cy - b), (cx + a, cy - b), (cx + a, cy + b), (cx + b, cy + b),
           (cx + b, cy + a), (cx - b, cy + a), (cx - b, cy + b), (cx - a, cy + b), (cx - a, cy - b), (cx - b, cy - b)]
    return rpoly(pts, 2)


@sym("1f4ff", "prayer beads: a loop of round wooden beads with a larger guide bead and a red tassel hanging from the bottom")
def _(g):
    rp = RAMPS["wood"]
    gid = g.i("bead")
    g.defs.append(f'<radialGradient id="{gid}" cx="0.42" cy="0.36" r="0.7"><stop offset="0%" stop-color="{rp["core"]}" />'
                  f'<stop offset="55%" stop-color="{mix(rp["core"], rp["falloff"], .7)}" /><stop offset="100%" stop-color="{rp["deep"]}" /></radialGradient>')
    pts = [(64 + 40 * math.cos(math.radians(i * 360 / 22 - 90)), 50 + 36 * math.sin(math.radians(i * 360 / 22 - 90))) for i in range(22)]
    g.layer("beads", "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="7.4" fill="url(#{gid})" />' for x, y in pts))
    P(g, "M 56 94 H 72 C 74 104 78 112 82 119 Q 64 126 46 119 C 50 112 54 104 56 94 Z", "red", bbox=(46, 94, 82, 123), sh=True)
    I(g, "M 60 104 L 56 119 M 68 104 L 72 119", "#B02E6E", w=2.2, op=0.6)
    P(g, circ(64, 87, 10), "brown", sh=True)
    P(g, rr(55, 95, 18, 7, 3), "gold", sh=True)

@sym("1f484", "lipstick: a red lipstick bullet with a slanted tip rising from a gold case on a dark plum base, tilted")
def _(g):
    g.xf = R(18, 64, 64)
    P(g, "M 46 54 L 46 20 C 46 10 60 6 66 14 L 82 40 V 54 Z", "red", bbox=(46, 8, 82, 54), gloss=True)
    P(g, rr(44, 50, 40, 26, 3), "gold", sh=True)
    P(g, rr(40, 74, 48, 40, 5), "plum", sh=True, gloss=True)
    I(g, "M 44 90 H 84", "#FFCF38", w=2.4, op=0.8)
    g.xf = None


@sym("1f48d", "ring: a polished gold band seen from the front with a large faceted pearl-white diamond on top")
def _(g):
    L(g, circle_d(64, 82, 30), 11, "gold", bbox=(28, 46, 100, 118), sh=True)
    P(g, "M 38 36 L 50 18 H 78 L 90 36 L 64 62 Z", "glass", bbox=(38, 18, 90, 62), gloss=True, crown=0.8)
    I(g, "M 38 36 H 90 M 50 18 L 56 36 L 64 62 L 72 36 L 78 18", "#FFFFFF", w=1.6, op=0.9)
    P(g, rr(52, 58, 24, 8, 3), "gold", sh=False)


@sym("1f48e", "gem stone: a faceted blue diamond with a clean flat table, crisp brilliant-cut facets, diagonal glassy gleam and sparkles")
def _(g):
    gem = "M 38 22 H 90 L 120 54 L 64 112 L 8 54 Z"
    P(g, gem, "glass", hem=True, bbox=(8, 22, 120, 112), gloss=False, crown=0.55)
    # Crisp brilliant-cut facet planes (no center V-shape)
    I(g, poly_d([(38, 22), (48, 54), (8, 54)]), "#FFFFFF", op=0.40)
    I(g, poly_d([(38, 22), (90, 22), (80, 54), (48, 54)]), "#FFFFFF", op=0.16)
    I(g, poly_d([(90, 22), (120, 54), (80, 54)]), "#2EA6FF", op=0.22)
    I(g, poly_d([(48, 54), (80, 54), (64, 112)]), "#2B62F0", op=0.22)
    I(g, poly_d([(80, 54), (120, 54), (64, 112)]), "#2D32A6", op=0.34)
    # Diagonal specular gleam ribbon sweeping smoothly across the upper-left table
    I(g, poly_d([(45, 22), (61, 22), (45, 54), (33, 54)]), "#FFFFFF", op=0.34, clip=gem)
    I(g, poly_d([(66, 22), (72, 22), (56, 54), (50, 54)]), "#FFFFFF", op=0.22, clip=gem)
    # Clean girdle and outer crown-to-pavilion facet ribs
    I(g, "M 8 54 H 120 M 38 22 L 48 54 L 64 112 M 90 22 L 80 54 L 64 112", "#FFFFFF", w=1.8, op=0.82)
    P(g, spark_d(106, 22, 9, 1.2), "yellow", sh=False, flat=True)
    P(g, spark_d(25, 28, 5.2, 0.9), "yellow", sh=False, flat=True)


@sym("1f9e5", "coat: a brown long winter coat with wide lapels, two rows of gold buttons, a belt and deep pockets")
def _(g):
    body = rpoly([(40, 12), (64, 34), (88, 12), (112, 30), (120, 106), (98, 106), (94, 54), (94, 118), (34, 118), (34, 54), (30, 106), (8, 106), (16, 30)],
                 [2, 2, 2, 8, 4, 4, 2, 4, 4, 2, 4, 4, 8])
    P(g, body, "brown", bbox=(8, 12, 120, 118), gloss=True)
    P(g, poly_d([(40, 12), (64, 34), (50, 64), (38, 40)]), "wood", sh=False, clip=body)
    P(g, poly_d([(88, 12), (64, 34), (78, 64), (90, 40)]), "wood", sh=False, clip=body)
    P(g, rr(34, 76, 60, 9, 2), "wood", sh=False)
    for y in (46, 62, 96):
        I(g, Shape().disc(58, y, 2.6) + Shape().disc(70, y, 2.6), "#FFCF38")
    I(g, "M 38 100 L 50 97 M 78 97 L 90 100", "#54222D", w=2.4, op=0.7)
