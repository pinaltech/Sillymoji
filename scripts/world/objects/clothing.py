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


sym("1f453", "two sky-glass lenses in dark plum round frames joined by a bridge, with short temple arms")(lambda g: lens_pair(g))


RAMPS["tomato_d"] = dict(highlight="#C9304E", core="#A3183F", falloff="#7E1038", deep="#560A2C", bounce="#C9486E")   # inside of a red garment


@sym("1f576", "sunglasses: two glossy dark indigo lenses with soft highlights in a plum frame joined by a bridge")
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
    strap = rr(6, 52, 116, 22, 8)
    P(g, strap, "blue", sh=False)
    I(g, "M 4 59 H 124 M 4 67 H 124", "#1D4BB8", w=1.4, op=0.4, clip=strap)
    frame = ("M 16 58 Q 16 38 36 38 H 92 Q 112 38 112 58 V 70 Q 112 90 92 90 "
             "H 80 Q 72 90 68 78 Q 64 72 60 78 Q 56 90 48 90 H 36 Q 16 90 16 70 Z")
    P(g, frame, "orange", bbox=(16, 38, 112, 90), gloss=True)
    lens = ("M 25 58 Q 25 46 37 46 H 91 Q 103 46 103 58 V 68 Q 103 81 91 81 "
            "H 81 Q 74 81 70 72 Q 64 64 58 72 Q 54 81 47 81 H 37 Q 25 81 25 68 Z")
    I(g, lens, "#C13B2E", w=3, op=0.4)
    P(g, lens, "glass", sh=False, crown=0.7)
    I(g, "M 64 40 V 76", "#E8693F", w=4.2, clip=lens)
    HL(g, "M 34 56 Q 40 50 52 50", 3.4, 0.8)


@sym("1f97c", "lab coat: a white coat with lapels, two hemmed front pockets, stitched cuffs, buttons and a blue pen in the pocket")
def _(g):
    body = "M 46 12 L 64 40 L 82 12 L 112 28 L 120 98 L 100 102 L 94 54 L 94 120 H 34 L 34 54 L 28 102 L 8 98 L 16 28 Z"
    P(g, body, "pearl", hem=True, bbox=(8, 12, 120, 120), crown=0.6)
    P(g, "M 46 12 H 82 L 64 46 Z", "blue", sh=False, flat=True)
    I(g, "M 64 46 V 124", "#A7B2DB", w=2.4, clip=body)
    I(g, "M 4 90 L 32 95.6 M 124 90 L 96 95.6", "#A7B2DB", w=1.8, op=0.8, clip=body)
    # the pen ends under the pocket's top edge
    P(g, "M 79 78 V 69 Q 79 67 81 67 Q 83 67 83 69 V 78 Z", "blue", sh=False, flat=True)
    I(g, "M 40 82.6 H 54 M 74 82.6 H 88", "#A7B2DB", w=1.4)
    I(g, "M 40 78 H 54 V 94 H 40 Z M 74 78 H 88 V 94 H 74 Z", "#92A0C4", w=2.2)
    for y in (68, 84, 100):
        I(g, Shape().disc(69, y, 2.6), "#5C678F")
    for s in (-1, 1):
        x = lambda v: 64 + s * v
        lapel = [(x(19), 12), (x(0), 46), (x(9), 66), (x(24), 45), (x(17), 40), (x(28), 34), (x(27), 17)]
        P(g, rpoly(lapel, 2), "storm", hem=True, sh=True)

@sym("1f9ba", "safety vest: an open orange high-visibility vest with broad shoulders and cut-in armholes, a V neck showing the dark inside of the back, yellow-edged silver reflective bands round the waist and over both shoulders, and a front zip")
def _(g):
    # the back runs under both fronts, so no background shows between them
    back = "M 41.5 10.4 C 54 18.4 74 18.4 86.5 10.4 L 82 52 L 64 60 L 46 52 Z"
    P(g, back, "brick", sh=False, bbox=(44, 10, 84, 52), flat=True)
    I(g, "M 40 11 C 56 22 72 22 88 11 V 18 C 72 28 56 28 40 18 Z", "#54222D", op=0.55, clip=back)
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
    I(g, "M 64 55 V 126", "#8A2A2A", w=2.4, op=0.9, clip="M 0 0 H 128 V 120 H 0 Z")
    P(g, rr(61.2, 56, 5.6, 10, 2.4), "steel", sh=True)


@sym("1f454", "necktie: a blue-and-pearl striped tie with a knot, tucked inside a crisp white shirt collar")
def _(g):
    # Subtle recessed storm inner collar band behind the tie knot for crisp white-background contrast
    P(g, "M 20.5 24 Q 64 19 107.5 24 L 64 50 Z", "storm", hem=True, sh=False)
    P(g, "M 20 24 L 58 44 L 64 62 L 34 42 Z", "pearl", hem=True, sh=True)
    P(g, "M 108 24 L 70 44 L 64 62 L 94 42 Z", "pearl", hem=True, sh=True)
    blade = "M 54 52 L 74 52 L 86 108 L 64 122 L 42 108 Z"
    P(g, blade, "blue", bbox=(42, 52, 86, 122), gloss=True)
    for k in range(3):
        P(g, poly_d([(40, 66 + k * 16), (90, 62 + k * 16), (90, 68 + k * 16), (40, 72 + k * 16)]), "pearl", sh=False, clip=blade, flat=True)
    P(g, rpoly([(52, 38), (76, 38), (72, 58), (56, 58)], 4), "blue", sh=True)


