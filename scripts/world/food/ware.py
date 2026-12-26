"""Dishware (7)."""
from food.kit import *
from reg import sym
from food.asian import *  # noqa: F401
from food.drink import glass, GL

RAMPS["cutlery"] = dict(highlight="#FFFFFF", core="#A3B1DE", falloff="#6776AC", deep="#3E4A7C", bounce="#9CB0F0")
RAMPS["platerim"] = dict(highlight="#E6EAFA", core="#C8D0F0", falloff="#9CA8D6", deep="#5C678F", bounce="#B8C8F5")
RAMPS["berryfill"] = dict(highlight="#FF8A9A", core="#D8203E", falloff="#A0123A", deep="#5E0A2E", bounce="#FF5E8A")
RAMPS["lacchop"] = dict(highlight="#FF9A8A", core="#D4303F", falloff="#9C1D45", deep="#5A1038", bounce="#F0607A")


def knife_d(cx, top, bot, w=20):
    hw = w / 2
    return (f"M {f(cx - hw)} {f(top + 1)} C {f(cx)} {f(top - 2)} {f(cx + hw)} {f(top + 16)} {f(cx + hw)} {f(top + 34)} C {f(cx + hw)} {f(top + 48)} {f(cx + 5)} {f(top + 52)} {f(cx + 4)} {f(top + 58)} "
            f"L {f(cx + 4)} {f(bot - 4)} C {f(cx + 4)} {f(bot + 2)} {f(cx - 4)} {f(bot + 2)} {f(cx - 4)} {f(bot - 4)} L {f(cx - 4)} {f(top + 58)} C {f(cx - hw + 3)} {f(top + 54)} {f(cx - hw)} {f(top + 48)} {f(cx - hw)} {f(top + 40)} Z")


@sym("1f962", "chopsticks: a pair of slim wooden chopsticks with fine lengthwise grain lying diagonally side by side, tapering to rounded tips at the lower left with red lacquered upper ends and gold bands")
def _(g):
    # two thick tapered sticks on the diagonal, tips drawn closer than the lacquered ends
    for top, tip in ((52, 57.5), (76, 70.5)):
        g.xf = R(45, 64, 64)
        lean = lambda y, a=top, b=tip: a + (b - a) * (y + 2) / 132
        half = lambda y: 7.4 - 4.6 * (y + 2) / 132

        def seg(y0, y1):
            return (f"M {f(lean(y0) - half(y0))} {y0} C {f(lean(y0) - half(y0))} {y0 - 6} {f(lean(y0) + half(y0))} {y0 - 6} {f(lean(y0) + half(y0))} {y0} "
                    f"L {f(lean(y1) + half(y1))} {y1} C {f(lean(y1) + half(y1))} {y1 + 3.5} {f(lean(y1) - half(y1))} {y1 + 3.5} {f(lean(y1) - half(y1))} {y1} Z")
        P(g, seg(2, 128), "wood", sh=True, bbox=(top - 8, -3, top + 8, 131), gloss=False, crown=0.6)
        # long grain runs out from under the gold band and follows the taper
        grain = Shape()
        for k, y1 in ((-0.3, 108), (0.32, 84)):
            grain = grain + Shape().stroke(f"M {f(lean(46) + k * half(46))} 46 L {f(lean(y1) + k * half(y1))} {y1}", 0.9)
        I(g, grain, RAMPS["wood"]["deep"], op=0.3)
        P(g, seg(2, 46), "lacchop", sh=False, bbox=(top - 8, -3, top + 8, 49), gloss=False, crown=0.8)
        I(g, poly_d([(lean(y) + k * half(y), y) for y, k in ((44, -1), (44, 1), (50, 1), (50, -1))]), "#FFCF38")
        g.xf = None


@sym("1f37d", "fork and knife with plate: a round white plate seen at a tilt with a blue rim line, a silver fork on the left and a silver knife on the right")
def _(g):
    P(g, fork_d(18, 12, 118, 24), "cutlery", hem="#7E88B5", sh=True, bbox=(6, 12, 30, 118), gloss=True, crown=0.9)
    P(g, knife_d(110, 12, 118, 18), "cutlery", hem="#7E88B5", sh=True, bbox=(98, 10, 120, 120), gloss=True, crown=0.9)
    P(g, ell(64, 70, 38, 35), "platerim", sh=True, bbox=(26, 35, 102, 105), gloss=False, crown=0.6)
    P(g, ell(64, 68, 38, 34), "ceramic", sh=False, bbox=(26, 34, 102, 102), gloss=False, crown=0.9)
    P(g, ell(64, 69, 26, 23), "white", sh=False, bbox=(38, 46, 90, 92), gloss=False, flat=True, op=0.7)
    I(g, Shape().stroke(ell(64, 68, 33, 29.5), 2.6), "#3A62C8", op=0.85)
    I(g, Shape().stroke(ell(64, 68, 26.5, 23.5), 1.4), "#AEB8E2", op=0.9)


