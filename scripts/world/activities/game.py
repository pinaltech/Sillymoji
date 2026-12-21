"""Activities: games (24)."""
import math
from objlib import *
from reg import sym
from animals.kit import ground


@sym("1f3af", "bullseye: a target of five alternating red and pearl rings with a steel dart with blue flights stuck into the centre from the upper right")
def _(g):
    for r_, ramp in ((54, "red"), (43, "pearl"), (32, "red"), (21, "pearl"), (10, "red")):
        P(g, circ(60, 68, r_), ramp, sh=(r_ == 54), hem=(ramp == "pearl"), bbox=(60 - r_, 68 - r_, 60 + r_, 68 + r_), flat=(r_ < 54))
    g.xf = R(40, 60, 68)
    P(g, rr(57, 0, 6, 58, 2), "steel", sh=True)
    g.xf = None
    P(g, Shape().fill(poly_d([(96, 12), (112, 8), (108, 24)])), "blue", sh=True)
    P(g, Shape().fill(poly_d([(84, 12), (94, 6), (98, 22)])), "blue", sh=False)


@sym("1fa80", "yo-yo: a red disc with a pearl inner ring and axle hanging from a periwinkle string that loops over a finger ring at the upper right")
def _(g):
    I(g, "M 54 70 C 66 40 84 28 92 16", "#7E88B5", w=2.8)
    L(g, circle_d(96, 12, 7), 3.4, "gold", sh=False)
    P(g, circ(50, 82, 34), "red", bbox=(16, 48, 84, 116), gloss=True, crown=0.7)
    P(g, circ(50, 82, 24), "red", sh=False, gloss=True)
    I(g, Shape().ring(50, 82, 20, 3), "#FFFFFF", op=0.9)
    P(g, circ(50, 82, 8), "gold", sh=False)
    HL(g, arc(50, 82, 28, 200, 250), 3.6, 0.7)


@sym("1fa81", "kite: a diamond kite quartered in red, yellow, blue and pink with crossed sticks and a long curving tail tied with small coloured bows")
def _(g):
    I(g, "M 52 80 C 40 96 66 104 50 120", "#92A0C4", w=2)
    for x, y, c in ((46, 96, "blue"), (60, 106, "pink"), (50, 116, "yellow")):
        P(g, Shape().fill(rpoly([(x, y), (x - 8, y - 5), (x - 8, y + 5)], 1.5)).fill(rpoly([(x, y), (x + 8, y - 5), (x + 8, y + 5)], 1.5)), c, sh=False, flat=True)
    g.xf = R(-14, 64, 40)
    pts = [(64, 6), (110, 40), (64, 84), (18, 40)]
    P(g, rpoly(pts, 4), "red", bbox=(18, 6, 110, 84), gloss=True)
    P(g, poly_d([(64, 6), (110, 40), (64, 40)]), "yellow", sh=False, clip=rpoly(pts, 4), flat=True)
    P(g, poly_d([(64, 40), (18, 40), (64, 84)]), "blue", sh=False, clip=rpoly(pts, 4), flat=True)
    P(g, poly_d([(64, 40), (110, 40), (64, 84)]), "pink", sh=False, clip=rpoly(pts, 4), flat=True)
    I(g, "M 64 6 V 84 M 18 40 H 110", "#FFFFFF", w=2.2, op=0.9)
    g.xf = None


@sym("1f3b1", "pool 8 ball: a glossy near-black violet sphere with a pearl circle patch holding a bold black number 8 and a bright highlight")
def _(g):
    P(g, circ(64, 64, 56), "plum", bbox=(8, 8, 120, 120), gloss=True, crown=0.7)
    dark_rim(g, circ(64, 64, 56))
    P(g, circ(60, 54, 24), "pearl", sh=False, hem=True)
    I(g, Shape().glyphs("8", 60, 54, 28, grow=2.2), INKC)
    HL(g, arc(64, 64, 48, 200, 250), 4.6, 0.7)


@sym("1f52e", "crystal ball: a purple glass sphere with glowing violet swirls and small stars inside, resting on a gold stand with three feet")
def _(g):
    P(g, "M 30 112 L 40 94 H 88 L 98 112 Z", "gold", sh=True)
    P(g, rr(26, 106, 76, 10, 4), "gold", sh=True)
    P(g, circ(64, 56, 46), "purple", bbox=(18, 10, 110, 102), gloss=True, crown=0.8)
    soft(g, "M 30 70 C 50 40 80 80 100 50", "#E6BAFF", 0.7, 4, clip=circle_d(64, 56, 45))
    for x, y, r_ in ((48, 54, 7), (80, 44, 5), (70, 72, 6), (56, 36, 4)):
        P(g, spark_d(x, y, r_, 1), "yellow", sh=False, flat=True)
    HL(g, arc(64, 56, 36, 200, 250), 5, 0.8)