@sym("1f455", "t-shirt: a teal short-sleeved shirt with a round collar band and stitched hems on the sleeves and the bottom")
def _(g):
    body = "M 40 14 Q 64 30 88 14 L 120 34 L 108 62 L 94 54 V 114 H 34 V 54 L 20 62 L 8 34 Z"
    P(g, body, "teal", bbox=(8, 14, 120, 114), gloss=True)
    I(g, Shape().stroke("M 42 15 Q 64 32 86 15", 5), "#178CE0", op=0.8, clip=body)
    I(g, "M 11 28.3 L 27 65.6 M 117 28.3 L 101 65.6 M 30 107.5 H 98", "#1D4BB8", w=1.8, op=0.35, clip=body)


@sym("1f456", "jeans: blue denim trousers with a dark waistband, belt loops, a button, a stitched fly, curved front pockets and stitched hems")
def _(g):
    legs = "M 30 10 H 98 L 106 118 H 70 L 64 54 L 58 118 H 22 Z"
    # spec 12.10: the blue cloth starts under the dark waistband
    P(g, "M 29.15 21.5 H 98.85 L 106 118 H 70 L 64 54 L 58 118 H 22 Z", "blue", bbox=(22, 10, 106, 118), gloss=True)
    I(g, "M 64 20 V 53", "#2D32A6", w=1.8, op=0.8)
    I(g, "M 45 20 C 45 33 38 39 24 40 M 83 20 C 83 33 90 39 104 40", "#FFE03D", w=1.8, op=0.8, clip=legs)
    I(g, "M 71 20 V 40 Q 71 47 64.9 48.5", "#FFE03D", w=1.4, op=0.7)
    P(g, "M 20 10 H 108 V 23 H 20 Z", "navy", sh=False, bbox=(30, 10, 98, 23), clip=legs)
    I(g, circ(64, 16.5, 2.6), "#FFCF38")
    for x in (40, 88):
        I(g, rr(x, 10.5, 3.4, 12, 1.2), "#14164F", op=0.8)
    I(g, "M 18 110 H 62 M 66 110 H 110", "#FFE03D", w=1.4, op=0.7, clip=legs)


@sym("1f9e3", "scarf: a thick red scarf wound into a soft neck loop, wrapped once at the front so that a long and a short striped end hang down, each with a pearl fringe")
def _(g):
    def tail(x, y, w, h, rot, bands):
        g.xf = R(rot, x + w / 2, y)
        for k in range(5):
            xx = x + 3 + k * (w - 6) / 4
            L(g, f"M {f(xx)} {y + h - 4} V {y + h + 9}", 4.2, "pearl", hem=True, sh=False)
        d = f"M {x + 2} {y} L {x} {y + h} H {x + w} L {x + w - 2} {y} Z"
        P(g, d, "red", bbox=(x, y, x + w, y + h))
        for b in bands:
            P(g, rr(x - 3, y + h - b, w + 6, 6.5, 0), "pearl", sh=False, clip=d, flat=True)
        g.xf = None
    P(g, ell(64, 30, 40, 14), "tomato_d", sh=False, flat=True)
    # the slit is cut out, so the inside of the loop shows through it
    loop = Shape().fill("M 10 36 C 10 18 36 11 64 11 C 92 11 118 18 118 36 C 118 56 94 65 64 65 C 34 65 10 56 10 36 Z M 30 28 C 40 37 88 37 98 28 C 92 20 36 20 30 28 Z", eo=True)
    P(g, loop, "red", bbox=(10, 11, 118, 65))
    I(g, "M 0 30 C 24 53 48 55 64 55 C 82 55 106 53 128 30", "#8F1245", w=2, op=0.35, clip="M 10 36 C 10 18 36 11 64 11 C 92 11 118 18 118 36 C 118 56 94 65 64 65 C 34 65 10 56 10 36 Z")
    tail(40, 49, 27, 47, -30, (10, 22))
    tail(34, 50, 31, 55, 7, (10, 22, 34))
    wrap = "M 32 42 Q 31 36 37 36 L 62 38 Q 68 38.5 68 44 L 66 66 Q 65.4 71 60 71 L 38 69 Q 33 68.6 32.8 64 Z"
    P(g, wrap, "red")
    I(g, "M 40 34 C 39 48 40 60 42 74 M 56 34 C 57 48 57 60 55 74", "#8F1245", w=1.8, op=0.35, clip=wrap)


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
    # spec 12.10: the coloured cloth ends 1.5px under the toe cap, so none of it rims the pearl
    def foot(t0, t1):
        return " L ".join(f"{f(x)} {f(y)}" for x, y in (bez((62, 70), (76, 74), (100, 84), (100, 102), t0 + (t1 - t0) * i / 24) for i in range(25)))

    (ax, ay), (bx, by) = (bez((62, 70), (76, 74), (100, 84), (100, 102), t) for t in (0.74, 0.77))
    cloth = body[:body.index("C 76")]
    cloth += "L " + foot(0, 0.77)
    cloth += f" Q {f(bx - 13)} {f(by + 8)} 77.5 116 H 46 C 34 116 30 106 30 96 Z"
    P(g, cloth, ramp, gloss=True, bbox=(30, 14, 100, 116))
    P(g, f"M {foot(0.74, 1)} C 100 112 92 116 84 116 H 76 Q {f(ax - 13)} {f(ay + 8)} {f(ax)} {f(ay)} Z", "pearl", hem=True, sh=False, bbox=(74, 90, 100, 116))
    I(g, "M 28 88 C 42 88 52 100 50 118", RAMPS[ramp]["deep"], w=2, op=0.35, clip=body)
    P(g, rr(28, 10, 36, 18, 5), "pearl", hem=True, sh=False)
    for x in (34, 40, 46, 52, 58):
        I(g, f"M {x} 13 V 25", "#A7B2DB", w=1.8)
    g.xf = None