@sym("1f374", "fork and knife: a silver fork with four tines and a silver knife with a rounded blade standing upright side by side, with polished metal highlights")
def _(g):
    P(g, fork_d(36, 6, 122, 30), "cutlery", hem="#7E88B5", sh=True, bbox=(20, 6, 52, 122), gloss=True, crown=0.9)
    # round-tipped table knife: one outline from blade into handle
    knife = ("M 83 14 C 83 4 93 3 98 9 C 105 17 108 28 108 40 C 108 54 99 58 96.5 68 L 96.5 116 C 96.5 124 86.5 124 86.5 116 "
             "L 86.5 68 C 86.5 61 83 59 83 52 Z")
    P(g, knife, "cutlery", hem="#7E88B5", sh=True, bbox=(80, 4, 110, 124), gloss=True, crown=0.9)
    I(g, "M 23.2 12 L 23.2 38", "#FFFFFF", w=1.6, op=0.9)
    I(g, "M 89 14 L 89 50", "#FFFFFF", w=3, op=0.9)


@sym("1f944", "spoon: a large polished silver spoon lying diagonally with an oval bowl at the upper right and a gently tapering handle ending in a rounded tip at the lower left, with bright metal highlights")
def _(g):
    g.xf = R(42, 64, 64)
    # long slender handle with a rounded, slightly flared tip
    handle = "M 62 58 C 61.5 80 59 104 58 114 C 57.5 122 70.5 122 70 114 C 69 104 66.5 80 66 58 Z"
    P(g, handle, "cutlery", hem="#7E88B5", sh=True, bbox=(57, 56, 71, 122), gloss=False, crown=0.8)
    # narrow egg-shaped bowl (rx 17, ~36 long), tapering into the neck
    bowl = "M 64 62 C 52 58 47 44 47 30 C 47 14 54 4 64 4 C 74 4 81 14 81 30 C 81 44 76 58 64 62 Z"
    P(g, bowl, "cutlery", hem="#7E88B5", sh=True, bbox=(47, 4, 81, 62), gloss=True, crown=0.9)
    P(g, "M 64 55 C 56 52 52 42 52 30 C 52 18 57 10 64 10 C 71 10 76 18 76 30 C 76 42 72 52 64 55 Z", "silver", sh=False, bbox=(52, 10, 76, 55), flat=True, op=0.7)
    I(g, "M 55 26 C 55 19 58 13 62 10", "#FFFFFF", w=3.2, op=0.95)
    I(g, "M 64 70 L 62 110", "#FFFFFF", w=2, op=0.8)
    g.xf = None


@sym("1f52a", "kitchen knife: a chef's knife lying diagonally with a long polished steel blade with a curved belly and sharp tip at the upper right, a dark wooden handle with fine grain and three golden rivets at the lower left")
def _(g):
    g.xf = R(45, 64, 64)
    # long blade: straight spine on the left (x=54), curved belly on the right sweeping up to a sharp tip
    blade = "M 54 78 L 54 4 C 58 6 66 14 72 28 C 78 44 78 62 76 78 Z"
    P(g, blade, "cutlery", hem="#7E88B5", sh=True, bbox=(54, 4, 78, 78), gloss=False, crown=0.9)
    # ground edge: a bevel that follows the belly and runs out at the tip
    I(g, "M 54 4 C 58 6 66 14 72 28 C 78 44 78 62 76 78 L 73.4 78 C 75.2 62 75.2 45 69.6 29.5 C 65 18 59 9 54 4 Z", "#E6ECFF", op=0.8, clip=blade)
    I(g, "M 58 12 L 58 72", "#FFFFFF", w=2.2, op=0.8, clip=blade)
    # the handle runs up under the bolster, so the two meet without a gap
    P(g, "M 56 78 L 74 78 L 74 114 C 74 118.4 70.4 122 66 122 L 64 122 C 59.6 122 56 118.4 56 114 Z", "choc", sh=True, bbox=(56, 82, 74, 122), gloss=False, crown=0.8)
    I(g, "M 59.6 80 L 59.6 114 M 70.4 80 L 70.4 110", "#3A1A28", w=0.9, op=0.35)
    P(g, rr(53, 76, 24, 6, 2), "cutlery", sh=True, bbox=(53, 76, 77, 82), gloss=True)
    dots(g, [(65, 92), (65, 103), (65, 114)], 2.4, "#FFCF38")
    g.xf = None