@sym("1fa84", "magic wand: a dark plum wand with white tips tilted diagonally, a glowing yellow star at the top right and little sparkles")
def _(g):
    g.xf = R(40, 64, 64)
    P(g, rr(58, 28, 12, 92, 5), "plum", sh=True, gloss=True)
    P(g, rr(58, 28, 12, 10, 4), "pearl", sh=False)
    P(g, rr(58, 110, 12, 10, 4), "pearl", sh=False)
    g.xf = None
    glow(g, 98, 28, 28, "#FFE03D", 0.5)
    P(g, star_d(98, 28, 20, 0.46, 5, 3), "yellow", sh=False, bbox=(78, 8, 118, 48), crown=0.8)
    for x, y, r_ in ((112, 66, 7), (66, 10, 6), (118, 100, 5)):
        P(g, spark_d(x, y, r_, 1), "yellow", sh=False, flat=True)


@sym("1f3ae", "video game controller: a slate gamepad with two grips, a pearl cross D-pad on the left, four coloured action buttons on the right and two small centre buttons")
def _(g):
    # shoulder humps with a slight centre dip and bumpers behind them; a flat top edge read as cropped by the canvas
    body = "M 28 36 C 42 29 54 33 64 35 C 74 33 86 29 100 36 C 118 42 124 78 116 102 C 110 116 94 114 88 98 C 84 90 78 88 64 88 C 50 88 44 90 40 98 C 34 114 18 116 12 102 C 4 78 10 42 28 36 Z"
    for x in (24, 78):
        P(g, rr(x, 27, 26, 12, 5), "steel", sh=False, bbox=(x, 27, x + 26, 39), gloss=True, crown=0.6)
    P(g, body, "slate", bbox=(6, 29, 122, 116), gloss=True)
    dark_rim(g, body, op=0.45)
    # D-pad and face buttons pushed outward so the centre buttons keep a >= 4px gap on both sides
    P(g, Shape().fill(rr(24, 52, 24, 8, 3)).fill(rr(32, 44, 8, 24, 3)), "pearl", sh=True)
    for x, y, c in ((94, 47, "yellow"), (94, 69, "green"), (83, 58, "blue"), (105, 58, "red")):
        P(g, circ(x, y, 6), c, sh=True, flat=False)
    P(g, rr(55, 54, 7, 4, 2), "pearl", sh=False)
    P(g, rr(66, 54, 7, 4, 2), "pearl", sh=False)


@sym("1f579", "joystick: a slate base with a red glossy ball on a short stick, two small coloured buttons and a rounded front edge")
def _(g):
    P(g, rr(14, 76, 100, 38, 14), "slate", gloss=True)
    P(g, ell(64, 78, 24, 6), "plum", sh=False, flat=True)
    P(g, rr(59, 38, 10, 42, 4), "steel", sh=True)
    P(g, circ(64, 30, 22), "red", bbox=(42, 8, 86, 52), gloss=True, crown=0.7)
    for x, c in ((28, "yellow"), (100, "green")):
        P(g, circ(x, 90, 6), c, sh=True, flat=False)


@sym("1f3b0", "slot machine: a red cabinet with a gold top lamp, a pearl window showing three red sevens, a coin tray and a steel side lever with a red ball knob")
def _(g):
    L(g, "M 108 44 V 82", 5, "steel", sh=True)
    P(g, circ(108, 38, 9), "red", sh=True, gloss=True)
    P(g, rr(18, 12, 84, 104, 10), "red", bbox=(18, 12, 102, 116), gloss=True)
    P(g, rr(30, 8, 60, 12, 6), "gold", sh=True)
    P(g, rr(28, 36, 64, 36, 5), "pearl", hem=True, sh=False)
    for x in (34, 54, 74):
        I(g, rr(x, 40, 16, 28, 2), "#E6EAF8")
        I(g, Shape().glyphs("7", x + 8, 54, 20, grow=1.6), "#E53650")
    P(g, rr(34, 88, 52, 12, 4), "plum", sh=False, flat=True)
    P(g, circ(60, 82, 3.5), "gold", sh=False)