@sym("1f9e6", "socks: a pair of socks, one red and one blue, with ribbed pearl cuffs, a heel seam and pearl toe caps, overlapping and tilted")
def _(g):
    sock(g, "blue", -14, -8)
    sock(g, "red", 16, 8)


@sym("1f457", "dress: a pink sleeveless dress with wide shoulder straps, a rounded V neck, a fitted bodice, a red belt round a narrow waist and a flared pleated skirt with a softly waved hem")
def _(g):
    dress = ("M 43 8 H 52 C 53 19 58 27 64 30 C 70 27 75 19 76 8 H 85 C 84 20 86 28 90.4 32.6 Q 92.6 35 90.8 38 C 88 44 85 47 84 52 C 92 74 106 94 118 109 Q 120 112 116 113.5 "
             "C 108 117 102 111 94 114 C 86 118 80 113 72 116 C 66 118 62 118 56 116 C 48 113 42 118 34 114 C 26 111 20 117 12 113.5 Q 8 112 10 109 C 22 94 36 74 44 52 C 43 47 40 44 37.2 38 Q 35.4 35 37.6 32.6 C 42 28 44 20 43 8 Z")
    P(g, dress, "pink", bbox=(8, 8, 120, 116), gloss=True)
    I(g, "M 52 56 C 48 78 42 98 34 114 M 60 56 C 60 78 58 98 56 116 M 68 56 C 68 78 71 98 72 116 M 76 56 C 80 78 87 98 94 114", "#9C1E63", w=1.8, op=0.35, clip=dress)
    P(g, "M 0 48 H 128 V 57.5 H 0 Z", "red", sh=False, clip=dress, bbox=(40, 48, 88, 58))


@sym("1f458", "kimono: a full-length red kimono with long square hanging sleeves, a white crossed collar, a broad gold obi with a pearl cord, an overlap edge down to the hem and two pale blossoms")
def _(g):
    robe = rpoly([(50, 10), (78, 10), (92, 15), (121, 23), (121, 84), (97, 88), (88, 47), (92, 120), (36, 120), (40, 47), (31, 88), (7, 84), (7, 23), (36, 15)],
                 [2, 2, 10, 5, 5, 5, 2, 3, 3, 2, 5, 5, 5, 10])
    P(g, robe, "red", bbox=(7, 10, 121, 120), sh=True)
    I(g, "M 40 60 L 42 8 M 88 60 L 86 8", "#9A1240", w=1.8, op=0.35, clip=robe)
    P(g, poly_d([(49, 8), (79, 8), (64, 34)]), "wine_d", sh=False, clip=robe, flat=True)
    L(g, "M 48 6 L 64 33", 7.5, "pearl", hem=True, sh=False, clip=robe)
    L(g, "M 80 6 L 45 64", 7.5, "pearl", hem=True, sh=False, clip=robe)
    I(g, "M 48 72 L 53 124", "#9A1240", w=2.4, op=0.5, clip=robe)
    waist = poly_d([(39.8, 50), (88.2, 50), (90.2, 90), (37.8, 90)])   # the body between the sleeves
    P(g, "M 0 56 H 128 V 78 H 0 Z", "gold", sh=False, shine=False, clip=waist, bbox=(36, 54, 92, 78))
    P(g, "M 0 64.5 H 128 V 69.5 H 0 Z", "pearl", sh=False, clip=waist, flat=True)
    for x, y, r_ in ((76, 100.5, 1.5), (20, 67, 1.3)):
        petals = Shape()
        for k in range(5):
            petals.disc(*arc_pt(x, y, 4.6 * r_, 72 * k - 90), 3.6 * r_)
        I(g, petals, "#FFE3EE")
        I(g, Shape().disc(x, y, 2.2 * r_), "#FFCF38")


@sym("1fa73", "shorts: teal shorts with a pearl waistband, two drawstring ends, curved pockets and two short hemmed legs")
def _(g):
    g.place = T(0, 9)
    legs = "M 24 20 H 104 L 112 96 H 72 L 64 62 L 56 96 H 16 Z"
    P(g, legs, "teal", bbox=(16, 20, 112, 96), gloss=True)
    I(g, "M 40 24 C 40 36 33 42 14 43 M 88 24 C 88 36 95 42 114 43 M 10 89.5 H 118", "#1D4BB8", w=1.8, op=0.35, clip=legs)
    P(g, rr(22, 14, 84, 14, 5), "pearl", hem=True, sh=False)
    I(g, "M 58 28 Q 54 44 50 52 M 70 28 Q 74 44 78 52", "#FFFFFF", w=2.4)
    I(g, Shape().disc(50, 54, 2.6) + Shape().disc(78, 54, 2.6), "#FFFFFF")


