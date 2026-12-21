"""Time: clocks, watches, hourglasses (31)."""
import math
from objlib import *
from reg import sym


def ticks(g, cx, cy, R, full=True):
    k = R / 46.0
    r0 = R * (35.0 / 46.0)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        q = i % 3 == 0
        x, y = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
        I(g, Shape().dot(x, y, (5.0 if q else 3.2) * max(k, 0.52)), INKC, op=0.9)


def hands(g, cx, cy, R, h, m, hc=INKC, wid=1.0, hl=None, ml=None, hub=None):
    am = math.radians(m * 6 - 90)
    ah = math.radians((h % 12) * 30 + m * 0.5 - 90)
    hl = R * (21.0 / 46.0) if hl is None else hl
    ml = R * (29.0 / 46.0) if ml is None else ml
    hub = min(4.6, max(2.8, R * 0.1)) if hub is None else hub
    I(g, Shape().line(cx, cy, cx + hl * math.cos(ah), cy + hl * math.sin(ah), 6.2 * wid), hc)
    I(g, Shape().line(cx, cy, cx + ml * math.cos(am), cy + ml * math.sin(am), 4.8 * wid), hc)
    I(g, Shape().disc(cx, cy, hub), "#E38D1E")


def clock(g, h, m):
    P(g, circ(64, 64, 55), "gold", bbox=(9, 9, 119, 119))
    P(g, circ(64, 64, 46), "pearl", sh=False, bbox=(18, 18, 110, 110))
    I(g, Shape().ring(64, 64, 46.5, 1.6), "#A64E29", op=0.45)
    HL(g, arc(64, 64, 51, 200, 260), 3.2, 0.6)
    ticks(g, 64, 64, 46)
    hands(g, 64, 64, 46, h, m)