@sym("1f3b2", "game die: a pearl cube in three-quarter view showing five pips on the front face, three on the top and two on the right side, with rounded edges")
def _(g):
    P(g, poly_d([(18, 44), (82, 44), (82, 112), (18, 112)]), "pearl", hem=True, bbox=(18, 44, 82, 112), gloss=True)
    P(g, poly_d([(82, 44), (112, 24), (112, 90), (82, 112)]), "storm", sh=False, bbox=(82, 24, 112, 112))
    P(g, poly_d([(18, 44), (48, 24), (112, 24), (82, 44)]), "pearl", sh=False, hem=True, bbox=(18, 24, 112, 44))
    for x, y in ((32, 58), (68, 58), (50, 78), (32, 98), (68, 98)):
        I(g, Shape().disc(x, y, 6), INKC)
    for x, y in ((44, 39), (65, 34), (86, 29)):
        I(g, ell(x, y, 4.4, 2.5), INKC)
    for x, y in ((92, 54), (102, 82)):
        I(g, ell(x, y, 3.2, 4.8), "#3B1A2E")


@sym("1f9e9", "puzzle piece: a teal jigsaw piece with round knobs sticking out of the top and right sides and matching round dents on the left and bottom")
def _(g):
    # one contour: knobs bulge out, the dents are real bites out of the left and bottom edges (no outline strokes)
    def arcpts(cx, cy, r, a0, a1, n=18):
        return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    pts = ([(34, 36)] + arcpts(62, 28, 14, 145.1, 394.9) + [(90, 36)] + arcpts(90, 46, 10, -90, 0, 6)
           + arcpts(106, 74, 14, 244.6, 475.4) + arcpts(90, 102, 10, 0, 90, 6)
           + arcpts(62, 112, 13, 0, -180) + arcpts(34, 102, 10, 90, 180, 6)
           + arcpts(24, 74, 13, 90, -90) + arcpts(34, 46, 10, 180, 270, 6))
    body = poly_d(pts)
    P(g, body, "teal", bbox=(24, 14, 120, 112), gloss=True, crown=0.7)
    HL(g, "M 34 48 H 46", 4, 0.7)


@sym("1f9f8", "teddy bear: a brown bear sitting front-on with round ears with pink inner ears, a sand muzzle, dark eyes and nose, a red bow tie, arms and feet pads")
def _(g):
    for x in (30, 98):
        P(g, circ(x, 28, 14), "brown", sh=True)
        P(g, circ(x, 28, 7), "rose", sh=False, flat=True)
    for x in (27, 101):
        P(g, circ(x, 78, 12), "brown", sh=True)
    for x in (36, 92):
        P(g, circ(x, 110, 13), "brown", sh=True)
        P(g, circ(x, 112, 6), "sand", sh=False, flat=True)
    P(g, ell(64, 86, 30, 30), "brown", bbox=(34, 56, 94, 116), gloss=True)
    P(g, ell(64, 90, 18, 20), "sand", sh=False)
    P(g, circ(64, 40, 32), "brown", bbox=(32, 8, 96, 72), gloss=True, crown=0.7)
    P(g, ell(64, 50, 15, 12), "sand", sh=False)
    for x in (52, 76):
        I(g, Shape().disc(x, 38, 3.6), INKC)
        I(g, Shape().disc(x - 1, 37, 1.1), "#FFFFFF")
    P(g, ell(64, 46, 5.5, 4), "plum", sh=False, flat=True)
    I(g, "M 64 50 V 54 M 58 56 Q 64 60 70 56", INKC, w=2)
    P(g, Shape().fill(rpoly([(64, 70), (46, 62), (46, 78)], 3)).fill(rpoly([(64, 70), (82, 62), (82, 78)], 3)), "red", sh=True, flat=False)


@sym("1faa9", "mirror ball: a silver sphere covered in a grid of shiny square mirror tiles with bright white sparkle stars and a small gold cap on top")
def _(g):
    P(g, rr(58, 4, 12, 12, 3), "gold", sh=True)
    P(g, circ(64, 68, 50), "steel", bbox=(14, 18, 114, 118), gloss=True, crown=0.7)
    cl = circle_d(64, 68, 50)
    for k in range(-4, 5):
        I(g, Shape().stroke(f"M {64 + k * 12} 18 Q {64 + k * 18} 68 {64 + k * 12} 118", 1.6), "#5C678F", op=0.5, clip=cl)
    for y in range(26, 118, 13):
        half = math.sqrt(max(0, 50 ** 2 - (y - 68) ** 2))
        I(g, f"M {64 - half} {y} Q 64 {y + 6} {64 + half} {y}", "#5C678F", w=1.6, op=0.5, clip=cl)
    for x, y, r_ in ((40, 44, 9), (92, 78, 7), (86, 38, 6), (50, 96, 6)):
        P(g, spark_d(x, y, r_ * 1.3, 1), "pearl", sh=False, flat=True)