@sym("1f459", "bikini: a pink two-piece swimsuit with two soft triangle cups joined by a short centre band, a halter strap, and briefs with tie ends at the hips")
def _(g):
    I(g, "M 38 28 C 40 10 52 7 64 7 C 76 7 88 10 90 28", "#DE3885", w=4.6)
    P(g, rr(52, 52, 24, 8, 3), "pink", sh=False, bbox=(40, 40, 88, 62))
    for s in (-1, 1):
        x = lambda v: 64 + s * v
        I(g, f"M {x(42)} 82 Q {x(52)} 80 {x(54)} 70 M {x(42)} 82 Q {x(52)} 86 {x(52)} 97", "#DE3885", w=4.4)
        cup = rpoly([(x(26), 21), (x(49), 63), (x(5), 63)], 9)
        P(g, cup, "pink", sh=True, bbox=(min(x(5), x(49)), 21, max(x(5), x(49)), 63))
        I(g, f"M {x(2)} 59.5 H {x(52)}", "#DE3885", w=6, clip=cup)
    briefs = "M 20 76 Q 64 88 108 76 Q 110 88 104 92 C 90 95 78 104 74 116 Q 64 123 54 116 C 50 104 38 95 24 92 Q 18 88 20 76 Z"
    P(g, briefs, "pink", sh=True, bbox=(20, 76, 108, 121))
    I(g, "M 18 78 Q 64 90 110 78", "#DE3885", w=6, clip=briefs)

@sym("1faad", "folding hand fan: an open pink paper fan with evenly folded pleats, a gold line near the rim and gold edge sticks fanning out from a single pivot")
def _(g):
    d = f"M 64 108 L {f(arc_pt(64,108,82,225)[0])} {f(arc_pt(64,108,82,225)[1])} " + arc(64, 108, 82, 225, 315, move=False) + " Z"
    P(g, d, "pink", bbox=(6, 26, 122, 108), gloss=True)
    # eight even pleats, every second one turned away from the light
    fold = [arc_pt(64, 108, 90, 225 + k * 11.25) for k in range(9)]
    I(g, " ".join(f"M 64 108 L {f(fold[k][0])} {f(fold[k][1])} L {f(fold[k + 1][0])} {f(fold[k + 1][1])} Z" for k in range(1, 8, 2)), "#DE3885", op=0.22, clip=d)
    I(g, " ".join(f"M 64 108 L {f(x)} {f(y)}" for x, y in fold[1:-1]), "#DE3885", w=1.6, op=0.6, clip=d)
    I(g, Shape().stroke(arc(64, 108, 70, 226, 314), 3), "#FFCF38", op=0.9)
    for a in (225, 315):
        x, y = arc_pt(64, 108, 84, a)
        L(g, f"M 64 108 L {f(x)} {f(y)}", 6, "gold", sh=True)
    P(g, circ(64, 108, 6), "gold", sh=False)


@sym("1f45b", "purse: a red rounded pouch with a seamed base, a gold clasp frame with a small gold ball catch and a thin gold carry handle")
def _(g):
    L(g, "M 34 42 C 34 10 94 10 94 42", 4.4, "gold", hem=True, sh=False, flat=False)
    pouch = "M 22 52 C 22 38 106 38 106 52 L 110 90 C 110 112 18 112 18 90 Z"
    P(g, pouch, "red", bbox=(18, 40, 110, 108), gloss=True)
    I(g, "M 14 77 C 22 101 106 101 114 77", "#9A1240", w=1.8, op=0.4, clip=pouch)
    P(g, rr(28, 40, 72, 13, 6), "gold", sh=True)
    P(g, circ(64, 52, 6), "gold", sh=False)


@sym("1f45c", "handbag: a red trapezoid handbag with a rounded carry handle, a flap with a gold clasp and a seamed base")
def _(g):
    bag = rpoly([(18, 50), (110, 50), (118, 114), (10, 114)], [5, 5, 10, 10])
    L(g, "M 38 58 V 40 C 38 6 90 6 90 40 V 58", 7, "wood", sh=True)
    P(g, bag, "red", bbox=(10, 50, 118, 114), gloss=True)
    P(g, "M 14 50 H 114 V 66 H 14 Z", "red", sh=False, clip=bag)
    I(g, "M 6 66 H 122 M 4 103 H 124", "#9A1240", w=1.8, op=0.4, clip=bag)
    P(g, rr(54, 58, 20, 14, 4), "gold", sh=True)
    I(g, Shape().disc(64, 66, 2.2), "#A64E29")


@sym("1f45d", "clutch bag: a wide purple rectangular clutch without a strap, with a curved topstitched flap and a gold clasp")
def _(g):
    bag = rr(10, 31, 108, 66, 10)
    P(g, bag, "purple", gloss=True)
    P(g, "M 10 41 Q 10 31 20 31 H 108 Q 118 31 118 41 V 55 Q 64 81 10 55 Z", "purple", gloss=True, crown=0.8)
    I(g, "M 10 55 Q 64 81 118 55", "#401C8C", w=2, op=0.5, clip=bag)
    I(g, "M 10 49.5 Q 64 75.5 118 49.5", "#401C8C", w=1.4, op=0.28, clip=bag)
    P(g, circ(64, 68, 6.5), "gold", sh=True)


@sym("1f6cd", "shopping bags: a pink and a blue paper shopping bag with folded rims, rope handles and small pearl labels, overlapping")
def _(g):
    L(g, "M 72 34 C 72 12 100 12 100 34", 4, "sand", sh=False, flat=True)
    P(g, rr(58, 32, 54, 82, 5), "blue", gloss=True, bbox=(58, 32, 112, 114))
    I(g, "M 56 41 H 114", RAMPS["blue"]["deep"], w=1.6, op=0.32, clip=rr(58, 32, 54, 82, 5))
    P(g, rr(72, 52, 26, 18, 4), "pearl", sh=False, hem=True)
    L(g, "M 22 42 C 22 18 50 18 50 42", 4, "sand", sh=False, flat=True)
    P(g, rr(8, 40, 54, 76, 5), "pink", gloss=True, bbox=(8, 40, 62, 116))
    I(g, "M 6 49 H 64", RAMPS["pink"]["deep"], w=1.6, op=0.32, clip=rr(8, 40, 54, 76, 5))
    P(g, rr(18, 58, 26, 18, 4), "pearl", sh=False, hem=True)
    P(g, heart_d(31, 67, 5), "red", sh=False, flat=True)


