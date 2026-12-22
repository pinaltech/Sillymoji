"""Sillymoji Extended set, wave 15 (Spec 27.2): the Animals & Nature flowers, drawn with the RGI plant kit
(scripts/world/animals/plant.py) so both sets share one petal and leaf style."""
from waves.wave1_games import *  # noqa: F401,F403
from animals.plant import _taper_branch, bloom, leaf_d, petals
from objlib import *  # noqa: F401,F403
from reg import sym

RAMPS["blackpetal"] = dict(highlight="#8674A6", core="#46365F", falloff="#33234A", deep="#1E1129", bounce="#7A4E94")
VEIN = "#0D696B"


def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def round_leaf(g, x0, y0, x1, y1, w, ramp="green"):
    d = leaf_d(x0, y0, x1, y1, w)
    P(g, Shape().fill(d, 5), ramp, sh=True, gloss=False)
    I(g, f"M {f(x0)} {f(y0)} L {f(x0 + (x1 - x0) * 0.8)} {f(y0 + (y1 - y0) * 0.8)}", VEIN, w=1.8, op=0.45)


@sym("2698", "flower: a pink five-petal flower with creased petals and a gold centre on a green stem with two leaves")
def _(g):
    cx, cy = 64, 46
    P(g, _taper_branch([(64.5, 120), (63, 104), (63, 84), (64, 60)], 8.5, 7), "green", sh=True, gloss=False)
    round_leaf(g, 63, 106, 98, 88, 12)
    round_leaf(g, 63, 113, 33, 98, 10, "leaf")
    P(g, petals(cx, cy, 5, 20, 16, 19), "pink", sh=True, bbox=(25, 7, 103, 85), gloss=False, crown=0.65)
    for i in range(5):
        p, c = -90 + i * 72, -54 + i * 72
        I(g, "M {} {} L {} {}".format(*map(f, (*polar(cx, cy, 13, c), *polar(cx, cy, 23.5, c)))), "#A01060", w=2.2, op=0.34)
        I(g, "M {} {} L {} {}".format(*map(f, (*polar(cx, cy, 13, p), *polar(cx, cy, 21, p)))), "#A01060", w=1.6, op=0.2)
    HL(g, arc(cx, cy, 32, 196, 222), 4, 0.4)
    P(g, circ(cx, cy, 11), "yellow", sh=True, bbox=(cx - 11, cy - 11, cx + 11, cy + 11), gloss=True, crown=0.65)


@sym("1f395", "bouquet of flowers: a leaning bunch of pink, orange and pearl blossoms in violet wrapping paper tied with a gold ribbon")
def _(g):
    g.xf = mm(T(4, 0.5), mm(R(-32, 64, 64), S(0.96, 0.96, 64, 64)))
    for x1, y1, w in ((22, 44, 11), (106, 44, 11), (40, 12, 11), (88, 12, 11)):
        round_leaf(g, 64, 64, x1, y1, w)
    back = "M 24 56 Q 44 46 64 50 Q 84 46 104 56 L 72 92 H 56 Z"
    P(g, Shape().fill(back, 5), "indigo", sh=True, gloss=False)
    for x, y, ramp, rot in ((64, 19, "white_petal", 8), (37, 34, "orange", -14), (91, 34, "pink", 20), (64, 40, "rose", 0), (49, 56, "pink", 30), (79, 56, "orange", -8)):
        bloom(g, x, y, 5, 9.5, 7.6, 9, ramp, "yellow", 5, rot=rot, gloss=False, hem=ramp == "white_petal")
    front = "M 24 56 Q 42 72 64 70 Q 86 72 104 56 L 73 92 Q 78 106 84 117 Q 64 123 44 117 Q 50 106 55 92 Z"
    P(g, Shape().fill(front, 5), "purple", sh=True, gloss=False, crown=0.6)
    I(g, "M 42 71 L 59 90 M 86 71 L 69 90 M 60 98 L 56 116 M 68 98 L 72 116", "#4C1E99", w=1.8, op=0.3)
    P(g, rr(52, 88, 24, 8.5, 4), "gold", sh=True, gloss=True)
    g.xf = None


def heart_petal_d(cx, cy):
    """Petal pointing up from (cx, cy): its tip sits r=13 from the centre, its notched top at r=47."""
    y = lambda r: f(cy - r)
    right = f"C {f(cx + 7)} {y(17)} {f(cx + 15.2)} {y(26)} {f(cx + 15.2)} {y(36)} C {f(cx + 15.2)} {y(43)} {f(cx + 11.5)} {y(47)} {f(cx + 7)} {y(47)} Q {f(cx + 2)} {y(47)} {f(cx)} {y(41.5)}"
    left = f"Q {f(cx - 2)} {y(47)} {f(cx - 7)} {y(47)} C {f(cx - 11.5)} {y(47)} {f(cx - 15.2)} {y(43)} {f(cx - 15.2)} {y(36)} C {f(cx - 15.2)} {y(26)} {f(cx - 7)} {y(17)} {f(cx)} {y(10)}"
    return f"M {f(cx)} {y(10)} {right} {left} Z"


@sym("1f3f6", "black rosette: seven black heart-shaped petals around a gold button on a rimmed gold disc")
def _(g):
    P(g, circ(64, 64, 56), "gold", sh=True, bbox=(8, 8, 120, 120), gloss=False, crown=0.6)
    P(g, circ(64, 64, 50), "yellow", sh=False, bbox=(14, 14, 114, 114), gloss=False, crown=0.5)
    sh = Shape()
    for i in range(7):
        sh = sh + Shape().fill(heart_petal_d(64, 64)).tf(R(i * 360 / 7, 64, 64))
    P(g, sh, "blackpetal", sh=True, bbox=(17, 17, 111, 111), gloss=False, crown=0.6)
    dark_rim(g, sh, op=0.45, k=(1.8, 2.2))
    P(g, circ(64, 64, 10), "gold", sh=True, bbox=(54, 54, 74, 74), gloss=True, crown=0.65)