@sym("1fa86", "nesting dolls: a large red matryoshka with a pearl face and flowered apron beside a smaller blue one and a tiny yellow one, each with a head scarf")
def _(g):
    def doll(cx, base, h, ramp, s):
        P(g, f"M {cx - 22 * s} {base} C {cx - 30 * s} {base - h * 0.5} {cx - 18 * s} {base - h * 0.9} {cx} {base - h} C {cx + 18 * s} {base - h * 0.9} {cx + 30 * s} {base - h * 0.5} {cx + 22 * s} {base} Z", ramp, sh=True, gloss=True, bbox=(cx - 30 * s, base - h, cx + 30 * s, base))
        P(g, circ(cx, base - h * 0.64, 13 * s), "pearl", hem=True, sh=False)
        I(g, Shape().disc(cx - 4 * s, base - h * 0.66, 1.6 * s) + Shape().disc(cx + 4 * s, base - h * 0.66, 1.6 * s), INKC)
        I(g, Shape().disc(cx, base - h * 0.58, 1.4 * s), "#E53650")
        P(g, ell(cx, base - h * 0.3, 11 * s, 14 * s), "yellow", sh=False, flat=True)
        P(g, circ(cx, base - h * 0.3, 4 * s), "red", sh=False, flat=True)
    doll(40, 116, 100, "red", 1.4)
    doll(92, 116, 72, "blue", 1.0)
    doll(116 - 4, 116, 44, "yellow", 0.7)


def suit(g, kind):
    if kind == "heart":
        lit(g, "s", Shape().fill(heart_d(64, 62, 52)), "red", bbox=(12, 10, 116, 116), shadow_op=0.28, gloss=True)
    elif kind == "diamond":
        lit(g, "s", Shape().fill(rpoly([(64, 8), (112, 64), (64, 120), (16, 64)], 10)), "red", bbox=(16, 8, 112, 120), shadow_op=0.28, gloss=True)
    elif kind == "spade":
        sh_ = Shape().fill(heart_d(64, 71, 45)).tf(S(1, -1, 64, 64)) + Shape().fill("M 64 72 C 64 98 58 108 44 118 H 84 C 70 108 64 98 64 72 Z")
        lit(g, "s", sh_, "plum", bbox=(16, 12, 112, 118), shadow=None, gloss=True, hem="#B7A9D9")
        dark_rim(g, sh_)
    else:
        sh_ = Shape().disc(64, 36, 25).disc(36, 74, 25).disc(92, 74, 25).fill("M 64 64 C 64 96 58 106 44 118 H 84 C 70 106 64 96 64 64 Z")
        lit(g, "s", sh_, "plum", bbox=(10, 10, 118, 118), shadow=None, gloss=True, hem="#B7A9D9")
        dark_rim(g, sh_)


sym("2660", "spade suit: a glossy dark plum spade with an upturned heart shape and a flared stem, edged with a lilac rim light")(lambda g: suit(g, "spade"))
sym("2665", "heart suit: a glossy red playing-card heart")(lambda g: suit(g, "heart"))
sym("2666", "diamond suit: a glossy red playing-card diamond with softly rounded corners")(lambda g: suit(g, "diamond"))
sym("2663", "club suit: a glossy dark plum club made of three round lobes and a flared stem, edged with a lilac rim light")(lambda g: suit(g, "club"))


@sym("265f", "chess pawn: a glossy dark plum pawn with a round head, a flat collar, a tapering body and a wide base, edged with a lilac rim light")
def _(g):
    sh_ = Shape().disc(64, 30, 20).fill(rr(42, 48, 44, 12, 6)).fill("M 50 58 C 52 78 46 90 36 100 H 92 C 82 90 76 78 78 58 Z").fill(rr(28, 98, 72, 18, 8))
    lit(g, "p", sh_, "plum", bbox=(28, 10, 100, 116), shadow=None, gloss=True, hem="#B7A9D9")
    dark_rim(g, sh_)