@sym("1f392", "backpack: a teal rounded school backpack with a top handle, a piped front panel, a pearl reflector strip, a zipped front pocket and two hemmed side pockets")
def _(g):
    L(g, "M 50 22 C 50 6 78 6 78 22", 6, "slate", sh=False, flat=True)
    P(g, rr(24, 18, 80, 98, 24), "teal", bbox=(24, 18, 104, 116), gloss=True)
    I(g, rr(29.5, 23.5, 69, 87, 19), "#1D4BB8", w=1.6, op=0.35)
    pocket = rr(34, 66, 60, 42, 12)
    P(g, pocket, "blue", sh=True)
    P(g, rr(40, 44, 48, 8, 4), "pearl", sh=False)
    I(g, "M 30 78 H 98", "#E6FCFF", w=2, op=0.8, clip=pocket)
    P(g, rr(14, 70, 12, 32, 6), "blue", sh=True)
    P(g, rr(102, 70, 12, 32, 6), "blue", sh=True)
    for x in (14, 102):
        I(g, f"M {x - 2} 78 H {x + 14}", "#1D4BB8", w=1.6, op=0.4, clip=rr(x, 70, 12, 32, 6))
    I(g, Shape().disc(64, 78, 2.6), "#E6FCFF")


@sym("1fa74", "thong sandal: a blue flip-flop sole in footprint shape seen from above with a raised footbed rim and an orange V-strap set into both sides")
def _(g):
    sole = "M 64 6 C 90 6 100 26 98 52 C 96 72 102 90 94 108 C 88 120 70 122 60 118 C 46 112 36 92 36 66 C 34 38 40 6 64 6 Z"
    P(g, sole, "blue", bbox=(34, 6, 102, 122), gloss=True)
    g.layer("rim", Shape().stroke(sole, 1.8).tf(S(0.88, 0.92, 67, 64)).render("#1D4BB8", extra=' opacity="0.35"'))
    strap = Shape().stroke("M 34 90 Q 50 70 66 40 Q 82 68 102 86", 9)
    soft(g, strap.tf(T(1, 1.8)), "#A8321E", 0.24, 1.6, clip=sole)
    P(g, strap, "orange", sh=False, flat=True, clip=sole)
    P(g, circ(66, 38, 6.5), "orange", sh=False)


def shoe_sole(g, d, ramp="plum"):
    P(g, d, ramp, sh=True, flat=True)


@sym("1f45f", "running shoe: a blue athletic shoe in left-facing side view with a low collar round a dark opening, a pale tongue, three laces, a white swoosh stripe and a shaped pearl sole that curls up at the toe over a red outsole")
def _(g):
    P(g, "M 60 46 C 61 35 65 30 72 29 Q 78 29 79 34 L 83 50 L 66 58 Z", "glass", sh=False, shine=False)
    P(g, "M 72 41 C 84 37 98 34 108 31 L 112 50 L 80 60 Z", "navy", sh=False, flat=True)
    upper = "M 9 86 C 7 74 20 69 33 65 C 46 61 54 52 62 42 L 73 40 C 78 52 92 54 101 40 C 103 35 105 31 109 31 C 115 32 114 40 113 46 C 112 59 116 67 115 83 L 110 90 H 14 Z"
    P(g, upper, "blue", bbox=(8, 30, 116, 90), sh=True)
    I(g, "M 72 39 C 78 52 92 54 101 39", "#2D32A6", w=6, op=0.45, clip=upper)   # padded collar
    I(g, "M 35 81 Q 72 81 97 60", "#FFFFFF", w=5.5, op=0.95)
    for x, y in ((49.5, 58.5), (56, 51.5), (62, 44)):
        I(g, f"M {x} {y} L {x + 9} {y + 7}", "#E6FCFF", w=3.4)
    sole = "M 6 84 Q 6 80.5 10 81 C 28 85 46 86 62 84 C 80 82 98 79 113 78 Q 118 78 118.4 83 L 119 91 Q 119 100 110 100 H 34 C 18 100 7 95 6 84 Z"
    P(g, sole, "pearl", hem=True, sh=True, shadow=RAMPS["blue"]["deep"])
    P(g, "M 0 84 C 10 94 20 95.6 34 95.6 H 128 V 106 H 0 Z", "red", sh=False, flat=True, clip=sole)


@sym("1f97e", "hiking boot: a tall tan-brown leather boot in left-facing side view with a chunky dark lugged sole, a toe cap seam, a heel seam, red laces and a padded ankle collar")
def _(g):
    lugs = Shape()
    for x in range(10, 104, 16):
        lugs.fill(rr(x, 96, 11, 14, 2.5))
    sole = rr(4, 90, 109, 14, 6)
    P(g, lugs, "slate", sh=True, flat=True)
    upper = "M 8 94 C 8 78 24 74.5 37 70.3 C 47 67 54 61 54 50 V 16 H 104 C 102 36 103 52 107 64 C 110 73 110 84 109 94 Z"
    P(g, upper, "wood", bbox=(8, 16, 110, 94), gloss=True)
    I(g, "M 37 66 C 28 74 26 84 28 96 M 112 66 C 97 69 91 80 92 96", RAMPS["wood"]["deep"], w=2, op=0.45, clip=upper)
    P(g, rr(50, 12, 58, 14, 6), "brown", sh=False)
    P(g, sole, "plum", sh=True, flat=True)
    dark_rim(g, sole, op=0.5, k=(2, 2.4))
    for y in (34, 46, 58):
        I(g, f"M 62 {y} H 88", "#FF4545", w=3.2)
        I(g, Shape().disc(62, y, 2.4) + Shape().disc(88, y, 2.4), "#FFE3C7")