NAMES = {0: "twelve", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven"}
FULL = {12: "1f55b", 1: "1f550", 2: "1f551", 3: "1f552", 4: "1f553", 5: "1f554", 6: "1f555", 7: "1f556", 8: "1f557", 9: "1f558", 10: "1f559", 11: "1f55a"}
HALF = {12: "1f567", 1: "1f55c", 2: "1f55d", 3: "1f55e", 4: "1f55f", 5: "1f560", 6: "1f561", 7: "1f562", 8: "1f563", 9: "1f564", 10: "1f565", 11: "1f566"}
for _h in range(1, 13):
    for _m, _tab in ((0, FULL), (30, HALF)):
        sym(_tab[_h], f"round gold-rimmed clock with a pearl face showing {_h}:{_m:02d} with plum hands and twelve tick dots")(
            (lambda h, m: lambda g: clock(g, h, m))(_h, _m))


@sym("23f0", "red alarm clock with two gold bells, a pearl face with plum hands and little feet")
def _(g):
    for dx in (-1, 1):
        x = 64 + dx * 36
        P(g, Shape().fill(ell(x, 30, 19, 12)).tf(R(dx * 40, x, 30)), "gold", bbox=(x - 20, 14, x + 20, 46))
    I(g, Shape().line(64, 20, 64, 26, 4), "#A64E29")
    for dx in (-1, 1):
        L(g, f"M {64 + dx * 22} 106 L {64 + dx * 31} 119", 7.5, "gold")
    P(g, circ(64, 70, 45), "red", bbox=(19, 25, 109, 115))
    P(g, circ(64, 70, 34), "pearl", sh=False, bbox=(30, 36, 98, 104))
    ticks(g, 64, 70, 34)
    hands(g, 64, 70, 34, 10, 10, wid=0.85)
    HL(g, arc(64, 70, 40, 195, 245), 3.2, 0.5)


@sym("231a", "wristwatch: teal strap, slate case and a sky-glass face with plum hands")
def _(g):
    P(g, rr(45, 6, 38, 116, 13), "teal", bbox=(45, 6, 83, 122))
    P(g, rr(99, 54, 8, 18, 4), "slate", sh=False)
    P(g, rr(25, 28, 76, 72, 22), "slate", bbox=(25, 28, 101, 100))
    P(g, rr(34, 37, 58, 54, 15), "glass", sh=False, bbox=(34, 37, 92, 91))
    hands(g, 63, 64, 26, 10, 10, wid=0.8, hl=15.0, ml=21.0, hub=3.4)
    HL(g, "M 40 50 Q 46 42 56 41", 3, 0.7)


@sym("23f1", "stopwatch: silver case, pearl face with a plum tick ring and a red sweeping hand, crown and side button")
def _(g):
    P(g, rr(52, 7, 24, 10, 5), "steel", bbox=(52, 7, 76, 17))
    P(g, rr(58, 14, 12, 12, 2), "steel", sh=False)
    P(g, Shape().fill(rr(92, 24, 12, 22, 5)).tf(R(40, 64, 72)), "steel", bbox=(84, 18, 110, 44))
    P(g, circ(64, 72, 47), "steel", bbox=(17, 25, 111, 119))
    P(g, circ(64, 72, 38), "pearl", sh=False, bbox=(26, 34, 102, 110))
    ticks(g, 64, 72, 38)
    a = math.radians(-35)
    I(g, Shape().line(64, 72, 64 + 23.5 * math.cos(a), 72 + 23.5 * math.sin(a), 4.4), "#E53650")
    I(g, Shape().disc(64, 72, 4.4), "#E53650")
    HL(g, arc(64, 72, 43, 200, 250), 3, 0.6)


@sym("23f2", "timer clock: orange round case with a pearl face, a red countdown wedge and a knob on top")
def _(g):
    P(g, rr(52, 6, 24, 14, 6), "orange", bbox=(52, 6, 76, 20))
    P(g, circ(64, 68, 50), "orange", bbox=(14, 18, 114, 118))
    P(g, circ(64, 68, 39), "pearl", sh=False, bbox=(25, 29, 103, 107))
    d = f"M 64 68 L 64 43.5 {arc(64, 68, 24.5, -90, 20, move=False)} Z"
    P(g, d, "red", sh=False, flat=True)
    ticks(g, 64, 68, 39)
    I(g, Shape().disc(64, 68, 4.4), INKC)
    HL(g, arc(64, 68, 45, 205, 250), 3, 0.5)


@sym("1f570", "mantelpiece clock: arched wooden case on a base, gold-rimmed pearl face and a small pendulum window")
def _(g):
    P(g, rr(22, 102, 84, 16, 7), "wood", bbox=(22, 102, 106, 118))
    P(g, "M 32 104 V 56 C 32 14 96 14 96 56 V 104 Z", "wood", bbox=(32, 14, 96, 104))
    P(g, circ(64, 56, 28), "gold", bbox=(36, 28, 92, 84))
    P(g, circ(64, 56, 22), "pearl", sh=False, bbox=(42, 34, 86, 78))
    ticks(g, 64, 56, 22)
    hands(g, 64, 56, 22, 10, 10, wid=0.65, hl=11.5, ml=14.2, hub=2.8)
    P(g, rr(46, 86, 36, 14, 6), "plum", sh=False, flat=True)
    P(g, circ(64, 93, 4.6), "gold", sh=False)
    HL(g, "M 42 44 Q 45 30 56 24", 2.8, 0.45)


def glass_body():
    return "M 34 24 H 94 C 94 50 73 58 73 64 C 73 70 94 78 94 104 H 34 C 34 78 55 70 55 64 C 55 58 34 50 34 24 Z"


@sym("231b", "hourglass with wooden plates, blue glass bulbs and a full golden sand pile at the bottom")
def _(g):
    gb = glass_body()
    P(g, rr(24, 8, 80, 14, 7), "wood", bbox=(24, 8, 104, 22))
    P(g, rr(24, 106, 80, 14, 7), "wood", bbox=(24, 106, 104, 120))
    P(g, gb, "glass", bbox=(34, 24, 94, 104), crown=0.7)
    P(g, "M 30 104 L 38 98 C 50 88 58 80 64 78 C 70 80 78 88 90 98 L 98 104 Z", "sand", sh=False, clip=gb)
    P(g, "M 58 28 H 70 C 68 36 66 46 64 52 C 62 46 60 36 58 28 Z", "sand", sh=False, clip=gb)
    HL(g, "M 41 30 Q 42 46 52 56", 3.2, 0.7)


@sym("23f3", "hourglass with wooden plates, blue glass bulbs, sand left on top and a thin golden stream falling")
def _(g):
    gb = glass_body()
    P(g, rr(24, 8, 80, 14, 7), "wood", bbox=(24, 8, 104, 22))
    P(g, rr(24, 106, 80, 14, 7), "wood", bbox=(24, 106, 104, 120))
    P(g, gb, "glass", bbox=(34, 24, 94, 104), crown=0.7)
    P(g, "M 30 24 H 98 C 96 38 80 48 69 58 H 59 C 48 48 32 38 30 24 Z", "sand", sh=False, clip=gb)
    I(g, Shape().line(64, 60, 64, 92, 3.4), "#E2B25E")
    P(g, "M 30 104 L 44 100 C 54 98 58 94 64 92 C 70 94 74 98 84 100 L 98 104 Z", "sand", sh=False, clip=gb)
    HL(g, "M 41 30 Q 42 46 52 56", 3.2, 0.7)