@sym("1f0cf", "joker card: a pearl playing card with a periwinkle edge showing a smiling jester in a purple and red three-pointed hat with gold bells and crisp J corner indices")
def _(g):
    P(g, rr(26, 6, 76, 116, 9), "pearl", hem=True, bbox=(26, 6, 102, 122), gloss=True)
    # Ruffled jester collar
    P(g, "M 42 96 L 50 91 L 57 99 L 64 89 L 71 99 L 78 91 L 86 96 L 84 108 H 44 Z", "red", sh=False, flat=True)
    P(g, circ(64, 75, 16), "skin", sh=False, flat=False)
    # Three-pointed jester hat raised cleanly clear of forehead and eyes
    P(g, "M 47 62 L 38 28 L 54 42 L 64 20 L 74 42 L 90 28 L 81 62 Q 64 57 47 62 Z", "purple", sh=True, gloss=True)
    P(g, "M 64 20 L 73 42 L 64 56 L 55 42 Z", "red", sh=False, flat=True)
    P(g, "M 47 62 Q 64 56 81 62 L 82 58 Q 64 52 46 58 Z", "gold", sh=False, flat=True)
    for x, y in ((38, 26), (64, 17), (90, 26)):
        P(g, circ(x, y, 4.4), "gold", sh=True)
    I(g, Shape().disc(58, 74, 2.2) + Shape().disc(70, 74, 2.2), INKC)
    I(g, "M 57 82 Q 64 88 71 82", "#E53650", w=2.4)
    # Crisp small J corner indices cleanly separated from artwork
    I(g, Shape().glyphs("J", 35, 18, 11, grow=0.35), "#E53650")
    I(g, Shape().glyphs("J", 93, 111, 11, grow=0.35).tf(R(180, 93, 111)), "#E53650")


@sym("1f004", "mahjong red dragon tile: a pearl tile with a green edge showing the bold red character zhong")
def _(g):
    P(g, rr(26, 14, 80, 106, 10), "green", bbox=(26, 14, 106, 120), gloss=True)
    P(g, rr(22, 8, 80, 104, 10), "pearl", hem=True, bbox=(22, 8, 102, 112), gloss=True)
    I(g, Shape().glyphs("中", 62, 60, 62, mode="box", grow=2.6), "#E53650")


@sym("1f3b4", "flower playing cards: a red hanafuda card with a pearl inner panel showing a pink plum blossom of five petals on a brown branch, with a dark lower label strip")
def _(g):
    P(g, rr(26, 6, 76, 116, 8), "red", bbox=(26, 6, 102, 122), gloss=True)
    P(g, rr(34, 14, 60, 80, 4), "pearl", sh=False, hem=True)
    L(g, "M 38 90 C 52 72 60 60 84 36", 4, "brown", sh=False, flat=True)
    for k in range(5):
        a = math.radians(-90 + 72 * k)
        P(g, circ(66 + 11 * math.cos(a), 52 + 11 * math.sin(a), 8), "pink", sh=False, flat=True)
    P(g, circ(66, 52, 5), "yellow", sh=False, flat=True)
    P(g, rr(34, 100, 60, 14, 3), "plum", sh=False, flat=True)


@sym("1f52b", "pistol: a simple semi-automatic handgun in left-facing side view with a brushed steel slide with rear serrations, front and rear sights and an ejection port, a dark frame with a trigger guard and trigger, and a textured dark grip raked gently back")
def _(g):
    P(g, rpoly([(78, 62), (110, 58), (114, 112), (84, 116)], [3, 6, 6, 6]), "slate", bbox=(78, 58, 114, 116), gloss=True, crown=0.6)
    for k in range(5):
        y = 72 + k * 9
        I(g, f"M {80 + (y - 62) * 0.11 + 3} {y + 1} L {110 + (y - 58) * 0.074 - 3} {y - 1}", "#1E1129", w=1.6, op=0.55)
    P(g, rr(24, 52, 88, 14, 4), "slate", sh=True, bbox=(24, 52, 112, 66), gloss=False)
    L(g, "M 52 65 C 50 90 74 92 80 82", 6, "slate", sh=True, bbox=(47, 62, 83, 92))
    P(g, rpoly([(64, 64), (71, 64), (69, 80), (66, 80)], 2), "steel", sh=False, flat=True)
    P(g, rr(10, 30, 104, 24, 7), "steel", bbox=(10, 30, 114, 54), gloss=True, crown=0.7)
    I(g, Shape().disc(17, 42, 3.4), "#26111F", op=0.9)
    P(g, rr(16, 25, 7, 7, 2), "steel", sh=True)
    P(g, rr(100, 25, 10, 7, 2), "steel", sh=True)
    P(g, rr(46, 37, 22, 7, 2.5), "slate", sh=False, flat=True)
    for x in range(86, 106, 4):
        I(g, f"M {x} 35 V 50", "#5C678F", w=1.8, op=0.8)
    I(g, "M 18 51 H 110", "#5C678F", w=1.6, op=0.5)
    HL(g, "M 22 36 H 80", 3.4, 0.7)