@sym("1f462", "a tall brown leather boot in left-facing side view with a shaft that narrows to the ankle, a curved instep, an almond toe, a raised arch on a slim dark sole, a tall tapered heel and a buckled ankle strap")
def _(g):
    boot = ("M 54 12 C 56 34 62 48 61 62 C 60 78 46 86 30 92 C 17 97 9 102 9 109 C 9 113 12 114 17 114 H 40 "
            "C 56 114 62 101 78 97 C 87 95 95 97 101 99 C 106 88 97 78 97 64 C 97 46 105 32 106 12 Z")
    P(g, "M 77 92 L 103 94 C 102 104 99 111 99 116 Q 99 118 97 118 H 89 Q 87 118 87 116 C 87 107 83 101 77 98 Z", "plum", sh=True, flat=True)
    # spec 12.10: the leather ends 1.5px under the sole
    P(g, "M 54 12 C 56 34 62 48 61 62 C 60 78 46 86 30 92 C 17 97 9 102 9 109 L 9.2 110.5 H 40 C 55 110.5 60.5 97.6 77.2 93.6 C 86.5 91.4 95 93.4 102.1 95.72 C 104.29 85.96 97 76.6 97 64 C 97 46 105 32 106 12 Z", "brown", bbox=(9, 12, 106, 114), gloss=True)
    sole = Shape().stroke("M 5 114 H 40 C 57 114 63 101 78 97.5 C 87 95.5 94 97 105 100", 10)
    P(g, sole, "plum", sh=False, flat=True, clip=boot)
    I(g, "M 93 14 C 92 36 85 48 85 66", "#54222D", w=2.2, op=0.45)
    P(g, "M 58 60 C 72 68 86 68 100 62 V 71 C 86 77 72 77 58 70 Z", "wood", sh=False, clip=boot)
    P(g, rr(69, 61, 13, 15, 3), "gold", sh=True)
    P(g, rr(73, 65, 5, 7, 1.5), "brown", sh=False, flat=True)
    P(g, rr(50, 7, 60, 12, 5), "wood", sh=True)


@sym("1faae", "hair pick: a tilted red-orange afro pick with a waisted handle pierced by a round hole and five long tapered teeth")
def _(g):
    g.place = mm(T(4, -1.2), S(0.88, 0.88, 64, 64))
    g.xf = R(25, 64, 64)
    pick = Shape().fill("M 52 2 H 76 Q 85 2 85 11 C 85 24 80 32 80 40 C 80 50 97 47 97 60 V 70 H 31 V 60 C 31 47 48 50 48 40 C 48 32 43 24 43 11 Q 43 2 52 2 Z " + circle_d(64, 20, 8.5), eo=True)
    for k in range(5):
        x = 31 + k * 58.4 / 4
        pick.fill(f"M {f(x)} 66 H {f(x + 7.6)} L {f(x + 6.6)} 112 Q {f(x + 3.8)} 132 {f(x + 1)} 112 Z")
    P(g, pick, "orange", bbox=(31, 2, 97, 122), sh=True)
    g.xf = None


@sym("1f451", "crown: a glossy gold crown with four points topped by pearls, a fifth pearl in the middle notch, a band set with a red ruby and two blue gems")
def _(g):
    P(g, "M 12 100 L 6 38 L 34 62 L 50 22 L 64 56 L 78 22 L 94 62 L 122 38 L 116 100 Z", "gold", bbox=(6, 22, 122, 100), gloss=True, crown=0.7)
    P(g, rr(10, 92, 108, 16, 6), "gold", sh=True)
    for x, y in ((6, 36), (50, 20), (78, 20), (122, 36), (64, 54)):
        P(g, circ(x, y, 6), "pearl", sh=False, hem=True)
    P(g, circ(64, 100, 8), "red", sh=False)
    for x in (32, 96):
        P(g, circ(x, 100, 6), "blue", sh=False)
    I(g, "M 12 92 H 116", "#E38D1E", w=1.6, op=0.6)


@sym("1f452", "a straw sun hat with a tall round crown and a broad brim, both sewn in curved rows, and an even red ribbon band tied in a small bow at the right")
def _(g):
    P(g, ell(64, 80, 56, 22), "sand", bbox=(8, 58, 120, 102), gloss=True)
    I(g, ell(64, 80, 48, 17.6) + " " + ell(64, 80, 40, 13.2), "#A8702E", w=1.6, op=0.38)
    crown = "M 32 78 C 32 62 34 48 40 38 C 46 28 82 28 88 38 C 94 48 96 62 96 78 C 80 86 48 86 32 78 Z"
    P(g, crown, "sand", bbox=(30, 28, 98, 84), gloss=True)
    I(g, "M 24 52 Q 64 64 104 52 M 24 42 Q 64 50 104 42", "#A8702E", w=1.6, op=0.38, clip=crown)
    P(g, "M 20 62 C 44 71 84 71 108 62 V 80 C 84 90 44 90 20 80 Z", "red", sh=False, clip=crown, flat=True)
    P(g, Shape().fill(rpoly([(85, 74), (77, 90), (85, 92)], 2.5)).fill(rpoly([(86, 74), (89, 92), (96, 89)], 2.5)), "red", sh=True, shadow=RAMPS["sand"]["deep"], flat=True)
    P(g, Shape().fill(rpoly([(86, 74), (73, 66), (73, 82)], 4)).fill(rpoly([(86, 74), (99, 66), (99, 82)], 4)), "red", sh=True, flat=True)
    P(g, circ(86, 74, 4.4), "red", sh=True)