@sym("1fad9", "jar: a clear glass preserving jar with a gingham cloth cover gathered over the lid with string, filled with red jam and whole berries, a cream label with a red berry and a bright highlight")
def _(g):
    jar = "M 32 40 L 96 40 C 100 46 104 52 104 62 L 104 104 C 104 114 98 120 88 120 L 40 120 C 30 120 24 114 24 104 L 24 62 C 24 52 28 46 32 40 Z"
    # jam fills only up to y=58: clear glass headspace above shows the jar is glass
    jam = "M 25 58 L 103 58 L 104 104 C 104 114 98 120 88 120 L 40 120 C 30 120 24 114 24 104 Z"
    P(g, jam, "berryfill", sh=False, bbox=(24, 58, 104, 120), gloss=False, crown=0.7, clip=jar)
    I(g, "M 25 58 C 50 62 78 62 103 58", "#FF8A9A", w=2, op=0.8)
    for x, y in ((40, 108), (62, 112), (88, 106), (32, 68), (96, 70)):
        ball(g, x, y, 5.6, "strawb", crown=0.5, sh=False)
    P(g, rr(38, 70, 52, 32, 7), "cream2", sh=False, hem=True, bbox=(38, 70, 90, 102), gloss=False)
    ball(g, 64, 87, 8, "tomato", crown=0.6, sh=False)
    leaf2(g, 64, 80, 72, 74, 3.2, "leaf", sh=False, vein=False)
    glass(g, jar, 0.22, bbox=(24, 40, 104, 120))
    I(g, jar, "#7A90D8", w=2.2, op=0.7)
    # the cloth covers the whole lid, is gathered by the string and flares into a ruffled skirt below it
    cloth = ("M 28 35 C 27 20 44 15 64 15 C 84 15 101 20 100 35 L 109 47 Q 102 53 94 48 Q 87 54 79 49 Q 72 55 64 49 "
             "Q 56 55 49 49 Q 41 54 34 48 Q 26 53 19 47 Z")
    P(g, cloth, "redware", sh=True, shadow=PAPER_SHADE, bbox=(19, 15, 109, 53), gloss=False, crown=0.6)
    gh = Shape()
    for x in range(26, 106, 10):
        gh = gh + Shape().stroke(f"M {f(64 + (x - 64) * 0.8)} 14 L {f(64 + (x - 64) * 0.92)} 35 L {f(64 + (x - 64) * 1.12)} 56", 4)
    for y in (22, 30, 44):
        gh = gh + Shape().stroke(f"M 20 {y} L 108 {y}", 3.4)
    I(g, gh, "#FFE6E0", op=0.5, clip=cloth)
    L(g, "M 29 36 Q 64 42 99 36", 2.6, "wood", sh=False, flat=True)
    I(g, "M 32 52 C 30 70 30 92 36 108", "#FFFFFF", w=3.4, op=0.85)


@sym("1f3fa", "amphora: an ancient Greek terracotta amphora with a flared lip, a narrow neck, two curved side handles, a swelling ovoid body and a footed base, decorated with a dark plum meander key band and a ring of pointed rays above the foot")
def _(g):
    P(g, Shape().stroke("M 50 24 C 26 20 18 36 32 54", 7), "terra", sh=True, bbox=(18, 18, 52, 56), gloss=False, crown=0.6)
    P(g, Shape().stroke("M 78 24 C 102 20 110 36 96 54", 7), "terra", sh=True, bbox=(76, 18, 110, 56), gloss=False, crown=0.6)
    body = "M 48 14 C 50 22 49 30 44 36 C 22 44 14 62 22 80 C 28 94 42 104 52 110 L 76 110 C 86 104 100 94 106 80 C 114 62 106 44 84 36 C 79 30 78 22 80 14 Z"
    P(g, body, "terra", sh=True, bbox=(16, 14, 112, 110), gloss=True, crown=0.8)
    foot = "M 52 108 L 76 108 L 86 117 C 87 119 86 120 84 120 L 44 120 C 42 120 41 119 42 117 Z"
    P(g, foot, "terra", sh=True, bbox=(42, 108, 86, 120), gloss=False, crown=0.5)
    P(g, rr(40, 7, 48, 10, 4), "terra", sh=True, bbox=(40, 7, 88, 17), gloss=True, crown=0.9)
    # black-figure decoration is clipped to the body so bands follow its curve instead of overhanging
    I(g, rr(0, 36, 128, 3.4, 0), "#3B1A2E", op=0.9, clip=body)
    I(g, rr(0, 52, 128, 22, 0), "#3B1A2E", clip=body)
    key = Shape()
    for i in range(5):
        x = 30 + i * 14
        key = key + Shape().stroke(f"M {x} 70 L {x} 56 L {x + 10} 56 L {x + 10} 66 L {x + 5} 66 L {x + 5} 61", 2.6)
    I(g, key, "#F09868", clip=body)
    rays = Shape()
    for x in range(44, 90, 10):
        rays = rays + Shape().fill(rpoly([(x - 3.6, 110), (x, 90), (x + 3.6, 110)], 1))
    I(g, rays, "#3B1A2E", op=0.75, clip=body)
    I(g, rr(51.5, 108, 25, 3, 0.8), "#3B1A2E", op=0.85)
