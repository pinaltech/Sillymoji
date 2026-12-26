"""Time: clocks, watches, hourglasses (31)."""
import math
from objlib import *
from reg import sym


def ticks(g, cx, cy, R, r0=None, minor=0.9):
    k = R / 46.0
    r0 = r0 or R * (35.0 / 46.0)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        q = i % 3 == 0
        x, y = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
        I(g, Shape().dot(x, y, (5.0 if q else 3.2) * max(k, 0.52)), INKC, op=0.9 if q else minor)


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
    # the hands carry the whole message: wide enough to fill a pixel at 16px, over dots that stay faint
    ticks(g, 64, 64, 46, r0=38.5, minor=0.55)
    hands(g, 64, 64, 46, h, m, wid=1.55, hl=19, ml=29.5, hub=3.2)


NAMES = {0: "twelve", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven"}
FULL = {12: "1f55b", 1: "1f550", 2: "1f551", 3: "1f552", 4: "1f553", 5: "1f554", 6: "1f555", 7: "1f556", 8: "1f557", 9: "1f558", 10: "1f559", 11: "1f55a"}
HALF = {12: "1f567", 1: "1f55c", 2: "1f55d", 3: "1f55e", 4: "1f55f", 5: "1f560", 6: "1f561", 7: "1f562", 8: "1f563", 9: "1f564", 10: "1f565", 11: "1f566"}
for _h in range(1, 13):
    for _m, _tab in ((0, FULL), (30, HALF)):
        sym(_tab[_h], f"round gold-rimmed clock with a pearl face showing {_h}:{_m:02d} with two thick plum hands and twelve dots")(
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


@sym("231a", "a teal wrist strap with two holes, a slate case with a crown, and a sky-glass face with plum hands and four hour dots")
def _(g):
    P(g, rr(45, 6, 38, 116, 13), "teal", bbox=(45, 6, 83, 122))
    for y in (108, 115):
        I(g, Shape().disc(63.5, y, 1.8), "#1E4B9E", op=0.5)
    P(g, rr(99, 54, 8, 18, 4), "slate", sh=False)
    dark_rim(g, rr(99, 54, 8, 18, 4), op=0.42, k=(1.2, 1.2))
    P(g, rr(25, 28, 76, 72, 22), "slate", bbox=(25, 28, 101, 100))
    dark_rim(g, rr(25, 28, 76, 72, 22), op=0.42, k=(1.7, 1.8))
    P(g, rr(34, 37, 58, 54, 15), "glass", sh=False, bbox=(34, 37, 92, 91))
    for dx, dy in ((0, -22), (23, 0), (0, 22), (-23, 0)):
        I(g, Shape().disc(63 + dx, 64 + dy, 1.7), INKC, op=0.9)
    hands(g, 63, 64, 26, 10, 10, wid=0.8, hl=15.0, ml=21.0, hub=3.4)
    HL(g, "M 40 50 Q 46 42 56 41", 3, 0.7)


def grip(g, knob, y0, y1, color):
    for x in (59, 64, 69):
        I(g, f"M {x} {y0 - 2} V {y1 + 2}", color, w=1.5, op=0.45, clip=knob)


@sym("23f1", "stopwatch: silver case, pearl face with a plum tick ring and a red sweeping hand, grooved crown and side button")
def _(g):
    P(g, rr(58, 14, 12, 12, 2), "steel", sh=False)
    P(g, rr(52, 7, 24, 10, 5), "steel", bbox=(52, 7, 76, 17))
    grip(g, rr(52, 7, 24, 10, 5), 7, 17, "#5C678F")
    P(g, Shape().fill(rr(92, 24, 12, 22, 5)).tf(R(40, 64, 72)), "steel")
    P(g, circ(64, 72, 47), "steel", bbox=(17, 25, 111, 119))
    P(g, circ(64, 72, 38), "pearl", sh=False, bbox=(26, 34, 102, 110))
    ticks(g, 64, 72, 38)
    a = math.radians(-35)
    I(g, Shape().line(64, 72, 64 + 23.5 * math.cos(a), 72 + 23.5 * math.sin(a), 4.4), "#E53650")
    I(g, Shape().disc(64, 72, 4.4), "#E53650")
    HL(g, arc(64, 72, 43, 200, 250), 3, 0.6)


@sym("23f2", "timer clock: orange round case with a pearl face, a red countdown wedge and a grooved knob on top")
def _(g):
    P(g, rr(52, 6, 24, 14, 6), "orange", bbox=(52, 6, 76, 20))
    grip(g, rr(52, 6, 24, 14, 6), 6, 20, "#A83A1E")
    P(g, circ(64, 68, 50), "orange", bbox=(14, 18, 114, 118))
    P(g, circ(64, 68, 39), "pearl", sh=False, bbox=(25, 29, 103, 107))
    d = f"M 64 68 L 64 43.5 {arc(64, 68, 24.5, -90, 20, move=False)} Z"
    P(g, d, "red", sh=False, flat=True)
    ticks(g, 64, 68, 39)
    I(g, Shape().disc(64, 68, 4.4), INKC)


@sym("1f570", "mantelpiece clock: arched wooden case on a grooved base, gold-rimmed pearl face and a small window with a gold pendulum")
def _(g):
    base = rr(22, 102, 84, 16, 7)
    P(g, base, "wood", bbox=(22, 102, 106, 118))
    I(g, "M 20 111.5 H 108", "#6E3A26", w=1.6, op=0.4, clip=base)
    P(g, "M 32 104 V 56 C 32 14 96 14 96 56 V 104 Z", "wood", bbox=(32, 14, 96, 104))
    P(g, circ(64, 56, 28), "gold", bbox=(36, 28, 92, 84))
    P(g, circ(64, 56, 22), "pearl", sh=False, bbox=(42, 34, 86, 78))
    ticks(g, 64, 56, 22)
    hands(g, 64, 56, 22, 10, 10, wid=0.65, hl=10.5, ml=13, hub=2.8)
    P(g, rr(46, 86, 36, 14, 6), "plum", sh=False, flat=True)
    I(g, "M 64 85 V 93", "#E38D1E", w=1.8, clip=rr(46, 86, 36, 14, 6))
    P(g, circ(64, 94, 4), "gold", sh=False)


def glass_body():
    return "M 34 18 H 94 C 94 48 73 58 73 64 C 73 70 94 80 94 110 H 34 C 34 80 55 70 55 64 C 55 58 34 48 34 18 Z"


def hourglass_caps(g):
    for y, seam in ((8, 17.5), (106, 110.5)):
        P(g, rr(24, y, 80, 14, 7), "wood", bbox=(24, y, 104, y + 14), shadow=PAPER_SHADE)
        I(g, f"M 22 {seam} H 106", "#6E3A26", w=1.6, op=0.4, clip=rr(24, y, 80, 14, 7))


@sym("231b", "hourglass with grooved wooden plates, blue glass bulbs and a full golden sand pile at the bottom")
def _(g):
    gb = glass_body()
    P(g, gb, "glass", bbox=(34, 18, 94, 110), crown=0.7)
    P(g, "M 30 110 V 100 C 46 94 56 82 64 78 C 72 82 82 94 98 100 V 110 Z", "sand", sh=False, clip=gb)
    soft(g, Shape().stroke("M 41.4 29 Q 42.6 40 50.6 49", 3.2), "#FFFFFF", 0.7, 0.9, clip=gb)
    hourglass_caps(g)


@sym("23f3", "hourglass with grooved wooden plates, blue glass bulbs, sand left on top and a thin golden stream falling")
def _(g):
    gb = glass_body()
    P(g, gb, "glass", bbox=(34, 18, 94, 110), crown=0.7)
    I(g, Shape().line(64, 62, 64, 96, 3.4), "#E2B25E")
    P(g, "M 30 34 Q 64 40 98 34 C 94 48 76 54 66 64 H 62 C 52 54 34 48 30 34 Z", "sand", sh=False, clip=gb)
    P(g, "M 30 110 V 104 C 46 102 56 94 64 91 C 72 94 82 102 98 104 V 110 Z", "sand", sh=False, clip=gb)
    soft(g, Shape().stroke("M 41.4 29 Q 42.6 40 50.6 49", 3.2), "#FFFFFF", 0.7, 0.9, clip=gb)
    hourglass_caps(g)