@sym("1f3a9", "top hat: a tall plum-black hat with a wide flat brim and a red band curving round the crown")
def _(g):
    P(g, ell(64, 94, 58, 16), "plum", bbox=(6, 78, 122, 110), sh=True)
    P(g, rr(30, 12, 68, 84, 10), "plum", bbox=(30, 12, 98, 96), gloss=True, crown=0.8)
    P(g, "M 30 68 Q 64 77 98 68 V 82 Q 64 91 30 82 Z", "red", sh=False, flat=True)


@sym("1f393", "graduation cap: a flat plum mortarboard diamond on a rounded cap base with a stranded gold tassel hanging from the centre button")
def _(g):
    P(g, "M 30 50 V 88 C 30 100 98 100 98 88 V 50 Z", "plum", bbox=(30, 62, 98, 100), sh=True)
    I(g, "M 30 57 L 64 74 L 98 57 V 66 L 64 83 L 30 66 Z", "#26111F", op=0.7, clip="M 30 50 V 88 C 30 100 98 100 98 88 V 50 Z")
    P(g, rpoly([(64, 22), (122, 48), (64, 74), (6, 48)], 4), "slate", bbox=(6, 22, 122, 74), gloss=True)
    L(g, "M 64 48 L 108 54 V 90", 3, "gold", sh=False, flat=True)
    # not registered as a surface: finish() would pour the lavender dark rim over the gold
    tassel = rr(103, 86, 10, 22, 4)
    P(g, tassel, "gold", sh=False)
    I(g, "M 100 92 H 116 M 106.5 92 V 112 M 109.8 92 V 112", "#A64E29", w=1.2, op=0.5, clip=tassel)
    P(g, circ(64, 48, 4.5), "gold", sh=False)


@sym("1f9e2", "billed cap: a blue baseball cap in left-facing side view with panel seams, a top button, a hem along the back, a darker stitched visor reaching forward to the left and a pearl logo patch")
def _(g):
    g.place = T(2, 2)
    dome = "M 40 84 C 34 44 58 26 82 28 C 108 30 120 52 117 82 Q 117 88 111 88 C 88 92 62 92 44 90 Q 40.6 89 40 84 Z"
    P(g, circ(80, 28, 4.8), "blue", sh=False)
    P(g, dome, "blue", bbox=(36, 26, 118, 92), gloss=True, crown=0.7)
    I(g, "M 80 26 C 66 44 62 66 64 96 M 82 26 C 94 42 100 64 100 96 M 30 81 C 60 85 96 84 124 79", "#2D32A6", w=1.8, op=0.6, clip=dome)
    visor = "M 62 80 C 46 70 18 74 7 88 Q 3 95 11 96 C 28 95 46 95 64 97 Q 72 97 71 90 Q 70 84 62 80 Z"
    P(g, visor, "navy", sh=True, bbox=(4, 72, 72, 98))
    I(g, "M 2 92 C 24 87 46 87 76 94", RAMPS["navy"]["deep"], w=1.5, op=0.45, clip=visor)
    P(g, circ(50, 62, 7), "pearl", sh=False, hem=True)

@sym("1fa96", "military helmet: an olive-green steel helmet with a rounded dome, large camouflage patches in two darker greens, a short rim and an anchored chin strap")
def _(g):
    L(g, "M 26 88 C 30 116 98 116 102 88", 4.5, "wood", sh=False, flat=True)
    dome = "M 12 82 C 10 36 40 14 66 14 C 94 14 118 36 116 82 Z"
    P(g, dome, "olive", bbox=(10, 14, 118, 82), gloss=True, crown=0.7)
    I(g, "M 22 30 C 34 22 50 24 52 34 C 54 44 40 42 36 50 C 32 60 18 58 8 52 Z M 78 8 C 74 22 82 28 92 30 C 102 32 100 44 112 42 L 124 20 Z "
         "M 58 62 C 52 54 62 48 70 50 C 80 52 86 58 82 66 C 78 74 66 72 58 62 Z", "#4F7D35", op=0.85, clip=dome)
    I(g, "M 30 84 C 30 72 40 66 46 72 C 50 76 50 82 52 90 Z M 96 62 C 98 54 110 54 122 60 V 78 C 108 80 94 74 96 62 Z", "#35603A", op=0.8, clip=dome)
    P(g, rr(8, 78, 112, 14, 6), "olive", sh=True)


@sym("26d1", "a white hard hat with a raised centre ridge, a short visor, a red cross badge and an anchored chin strap")
def _(g):
    L(g, "M 26 90 C 30 116 98 116 102 90", 4.2, "red", sh=False, flat=True)
    P(g, "M 14 86 C 12 40 40 18 64 18 C 88 18 116 40 114 86 Z", "pearl", hem=True, bbox=(12, 18, 116, 86), gloss=True)
    P(g, rr(56, 12, 16, 76, 6), "pearl", hem=True, sh=False)
    P(g, rr(8, 80, 112, 14, 7), "pearl", hem=True, sh=True)
    P(g, cross_d_h(64, 52, 12, 4.5), "red", sh=False, gloss=True)


