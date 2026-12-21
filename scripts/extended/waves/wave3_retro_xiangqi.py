"""Sillymoji Extended set, wave 3 (Spec 27.2): power/UI/retro tech, hands/faces/figures, alchemy, vehicles & objects, checkboxes/flags/crosses, Xiangqi."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d, kanji
from waves.wave2_board_astro import Z, ln, strk, pol, gear_d, crescent_d  # noqa: F401
from objlib import *  # noqa: F401,F403
from reg import sym





# ------------------------------------------------------------------------------ 1. power, UI & retro tech
@sym("23fb", "power symbol: a thick green open ring with a vertical bar through the gap at the top")
def _(g):
    Z(g, strk(arc(64, 68, 42, -50, 230), 12) + ln(64, 14, 64, 62, 12), "green", bbox=(14, 10, 114, 114))


@sym("23fe", "power sleep symbol: a plump blue crescent moon with a small gold star")
def _(g):
    P(g, crescent_d(64, 66, 50, 92, 42), "blue", sh=False, bbox=(14, 16, 86, 116), gloss=True, crown=0.6)
    P(g, star_d(98, 36, 14, 0.5, 4, 2), "yellow", sh=False, bbox=(84, 22, 112, 50), gloss=True)


@sym("23ff", "observer eye symbol: a pearl almond eye with a blue iris, plum pupil and a bright catchlight")
def _(g):
    P(g, "M 6 64 Q 64 2 122 64 Q 64 126 6 64 Z", "pearl", hem=True, sh=False, bbox=(6, 20, 122, 108), gloss=False)
    ball(g, 64, 64, 28, "blue", sh=False, crown=0.5)
    P(g, circ(64, 64, 12), "plum", sh=False, bbox=(52, 52, 76, 76), gloss=False, flat=True)
    P(g, circ(72, 56, 5), "pearl", sh=False, bbox=(67, 51, 77, 61), gloss=False, flat=True)


@sym("2325", "option key: a blue option-key glyph made of a bent line with a short bar at the top right")
def _(g):
    Z(g, strk("M 14 30 H 44 L 80 98 H 114", 12) + ln(70, 30, 114, 30, 12), "blue", bbox=(8, 24, 120, 104))


@sym("2387", "alternative key: a blue key glyph with a line branching into two arrowed paths to the right")
def _(g):
    s = strk("M 12 64 H 44 L 70 34 H 104", 11) + strk("M 44 64 L 70 94 H 104", 11)
    for y in (34, 94):
        s = s + strk(f"M 94 {y - 11} L 108 {y} L 94 {y + 11}", 9)
    Z(g, s, "blue", bbox=(8, 20, 120, 108))


@sym("1f5b3", "old personal computer: a cream beige desktop case under a boxy CRT monitor showing a green prompt")
def _(g):
    P(g, rr(14, 86, 100, 28, 6), "cream", hem=True, sh=True, bbox=(14, 86, 114, 114), gloss=True)
    P(g, rr(76, 96, 28, 5, 2.5), "plum", sh=False, bbox=(76, 96, 104, 101), gloss=False, flat=True)
    P(g, circ(26, 100, 3.5), "green", sh=False, bbox=(22, 96, 30, 104), gloss=True)
    P(g, rr(24, 8, 80, 76, 12), "cream", hem=True, sh=True, bbox=(24, 8, 104, 84), gloss=True)
    P(g, rr(34, 18, 60, 52, 8), "navy", sh=False, bbox=(34, 18, 94, 70), gloss=True)
    I(g, "M 44 34 L 54 42 L 44 50", "#5CEAD4", w=4)
    I(g, "M 60 52 H 76", "#5CEAD4", w=4)


@sym("1f5b4", "hard disk: a steel hard-drive case seen from above with a silver platter, a pivoting arm and a green status light")
def _(g):
    P(g, rr(10, 22, 108, 84, 12), "steel", hem=True, sh=True, bbox=(10, 22, 118, 106), gloss=True)
    ball(g, 54, 64, 30, "silver", sh=False, crown=0.5)
    P(g, circ(54, 64, 8), "slate", sh=False, bbox=(46, 56, 62, 72), gloss=False, flat=True)
    P(g, "M 98 34 L 104 38 L 62 70 L 58 64 Z", "slate", sh=True, bbox=(58, 34, 104, 70), gloss=True, r=1.5)
    P(g, circ(104, 94, 4), "green", sh=False, bbox=(100, 90, 108, 98), gloss=True)


@sym("1f580", "telephone on top of modem: a red desk phone with a handset resting on a cream modem box with green indicator lights")
def _(g):
    P(g, rr(12, 76, 104, 36, 8), "cream", hem=True, sh=True, bbox=(12, 76, 116, 112), gloss=True)
    for i, x in enumerate((28, 44, 60)):
        P(g, circ(x, 94, 4), "green" if i != 1 else "yellow", sh=False, bbox=(x - 4, 90, x + 4, 98), gloss=True)
    P(g, rr(26, 50, 76, 28, 8), "red", sh=True, bbox=(26, 50, 102, 78), gloss=True)
    P(g, rr(20, 30, 88, 16, 8), "red", sh=True, bbox=(20, 30, 108, 46), gloss=True)
    P(g, rr(14, 34, 14, 22, 5), "red", sh=False, bbox=(14, 34, 28, 56), gloss=True)
    P(g, rr(100, 34, 14, 22, 5), "red", sh=False, bbox=(100, 34, 114, 56), gloss=True)
    for x in (48, 64, 80):
        I(g, Shape().disc(x, 64, 4), "#FFE3EE", op=0.9)


@sym("1f5d4", "desktop window: a pearl application window with a blue title bar, three round buttons and soft content lines")
def _(g):
    P(g, rr(10, 16, 108, 96, 12), "pearl", hem=True, sh=True, bbox=(10, 16, 118, 112), gloss=False)
    P(g, "M 10 28 Q 10 16 22 16 H 106 Q 118 16 118 28 V 38 H 10 Z", "blue", sh=False, bbox=(10, 16, 118, 38), gloss=True)
    for x, c in ((24, "red"), (38, "yellow"), (52, "green")):
        P(g, circ(x, 27, 4.5), c, sh=False, bbox=(x - 5, 22, x + 5, 32), gloss=False, flat=True)
    P(g, rr(22, 50, 52, 40, 5), "glass", sh=False, bbox=(22, 50, 74, 90), gloss=False, flat=True)
    for y, w in ((52, 24), (66, 20), (80, 14)):
        I(g, Shape().line(84, y, 84 + w, y, 6), "#9CA8D6", op=0.9)


def horn(g, ox=0):
    P(g, rr(30 + ox, 76, 14, 30, 5), "slate", sh=True, bbox=(30 + ox, 76, 44 + ox, 106), gloss=True)
    P(g, rr(14 + ox, 46, 24, 34, 6), "red", sh=True, bbox=(14 + ox, 46, 38 + ox, 80), gloss=True)
    P(g, f"M {36 + ox} 46 L {86 + ox} 18 Q {94 + ox} 14 {94 + ox} 24 V 96 Q {94 + ox} 106 {86 + ox} 102 L {36 + ox} 80 Z", "red", sh=True, bbox=(36 + ox, 14, 94 + ox, 106), gloss=True, r=2)
    P(g, rr(86 + ox, 18, 12, 82, 6), "yellow", sh=False, bbox=(86 + ox, 18, 98 + ox, 100), gloss=True)


@sym("1f56b", "bullhorn: a red megaphone with a gold flared rim, a body and a slate handle")
def _(g):
    horn(g, 4)


@sym("1f56c", "bullhorn with sound waves: a red megaphone with three gold curved sound waves in front of its rim")
def _(g):
    horn(g, -14)
    for i, r_ in enumerate((14, 28, 42)):
        Z(g, strk(arc(88, 60, r_, -45, 45), 8), "yellow", bbox=(80, 10, 126, 110))


def bell(g, cx=64, cy=0, s=1.0):
    P(g, f"M {cx - 28 * s} {cy + 80 * s} C {cx - 20 * s} {cy + 66 * s} {cx - 22 * s} {cy + 52 * s} {cx - 22 * s} {cy + 40 * s} C {cx - 22 * s} {cy + 20 * s} {cx - 10 * s} {cy + 10 * s} {cx} {cy + 10 * s} C {cx + 10 * s} {cy + 10 * s} {cx + 22 * s} {cy + 20 * s} {cx + 22 * s} {cy + 40 * s} C {cx + 22 * s} {cy + 52 * s} {cx + 20 * s} {cy + 66 * s} {cx + 28 * s} {cy + 80 * s} Z",
      "gold", sh=True, bbox=(cx - 28 * s, cy + 10 * s, cx + 28 * s, cy + 80 * s), gloss=True)
    P(g, rr(cx - 34 * s, cy + 76 * s, 68 * s, 11 * s, 5.5 * s), "gold", sh=True, bbox=(cx - 34 * s, cy + 76 * s, cx + 34 * s, cy + 87 * s), gloss=True)
    P(g, circ(cx, cy + 96 * s, 8 * s), "gold", sh=True, bbox=(cx - 8 * s, cy + 88 * s, cx + 8 * s, cy + 104 * s), gloss=True)
    P(g, circ(cx, cy + 8 * s, 6 * s), "gold", sh=False, bbox=(cx - 6 * s, cy + 2 * s, cx + 6 * s, cy + 14 * s), gloss=True)


@sym("1f56d", "ringing bell: a gold bell with a clapper and curved motion arcs on both sides")
def _(g):
    bell(g, 64, 8, 1.0)
    for a0, a1 in ((150, 210), (-30, 30)):
        Z(g, strk(arc(64, 60, 56, a0, a1), 7), "orange", bbox=(4, 20, 124, 100))


@sym("1f584", "envelope with lightning: a pearl envelope with a slate flap and a yellow lightning bolt across its corner")
def _(g):
    P(g, rr(8, 26, 104, 72, 10), "pearl", hem=True, sh=True, bbox=(8, 26, 112, 98), gloss=False)
    I(g, "M 14 34 L 60 68 L 106 34", "#9CA8D6", w=5)
    P(g, bolt_d(98, 82, 1.25), "yellow", sh=True, bbox=(70, 52, 126, 118), gloss=True)


@sym("1f585", "flying envelope: a pearl envelope with two feathery wings and soft speed lines")
def _(g):
    for sx in (-1, 1):
        P(g, f"M {64 + sx * 22} 52 C {64 + sx * 44} 30 {64 + sx * 54} 36 {64 + sx * 60} 24 C {64 + sx * 64} 46 {64 + sx * 52} 64 {64 + sx * 22} 76 Z", "storm", sh=True, bbox=(4, 24, 124, 76), gloss=True)
    g.xf = R(-8, 64, 66)
    P(g, rr(36, 50, 56, 40, 7), "pearl", hem=True, sh=True, bbox=(36, 50, 92, 90), gloss=False)
    I(g, "M 40 56 L 64 74 L 88 56", "#9CA8D6", w=3.6)
    g.xf = None
    for y, x0 in ((100, 40), (110, 54), (118, 70)):
        Z(g, ln(x0, y, x0 + 22, y, 5), "steel", bbox=(x0, y - 3, x0 + 22, y + 3))


# ------------------------------------------------------------------------------ 2. hands, faces & figures
@sym("263b", "black smiling face: a glossy plum-black ball with two yellow oval eyes and a wide yellow smile")
def _(g):
    ball(g, 64, 64, 56, "plum", sh=False, crown=0.5)
    for x in (44, 84):
        P(g, ell(x, 50, 7, 10), "yellow", sh=False, bbox=(x - 7, 40, x + 7, 60), gloss=False, flat=True)
    Z(g, strk("M 32 74 Q 64 112 96 74", 8), "yellow", bbox=(28, 70, 100, 100))


@sym("1f5e2", "lips: plump rose-red lips with a gentle cupid's bow, a plum mouth line and soft highlights")
def _(g):
    P(g, "M 8 64 C 28 50 44 34 64 48 C 84 34 100 50 120 64 C 100 70 82 72 64 72 C 46 72 28 70 8 64 Z", "red", sh=True, bbox=(8, 36, 120, 72), gloss=True, r=2)
    P(g, "M 8 64 C 40 72 88 72 120 64 C 104 98 82 108 64 108 C 46 108 24 98 8 64 Z", "rose", sh=True, bbox=(8, 64, 120, 108), gloss=True, r=2)
    I(g, "M 12 64 C 40 71 88 71 116 64", INK, w=3)


def fingers(g, specs, ramp="yellow"):
    for x, top, w, rot in specs:
        P(g, Shape().fill(rr(x, top, w, 70 - top, w / 2)).tf(R(rot, x + w / 2, 70)), ramp, sh=True, gloss=True)


def raised(g, mirror):
    g.xf = S(-1, 1, 64, 64) if mirror else None
    fingers(g, ((36, 22, 14, -4), (52, 12, 14, 0), (68, 18, 14, 3), (84, 34, 13, 8)))
    P(g, Shape().fill(rr(10, 62, 40, 15, 7.5)).tf(R(-38, 34, 70)), "yellow", sh=True, gloss=True)
    P(g, rr(34, 54, 62, 58, 22), "yellow", sh=True, bbox=None, gloss=True)
    for x in (43, 59, 75):
        I(g, Shape().stroke(f"M {x - 4} 66 Q {x} 62 {x + 4} 66", 2.4), "#C9483B", op=0.5)
    g.xf = None


sym("1f591", "reversed raised hand: the back of an open yellow hand with four fingers and a thumb pointing to the right")(lambda g: raised(g, True))


def thumb_hand(g, flip_v, mirror):
    m = (1, 0, 0, 1, 0, 0)
    if mirror:
        m = mm(S(-1, 1, 64, 64), m)
    if flip_v:
        m = mm(S(1, -1, 64, 64), m)
    g.xf = m
    P(g, rr(8, 62, 22, 48, 7), "blue", sh=True, gloss=True)
    P(g, rr(28, 56, 66, 54, 18), "yellow", sh=True, gloss=True)
    P(g, rr(34, 10, 20, 56, 10), "yellow", sh=True, gloss=True)
    for y in (72, 85, 98):
        I(g, Shape().stroke(f"M 62 {y} H 90", 2.6), "#C9483B", op=0.5)
    g.xf = None


sym("1f592", "reversed thumbs up: a yellow fist with a raised thumb and blue cuff, mirrored so the thumb is on the right")(lambda g: thumb_hand(g, False, True))
sym("1f593", "reversed thumbs down: a yellow fist with a lowered thumb and blue cuff, mirrored so the thumb is on the right")(lambda g: thumb_hand(g, True, True))


@sym("1f594", "reversed victory hand: a yellow fist from behind with index and middle fingers raised in a V and a blue cuff")
def _(g):
    g.xf = S(-1, 1, 64, 64)
    P(g, rr(8, 64, 22, 48, 7), "blue", sh=True, gloss=True)
    fingers(g, ((40, 8, 15, -9), (62, 8, 15, 9)))
    P(g, rr(30, 58, 64, 54, 18), "yellow", sh=True, gloss=True)
    P(g, Shape().fill(rr(64, 70, 30, 13, 6.5)), "yellow", sh=True, gloss=True)
    for y in (90, 102):
        I(g, Shape().stroke(f"M 60 {y} H 90", 2.6), "#C9483B", op=0.5)
    g.xf = None


@sym("1f58f", "turned OK hand: a yellow OK gesture with a thumb-and-index ring and three fingers, rotated half a turn")
def _(g):
    g.xf = R(180, 64, 64)
    fingers(g, ((60, 10, 13, 8), (74, 16, 13, 14), (88, 28, 12, 20)))
    P(g, rr(30, 58, 64, 54, 20), "yellow", sh=True, gloss=True)
    Z(g, Shape().ring(48, 46, 17, 11), "yellow", sh=True)
    g.xf = None


def manicule(g, mode):
    m = {"r": None, "l": S(-1, 1, 64, 64), "d": R(90, 64, 64)}[mode]
    g.xf = m
    P(g, rr(6, 46, 24, 46, 6), "blue", sh=True, gloss=True)
    P(g, rr(26, 52, 50, 42, 15), "yellow", sh=True, gloss=True)
    P(g, rr(60, 52, 58, 15, 7.5), "yellow", sh=True, gloss=True)
    P(g, rr(52, 40, 28, 15, 7.5), "yellow", sh=True, gloss=True)
    for y in (70, 80, 90):
        I(g, Shape().stroke(f"M 58 {y} H 76", 2.4), "#C9483B", op=0.5)
    g.xf = None


sym("261c", "white left pointing index: a yellow hand with a blue cuff and one long finger pointing left")(lambda g: manicule(g, "l"))
sym("261e", "white right pointing index: a yellow hand with a blue cuff and one long finger pointing right")(lambda g: manicule(g, "r"))
sym("261f", "white down pointing index: a yellow hand with a blue cuff and one long finger pointing down")(lambda g: manicule(g, "d"))


def stick(g, kind):
    m = None
    if kind == "left":
        m = R(-16, 64, 116)
    elif kind == "right":
        m = R(16, 64, 116)
    g.xf = m
    P(g, circ(64, 20, 12), "blue", sh=False, gloss=True, bbox=(52, 8, 76, 32))
    Z(g, ln(64, 36, 64, 74, 10), "blue")
    if kind == "up":
        Z(g, strk("M 64 48 L 38 22", 10) + strk("M 64 48 L 90 22", 10), "blue")
    else:
        Z(g, strk("M 64 48 L 38 66", 10) + strk("M 64 48 L 90 66", 10), "blue")
    if kind == "dress":
        P(g, rpoly([(64, 40), (92, 96), (36, 96)], 4), "pink", sh=False, gloss=True)
        Z(g, ln(54, 100, 54, 118, 9) + ln(74, 100, 74, 118, 9), "blue")
    else:
        Z(g, strk("M 64 74 L 44 114", 10) + strk("M 64 74 L 84 114", 10), "blue")
    g.xf = None


for _k, _cp, _n in (("plain", 0x1FBC5, "stick figure"), ("up", 0x1FBC6, "stick figure with arms raised"), ("left", 0x1FBC7, "stick figure leaning left"),
                    ("right", 0x1FBC8, "stick figure leaning right"), ("dress", 0x1FBC9, "stick figure with dress")):
    sym(f"{_cp:x}", f"{_n}: a simple figure made of a round head and thick rounded blue limbs")(lambda g, k=_k: stick(g, k))


# ------------------------------------------------------------------------------ 3. alchemy
def tri(g, up, bar, ramp):
    pts = [(64, 14), (116, 102), (12, 102)] if up else [(12, 26), (116, 26), (64, 114)]
    s = Shape().stroke(rpoly(pts, 5), 11)
    if bar:
        y = 78 if up else 50
        x = 22 if up else 22
        s = s + ln(26 if up else 28, y, 102 if up else 100, y, 10)
    Z(g, s, ramp)


sym("1f701", "alchemical symbol for air: a sky-blue upward triangle crossed by a horizontal bar")(lambda g: tri(g, True, True, "teal"))
sym("1f702", "alchemical symbol for fire: a bold orange upward triangle")(lambda g: tri(g, True, False, "orange"))
sym("1f703", "alchemical symbol for earth: a brown downward triangle crossed by a horizontal bar")(lambda g: tri(g, False, True, "brown"))
sym("1f704", "alchemical symbol for water: a blue downward triangle")(lambda g: tri(g, False, False, "blue"))


@sym("1f71a", "alchemical symbol for gold: a gold ring with a centre dot, like a small sun")
def _(g):
    Z(g, Shape().ring(64, 64, 44, 12), "gold", bbox=(14, 14, 114, 114))
    P(g, circ(64, 64, 10), "gold", sh=False, bbox=(54, 54, 74, 74), gloss=True)


@sym("1f71b", "alchemical symbol for silver: a silver crescent moon")
def _(g):
    P(g, crescent_d(60, 64, 52, 90, 44), "silver", sh=False, bbox=(8, 12, 80, 116), gloss=True, crown=0.6)


@sym("1f70d", "alchemical symbol for sulfur: a yellow upward triangle over a cross")
def _(g):
    Z(g, Shape().stroke(rpoly([(64, 8), (108, 68), (20, 68)], 4), 10) + ln(64, 68, 64, 118, 10) + ln(44, 96, 84, 96, 10), "yellow")


@sym("1f714", "alchemical symbol for salt: a steel ring bisected by a horizontal bar")
def _(g):
    Z(g, Shape().ring(64, 64, 44, 11) + ln(20, 64, 108, 64, 11), "steel", bbox=(14, 14, 114, 114))


# ------------------------------------------------------------------------------ 4. vehicles, weather & objects
@sym("1f6f1", "oncoming fire engine: a red fire truck seen head-on with a glass windscreen, gold lamps, roof ladder and siren lights")
def _(g):
    P(g, rr(22, 10, 84, 10, 5), "silver", sh=True, bbox=(22, 10, 106, 20), gloss=True)
    P(g, rr(18, 22, 92, 74, 14), "red", sh=True, bbox=(18, 22, 110, 96), gloss=True)
    P(g, rr(28, 30, 72, 28, 8), "glass", sh=False, bbox=(28, 30, 100, 58), gloss=True)
    P(g, rr(44, 68, 40, 16, 5), "slate", sh=False, bbox=(44, 68, 84, 84), gloss=True)
    for x in (30, 98):
        P(g, circ(x, 76, 7), "yellow", sh=False, bbox=(x - 7, 69, x + 7, 83), gloss=True)
    for x, c in ((34, "blue"), (94, "blue")):
        P(g, rr(x - 8, 2, 16, 8, 4), c, sh=False, bbox=(x - 8, 2, x + 8, 10), gloss=True)
    P(g, rr(14, 92, 100, 14, 6), "storm", sh=True, bbox=(14, 92, 114, 106), gloss=True)
    for x in (26, 102):
        P(g, rr(x - 7, 100, 14, 20, 5), "plum", sh=False, bbox=(x - 7, 100, x + 7, 120), gloss=True)


@sym("1f6e6", "military airplane: a steel fighter jet seen from above with swept wings, tailplanes and a glass cockpit")
def _(g):
    R_ = [(64, 6), (70, 30), (72, 50), (120, 94), (120, 106), (72, 92), (70, 108), (86, 118), (86, 124), (64, 118)]
    pts = R_ + [(128 - x, y) for x, y in reversed(R_[1:-1])]
    P(g, rpoly(pts, 2.5), "steel", hem=True, sh=False, bbox=(8, 6, 120, 124), gloss=True)
    P(g, ell(64, 40, 6, 14), "glass", sh=False, bbox=(58, 26, 70, 54), gloss=True)
    P(g, rr(61, 60, 6, 42, 3), "slate", sh=False, bbox=(61, 60, 67, 102), gloss=False, flat=True)


def wheel(g, x, y, r=11):
    P(g, circ(x, y, r), "plum", sh=True, bbox=(x - r, y - r, x + r, y + r), gloss=True)
    P(g, circ(x, y, r * 0.4), "silver", sh=False, bbox=(x - r * .4, y - r * .4, x + r * .4, y + r * .4), gloss=False, flat=True)


@sym("26df", "black truck: a plum-black box truck in side view with a cab window and silver wheels")
def _(g):
    P(g, rr(6, 28, 72, 62, 8), "plum", sh=True, bbox=(6, 28, 78, 90), gloss=True)
    P(g, "M 80 48 H 100 Q 108 48 112 58 L 120 74 V 90 H 80 Z", "plum", sh=True, bbox=(80, 48, 120, 90), gloss=True, r=3)
    P(g, "M 88 55 H 99 L 108 70 H 88 Z", "glass", sh=False, bbox=(88, 55, 108, 70), gloss=False, flat=True)
    for x in (28, 100):
        wheel(g, x, 94)


@sym("26cd", "disabled car: a blue car in side view carrying a pearl wheelchair pictogram on its door")
def _(g):
    P(g, "M 6 80 C 6 70 12 64 20 62 L 36 40 C 40 34 46 32 54 32 H 80 C 88 32 94 36 100 44 L 108 62 C 118 64 122 70 122 80 V 92 H 6 Z", "blue", sh=True, bbox=(6, 32, 122, 92), gloss=True, r=3)
    P(g, circ(60, 52, 7), "pearl", sh=False, bbox=(53, 45, 67, 59), gloss=False, flat=True)
    Z(g, strk("M 58 62 V 74 H 70 L 76 84", 5) + strk(arc(58, 78, 10, 40, 300), 4.5), "pearl", bbox=(46, 60, 80, 90))
    for x in (30, 98):
        wheel(g, x, 94)


@sym("26c7", "black snowman: a plum-black snowman with pearl eyes, an orange carrot nose, a red scarf and a gold top hat")
def _(g):
    ball(g, 64, 86, 32, "plum", sh=True, crown=0.5)
    ball(g, 64, 42, 24, "plum", sh=True, crown=0.5)
    P(g, rr(36, 62, 56, 11, 5.5), "red", sh=True, bbox=(36, 62, 92, 73), gloss=True)
    P(g, rr(36, 16, 56, 8, 4), "gold", sh=True, bbox=(36, 16, 92, 24), gloss=True)
    P(g, rr(46, 2, 36, 18, 4), "gold", sh=True, bbox=(46, 2, 82, 20), gloss=True)
    for x in (54, 74):
        P(g, circ(x, 38, 3.4), "pearl", sh=False, bbox=(x - 4, 34, x + 4, 42), gloss=False, flat=True)
    P(g, "M 64 44 L 90 50 L 64 54 Z", "orange", sh=False, bbox=(64, 44, 90, 54), gloss=False, flat=True, r=1)
    for y in (82, 96):
        P(g, circ(64, y, 3.4), "pearl", sh=False, bbox=(60, y - 4, 68, y + 4), gloss=False, flat=True)


@sym("2698", "flower: a pink five-petal flower with a gold centre on a green stem with two leaves")
def _(g):
    Z(g, strk("M 64 60 C 62 84 66 100 64 120", 8), "green", bbox=(56, 60, 72, 120))
    P(g, "M 64 100 C 80 92 94 94 102 82 C 92 70 76 78 64 100 Z", "green", sh=False, bbox=(64, 70, 102, 100), gloss=True)
    P(g, "M 64 108 C 50 102 38 104 30 94 C 40 84 56 90 64 108 Z", "green", sh=False, bbox=(30, 84, 64, 108), gloss=True)
    for i in range(5):
        a = math.radians(-90 + i * 72)
        x, y = 64 + 22 * math.cos(a), 36 + 22 * math.sin(a)
        P(g, circ(x, y, 15), "pink", sh=True, bbox=(x - 15, y - 15, x + 15, y + 15), gloss=True)
    P(g, circ(64, 36, 11), "yellow", sh=False, bbox=(53, 25, 75, 47), gloss=True)


@sym("26fe", "cup on black square: a pearl coffee cup with a handle and rising steam on a plum-black rounded square")
def _(g):
    P(g, rr(8, 8, 112, 112, 20), "plum", sh=False, bbox=(8, 8, 120, 120), gloss=True)
    Z(g, Shape().stroke(arc(88, 70, 14, -90, 90), 8), "pearl", bbox=(74, 56, 102, 84))
    P(g, "M 30 52 H 88 V 78 C 88 96 76 104 59 104 C 42 104 30 96 30 78 Z", "pearl", sh=False, bbox=(30, 52, 88, 104), gloss=True)
    P(g, rr(24, 104, 70, 7, 3.5), "pearl", sh=False, bbox=(24, 104, 94, 111), gloss=True)
    for x in (46, 62):
        Z(g, strk(f"M {x} 42 C {x - 6} 34 {x + 6} 28 {x} 18", 5), "pearl", bbox=(x - 8, 16, x + 8, 44), op=0.8)


@sym("1f571", "black skull and crossbones: a plum-black skull with pearl eye sockets and nose over two crossed plum bones")
def _(g):
    for a in (40, -40):
        g.xf = R(a, 64, 80)
        P(g, rr(10, 74, 108, 12, 6), "plum", sh=False, bbox=(10, 74, 118, 86), gloss=True)
        for x, y in ((12, 74), (12, 86), (116, 74), (116, 86)):
            P(g, circ(x, y, 7), "plum", sh=False, bbox=(x - 7, y - 7, x + 7, y + 7), gloss=True)
        g.xf = None
    P(g, "M 64 8 C 94 8 108 28 106 52 C 105 64 98 70 90 74 V 92 H 38 V 74 C 30 70 23 64 22 52 C 20 28 34 8 64 8 Z", "plum", sh=True, bbox=(20, 8, 108, 92), gloss=True)
    for x in (46, 82):
        P(g, circ(x, 54, 11), "pearl", sh=False, bbox=(x - 11, 43, x + 11, 65), gloss=False, flat=True)
    P(g, "M 64 66 L 72 80 H 56 Z", "pearl", sh=False, bbox=(56, 66, 72, 80), gloss=False, flat=True, r=1.5)
    for x in (50, 64, 78):
        I(g, Shape().stroke(f"M {x} 82 V 92", 3.4), "#CDD4EE", op=0.9)


@sym("1f54f", "bowl of Hygieia: a gold bowl on a short stem with a green snake rising out of it")
def _(g):
    Z(g, strk("M 64 70 C 40 60 90 46 64 34 C 52 28 52 14 66 14 H 76", 9), "green", bbox=(40, 10, 90, 72))
    P(g, circ(74, 15, 4.5), "green", sh=False, bbox=(69, 10, 79, 20), gloss=True)
    P(g, "M 12 68 H 116 C 112 100 90 110 64 110 C 38 110 16 100 12 68 Z", "gold", sh=True, bbox=(12, 68, 116, 110), gloss=True)
    P(g, rr(52, 106, 24, 8, 3), "gold", sh=True, bbox=(52, 106, 76, 114), gloss=True)
    P(g, rr(34, 112, 60, 8, 4), "gold", sh=True, bbox=(34, 112, 94, 120), gloss=True)


# ------------------------------------------------------------------------------ 5. checkboxes, flags & crosses
def box(g, ramp="slate"):
    P(g, rr(14, 14, 100, 100, 18), "pearl", sh=False, bbox=(14, 14, 114, 114), gloss=False)
    Z(g, Shape().stroke(rr_d(19, 19, 90, 90, 14), 11), ramp, bbox=(10, 10, 118, 118))


sym("2610", "ballot box: an empty pearl rounded checkbox framed in a thick slate-blue border")(lambda g: box(g))


@sym("2612", "ballot box with X: a pearl rounded checkbox with a slate-blue border and a bold red X")
def _(g):
    box(g)
    Z(g, ln(40, 40, 88, 88, 13) + ln(88, 40, 40, 88, 13), "red", bbox=(30, 30, 98, 98))


@sym("1f5f9", "ballot box with bold check: a pearl rounded checkbox with a slate-blue border and a bold green check mark")
def _(g):
    box(g)
    Z(g, strk("M 36 66 L 56 86 L 96 36", 15), "green", bbox=(26, 26, 106, 96))


@sym("237b", "not check mark: a green check mark struck through by a diagonal red slash")
def _(g):
    Z(g, strk("M 18 66 L 46 96 L 108 24", 16), "green", bbox=(8, 14, 118, 106))
    Z(g, ln(24, 112, 104, 16, 11), "red", bbox=(14, 6, 114, 122))


def flag(g, ramp, hem):
    P(g, rr(18, 8, 10, 112, 5), "rock", sh=True, bbox=(18, 8, 28, 120), gloss=True)
    P(g, "M 28 16 C 52 4 68 28 94 18 C 104 14 110 14 114 16 V 74 C 106 72 100 72 94 76 C 68 86 52 62 28 74 Z", ramp, hem=hem, sh=True, bbox=(28, 4, 114, 86), gloss=True)
    P(g, circ(23, 8, 8), "gold", sh=False, bbox=(15, 0, 31, 16), gloss=True)


sym("2690", "white flag: a pearl pennant waving on a stone-coloured pole with a gold finial")(lambda g: flag(g, "pearl", True))
sym("2691", "black flag: a plum-black pennant waving on a stone-coloured pole with a gold finial")(lambda g: flag(g, "plum", False))


@sym("1f548", "celtic cross: a gold cross with a ring around the crossing")
def _(g):
    Z(g, ln(64, 8, 64, 120, 14) + ln(22, 44, 106, 44, 14) + Shape().ring(64, 44, 26, 9), "gold", bbox=(14, 4, 114, 124))


@sym("2628", "cross of Lorraine: a gold cross with two horizontal bars, the upper one shorter")
def _(g):
    Z(g, ln(64, 10, 64, 118, 14) + ln(44, 30, 84, 30, 14) + ln(26, 62, 102, 62, 14), "gold", bbox=(14, 4, 114, 124))


@sym("2629", "cross of Jerusalem: a gold potent cross with T-shaped arm ends and four small crosses in its corners")
def _(g):
    s = ln(64, 22, 64, 106, 12) + ln(22, 64, 106, 64, 12)
    for x, y, dx, dy in ((64, 22, 1, 0), (64, 106, 1, 0), (22, 64, 0, 1), (106, 64, 0, 1)):
        s = s + ln(x - 14 * dx, y - 14 * dy, x + 14 * dx, y + 14 * dy, 10)
    for x, y in ((36, 36), (92, 36), (36, 92), (92, 92)):
        s = s + ln(x - 8, y, x + 8, y, 6) + ln(x, y - 8, x, y + 8, 6)
    Z(g, s, "gold", bbox=(8, 8, 120, 120))


# ------------------------------------------------------------------------------ 6. Xiangqi U+1FA60-1FA6D
XQ_RED = "帥仕相傌俥炮兵"
XQ_BLACK = "將士象馬車砲卒"
XQ_NAMES = ["general", "mandarin", "elephant", "horse", "chariot", "cannon", "soldier"]


def xq(g, ch, red):
    P(g, circ(64, 70, 54), "wood", sh=False, bbox=(10, 16, 118, 124), gloss=False, crown=0.4)
    P(g, circ(64, 62, 54), "sand", hem=True, sh=False, bbox=(10, 8, 118, 116), gloss=True, crown=0.55)
    I(g, Shape().ring(64, 62, 43, 3.6), "#C21B4B" if red else "#2B1A40", op=0.55)
    kanji(g, ch, 64, 62, 54, "cardred" if red else "chessb", 1.5)


for _i in range(7):
    sym(f"{0x1FA60 + _i:x}", f"xiangqi red {XQ_NAMES[_i]}: a round boxwood piece with a thin ring and the red character {XQ_RED[_i]}")(lambda g, c=XQ_RED[_i]: xq(g, c, True))
    sym(f"{0x1FA67 + _i:x}", f"xiangqi black {XQ_NAMES[_i]}: a round boxwood piece with a thin ring and the plum-black character {XQ_BLACK[_i]}")(lambda g, c=XQ_BLACK[_i]: xq(g, c, False))
