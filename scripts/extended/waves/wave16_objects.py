"""Sillymoji Extended set, wave 16 (Spec 27.2): the office, phone, media and computer pictographs of 08-objects as full-size
drawings that share proportions and materials with their RGI relatives (1f4fb, 1f50a, 260e, 1f5a8, 1f5b1, 2328, 1f4be, 1f4c1)."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave2_board_astro import Z, ln, strk  # noqa: F401
from waves.wave3_retro_xiangqi import CURVED_HANDSET
from objlib import *  # noqa: F401,F403
import objects.desk  # noqa: F401
import objects.media  # noqa: F401
from reg import REG, sym

LINE = "#9CA8D6"
EDGE = "#7E8BC4"
FLIP = (-1, 0, 0, 1, 128, 0)

RAMPS["black"] = dict(highlight="#7A6590", core="#4A3857", falloff="#35223F", deep="#221229", bounce="#7A4E94")
RAMPS["reel"] = dict(highlight="#C08A6A", core="#8A5340", falloff="#663629", deep="#43201F", bounce="#A8605A")


def rimmed(g, d, ramp="black", bbox=None, op=0.5, **kw):
    kw.setdefault("sh", True)
    P(g, d, ramp, bbox=bbox, gloss=False, **kw)
    dark_rim(g, d, op=op)


def text_lines(g, x0, x1, ys, last=None, w=3.4, color=LINE):
    for i, y in enumerate(ys):
        I(g, f"M {x0} {y} H {last if last and i == len(ys) - 1 else x1}", color, w=w)


# ------------------------------------------------------------------------------ music & sound
@sym("1f398", "musical keyboard with jacks: a slate piano keyboard with two cables, one red and one blue, plugged into jacks on its front edge")
def _(g):
    for x, ramp, d in ((42, "red", "M 42 96 C 42 120 16 118 14 98"), (86, "blue", "M 86 96 C 86 120 112 118 114 98")):
        L(g, d, 6, ramp, sh=False)
        P(g, rr(x - 7, 80, 14, 22, 4), ramp, sh=True, gloss=False)
        P(g, rr(x - 3.5, 72, 7, 10, 1.5), "steel", sh=False, gloss=False)
    case = rr(6, 12, 116, 64, 10)
    rimmed(g, case, "slate", bbox=(6, 12, 122, 76))
    for i in range(7):
        P(g, rr(13 + i * 14.7, 19, 13, 42, 3), "pearl", sh=False, gloss=False)
    for i in (0, 1, 3, 4, 5):
        P(g, rr(13 + (i + 1) * 14.7 - 5.2, 19, 9, 25, 2.5), "plum", sh=False)
    for x in (42, 86):
        P(g, circ(x, 69, 5), "steel", sh=False, gloss=False)


def beamed(g, y0, y1, ramp):
    """Two notes under one beam that runs from y0 on the left to y1 on the right."""
    foot = 72
    lx, rx, w = 45, 111, 9
    slope = (y1 - y0) / (rx - lx)
    s = Shape().fill(rpoly([(lx, y0), (rx, y1), (rx, y1 + 19), (lx, y0 + 19)], 2.5))
    s = s.fill(rpoly([(lx, y0 + 4), (lx + w, y0 + 4 + slope * w), (lx + w, y0 + foot - 3), (lx, y0 + foot - 3)], [2, 2, 0.1, 0.1]))
    s = s.fill(rpoly([(rx - w, y1 + 4 - slope * w), (rx, y1 + 4), (rx, y1 + foot - 3), (rx - w, y1 + foot - 3)], [2, 2, 0.1, 0.1]))
    P(g, s, ramp, sh=True, bbox=(lx, min(y0, y1), rx, max(y0, y1) + foot), gloss=False)
    for x, y in ((lx - 9, y0 + foot), (rx - w - 9, y1 + foot)):
        P(g, Shape().fill(ell(x, y, 19, 13)).tf(R(-22, x, y)), ramp, sh=False, bbox=(x - 19, y - 15, x + 19, y + 15), gloss=True)


sym("1f39c", "beamed ascending musical notes: two pink notes joined by a thick beam that climbs to the right")(lambda g: beamed(g, 36, 10, "pink"))
sym("1f39d", "beamed descending musical notes: two teal notes joined by a thick beam that drops to the right")(lambda g: beamed(g, 10, 36, "teal"))


@sym("1f4fe", "portable stereo: a red boombox with two round speakers, a tape deck, a tuning dial with a needle and a steel carry handle")
def _(g):
    L(g, "M 30 42 V 28 Q 30 18 40 18 H 88 Q 98 18 98 28 V 42", 8, "steel", sh=False)
    P(g, rr(6, 36, 116, 74, 13), "red", sh=True, bbox=(6, 36, 122, 110), gloss=True)
    dial = rr(44, 43, 40, 11, 4)
    P(g, dial, "yellow", sh=False, flat=True)
    I(g, " ".join(f"M {x} 56 V {50.5 if k % 2 else 48.5}" for k, x in enumerate((50, 57, 64, 71, 78))), "#B82E42", w=1.5, op=0.75, clip=dial)
    I(g, "M 67.5 40 V 58", "#C9164B", w=2.2, clip=dial)
    for x in (30, 98):
        P(g, circ(x, 78, 20), "pearl", sh=False, bbox=(x - 20, 58, x + 20, 98), gloss=False)
        P(g, circ(x, 78, 15), "slate", sh=False, bbox=(x - 15, 63, x + 15, 93), gloss=False)
        I(g, Shape().ring(x, 78, 10.6, 1.5), "#9CA8FF", op=0.32)
        P(g, circ(x, 78, 6), "steel", sh=False, bbox=(x - 6, 72, x + 6, 84), gloss=False)
    # no reel holes or button row between the speakers: they read as a face
    P(g, rr(53, 61, 22, 37, 4), "slate", sh=False, bbox=(53, 61, 75, 98), gloss=False)
    P(g, rr(57, 65, 14, 14, 2), "glass", sh=False, gloss=False)
    I(g, "M 58.5 86 H 69.5 M 58.5 92 H 69.5", LINE, w=2.4)


def right_speaker(g, waves):
    """The speaker stands on the right and plays to the left, the mirror of 1f508."""
    dx = {0: 0, 1: 10, 3: 24}[waves]
    k = 1.32 if waves == 0 else 1.0
    g.xf = mm(T(dx, 0), S(k, k, 64, 64))
    # the neck runs 1.5px inside the box: level with it, the cone shows as a pale line along the dark edge (§12.10)
    cone = [(88, 49.5), (67.6, 49.5), (38, 22), (38, 106), (67.6, 78.5), (88, 78.5)]
    P(g, rpoly(cone, 6), "steel", hem=EDGE, sh=True, bbox=(38, 22, 90, 106), gloss=False)
    objects.media.rim_seam(g, rpoly(cone, 6), 44.5, "#5C678F")
    P(g, rr(66, 48, 26, 32, 5), "slate", sh=True, gloss=False)
    g.xf = None
    for i in range(waves):
        L(g, arc(40 + dx, 64, 20 + i * 15, 138, 222), 7, "teal", sh=False)


sym("1f568", "right speaker: a steel speaker cone facing left with a slate box behind it")(lambda g: right_speaker(g, 0))
sym("1f569", "right speaker with one sound wave: a steel speaker facing left with one teal sound wave")(lambda g: right_speaker(g, 1))
sym("1f56a", "right speaker with three sound waves: a steel speaker facing left with three teal sound waves")(lambda g: right_speaker(g, 3))


# ------------------------------------------------------------------------------ telephones
def handset_shape():
    """Upright receiver: the grip on the left, both cups facing right. One outline, so the arc flows into the cups."""
    return Shape().fill("M 26 64 C 26 43 31 25 40 13 C 45 7.5 51 7 58 9.5 L 79 16.5 C 86 19 88.5 23.5 86.5 30 L 82 44 C 80 50 74.5 52.5 68 50.5 "
                        "L 57 46 C 50 45 46 51 46 64 C 46 77 50 83 57 82 L 68 77.5 C 74.5 75.5 80 78 82 84 L 86.5 98 C 88.5 104.5 86 109 79 111.5 "
                        "L 58 118.5 C 51 121 45 120.5 40 115 C 31 103 26 85 26 64 Z")


def handset(g, ramp="red", m=IDENT, shadow="auto"):
    s = handset_shape().tf(m)
    P(g, s, ramp, sh=True, bbox=s.bbox(), gloss=False, crown=0.7, shadow=shadow)
    caps, holes = Shape(), Shape()
    for y, a in ((26, 18), (102, -18)):
        caps = caps + Shape().fill(rr(77, y - 18, 10, 36, 4.5)).tf(R(a, 50, y))
        for dy in (-7.5, -2.5, 2.5, 7.5):
            holes = holes + Shape().disc(82.2, y + dy, 1.5).tf(R(a, 50, y))
    P(g, caps.tf(m), "slate", sh=False, gloss=False)
    I(g, holes.tf(m), "#9CA8FF", op=0.6)


sym("1f57b", "left hand telephone receiver: an upright red receiver, its grip on the left and both cups facing right, with speaker holes in their dark caps")(lambda g: handset(g, m=T(4, 0)))
sym("1f57d", "right hand telephone receiver: an upright red receiver, its grip on the right and both cups facing left, with speaker holes in their dark caps")(lambda g: handset(g, m=mm(FLIP, T(4, 0))))


@sym("1f57c", "telephone receiver with page: an upright red receiver in front of a tilted pearl page with text lines")
def _(g):
    g.xf = R(9, 84, 64)
    P(g, rr(54, 18, 60, 88, 6), "pearl", hem=EDGE, sh=True, bbox=(54, 18, 114, 106), gloss=False)
    text_lines(g, 72, 105, (34, 46, 58, 70, 82), 94, w=3.6)
    g.xf = None
    handset(g, m=mm(T(-15, 5), S(0.92, 0.92, 0, 0)), shadow=RAMPS["storm"]["deep"])


def desk_phone(g, ramp, keys, hem=None):
    dark = ramp == "black"
    body = rpoly([(34, 50), (94, 50), (118, 100), (112, 116), (16, 116), (10, 100)], 9)
    P(g, Shape().fill(rr(40, 32, 9, 24, 3)).fill(rr(79, 32, 9, 24, 3)), ramp, sh=False, hem=hem, gloss=False)
    P(g, body, ramp, sh=True, hem=hem, bbox=(10, 50, 118, 116), gloss=False)
    if dark:
        dark_rim(g, body, op=0.5)
    seam = dict(color="#1E0E1E", op=0.6) if dark else dict(color=EDGE, op=0.5)
    I(g, "M 0 110 H 128", w=1.8, clip=body, **seam)
    pad = Shape()
    for j in range(3):
        for i in range(4):
            w = 11 + j * 1.6
            pad.fill(rr(64 + (i - 1.5) * (14 + j * 2) - w / 2, 63 + j * 15, w, 10.5, 3))
    P(g, pad, keys, sh=False, gloss=False)
    hs = sh_of(CURVED_HANDSET, 0).tf(T(0, -8))
    P(g, hs, ramp, sh=True, hem=hem, bbox=(8, 15, 120, 52), gloss=False)
    if dark:
        dark_rim(g, hs, op=0.5, k=(2.6, 3.0))
    g.xf = T(0, -8)
    I(g, "M 0 50 Q 20 53.5 40 50 M 128 50 Q 108 53.5 88 50", w=1.8, clip=CURVED_HANDSET, **seam)
    g.xf = None


sym("1f57e", "white touchtone telephone: a pearl desk phone with a blue push-button keypad and its handset on the cradle")(lambda g: desk_phone(g, "pearl", "blue", EDGE))
sym("1f57f", "black touchtone telephone: a black desk phone with a pearl push-button keypad and its handset on the cradle")(lambda g: desk_phone(g, "black", "pearl"))


@sym("2706", "telephone location sign: a round green sign with a pearl ring around a pearl telephone receiver")
def _(g):
    P(g, circ(64, 64, 56), "green", sh=True, bbox=(8, 8, 120, 120), gloss=True)
    Z(g, Shape().ring(64, 64, 46, 5), "pearl", bbox=(16, 16, 112, 112), gloss=False)
    s = handset_shape().tf(mm(R(32, 64, 64), mm(T(64, 64), mm(S(0.62), T(-62, -64)))))
    P(g, s, "pearl", sh=True, bbox=s.bbox(), gloss=False, shadow=RAMPS["green"]["deep"])


# ------------------------------------------------------------------------------ mail
@sym("1f582", "back of envelope: a pearl envelope seen from behind, its pointed flap closed over two lower folds with a red wax seal")
def _(g):
    P(g, rr(8, 24, 112, 80, 9), "pearl", hem=EDGE, sh=True, bbox=(8, 24, 120, 104), gloss=False)
    I(g, "M 6 104 L 58 61 M 122 104 L 70 61", LINE, w=2.6, clip=rr(8, 24, 112, 80, 9))
    P(g, rpoly([(4, 24), (124, 24), (64, 77)], [0.5, 0.5, 9]), "storm", hem=EDGE, sh=False, bbox=(9, 25, 119, 77), gloss=False, clip=rr(8, 24, 112, 80, 9))
    P(g, circ(64, 68, 13), "red", sh=True, shadow=PAPER_SHADE, bbox=(51, 55, 77, 81), gloss=False)
    I(g, Shape().ring(64, 68, 7.5, 2.4), "#8A1040", op=0.5)


def stamped(g, y=24):
    P(g, rr(8, y, 112, 80, 9), "pearl", hem=EDGE, sh=True, bbox=(8, y, 120, y + 80), gloss=False)
    stamp = Shape().fill(rr(86, y + 9, 25, 29, 1.5))
    P(g, stamp, "blue", sh=False, bbox=(86, y + 9, 111, y + 38), gloss=False)
    I(g, Shape().stroke(rr(88.5, y + 11.5, 20, 24, 1), 1.8), "#FFFFFF", op=0.85)
    P(g, star_d(98.5, y + 23.5, 7.5, 0.5, 5, 0.8), "yellow", sh=False, flat=True)


@sym("1f583", "stamped envelope: the front of a pearl envelope with a blue star stamp and three address lines")
def _(g):
    stamped(g)
    text_lines(g, 22, 72, (62, 75, 88), 56, w=5)


@sym("1f586", "pen over stamped envelope: a blue and gold fountain pen writing the address on a stamped pearl envelope")
def _(g):
    stamped(g, 38)
    text_lines(g, 22, 62, (92, 104), 44, w=5)
    g.xf = mm(T(2, -9), mm(R(-8, 64, 64), S(0.84, 0.84, 64, 64)))
    pen = rr(52, 0, 24, 58, 8)
    base = g.xf
    g.xf = mm(base, R(45, 64, 64))
    P(g, pen, "blue", sh=True, bbox=(52, 0, 76, 58), gloss=False, shadow=PAPER_SHADE)
    I(g, "M 50 11 H 78", "#2D32A6", w=1.6, op=0.45, clip=pen)
    P(g, rr(50, 54, 28, 8, 3), "gold", sh=True, gloss=False, shadow=PAPER_SHADE)
    P(g, rr(54, 60, 20, 18, 4), "navy", sh=True, gloss=False, shadow=PAPER_SHADE)
    nib = "M 54 77 H 74 C 72 92 68 104 64 118 C 60 104 56 92 54 77 Z"
    P(g, nib, "gold", sh=True, bbox=(54, 77, 74, 118), gloss=False, shadow=PAPER_SHADE)
    I(g, "M 64 90 V 120", "#A64E29", w=2, clip=nib)
    P(g, circ(64, 89, 3), "plum", sh=False, flat=True)
    g.xf = None


# ------------------------------------------------------------------------------ disks, keyboards, mice
def hard_floppy(g, black):
    """1f5aa and 1f5ab are one drawing in two colours; shutter track and write-protect hole as on 1f4be."""
    case = rpoly([(12, 11), (102, 11), (117, 26), (117, 117), (12, 117)], [9, 5, 5, 9, 9])
    if black:
        rimmed(g, case, "black", bbox=(12, 11, 117, 117))
    else:
        P(g, case, "pearl", hem=EDGE, sh=True, bbox=(12, 11, 117, 117), gloss=False)
    dent, shade = ("#1E0E1E", RAMPS["black"]["deep"]) if black else (LINE, RAMPS["storm"]["deep"])
    I(g, "M 30 11 H 98 V 46 Q 98 49 95 49 H 33 Q 30 49 30 46 Z", dent, op=0.4)
    P(g, rr(36, 11, 52, 34, 3), "steel", sh=True, bbox=(36, 11, 88, 45), gloss=False, shadow=shade)
    P(g, rr(70, 17, 10, 22, 2.5), "slate", sh=False, flat=True)
    P(g, rr(23, 60, 78, 51, 5), "pearl" if black else "storm", sh=True, bbox=(23, 60, 101, 111), gloss=False, shadow=shade)
    text_lines(g, 33, 91, (74, 86, 98), 70, color=LINE if black else "#7E8BC4")
    I(g, rr(106.5, 103, 5, 7, 1.2), dent, op=0.9)


sym("1f5aa", "black hard shell floppy disk: a black case with a clipped corner, a steel shutter in its track, a write-protect hole and a pearl label with ruled lines")(lambda g: hard_floppy(g, True))
sym("1f5ab", "white hard shell floppy disk: a pearl case with a clipped corner, a steel shutter in its track, a write-protect hole and a silver-blue label with ruled lines")(lambda g: hard_floppy(g, False))


@sym("1f5ac", "soft shell floppy disk: a square blue sleeve with a pearl label, a round hub, a read slot and a notch in its right edge")
def _(g):
    k = 24
    sleeve = rpoly([(10, 10), (118, 10), (118, k + 6), (112, k + 6), (112, k + 18), (118, k + 18), (118, 118), (10, 118)], [5, 5, 1.5, 1.5, 1.5, 1.5, 5, 5])
    P(g, sleeve, "blue", sh=True, bbox=(10, 10, 118, 118), gloss=False)
    P(g, rr(20, 18, 62, 25, 3), "pearl", sh=False, gloss=False)
    text_lines(g, 27, 74, (26, 35), 58, w=3)
    P(g, circ(64, 70, 19), "navy", sh=False, bbox=(45, 51, 83, 89), gloss=False)
    P(g, circ(64, 70, 14), "steel", sh=False, bbox=(50, 56, 78, 84), gloss=False)
    P(g, circ(64, 70, 7), "navy", sh=False, flat=True)
    P(g, rr(58, 94, 12, 20, 6), "navy", sh=False, flat=True)


@sym("1f5ae", "wired keyboard: a slate keyboard with rows of pearl keys and a cable rising from its back edge")
def _(g):
    L(g, "M 64 54 C 64 32 86 38 86 12", 5.5, "steel", sh=False)
    case = rr(6, 44, 116, 68, 12)
    rimmed(g, case, "slate", bbox=(6, 44, 122, 112))
    keys = Shape()
    for j in range(3):
        for i in range(8):
            keys.fill(rr(14 + i * 12.77, 51 + j * 14.5, 10.6, 11.5, 2.5))
    keys.fill(rr(14, 94.5, 14, 11.5, 2.5)).fill(rr(31, 94.5, 66, 11.5, 2.5)).fill(rr(100, 94.5, 14, 11.5, 2.5))
    P(g, keys, "pearl", sh=False, bbox=(14, 51, 114, 106), gloss=False)


def mouse(g, two):
    L(g, "M 64 40 C 64 20 82 24 82 8", 5, "steel", sh=False)
    body = "M 64 30 C 92 30 99 54 99 78 C 99 108 82 120 64 120 C 46 120 29 108 29 78 C 29 54 36 30 64 30 Z"
    # the shell ends under the button, so no pearl fringe follows the blue outline (12.10)
    P(g, body, "pearl", hem=EDGE, sh=False, bbox=(29, 30, 99, 120), gloss=False, clip="M 0 60 H 128 V 128 H 0 Z")
    P(g, "M 0 0 H 128 V 66 H 99 Q 64 78 29 66 H 0 Z", "blue", sh=False, bbox=(29, 30, 99, 74), gloss=False, clip=body)
    if two:
        I(g, "M 61.7 20 H 66.3 V 72 H 61.7 Z", "#E6EAF8", clip=body)


sym("1f5af", "one button mouse: a pearl mouse seen from above with a single wide blue button and a cable")(lambda g: mouse(g, False))
sym("1f5b0", "two button mouse: a pearl mouse seen from above with two blue buttons side by side and a cable")(lambda g: mouse(g, True))


# ------------------------------------------------------------------------------ screens, printers, tape
@sym("1f5b5", "screen: a wide flat screen in a silver bezel with a glowing blue display with two soft hills on a short stand")
def _(g):
    P(g, rr(38, 102, 52, 10, 5), "steel", sh=True, bbox=(38, 102, 90, 112), gloss=False)
    P(g, rr(55, 90, 18, 16, 2), "steel", sh=True, bbox=(55, 90, 73, 106), gloss=False)
    P(g, rr(6, 18, 116, 76, 9), "silver", hem=EDGE, sh=True, bbox=(6, 18, 122, 94), gloss=False)
    d = rr(13, 25, 102, 60, 4)
    P(g, d, "blue", sh=False, bbox=(13, 25, 115, 85), gloss=False)
    I(g, "M 8 69 C 32 53 48 70 70 60 C 88 51 102 58 120 51 V 90 H 8 Z", "#6FF0E0", op=0.22, clip=d)
    I(g, "M 8 79 C 36 66 58 83 84 72 C 98 66 108 69 120 66 V 90 H 8 Z", "#6FF0E0", op=0.26, clip=d)
    HL(g, "M 22 34 H 50", 3.4, 0.7)


@sym("1f5b6", "printer icon: a black printer with a blank sheet in the back tray, a printed page coming out of the front and a green light")
def _(g):
    P(g, rr(32, 8, 64, 42, 4), "pearl", hem=EDGE, sh=True, bbox=(32, 8, 96, 50), gloss=False)
    body = rr(8, 38, 112, 58, 13)
    rimmed(g, body, "black", bbox=(8, 38, 120, 96), shadow=RAMPS["storm"]["deep"])
    P(g, circ(102, 54, 5), "lime", sh=False, flat=True)
    I(g, rr(24, 68, 80, 8, 4), "#1E0E1E", op=0.8)
    P(g, rr(30, 72, 68, 47, 4), "pearl", hem=EDGE, sh=True, bbox=(30, 72, 98, 119), gloss=False, shadow=RAMPS["black"]["deep"])
    text_lines(g, 41, 87, (84, 95, 106), 70, w=4)


@sym("2707", "tape drive: a steel tape reel with three round openings that show the brown tape, its loose end trailing to the right")
def _(g):
    L(g, "M 56 106 C 80 120 97 103 119 112", 6, "reel", sh=False)
    P(g, circ(62, 61, 54), "steel", hem=EDGE, sh=True, bbox=(8, 7, 116, 115), gloss=False)
    holes = Shape()
    for i in range(3):
        a = math.radians(i * 120 - 90)
        holes = holes + Shape().disc(62 + 30 * math.cos(a), 61 + 30 * math.sin(a), 17)
    P(g, holes, "reel", sh=False, bbox=(18, 17, 106, 105), gloss=False)
    P(g, circ(62, 61, 10), "slate", sh=False, bbox=(52, 51, 72, 71), gloss=False)
    P(g, circ(62, 61, 3.6), "pearl", sh=False, flat=True)


# ------------------------------------------------------------------------------ documents
def doc(g):
    page = "M 26 8 H 78 L 104 34 V 112 Q 104 120 96 120 H 32 Q 24 120 24 112 V 16 Q 24 8 32 8 Z".replace("M 26 8", "M 32 8", 1)
    P(g, page, "pearl", hem=EDGE, sh=True, bbox=(24, 8, 104, 120), gloss=False)
    P(g, "M 78 8 V 26 Q 78 34 86 34 H 104 Z", "orange", sh=True, bbox=(78, 8, 104, 34), gloss=False, shadow=PAPER_SHADE)


def picture(g, x, y, w, h):
    d = rr(x, y, w, h, 4)
    vgrad(g, d, [(0, "#4BB6FF"), (100, "#C9F3FF")], y, y + h)
    P(g, circ(x + w * 0.76, y + h * 0.3, h * 0.14), "yellow", sh=False, flat=True)
    P(g, f"M {x} {y + h * .72} Q {x + w * .3} {y + h * .3} {x + w * .62} {y + h} H {x} Z", "green", sh=False, gloss=False, clip=d)
    P(g, f"M {x + w * .3} {y + h} Q {x + w * .72} {y + h * .42} {x + w} {y + h * .74} V {y + h} Z", "leaf", sh=False, gloss=False, clip=d)


@sym("1f5b9", "document with text: a pearl page with an orange folded corner, a bold orange headline and text lines")
def _(g):
    doc(g)
    I(g, "M 38 30 H 64", "#FF832B", w=7)
    text_lines(g, 37, 91, (50, 64, 78, 92, 106), 70, w=4.4)


@sym("1f5ba", "document with text and picture: a pearl page with an orange folded corner, a landscape picture and text lines")
def _(g):
    doc(g)
    picture(g, 34, 42, 60, 34)
    I(g, "M 38 28 H 64", "#FF832B", w=7)
    text_lines(g, 37, 91, (88, 98, 108), 70, w=4.4)


@sym("1f5bb", "document with picture: a pearl page with an orange folded corner around one large landscape picture")
def _(g):
    doc(g)
    picture(g, 34, 44, 60, 64)


# ------------------------------------------------------------------------------ folders & chart
def folder(g, ramp, front, open_=False):
    if open_:
        back = "M 10 30 Q 10 21 19 21 H 46 L 57 32 H 105 Q 114 32 114 41 V 99 Q 114 108 105 108 H 19 Q 10 108 10 99 Z"
    else:   # ends under the front panel, whose lower corners it would fringe
        back = "M 8 30 Q 8 21 17 21 H 46 L 57 32 H 111 Q 120 32 120 41 V 54 H 8 Z"
    P(g, back, ramp, sh=True, bbox=(8, 21, 120, 108), gloss=False)
    if open_:
        P(g, rr(20, 38, 84, 50, 3), "pearl", hem=EDGE, sh=True, bbox=(20, 38, 104, 88), gloss=False, shadow=RAMPS[ramp]["deep"])
        d = rpoly([(25, 56), (122, 56), (108, 108), (8, 108)], 6)
    else:
        d = rr(8, 44, 112, 64, 9)
    P(g, d, front, sh=True, bbox=(8, 44, 120, 108), gloss=True)
    return Shape().fill(back).fill(d)


@sym("1f5bf", "black folder: a closed black file folder with a raised tab")
def _(g):
    dark_rim(g, folder(g, "slate", "black"), op=0.5, k=(1.7, 1.9))
    I(g, "M 8 53 Q 8 44 17 44 H 111 Q 120 44 120 53 Q 119 45.9 111 45.9 H 17 Q 9 45.9 8 53 Z", "#9C8CC4", op=0.6)


sym("1f5c0", "folder: a closed blue file folder with a raised tab")(lambda g: folder(g, "blue", "sky"))
sym("1f5c1", "open folder: a blue file folder with its front swung open and a pearl sheet inside")(lambda g: folder(g, "blue", "sky", True))
RAMPS["sky"] = dict(highlight="#B8EDFF", core="#5CC4FF", falloff="#3A8FF5", deep="#2B62F0", bounce="#9CA8FF")


@sym("1f5e0", "stock chart: a pearl panel with slate axes, four pale bars and a bold green line climbing to an arrowhead")
def _(g):
    P(g, rr(7, 14, 114, 100, 12), "pearl", hem=EDGE, sh=True, bbox=(7, 14, 121, 114), gloss=False)
    for x, y in ((36, 80), (56, 68), (76, 74), (96, 62)):
        P(g, rr(x - 6, y, 12, 98 - y, 2), "storm", sh=False, gloss=False)
    I(g, "M 23 27 V 98 H 108", "#5C678F", w=4.5)
    Z(g, strk("M 33 74 L 52 52 L 70 64 L 98 34", 7.5) + strk("M 82 32 H 100 V 50", 7.5), "green", bbox=(30, 28, 104, 78), gloss=False)