def cross_d_h(cx, cy, a, b):
    pts = [(cx - b, cy - a), (cx + b, cy - a), (cx + b, cy - b), (cx + a, cy - b), (cx + a, cy + b), (cx + b, cy + b),
           (cx + b, cy + a), (cx - b, cy + a), (cx - b, cy + b), (cx - a, cy + b), (cx - a, cy - b), (cx - b, cy - b)]
    return rpoly(pts, 2)


@sym("1f4ff", "prayer beads: a loop of large round wooden beads that just touch, with a bigger guide bead and a red tassel hanging at the lower right")
def _(g):
    g.place = T(1.8, 1.4)
    rp = RAMPS["wood"]
    gid = g.i("bead")
    g.defs.append(f'<radialGradient id="{gid}" cx="0.42" cy="0.36" r="0.7"><stop offset="0%" stop-color="{rp["core"]}" />'
                  f'<stop offset="55%" stop-color="{mix(rp["core"], rp["falloff"], .7)}" /><stop offset="100%" stop-color="{rp["deep"]}" /></radialGradient>')
    n, a0, ring = 14, 58, 39
    r_ = ring * math.sin(math.pi / n) + 0.35
    pts = [arc_pt(62, 53, ring, a0 + k * 360 / n) for k in range(n)]
    g.layer("beads", "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r_)}" fill="url(#{gid})" />' for x, y in pts[1:]))
    x, y = pts[0]
    at = lambda dx, dy: f"{f(x + dx)} {f(y + dy)}"
    tassel = f"M {at(-7, 11)} L {at(7, 11)} C {at(8.5, 18)} {at(11, 25)} {at(14, 31)} Q {at(0, 37)} {at(-14, 31)} C {at(-11, 25)} {at(-8.5, 18)} {at(-7, 11)} Z"
    P(g, tassel, "red", sh=True)
    I(g, f"M {at(-3.4, 14)} C {at(-4, 23)} {at(-6, 30)} {at(-8, 40)} M {at(3.4, 14)} C {at(4, 23)} {at(6, 30)} {at(8, 40)}", "#8F1245", w=1.8, op=0.45, clip=tassel)
    P(g, circ(x, y, 10.6), "brown", sh=True)
    P(g, rr(x - 8.5, y + 9, 17, 7, 3), "gold", sh=True)

@sym("1f484", "lipstick: a red lipstick bullet with straight sides and one slanted cut showing a paler oval face, rising from a gold case on a dark plum base, tilted")
def _(g):
    g.place = T(6, 0)
    g.xf = R(18, 64, 64)
    # only the plum base is registered as a surface: finish() would pour the lavender dark rim over the red and the gold
    face = Shape().fill(ell(64, 25, 19.8, 9)).tf(R(37, 64, 25))
    P(g, Shape().fill("M 48 56 V 13 L 80 37 V 56 Z") + face, "red", bbox=(46, 6, 82, 56), gloss=True, sh=False)
    P(g, face, dict(highlight="#FFA8A2", core="#FF8582", falloff="#F0525E", deep="#A3163F", bounce="#FF9FB8"), sh=False, flat=True)
    tube, base = rr(44, 50, 40, 26, 3), rr(40, 74, 48, 40, 5)
    P(g, tube, "gold", sh=False)
    I(g, "M 40 56 H 88", "#A64E29", w=1.4, op=0.45, clip=tube)
    P(g, base, "plum", sh=True, gloss=True)
    I(g, "M 36 90 H 92", "#FFCF38", w=2.4, op=0.8, clip=base)
    g.xf = None


@sym("1f48d", "ring: a polished gold band seen from the front with a large faceted sky-blue diamond on top")
def _(g):
    L(g, circle_d(64, 82, 30), 11, "gold", bbox=(28, 46, 100, 118), sh=True)
    stone = "M 38 36 L 50 18 H 78 L 90 36 L 64 62 Z"
    P(g, stone, "glass", bbox=(38, 18, 90, 62), gloss=True, crown=0.8)
    I(g, "M 36 36 H 92 M 49.3 16 L 56 36 L 64 62 L 72 36 L 78.7 16", "#FFFFFF", w=1.6, op=0.9, clip=stone)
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


@sym("1f9e5", "coat: a brown long winter coat with wide lapels, two rows of gold buttons on a lapped front, a belt, slanted pockets and seamed cuffs")
def _(g):
    body = rpoly([(40, 12), (64, 34), (88, 12), (112, 30), (120, 106), (98, 106), (94, 54), (94, 118), (34, 118), (34, 54), (30, 106), (8, 106), (16, 30)],
                 [2, 2, 2, 8, 4, 4, 2, 4, 4, 2, 4, 4, 8])
    P(g, body, "brown", bbox=(8, 12, 120, 118), gloss=True)
    P(g, poly_d([(40, 12), (64, 34), (50, 64), (38, 40)]), "wood", sh=False, clip=body)
    P(g, poly_d([(88, 12), (64, 34), (78, 64), (90, 40)]), "wood", sh=False, clip=body)
    I(g, "M 38 40 L 50 64 L 64 34 L 78 64 L 90 40 M 78 64 V 122 M 4 97 H 32 M 96 97 H 124", "#54222D", w=1.6, op=0.4, clip=body)
    P(g, rr(34, 76, 60, 9, 2), "wood", sh=False)
    for y in (46, 62, 96):
        I(g, Shape().disc(58, y, 2.6) + Shape().disc(70, y, 2.6), "#FFCF38")
    I(g, "M 37 100 L 47 97.5 M 81 97.5 L 91 100", "#54222D", w=2.4, op=0.7)
