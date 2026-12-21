"""Sillymoji Extended set, wave 9 (Spec 27.2): finishes the Chess Symbols, Transport and Map, Supplemental Symbols and Pictographs,
Miscellaneous Symbols and Pictographs, Miscellaneous Symbols Supplement and Ancient Symbols blocks.

Abstract marks (Roman weight signs, shadowed circles, crosses formee, half-circles, hooks, script ballot X) are Noto Sans Symbols 2
outlines (SIL OFL, extract.py --target fonts5 -> font_data5.py); everything else is drawn."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d
from waves.wave2_board_astro import Z, ln, strk, pol  # noqa: F401
from waves.wave3_retro_xiangqi import box, manicule  # noqa: F401
from waves.wave5_pictographs import tablet
from objlib import *  # noqa: F401,F403
import objlib
from reg import sym
import symlib
from data import font_data5
from data import wave9_table as T

symlib.GLYPHS.update(font_data5.GLYPHS)

# ------------------------------------------------------------------------------ font-based marks
for _cp, _f, _r, _st, _sz, _gr in T.ITEMS:
    if chr(_cp) not in font_data5.GLYPHS or _cp in (0x1F5F4, 0x1F5F6):
        continue

    def _fg(g, cp=_cp, r=_r, st=_st, sz=_sz, gr=_gr):
        if st == "tab":
            tablet(g)
        Z(g, text_shape(chr(cp), 64, 64, sz, "box", gr), r)
    sym(f"{_cp:x}", f"a satin {_r} glyph" + (" on a pearl rounded tablet" if _st == "tab" else ""))(_fg)


# ------------------------------------------------------------------------------ shatranj ferz & alfil  U+1FA54-1FA57
def _plinth(g, ramp, hem):
    P(g, rr(26, 100, 76, 16, 8), ramp, hem=hem, bbox=(26, 100, 102, 116), gloss=True)
    P(g, ell(64, 100, 34, 6), ramp, sh=False, hem=hem, bbox=(30, 94, 98, 106), gloss=False)


def _bell(top, w):
    return f"M {64 - w} 100 C {64 - w} {100 - (100 - top) * .4} {64 - w * .5} {top + 8} 64 {top} C {64 + w * .5} {top + 8} {64 + w} {100 - (100 - top) * .4} {64 + w} 100 Z"


def shatranj(g, kind, white):
    ramp = "chessw" if white else "chessb"
    ink = INKC if white else "#C9B8E8"
    _plinth(g, ramp, white)
    if kind == "ferz":
        P(g, _bell(64, 17), ramp, hem=white, bbox=(47, 64, 81, 100), gloss=True)
        P(g, rr(43, 58, 42, 9, 4.5), ramp, hem=white, bbox=(43, 58, 85, 67), gloss=True)
        P(g, circ(64, 34, 24), ramp, hem=white, bbox=(40, 10, 88, 58), gloss=True)
        I(g, ln(54, 24, 74, 44, 5) + ln(74, 24, 54, 44, 5), ink, op=0.85)
    else:
        P(g, _bell(56, 20), ramp, hem=white, bbox=(44, 56, 84, 100), gloss=True)
        P(g, Shape().fill(taper_d((52, 40), (30, 50), (30, 94), (17, 90), 28, 12)).disc(17, 90, 6), ramp, hem=white, bbox=(11, 30, 60, 100), gloss=True)
        P(g, circ(66, 42, 26), ramp, hem=white, bbox=(40, 16, 92, 68), gloss=True)
        P(g, ell(88, 48, 17, 23), ramp, hem=white, bbox=(71, 25, 105, 71), gloss=True)
        I(g, strk("M 82 34 C 92 38 95 54 89 62", 3), ink, op=0.4)
        P(g, "M 54 62 C 52 72 46 78 38 80 C 42 74 46 68 46 60 Z", "ivory", sh=False, hem=True, bbox=(30, 58, 48, 78), gloss=False)
        I(g, Shape().disc(58, 36, 3.6), ink)


sym("1fa54", "a lineless ivory shatranj ferz: an orb marked with a saltire on a bell neck and round plinth, satin shaded")(lambda g: shatranj(g, "ferz", True))
sym("1fa55", "a lineless ivory shatranj alfil: an elephant head with a curled trunk, ear and tusk on a round plinth")(lambda g: shatranj(g, "alfil", True))
sym("1fa56", "a lineless plum-black shatranj ferz: an orb marked with a saltire on a bell neck and round plinth, satin shaded")(lambda g: shatranj(g, "ferz", False))
sym("1fa57", "a lineless plum-black shatranj alfil: an elephant head with a curled trunk, ear and tusk on a round plinth")(lambda g: shatranj(g, "alfil", False))


# ------------------------------------------------------------------------------ airplanes & rounded triangle
def airliner(g):
    P(g, rpoly([(60, 98), (68, 98), (94, 112), (94, 118), (68, 114), (60, 114), (34, 118), (34, 112)], 3), "pearl", hem=True, sh=True, bbox=(34, 98, 94, 118), gloss=True)
    for x in (38, 90):
        P(g, rr(x - 6, 52, 12, 22, 6), "blue", sh=True, bbox=(x - 6, 52, x + 6, 74), gloss=True)
    P(g, rpoly([(60, 44), (68, 44), (118, 78), (118, 88), (68, 72), (60, 72), (10, 88), (10, 78)], 3.5), "pearl", hem=True, sh=True, bbox=(10, 44, 118, 88), gloss=True)
    P(g, rr(55, 6, 18, 112, 9), "pearl", hem=True, sh=True, bbox=(55, 6, 73, 118), gloss=True)
    P(g, ell(64, 20, 5, 7), "glass", sh=False, bbox=(59, 13, 69, 27), gloss=True)
    P(g, rr(61, 100, 6, 18, 3), "blue", sh=False, bbox=(61, 100, 67, 118), gloss=True)


sym("1f6e7", "a pearl airliner seen from above, nose up, with swept wings, blue engines and tail fin, and a glass cockpit")(airliner)


@sym("1f6ea", "a pearl airliner seen from above heading to the upper right, with swept wings, blue engines and a glass cockpit")
def _(g):
    g.xf = mm(R(45, 64, 64), S(0.8, 0.8, 64, 64))
    airliner(g)
    g.xf = None


@sym("1f6e8", "a small red-and-pearl propeller plane seen from above, nose up, with a straight high wing and a slate propeller")
def _(g):
    P(g, rr(38, 96, 52, 12, 6), "red", sh=True, bbox=(38, 96, 90, 108), gloss=True)
    P(g, rpoly([(57, 16), (71, 16), (68, 110), (60, 110)], 5), "pearl", hem=True, sh=True, bbox=(57, 16, 71, 110), gloss=True)
    P(g, rr(10, 36, 108, 18, 9), "red", sh=True, bbox=(10, 36, 118, 54), gloss=True)
    P(g, ell(64, 30, 5, 5), "glass", sh=False, bbox=(59, 25, 69, 35), gloss=True)
    P(g, rr(42, 9, 44, 7, 3.5), "slate", sh=True, bbox=(42, 9, 86, 16), gloss=True)
    P(g, circ(64, 13, 5), "silver", sh=False, bbox=(59, 8, 69, 18), gloss=True)


@sym("1f6c6", "a thick satin orange triangle outline with generously rounded corners")
def _(g):
    Z(g, strk(rpoly([(64, 16), (114, 104), (14, 104)], 12), 13), "orange", bbox=(8, 10, 120, 110))


# ------------------------------------------------------------------------------ supplemental: left half circle  U+1F907
@sym("1f907", "a satin teal left half circle, an open arc facing right")
def _(g):
    Z(g, strk(arc(78, 64, 40, 90, 270), 12), "teal", bbox=(32, 18, 84, 110))


# ------------------------------------------------------------------------------ crosses
def pommee(cx, cy, arm, w=13, knob=9.5, skip=()):
    s = ln(cx, cy - arm, cx, cy + arm, w) + ln(cx - arm, cy, cx + arm, cy, w)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        if (dx, dy) not in skip:
            s = s + Shape().disc(cx + dx * arm, cy + dy * arm, knob)
    return s


sym("1f542", "a gold cross pommee: an even cross whose four arms end in round knobs")(lambda g: Z(g, pommee(64, 64, 46), "gold", bbox=(8, 8, 120, 120)))
sym("1f540", "a gold ring around a gold cross pommee")(lambda g: Z(g, Shape().ring(64, 64, 51, 9) + pommee(64, 64, 30, 11, 8), "gold", bbox=(8, 8, 120, 120)))


@sym("1f541", "a gold cross pommee standing in a gold half-circle bowl")
def _(g):
    Z(g, strk(arc(64, 58, 46, 0, 180), 10) + pommee(64, 58, 34, 11, 8.5, skip=((0, 1),)) + ln(64, 58, 64, 104, 11), "gold", bbox=(14, 14, 114, 110))


@sym("1f546", "a pearl latin cross with a periwinkle hem, the cross bar set high")
def _(g):
    P(g, Shape().fill(rr(53, 8, 22, 112, 5)).fill(rr(24, 32, 80, 22, 5)), "pearl", hem=True, sh=True, bbox=(24, 8, 104, 120), gloss=True)


@sym("1f547", "a heavy gold latin cross with broad arms, the cross bar set high")
def _(g):
    Z(g, Shape().fill(rr(48, 8, 32, 112, 7)).fill(rr(18, 28, 92, 32, 7)), "gold", bbox=(18, 8, 110, 120))


# ------------------------------------------------------------------------------ hand indexes  U+1F597-1F5A3
def _skin(black):
    return ("plum", "gold", "#B3BCFF", 0.55) if black else ("yellow", "blue", "#C9483B", 0.5)


def hand_xf(point, left=False):
    m = {"r": None, "l": S(-1, 1, 64, 64), "u": R(-90, 64, 64), "d": R(90, 64, 64)}[point]
    if left:
        m = mm(S(-1, 1, 64, 64), m or symlib.IDENT)
    return m


def sideways(g, point, black):
    skin, cuff, crease, cop = _skin(black)
    g.xf = hand_xf(point)
    P(g, rr(6, 44, 22, 40, 7), cuff, sh=True, gloss=True)
    for x, y in ((46, 70), (58, 72), (70, 69)):
        P(g, rr(x - 7, y, 14, 14, 7), skin, sh=True, gloss=True)
    P(g, rr(24, 46, 54, 32, 15), skin, sh=True, gloss=True)
    P(g, rr(58, 50, 60, 13, 6.5), skin, sh=True, gloss=True)
    P(g, rr(36, 38, 38, 12, 6), skin, sh=True, gloss=True)
    I(g, strk("M 40 66 Q 50 70 64 68", 2.4), crease, op=cop)
    g.xf = None


def backhand(g, point, black):
    skin, cuff, crease, cop = _skin(black)
    g.xf = hand_xf(point)
    P(g, rr(6, 40, 22, 50, 7), cuff, sh=True, gloss=True)
    P(g, rr(24, 36, 62, 58, 24), skin, sh=True, gloss=True)
    for x, y, r in ((84, 64, 9), (84, 79, 9), (79, 92, 8)):
        P(g, circ(x, y, r), skin, sh=True, gloss=True)
    P(g, rr(64, 42, 54, 15, 7.5), skin, sh=True, gloss=True)
    I(g, strk("M 36 62 Q 52 64 70 62", 2.4) + strk("M 36 76 Q 52 78 70 78", 2.4), crease, op=cop * 0.7)
    g.xf = None


@sym("1f597", "white down pointing left hand index: a yellow left hand with a blue cuff and one long finger pointing down")
def _(g):
    g.xf = hand_xf("d", left=True)
    P(g, rr(6, 46, 24, 46, 6), "blue", sh=True, gloss=True)
    P(g, rr(26, 52, 50, 42, 15), "yellow", sh=True, gloss=True)
    P(g, rr(60, 52, 58, 15, 7.5), "yellow", sh=True, gloss=True)
    P(g, rr(52, 40, 28, 15, 7.5), "yellow", sh=True, gloss=True)
    for y in (70, 80, 90):
        I(g, Shape().stroke(f"M 58 {y} H 76", 2.4), "#C9483B", op=0.5)
    g.xf = None


_DIRN = {"l": "left", "r": "right", "u": "up", "d": "down"}
for _cp, _pt, _blk in ((0x1F598, "l", False), (0x1F599, "r", False), (0x1F59A, "l", True), (0x1F59B, "r", True),
                       (0x1F59E, "u", False), (0x1F59F, "d", False), (0x1F5A0, "u", True), (0x1F5A1, "d", True)):
    sym(f"{_cp:x}", f"a {'plum-gloved hand with a gold cuff' if _blk else 'yellow hand with a blue cuff'} seen edge-on, thumb along the top, "
        f"curled fingers below and the index finger pointing {_DIRN[_pt]}")(lambda g, p=_pt, b=_blk: sideways(g, p, b))
for _cp, _pt in ((0x1F59C, "l"), (0x1F59D, "r"), (0x1F5A2, "u"), (0x1F5A3, "d")):
    sym(f"{_cp:x}", f"the back of a plum-gloved fist with a gold cuff, three knuckles in front and the index finger pointing {_DIRN[_pt]}")(
        lambda g, p=_pt: backhand(g, p, True))
objlib.DARK_RIM.update({s: 0.5 for s in ("1f59a", "1f59b", "1f5a0", "1f5a1", "1f59c", "1f59d", "1f5a2", "1f5a3", "1f588", "1f5b8", "1f572")})


@sym("1f58e", "left writing hand: a yellow left hand with a blue cuff pinching a blue pencil that writes toward the lower right")
def _(g):
    P(g, rr(4, 50, 22, 44, 7), "blue", sh=True, gloss=True)
    P(g, rr(22, 44, 52, 46, 18), "yellow", sh=True, gloss=True)
    for y in (60, 71):
        I(g, strk(f"M 28 {y} Q 36 {y - 3} 44 {y}", 2.4), "#C9483B", op=0.45)
    g.xf = R(-34, 64, 64)
    P(g, rr(57, 4, 14, 84, 2.5), "blue", sh=True, bbox=(57, 4, 71, 88), gloss=True)
    P(g, rpoly([(57, 88), (71, 88), (64, 112)], 2), "sand", sh=True, bbox=(57, 88, 71, 112))
    P(g, rpoly([(61, 103), (67, 103), (64, 112)], 1), "plum", sh=False, bbox=(61, 103, 67, 112))
    g.xf = None
    P(g, Shape().line(36, 50, 70, 60, 14), "yellow", sh=True, gloss=True)
    P(g, Shape().line(38, 80, 64, 74, 13), "yellow", sh=True, gloss=True)
    I(g, strk("M 50 116 C 58 108 64 120 72 112 C 78 106 84 114 90 110", 3.2), "#5C678F", op=0.7)


# ------------------------------------------------------------------------------ office & desk objects
@sym("1f56e", "a closed red hardback book with a darker spine, a gold title label and pearl page edges")
def _(g):
    P(g, rr(34, 16, 72, 104, 6), "pearl", hem=True, sh=True, bbox=(34, 16, 106, 120), gloss=False)
    for y in (106, 111):
        I(g, strk(f"M 40 {y} H 100", 1.6), "#9CA8D6", op=0.8)
    P(g, rr(22, 8, 76, 106, 8), "red", sh=True, bbox=(22, 8, 98, 114), gloss=True)
    P(g, rr(22, 8, 14, 106, 7), "brick", sh=False, bbox=(22, 8, 36, 114), gloss=False)
    P(g, rr(46, 28, 40, 20, 4), "gold", sh=False, bbox=(46, 28, 86, 48), gloss=True)
    I(g, strk("M 54 38 H 78", 3), "#8A1040", op=0.6)


@sym("1f572", "no piracy: a pearl skull and crossbones on a plum disc, blocked by a red prohibition ring and slash")
def _(g):
    P(g, circ(64, 64, 50), "plum", sh=True, bbox=(14, 14, 114, 114), gloss=True)
    g.xf = S(0.68, 0.68, 64, 58)
    for a in (40, -40):
        g.xf = mm(S(0.68, 0.68, 64, 58), R(a, 64, 80))
        P(g, rr(10, 74, 108, 12, 6), "pearl", sh=False, bbox=(10, 74, 118, 86), gloss=True)
        for x, y in ((12, 74), (12, 86), (116, 74), (116, 86)):
            P(g, circ(x, y, 7), "pearl", sh=False, bbox=(x - 7, y - 7, x + 7, y + 7), gloss=True)
    g.xf = S(0.68, 0.68, 64, 58)
    P(g, "M 64 8 C 94 8 108 28 106 52 C 105 64 98 70 90 74 V 92 H 38 V 74 C 30 70 23 64 22 52 C 20 28 34 8 64 8 Z", "pearl", sh=True, bbox=(20, 8, 108, 92), gloss=True)
    for x in (46, 82):
        P(g, circ(x, 54, 11), "plum", sh=False, bbox=(x - 11, 43, x + 11, 65), gloss=False, flat=True)
    P(g, "M 64 66 L 72 80 H 56 Z", "plum", sh=False, bbox=(56, 66, 72, 80), gloss=False, flat=True, r=1.5)
    g.xf = None
    Z(g, Shape().ring(64, 64, 50, 12) + ln(30, 30, 98, 98, 12), "red", bbox=(8, 8, 120, 120), sh=True)


@sym("1f581", "an open silver clamshell mobile phone with a glass screen above the hinge and a slate keypad below")
def _(g):
    P(g, rr(36, 6, 56, 54, 12), "silver", sh=True, bbox=(36, 6, 92, 60), gloss=True)
    P(g, rr(44, 14, 40, 32, 5), "glass", sh=False, bbox=(44, 14, 84, 46), gloss=True)
    P(g, rr(58, 50, 12, 4, 2), "slate", sh=False, bbox=(58, 50, 70, 54), gloss=False, flat=True)
    P(g, rr(36, 66, 56, 56, 12), "silver", sh=True, bbox=(36, 66, 92, 122), gloss=True)
    P(g, rr(38, 56, 52, 12, 6), "slate", sh=True, bbox=(38, 56, 90, 68), gloss=True)
    P(g, rr(50, 72, 28, 9, 4.5), "blue", sh=False, bbox=(50, 72, 78, 81), gloss=True)
    keys = Shape()
    for j in range(3):
        for i in range(3):
            keys.fill(rr(46 + i * 13, 86 + j * 10, 10, 7, 3))
    P(g, keys, "slate", sh=False, bbox=(46, 86, 82, 113), gloss=False)


@sym("1f588", "a plum-black pushpin tilted to the lower left with a steel needle")
def _(g):
    g.xf = R(35, 64, 64)
    P(g, Shape().line(64, 62, 64, 120, 4), "steel", sh=True, bbox=(60, 62, 68, 120), gloss=True)
    P(g, rr(36, 52, 56, 13, 6.5), "plum", sh=True, bbox=(36, 52, 92, 65), gloss=True)
    P(g, rpoly([(52, 22), (76, 22), (80, 56), (48, 56)], 4), "plum", sh=True, bbox=(48, 22, 80, 56), gloss=True)
    P(g, rr(42, 8, 44, 18, 9), "plum", sh=True, bbox=(42, 8, 86, 26), gloss=True)
    g.xf = None


@sym("1f589", "a blue-lacquered pencil pointing to the lower left with a pink eraser, silver ferrule and sharpened wooden tip")
def _(g):
    g.xf = R(45, 64, 64)
    P(g, rr(54, 4, 20, 16, 6), "pink", sh=True, bbox=(54, 4, 74, 20), gloss=True)
    P(g, rr(53, 16, 22, 12, 2.5), "silver", sh=True, bbox=(53, 16, 75, 28), gloss=True)
    P(g, rr(54, 26, 20, 66, 2), "blue", sh=True, bbox=(54, 26, 74, 92), gloss=True)
    I(g, strk("M 64 30 V 88", 2.2), "#FFFFFF", op=0.35)
    P(g, rpoly([(54, 92), (74, 92), (64, 120)], 2), "sand", sh=True, bbox=(54, 92, 74, 120))
    P(g, rpoly([(60, 108), (68, 108), (64, 120)], 1.2), "plum", sh=False, bbox=(60, 108, 68, 120))
    g.xf = None


@sym("1f5a6", "a slate keyboard with rows of pearl keys and a pearl mouse on a curving cord")
def _(g):
    Z(g, strk("M 104 66 C 104 50 88 42 74 56", 3.2), "steel", bbox=(70, 40, 108, 70))
    P(g, rpoly([(10, 60), (84, 60), (88, 102), (6, 102)], 8), "slate", sh=True, bbox=(6, 60, 88, 102), gloss=True)
    keys = Shape()
    for j, (y, n, x0) in enumerate(((66, 6, 16), (77, 6, 14), (88, 6, 12))):
        for i in range(n):
            keys.fill(rr(x0 + i * 11.5, y, 9.5, 8, 2.5))
    P(g, keys, "pearl", sh=False, bbox=(12, 66, 82, 96), gloss=False)
    P(g, ell(106, 84, 14, 19), "pearl", hem=True, sh=True, bbox=(92, 65, 120, 103), gloss=True)
    I(g, strk("M 106 66 V 80 M 93 80 Q 106 84 119 80", 2), "#A7B2DB", op=0.9)


def monitor(g, cx, cy):
    P(g, rr(cx - 12, cy + 18, 24, 6, 3), "slate", sh=True, bbox=(cx - 12, cy + 18, cx + 12, cy + 24), gloss=True)
    P(g, rr(cx - 4, cy + 12, 8, 8, 1.5), "slate", sh=True, bbox=(cx - 4, cy + 12, cx + 4, cy + 20), gloss=False)
    P(g, rr(cx - 21, cy - 16, 42, 30, 6), "slate", sh=True, bbox=(cx - 21, cy - 16, cx + 21, cy + 14), gloss=True)
    P(g, rr(cx - 16, cy - 11, 32, 20, 3), "glass", sh=False, bbox=(cx - 16, cy - 11, cx + 16, cy + 9), gloss=True)


@sym("1f5a7", "three slate computer monitors with glass screens linked by blue network cables")
def _(g):
    Z(g, ln(64, 40, 64, 62, 5) + ln(30, 62, 98, 62, 5) + ln(30, 62, 30, 72, 5) + ln(98, 62, 98, 72, 5), "blue", bbox=(26, 38, 102, 76))
    monitor(g, 64, 22)
    monitor(g, 30, 86)
    monitor(g, 98, 86)
    P(g, circ(64, 62, 5), "blue", sh=False, bbox=(59, 57, 69, 67), gloss=True)


@sym("1f5a9", "a slate pocket calculator with a green display, pearl number keys and orange operator keys")
def _(g):
    P(g, rr(24, 6, 80, 116, 14), "slate", sh=True, bbox=(24, 6, 104, 122), gloss=True)
    P(g, rr(34, 16, 60, 24, 5), "lime", sh=False, bbox=(34, 16, 94, 40), gloss=True)
    P(g, text_shape("123", 76, 28, 12, "cap", 0.6), "plum", sh=False, bbox=(60, 20, 92, 36), flat=True)
    num, op = Shape(), Shape()
    for j in range(4):
        for i in range(4):
            (op if i == 3 else num).fill(rr(34 + i * 16, 50 + j * 17, 12, 12, 3.5))
    P(g, num, "pearl", sh=False, bbox=(34, 50, 78, 113), gloss=False)
    P(g, op, "orange", sh=False, bbox=(82, 50, 94, 113), gloss=True)


@sym("1f5ab", "a white hard-shell floppy disk: a pearl case with a steel shutter and a pearl label ruled in periwinkle")
def _(g):
    P(g, rpoly([(14, 12), (102, 12), (116, 26), (116, 116), (14, 116)], 9), "pearl", hem=True, sh=True, bbox=(14, 12, 116, 116), gloss=True)
    P(g, rr(38, 12, 52, 34, 3), "steel", sh=True, bbox=(38, 12, 90, 46), gloss=True)
    P(g, rr(72, 18, 10, 22, 2.5), "slate", sh=False, bbox=(72, 18, 82, 40), gloss=False, flat=True)
    P(g, rr(28, 62, 74, 46, 5), "storm", sh=True, bbox=(28, 62, 102, 108), gloss=False)
    I(g, strk("M 36 76 H 94 M 36 88 H 94 M 36 100 H 76", 2.4), "#5C678F", op=0.55)
    P(g, rr(18, 104, 6, 8, 2), "blue", sh=False, bbox=(18, 104, 24, 112), gloss=False, flat=True)


@sym("1f5ad", "a slate tape cartridge with a glass window over two brown tape reels and a pearl label")
def _(g):
    P(g, rr(8, 22, 112, 84, 12), "slate", sh=True, bbox=(8, 22, 120, 106), gloss=True)
    P(g, rr(24, 32, 80, 40, 10), "glass", sh=False, bbox=(24, 32, 104, 72), gloss=True)
    for x in (46, 82):
        P(g, circ(x, 52, 14), "brown", sh=True, bbox=(x - 14, 38, x + 14, 66), gloss=True)
        P(g, circ(x, 52, 6), "pearl", sh=False, bbox=(x - 6, 46, x + 6, 58), gloss=False)
    P(g, rr(26, 80, 76, 18, 4), "pearl", sh=True, bbox=(26, 80, 102, 98), gloss=False)
    I(g, strk("M 34 89 H 86", 2.4), "#9CA8D6", op=0.9)


@sym("1f5b7", "a silver fax machine with a slate handset, a keypad and a printed page feeding out of the top")
def _(g):
    P(g, rr(50, 8, 52, 52, 3), "pearl", hem=True, sh=True, bbox=(50, 8, 102, 60), gloss=False)
    I(g, strk("M 58 20 H 94 M 58 30 H 94 M 58 40 H 82", 2.6), "#9CA8D6", op=0.9)
    P(g, rr(8, 50, 112, 62, 14), "silver", sh=True, bbox=(8, 50, 120, 112), gloss=True)
    P(g, rr(46, 52, 62, 8, 4), "plum", sh=False, bbox=(46, 52, 108, 60), gloss=False, flat=True)
    P(g, rr(14, 42, 24, 64, 11), "slate", sh=True, bbox=(14, 42, 38, 106), gloss=True)
    P(g, rr(50, 68, 26, 12, 3), "lime", sh=False, bbox=(50, 68, 76, 80), gloss=True)
    keys = Shape()
    for j in range(2):
        for i in range(3):
            keys.fill(rr(82 + i * 10, 68 + j * 12, 8, 8, 2.5))
    P(g, keys, "pearl", sh=False, bbox=(82, 68, 110, 96), gloss=False)
    P(g, rr(50, 86, 26, 8, 4), "blue", sh=False, bbox=(50, 86, 76, 94), gloss=True)


@sym("1f5b8", "an optical disc icon: a silver disc with a pearl centre ring on a navy rounded square")
def _(g):
    P(g, rr(10, 10, 108, 108, 24), "navy", sh=True, bbox=(10, 10, 118, 118), gloss=True)
    P(g, circ(64, 64, 42), "silver", sh=True, bbox=(22, 22, 106, 106), gloss=True)
    I(g, Shape().ring(64, 64, 30, 2), "#B8C8F5", op=0.6)
    P(g, circ(64, 64, 15), "pearl", sh=False, bbox=(49, 49, 79, 79), gloss=False)
    P(g, circ(64, 64, 6), "navy", sh=False, bbox=(58, 58, 70, 70), gloss=False, flat=True)


def frame(g):
    P(g, Shape().fill(rr(8, 16, 112, 96, 12), 0), "gold", sh=True, bbox=(8, 16, 120, 112), gloss=True)
    for x, y in ((14, 22), (114, 22), (14, 106), (114, 106)):
        P(g, circ(x, y, 7), "gold", sh=True, bbox=(x - 7, y - 7, x + 7, y + 7), gloss=True)
    P(g, rr(24, 32, 80, 64, 4), "brown", sh=False, bbox=(24, 32, 104, 96), gloss=False, flat=True)


@sym("1f5bd", "a gold picture frame with corner bosses holding a grid of six glass tiles")
def _(g):
    frame(g)
    t = Shape()
    for j in range(2):
        for i in range(3):
            t.fill(rr(28 + i * 25, 36 + j * 29, 22, 26, 3))
    P(g, t, "glass", sh=False, bbox=(28, 36, 100, 92), gloss=True)


@sym("1f5be", "a gold picture frame with corner bosses around a pearl panel crossed by a red X")
def _(g):
    frame(g)
    P(g, rr(28, 36, 72, 56, 3), "pearl", sh=False, bbox=(28, 36, 100, 92), gloss=False)
    Z(g, ln(40, 44, 88, 84, 8) + ln(88, 44, 40, 84, 8), "red", bbox=(34, 40, 94, 88))


# ------------------------------------------------------------------------------ notes, documents and pages  U+1F5C5-1F5D0
def sheet(g, x, y, w, h, ramp, fold, lines):
    hem = ramp == "pearl"
    ink = "#9CA8D6" if hem else "#E8782A"
    if fold:
        k = 15
        P(g, rpoly([(x, y), (x + w - k, y), (x + w, y + k), (x + w, y + h), (x, y + h)], [4, 1, 1, 4, 4]), ramp, hem=hem, sh=True, bbox=(x, y, x + w, y + h), gloss=False)
        P(g, rpoly([(x + w - k, y), (x + w - k, y + k), (x + w, y + k)], [1, 2.5, 1]), "storm" if hem else "orange", sh=False, bbox=(x + w - k, y, x + w, y + k), gloss=False)
    else:
        P(g, rr(x, y, w, h, 4), ramp, hem=hem, sh=True, bbox=(x, y, x + w, y + h), gloss=False)
    if lines:
        n = max(2, int((h - 24) // 11))
        s = Shape()
        for i in range(n):
            yy = y + 16 + i * 11 + (6 if fold else 0)
            if yy > y + h - 10:
                break
            s = s + ln(x + 10, yy, x + w - (22 if i == n - 1 else 10), yy, 3.2)
        I(g, s, ink, op=0.9)


def paper(g, kind, form, lines):
    w, h, ramp = (70, 70, "yellow") if kind == "note" else (66, 90, "pearl")
    stack = form == "stack"
    off = 9 if stack else 0
    x0, y0 = (128 - w - 2 * off) / 2, (128 - h - 2 * off) / 2
    if stack:
        for k in (2, 1):
            sheet(g, x0 + k * off, y0 + (2 - k) * off, w, h, ramp, False, False)
    sheet(g, x0, y0 + 2 * off, w, h, ramp, form == "fold", lines)


_PAPER = [(0x1F5C5, "note", "fold", False), (0x1F5C6, "note", "flat", False), (0x1F5C7, "note", "stack", False),
          (0x1F5C8, "note", "fold", True), (0x1F5C9, "note", "flat", True), (0x1F5CA, "note", "stack", True),
          (0x1F5CB, "doc", "fold", False), (0x1F5CC, "doc", "flat", False), (0x1F5CD, "doc", "stack", False),
          (0x1F5CE, "doc", "fold", True), (0x1F5CF, "doc", "flat", True), (0x1F5D0, "doc", "stack", True)]
for _cp, _k, _fm, _ln in _PAPER:
    _what = ("a yellow square note" if _k == "note" else "a pearl portrait page") + \
            {"fold": " with a folded corner", "flat": "", "stack": " stacked three deep"}[_fm] + (" ruled with lines" if _ln else ", blank")
    sym(f"{_cp:x}", _what)(lambda g, k=_k, fm=_fm, l=_ln: paper(g, k, fm, l))


@sym("1f5df", "a pearl page with a folded corner and text lines, one line circled in red")
def _(g):
    sheet(g, 31, 19, 66, 90, "pearl", True, True)
    Z(g, strk(ell(60, 64, 26, 11), 4.5), "red", bbox=(32, 52, 88, 76))


# ------------------------------------------------------------------------------ window controls & font size
def button(g, ramp):
    P(g, rr(12, 12, 104, 104, 24), ramp, sh=True, bbox=(12, 12, 116, 116), gloss=True, crown=0.5)


@sym("1f5d5", "minimize: a glossy blue window-control button with a pearl bar along the bottom")
def _(g):
    button(g, "blue")
    P(g, rr(34, 78, 60, 14, 6), "pearl", sh=False, bbox=(34, 78, 94, 92), gloss=False)


@sym("1f5d6", "maximize: a glossy blue window-control button with a pearl window frame")
def _(g):
    button(g, "blue")
    P(g, Shape().stroke(rr_d(36, 36, 56, 56, 6), 7).fill(rr(32.5, 32.5, 63, 18, 6)), "pearl", sh=False, bbox=(32, 32, 96, 96), gloss=False)


@sym("1f5d7", "overlap: a glossy blue window-control button with two overlapping pearl window frames")
def _(g):
    button(g, "blue")
    P(g, Shape().stroke(rr_d(50, 30, 44, 40, 5), 6).fill(rr(47, 27, 50, 12, 5)), "pearl", sh=False, bbox=(46, 26, 98, 74), gloss=False)
    P(g, rr(30, 52, 50, 46, 5), "blue", sh=False, bbox=(30, 52, 80, 98), gloss=False)
    P(g, Shape().stroke(rr_d(34, 56, 42, 38, 5), 6).fill(rr(31, 53, 48, 12, 5)), "pearl", sh=False, bbox=(30, 52, 80, 98), gloss=False)


@sym("1f5d9", "cancellation X: a glossy red window-control button with a bold pearl X")
def _(g):
    button(g, "red")
    P(g, ln(42, 42, 86, 86, 13) + ln(86, 42, 42, 86, 13), "pearl", sh=False, bbox=(34, 34, 94, 94), gloss=False)


def fontsize(g, grow):
    small, big = (34, 76) if grow else (76, 34)
    xs, xb = (30, 80) if grow else (48, 98)
    P(g, text_shape("A", xs, 104 - small / 2, small, "cap", 1.0), "purple", sh=False, bbox=(xs - small / 2, 104 - small, xs + small / 2, 104), gloss=True)
    P(g, text_shape("A", xb, 104 - big / 2, big, "cap", 1.0), "blue", sh=False, bbox=(xb - big / 2, 104 - big, xb + big / 2, 104), gloss=True)


sym("1f5da", "increase font size: a small purple letter A followed by a large blue letter A on one baseline")(lambda g: fontsize(g, True))
sym("1f5db", "decrease font size: a large purple letter A followed by a small blue letter A on one baseline")(lambda g: fontsize(g, False))


# ------------------------------------------------------------------------------ bubbles
@sym("1f5e9", "right speech bubble: a pearl rounded speech bubble with its tail at the lower right and two slate text lines")
def _(g):
    P(g, Shape().fill(rr(10, 16, 108, 74, 30)).fill(rpoly([(78, 80), (106, 114), (100, 80)], 4)), "pearl", hem=True, sh=True, bbox=(10, 16, 118, 114), gloss=True)
    I(g, ln(32, 44, 96, 44, 6) + ln(32, 62, 80, 62, 6), "#5C678F", op=0.8)


@sym("1f5ec", "left thought bubble: a pearl cloud-shaped bubble trailing two small pearl circles to the lower left")
def _(g):
    for x, y, r in ((18, 112, 6), (30, 98, 9)):
        P(g, circ(x, y, r), "pearl", hem=True, sh=True, bbox=(x - r, y - r, x + r, y + r), gloss=True)
    P(g, Shape().disc(46, 52, 24).disc(70, 40, 28).disc(94, 54, 22).disc(80, 72, 20).disc(54, 72, 20), "pearl", hem=True, sh=True, bbox=(22, 12, 116, 92), gloss=True)


@sym("1f5ee", "left anger bubble: a spiky pearl burst with its tail at the lower left and a red jagged mark inside")
def _(g):
    P(g, Shape().fill(star_d(68, 56, 52, 0.76, 12, 3)).fill(rpoly([(34, 74), (10, 116), (54, 86)], 3)), "pearl", hem=True, sh=True, bbox=(10, 4, 120, 116), gloss=True)
    Z(g, strk("M 52 40 L 76 52 L 58 62 L 84 74", 8), "red", bbox=(46, 34, 90, 80))


# ------------------------------------------------------------------------------ ballot marks
for _cp, _w, _bx in ((0x1F5F4, "", False), (0x1F5F5, "", True), (0x1F5F6, "bold ", False), (0x1F5F7, "bold ", True)):
    _src = 0x1F5F4 if not _w else 0x1F5F6

    def _bx_(g, src=_src, bx=_bx):
        if bx:
            box(g)
            Z(g, text_shape(chr(src), 64, 64, 60, "box", 1.2), "red")
        else:
            Z(g, text_shape(chr(src), 64, 64, 96, "box", 1.4), "red")
    sym(f"{_cp:x}", (f"a pearl rounded checkbox with a slate-blue border and a {_w}red script X" if _bx else f"a {_w}satin red script X"))(_bx_)


@sym("1f5f8", "light check mark: a slim satin green check mark")
def _(g):
    Z(g, strk("M 20 68 L 46 96 L 108 28", 9), "green", bbox=(14, 22, 114, 102))


# ------------------------------------------------------------------------------ Misc Symbols Supplement: alchemy, radicals, Leibniz, geometry
@sym("1ced2", "alchemical symbol for oil inverted: three satin gold rings, two above and one below")
def _(g):
    Z(g, Shape().ring(40, 44, 17, 8) + Shape().ring(88, 44, 17, 8) + Shape().ring(64, 88, 17, 8), "gold", bbox=(18, 22, 110, 110))


@sym("1ced3", "alchemical symbol for moon-jupiter: a purple crescent moon whose lower tip runs into a crossed bar")
def _(g):
    cres = Shape().fill(arc(58, 50, 32, -55, -305) + " " + arc(84, 50, 28.5, 112, 248, move=False) + " Z")
    Z(g, cres + ln(56, 92, 108, 92, 9) + ln(92, 66, 92, 114, 9), "purple", bbox=(24, 16, 112, 118))


@sym("1ced4", "alchemical symbol for salt of tartar: a teal barred circle resting on an open box above a small cross")
def _(g):
    Z(g, strk(rr_d(36, 46, 56, 30, 4), 8) + Shape().ring(64, 32, 17, 8) + ln(47, 32, 81, 32, 7) + ln(64, 76, 64, 116, 8) + ln(48, 100, 80, 100, 8), "teal", bbox=(30, 10, 98, 120))


def radix(n):
    w = {2: 9, 3: 8, 4: 7}[n]
    x0, x1 = 14, 114
    seg = (x1 - x0 - 10) / n
    pts = [(x0, 70), (x0 + 8, 64)]
    for i in range(n):
        xa = x0 + 8 + seg * i
        pts += [(xa + seg * 0.38, 98), (xa + seg, 30 if i == n - 1 else 44)]
    return strk(poly_d(pts, False), w)


for _i, _n in enumerate((2, 3, 4)):
    sym(f"{0x1CEDD + _i:x}", f"{_n} nested satin green radical signs chained into one zigzag stroke")(lambda g, n=_n: Z(g, radix(n), "green", bbox=(8, 24, 120, 104)))


@sym("1cef0", "a satin blue ring crossed by a horizontal bar")
def _(g):
    Z(g, Shape().ring(64, 64, 24, 9) + ln(18, 64, 110, 64, 9), "blue", bbox=(12, 34, 116, 94))


sym("1cef1", "leibnizian division sign: a satin blue lower half circle")(lambda g: Z(g, strk(arc(64, 46, 36, 0, 180), 11), "blue", bbox=(22, 40, 106, 88)))
sym("1cef2", "leibnizian multiplication sign: a satin blue upper half circle")(lambda g: Z(g, strk(arc(64, 82, 36, 180, 360), 11), "blue", bbox=(22, 40, 106, 88)))
sym("1cef3", "leibnizian multiplication-division sign: a satin blue upper half circle above a lower half circle")(
    lambda g: Z(g, strk(arc(64, 50, 28, 180, 360), 10) + strk(arc(64, 78, 28, 0, 180), 10), "blue", bbox=(30, 16, 98, 112)))
sym("1cef4", "leibnizian fraction reduction sign: a satin blue upright stroke with a small cup hooked to the right at its top")(
    lambda g: Z(g, strk("M 50 114 L 50 34 " + arc(66, 34, 16, 180, 0, move=False), 10), "blue", bbox=(44, 12, 88, 118)))
sym("1cef5", "leibnizian fraction reduction sign-2: a satin blue upright stroke whose top curls over to the left")(
    lambda g: Z(g, strk("M 72 114 L 72 34 " + arc(58, 34, 14, 0, -180, move=False) + " L 44 44", 10), "blue", bbox=(38, 12, 78, 118)))

_APEX, _RS, _A0, _A1 = (64, 104), 62, -131, -49


def _radii(w=8):
    a, b = arc_pt(*_APEX, _RS, _A0), arc_pt(*_APEX, _RS, _A1)
    return strk(f"M {a[0]:.2f} {a[1]:.2f} L {_APEX[0]} {_APEX[1]} L {b[0]:.2f} {b[1]:.2f}", w), a, b


@sym("1cef6", "sector with chord: a satin orange fan, apex down, with a straight chord under its arc")
def _(g):
    r, a, b = _radii()
    Z(g, r + strk(arc(*_APEX, _RS, _A0, _A1), 8) + ln(a[0], a[1], b[0], b[1], 7), "orange", bbox=(18, 36, 110, 110))


@sym("1cef7", "sector with double arc: a satin orange fan, apex down, with two concentric arcs")
def _(g):
    r, a, b = _radii()
    Z(g, r + strk(arc(*_APEX, _RS, _A0, _A1), 8) + strk(arc(*_APEX, _RS - 14, _A0, _A1), 7), "orange", bbox=(18, 36, 110, 110))


@sym("1cef8", "sector with chord and dotted arc: a satin orange triangle of two radii and a chord under a dotted arc")
def _(g):
    r, a, b = _radii()
    s = r + ln(a[0], a[1], b[0], b[1], 8)
    for i in range(9):
        p = arc_pt(*_APEX, _RS + 6, _A0 + (_A1 - _A0) * i / 8)
        s = s + Shape().disc(p[0], p[1], 3.8)
    Z(g, s, "orange", bbox=(18, 32, 110, 110))


_V, _SL = (18, 100), -38


def _angle(w=8):
    p = arc_pt(*_V, 108, _SL)
    return strk(f"M {p[0]:.2f} {p[1]:.2f} L {_V[0]} {_V[1]} L 112 {_V[1]}", w)


def _concave(r):
    a, b = (_V[0] + r, _V[1]), arc_pt(*_V, r, _SL)
    c = arc_pt(*_V, r * 0.62, _SL / 2)
    return strk(f"M {a[0]:.2f} {a[1]:.2f} Q {c[0]:.2f} {c[1]:.2f} {b[0]:.2f} {b[1]:.2f}", 6)


sym("1cef9", "measured angle with double arc: a satin teal angle opening right with two arcs between its arms")(
    lambda g: Z(g, _angle() + strk(arc(*_V, 46, _SL, 0), 6) + strk(arc(*_V, 60, _SL, 0), 6), "teal", bbox=(12, 26, 118, 106)))
sym("1cefa", "measured angle with concave arc: a satin teal angle opening right with one arc bowed toward the vertex")(
    lambda g: Z(g, _angle() + _concave(54), "teal", bbox=(12, 26, 118, 106)))
sym("1cefb", "measured angle with double concave arc: a satin teal angle opening right with two arcs bowed toward the vertex")(
    lambda g: Z(g, _angle() + _concave(48) + _concave(64), "teal", bbox=(12, 26, 118, 106)))
sym("1cefc", "angle opening up: a satin purple V")(lambda g: Z(g, strk("M 30 24 L 64 106 L 98 24", 11), "purple", bbox=(24, 18, 104, 112)))
sym("1cefd", "hyperbola: a satin purple arch whose arms straighten toward the bottom")(
    lambda g: Z(g, strk("M 18 106 C 30 68 46 40 64 40 C 82 40 98 68 110 106", 11), "purple", bbox=(12, 34, 116, 112)))
