"""Sillymoji Extended set, wave 9 (Spec 27.2): finishes the Chess Symbols, Transport and Map, Supplemental Symbols and Pictographs,
Miscellaneous Symbols and Pictographs, Miscellaneous Symbols Supplement and Ancient Symbols blocks.

Abstract marks (Roman weight signs, shadowed circles, crosses formee, half-circles, hooks, script ballot X) are Noto Sans Symbols 2
outlines (SIL OFL, extract.py --target fonts5 -> font_data5.py); everything else is drawn."""
import math
import re
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d, chess_paint, CHESS_FOOT, CHESS_SIDE, CHESS_SKIRT
from waves.wave2_board_astro import Z, ln, strk, pol  # noqa: F401
from waves.wave3_retro_xiangqi import box  # noqa: F401
from waves.wave5_pictographs import tablet
from pics import place
from objlib import *  # noqa: F401,F403
import objlib
from reg import sym
import symlib
from data import font_data5
from data import wave9_table as T

symlib.GLYPHS.update(font_data5.GLYPHS)


def crosslet(g, cp, ramp, size, grow):
    """The dots are poured without the metal hotspot, which bleached the upper left one."""
    d = symlib.GLYPHS[chr(cp)][1]
    x0, y0, x1, y1 = symlib.path_bbox(d)
    k = size / max(x1 - x0, y1 - y0)
    parts = ([], [])
    for c in re.findall(r"M[^M]*", d):
        b = symlib.path_bbox(c)
        parts[b[2] - b[0] < 170].append(place(c, k, 64 - k * (x0 + x1) / 2, 64 - k * (y0 + y1) / 2))
    for part, shine in zip(parts, (None, False)):
        Z(g, Shape().fill(" ".join(part), grow), ramp, bbox=(12, 12, 116, 116), shine=shine)


# box-fitting the font's wide, flat bars made them half as heavy again as the other Roman signs
ROMAN_BARS = {0x10190: Shape().fill(rr(17, 39, 94, 11, 0.75)).fill(rr(17, 78, 94, 11, 0.75)), 0x10191: Shape().fill(rr(17, 58.5, 94, 11, 0.75))}


# ------------------------------------------------------------------------------ font-based marks
for _cp, _f, _r, _st, _sz, _gr in T.ITEMS:
    if chr(_cp) not in font_data5.GLYPHS or _cp in (0x1F5F4, 0x1F5F6):
        continue

    def _fg(g, cp=_cp, r=_r, st=_st, sz=_sz, gr=_gr):
        if st == "tab":
            tablet(g)
        if cp in (0x1F900, 0x1F901):
            crosslet(g, cp, r, sz, gr)
            return
        Z(g, ROMAN_BARS.get(cp) or text_shape(chr(cp), 64, 64, sz, "box", gr), r)
    sym(f"{_cp:x}", f"a satin {_r} glyph" + (" on a pearl rounded tablet" if _st == "tab" else ""))(_fg)


# ------------------------------------------------------------------------------ shatranj ferz & alfil  U+1FA54-1FA57
def shatranj(g, kind, white):
    s = Shape().fill(CHESS_FOOT)
    if kind == "ferz":
        s.fill(CHESS_SKIRT).fill(rr(42, 55, 44, 12, 6)).disc(64, 33, 25)
        ink = chess_paint(g, s, white)
        I(g, ln(54, 23, 74, 43, 5.5) + ln(74, 23, 54, 43, 5.5), ink)
    else:
        s.fill("M 52 56 C 54 78 48 90 38 100 H 92 C 82 90 78 78 80 56 Z")
        s.fill("M 48.3 24.3 C 41 31.5 31 42 25 62 C 23 70 21 77 19.6 84 C 19.4 85.5 18.5 86 17 86 C 14.8 86 13 87.8 13 90 C 13 92.6 15.5 94.5 19 94.5 "
               "C 28 94.5 32.5 84 37 75 C 41 67 44 62 50 56 L 60 40 Z", 4).disc(66, 42, 27).fill(ell(88, 48, 18, 24))
        ink = chess_paint(g, s, white)
        ear = ell(88, 48, 18, 24)
        I(g, "M 86.4 24.1 C 60 24 60 60 79.6 69.7 C 69.5 61 70.5 34 86.4 24.1 Z", ink, op=0.55, clip=ear)
        tusk = "M 55 61.5 C 54 74 46 83 34 82 C 40.5 77 43 70 44 59.5 Q 49.5 58.5 55 61.5 Z"
        I(g, Shape().fill(tusk, 3.4), "#A9844F")
        I(g, tusk, "#FFFDF4")
        I(g, Shape().disc(58, 36, 3.6), ink)


SHATRANJ_LOOK = {"ferz": "a round head marked with a diagonal cross, on a collar, a tapering body and a wide rounded base",
                 "alfil": "an elephant head, a curled trunk, a tusk and a large ear, on a wide rounded base"}
for _i, (_k, _w) in enumerate((("ferz", True), ("alfil", True), ("ferz", False), ("alfil", False))):
    sym(f"{0x1FA54 + _i:x}", f"{'white' if _w else 'black'} chess {_k}: {CHESS_SIDE[_w][0]} shatranj {_k} with {SHATRANJ_LOOK[_k]}, edged with {CHESS_SIDE[_w][1]} rim")(
        lambda g, k=_k, w=_w: shatranj(g, k, w))


# ------------------------------------------------------------------------------ airplanes & rounded triangle
# body ramp of the RGI airplane 2708, which holds on #FFFFFF at 16px
RAMPS["airframe"] = dict(highlight="#E3EAFF", core="#AFC0F2", falloff="#7B90D8", deep="#4C5CA8", bounce="#9CA8FF")


def airliner(g):
    """The RGI airplane 2708 with a slimmer fuselage."""
    for x in (38, 90):
        P(g, rr(x - 6, 52, 12, 22, 6), "blue", sh=True, bbox=(x - 6, 52, x + 6, 74))
    wings = rpoly([(60, 44), (68, 44), (118, 78), (118, 88), (68, 72), (60, 72), (10, 88), (10, 78)], 3.5)
    tail = rpoly([(60, 98), (68, 98), (94, 112), (94, 118), (68, 114), (60, 114), (34, 118), (34, 112)], 3)
    P(g, Shape().fill(wings).fill(tail).fill(rr(55, 6, 18, 112, 9)), "airframe", sh=True, bbox=(10, 6, 118, 118))
    I(g, "M 58.6 17.5 Q 64 12.8 69.4 17.5 L 68.6 22 Q 64 19.7 59.4 22 Z", "#262A82", r=1.5)
    I(g, "M 55 40 V 80 M 73 40 V 80 M 5 84.1 L 55 68.1 M 123 84.1 L 73 68.1 M 55 95 V 120 M 73 95 V 120 M 29 114.8 L 55 110.8 M 99 114.8 L 73 110.8",
      RAMPS["airframe"]["deep"], w=1.4, op=0.42, clip=wings + " " + tail)
    I(g, rr(61.7, 97, 4.6, 18.5, 2.3), "#2B62F0")


sym("1f6e7", "a periwinkle airliner seen from above, nose up, with swept wings, a tailplane, two blue engines, a blue tail fin and a dark cockpit window")(airliner)


@sym("1f6ea", "a periwinkle airliner seen from above heading to the upper right, with swept wings, a tailplane, two blue engines, a blue tail fin and a dark cockpit window")
def _(g):
    g.xf = mm(objlib.T(7.5, -8), mm(R(45, 64, 64), S(1.06, 1.06, 64, 64)))
    airliner(g)
    g.xf = None


@sym("1f6e8", "small airplane: a red single-engine propeller plane seen from above, nose up, with straight rounded wings, white wing bands, a tapered fuselage, a yellow spinner and a glass canopy")
def _(g):
    P(g, ell(64, 17, 31, 4.5), "slate", sh=False)
    sil = Shape().fill("M 64 16 C 75 16 80 28 79 46 L 70 110 Q 69 117 64 117 Q 59 117 58 110 L 49 46 C 48 28 53 16 64 16 Z")
    sil.fill(rr(5, 41, 118, 25, 11)).fill(rr(36, 95, 56, 17, 8))
    P(g, sil, "red", sh=True, bbox=(5, 16, 123, 117))
    for x in (18, 102):
        I(g, rr(x, 41, 8, 25, 0), "#FBFAFF")
    # the seams of 1f6e9
    I(g, "M 20 59.5 H 51.2 M 108 59.5 H 76.8 M 48.8 38 L 49.2 46 L 52.4 69 M 79.2 38 L 78.8 46 L 75.6 69 "
         "M 30 106 H 57.4 M 98 106 H 70.6 M 55.6 92 L 58 109.5 L 58.8 115 M 72.4 92 L 70 109.5 L 69.2 115",
      RAMPS["red"]["deep"], w=1.4, op=0.42, clip=rr(26, 41, 76, 25, 0) + " " + rr(36, 95, 56, 17, 8))
    P(g, "M 64 36 C 71 36 73 44 72 54 Q 71 62 64 62 Q 57 62 56 54 C 55 44 57 36 64 36 Z", "glass", sh=True, crown=0.8)
    P(g, "M 64 7 C 70 9 73 15 73 21 H 55 C 55 15 58 9 64 7 Z", "yellow", sh=True)


@sym("1f6c6", "a thick satin orange triangle outline with generously rounded corners")
def _(g):
    Z(g, strk(rpoly([(64, 16), (114, 104), (14, 104)], 12), 13), "orange", bbox=(8, 10, 120, 110))


# ------------------------------------------------------------------------------ supplemental: left half circle  U+1F907
@sym("1f907", "a satin teal left half circle, an open arc facing right")
def _(g):
    d = re.match(r"M[^M]*", symlib.GLYPHS["\U0001f906"][1])[0]  # the arc of the four dotted half circles
    k = 96 / 922
    Z(g, Shape().fill(place(d, k, 64 - k * 296, 64 + k * 413), 1.4), "teal")


# ------------------------------------------------------------------------------ crosses
def pommee(cx, cy, arm, w=13, knob=9.5):
    s = ln(cx, cy - arm, cx, cy + arm, w) + ln(cx - arm, cy, cx + arm, cy, w)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        s = s + Shape().disc(cx + dx * arm, cy + dy * arm, knob)
    return s


sym("1f542", "a gold cross pommee: an even cross whose four arms end in round knobs")(lambda g: Z(g, pommee(64, 64, 46), "gold", bbox=(8, 8, 120, 120)))
sym("1f540", "a gold ring around a gold cross pommee")(lambda g: Z(g, Shape().ring(64, 64, 51, 9) + pommee(64, 64, 30, 11, 8), "gold", bbox=(8, 8, 120, 120)))


@sym("1f541", "a gold cross pommee inside the upper opening of a gold half circle")
def _(g):
    Z(g, strk(arc(64, 55, 51, 0, 180), 9) + pommee(64, 55, 30, 11, 8), "gold", bbox=(8, 14, 120, 110))


@sym("1f546", "a pearl latin cross with a periwinkle hem, the cross bar set high")
def _(g):
    # the hem is a full pixel at 16px; the usual 1.5px inset one disappears on #FFFFFF
    I(g, Shape().fill(rr(50, 8, 28, 112, 6)).fill(rr(22, 29, 84, 28, 6)), BUBBLE_HEM)
    P(g, Shape().fill(rr(56, 14, 16, 100, 2)).fill(rr(28, 35, 72, 16, 2)), "bubble", sh=False, bbox=(24, 8, 104, 120), gloss=False)


@sym("1f547", "a heavy gold latin cross with broad arms, the cross bar set high")
def _(g):
    Z(g, Shape().fill(rr(48, 8, 32, 112, 7)).fill(rr(18, 28, 92, 32, 7)), "gold", bbox=(18, 8, 110, 120))


objlib.DARK_RIM.update({"1f5b8": 0.5, "1f5a9": 0.5, "1f5ad": 0.5})


# ------------------------------------------------------------------------------ office & desk objects
@sym("1f56e", "a closed red hardback book with a brick-red spine, pearl page edges at the right and a gold title label")
def _(g):
    cover = rr(24, 8, 80, 112, 8)
    P(g, cover, "red", gloss=True, bbox=(24, 8, 104, 120))
    P(g, rr(20, 4, 22.1, 120, 0), "brick", sh=False, bbox=(24, 8, 41, 120), clip=cover)
    I(g, "M 41 6 V 122", "#26111F", w=2.2, op=0.35, clip=cover)
    # page block of the RGI books 1f4d5
    P(g, rr(97, 12, 9, 104, 3), "pearl", sh=False, hem=True)
    I(g, "M 100.3 13.5 V 114.5 M 102.8 13.5 V 114.5", "#A7B2DB", w=0.9, op=0.8)
    P(g, rr(49, 28, 40, 24, 4), "gold", sh=False, bbox=(49, 28, 89, 52), shine=False)
    I(g, strk("M 57 36 H 81 M 57 44 H 74", 3), "#8A1040", op=0.6)


@sym("1f572", "no piracy: a pearl skull above crossed bones on a plum disc, blocked by a red prohibition ring and slash")
def _(g):
    # ring, slash and disc have the proportions of 1f6ab
    P(g, circ(64, 64, 51), "plum", sh=True, bbox=(14, 14, 114, 114), gloss=True)
    bones = Shape()
    for dy in (-5, 5):
        bones = bones + ln(46, 90 + dy, 82, 90 - dy, 6)
        for x, y in ((46, 90 + dy), (82, 90 - dy)):
            bones.disc(x, y, 4.6)
    P(g, bones, "pearl", sh=False, bbox=(42, 80, 86, 100), gloss=False)
    skull = Shape().disc(64, 53.5, 25).fill(rr(51.5, 67, 25, 14.5, 5))
    P(g, skull, "pearl", sh=True, bbox=(39, 28, 89, 82), gloss=False, shadow=RAMPS["plum"]["deep"])
    # the slash runs between the sockets, so both stay open
    for x in (50, 78):
        P(g, circ(x, 60.5, 7.4), "plum", sh=False, bbox=(x - 7, 53, x + 7, 68), gloss=False, flat=True)
    P(g, "M 64 66 L 68.4 74 H 59.6 Z", "plum", sh=False, bbox=(59, 66, 69, 74), gloss=False, flat=True, r=1.3)
    Z(g, Shape().ring(64, 64, 48, 11.5) + ln(30.1, 30.1, 97.9, 97.9, 11.5), "red", bbox=(8, 8, 120, 120), sh=True, shadow=RAMPS["plum"]["deep"])


@sym("1f581", "an open silver clamshell mobile phone with an earpiece and a glass screen above the hinge and a slate keypad below")
def _(g):
    P(g, rr(36, 6, 56, 54, 12), "silver", sh=True, bbox=(36, 6, 92, 60), gloss=True)
    P(g, rr(44, 18, 40, 32, 5), "glass", sh=False, bbox=(44, 18, 84, 50), gloss=True)
    P(g, rr(58, 10.5, 12, 3.6, 1.8), "slate", sh=False)
    P(g, rr(36, 66, 56, 56, 12), "silver", sh=True, bbox=(36, 66, 92, 122), gloss=True)
    hinge = rr(38, 56, 52, 12, 6)
    P(g, hinge, "slate", sh=True, bbox=(38, 56, 90, 68), gloss=True)
    dark_rim(g, hinge, op=0.5, k=(1.4, 1.7))
    P(g, rr(50, 72, 28, 9, 4.5), "blue", sh=False, bbox=(50, 72, 78, 81), gloss=True)
    keys = Shape()
    for j in range(3):
        for i in range(3):
            keys.fill(rr(46 + i * 13, 86 + j * 10, 10, 7, 3))
    P(g, keys, "slate", sh=False, bbox=(46, 86, 82, 113), gloss=False)


@sym("1f588", "a plum-black pushpin with a tapered body between a flat cap and a wide collar, tilted to the lower left on a pointed steel needle")
def _(g):
    g.xf = R(35, 64, 64)
    needle = "M 60.8 62 H 67.2 L 65.2 120.5 Q 64 122.5 62.8 120.5 Z"
    body = "M 52 20 H 76 L 80 56 H 48 Z"
    collar, cap = rr(36, 52, 56, 13, 6.5), rr(42, 8, 44, 18, 9)
    P(g, needle, "steel", sh=True, bbox=(60, 62, 68, 120), gloss=True)
    for d, bb in ((body, (48, 22, 80, 56)), (collar, (36, 52, 92, 65)), (cap, (42, 8, 86, 26))):
        P(g, d, "plum", sh=True, bbox=bb, gloss=True)
        dark_rim(g, d, op=0.75, k=(1.6, 1.8))
    g.xf = None


@sym("1f589", "a blue-lacquered hexagonal pencil pointing to the lower left with a pink eraser, a grooved silver ferrule, a scalloped paint edge, a sharpened wood cone and a graphite tip")
def _(g):
    g.xf = R(45, 64, 64)
    P(g, rr(54, 4, 20, 16, 6), "pink", sh=True, bbox=(54, 4, 74, 20), gloss=True)
    ferrule = rr(53, 16, 22, 12, 2.5)
    P(g, ferrule, "silver", sh=True, bbox=(53, 16, 75, 28), gloss=True)
    I(g, "M 50 20 H 78 M 50 24 H 78", "#5C678F", w=1.4, op=0.7, clip=ferrule)
    P(g, "M 54 90 H 74 L 67.5 109.5 H 60.5 Z", "sand", sh=True, bbox=(54, 90, 74, 120))
    I(g, rpoly([(60, 108), (68, 108), (64, 120)], [0, 0, 2]), "#43283D")
    # one scallop of paint per facet, as on the RGI pencil 270f
    paint = "M 54 28 H 74 V 91 Q 71 93.6 68 91 Q 64 94.4 60 91 Q 57 93.6 54 91 Z"
    P(g, paint, "blue", sh=True, bbox=(54, 26, 74, 92), gloss=True)
    I(g, "M 60 28 V 96 M 68 28 V 96", "#2D32A6", w=1.5, op=0.45, clip=paint)
    g.xf = None


@sym("1f5a6", "a slate keyboard with rows of pearl keys and a space bar, and a pearl mouse on a curving cord")
def _(g):
    L(g, "M 106 70 C 106 36 62 32 62 66", 4.5, "steel", sh=False, bbox=(60, 40, 108, 70))
    board = rpoly([(10, 60), (84, 60), (88, 102), (6, 102)], 8)
    P(g, board, "slate", sh=True, bbox=(6, 60, 88, 102), gloss=False)
    dark_rim(g, board, op=0.5, k=(2.2, 2.5))
    keys = Shape()
    for y, p in ((66, 11.2), (77, 11.55), (88, 11.9)):
        w, x0 = p - 2, 47 - 3 * p + 1
        for i in range(6) if y < 88 else (0, 5):
            keys.fill(rr(x0 + i * p, y, w, 8, 2.5))
    keys.fill(rr(x0 + p, y, 4 * p - 2, 8, 2.5))
    P(g, keys, "pearl", sh=False, bbox=(12, 66, 82, 96), gloss=False)
    shell = ell(106, 84, 14, 19)
    P(g, shell, "pearl", hem=True, sh=True, bbox=(92, 65, 120, 103), gloss=True)
    I(g, strk("M 106 60 V 81.5 M 88 79 Q 106 84 124 79", 2), "#A7B2DB", op=0.9, clip=shell)


def monitor(g, cx, cy):
    P(g, rr(cx - 12, cy + 18, 24, 6, 3), "slate", sh=True, bbox=(cx - 12, cy + 18, cx + 12, cy + 24), gloss=True)
    P(g, rr(cx - 4, cy + 12, 8, 8, 1.5), "slate", sh=True, bbox=(cx - 4, cy + 12, cx + 4, cy + 20), gloss=False)
    case = rr(cx - 21, cy - 16, 42, 30, 6)
    P(g, case, "slate", sh=True, bbox=(cx - 21, cy - 16, cx + 21, cy + 14), gloss=False)
    dark_rim(g, case, op=0.5, k=(1.8, 2.1))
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
    P(g, text_shape("123", 72, 28, 14, "cap", 0.2), "plum", sh=False, bbox=(50, 20, 90, 36), flat=True)
    num, op = Shape(), Shape()
    for j in range(4):
        for i in range(4):
            (op if i == 3 else num).fill(rr(34 + i * 16, 50 + j * 17, 12, 12, 3.5))
    P(g, num, "pearl", sh=False, bbox=(34, 50, 78, 113), gloss=False)
    P(g, op, "orange", sh=False, bbox=(82, 50, 94, 113), gloss=True)


@sym("1f5ad", "a slate tape cartridge with a pearl label along the top and a window showing a full and a nearly empty tape reel")
def _(g):
    P(g, rr(8, 16, 112, 96, 11), "slate", sh=True, bbox=(8, 16, 120, 112), gloss=False)
    P(g, rr(18, 25, 92, 22, 4), "pearl", sh=False, bbox=(18, 25, 110, 47), gloss=False)
    P(g, "M 18 25 H 110 V 32.5 H 18 Z", "red", sh=False, clip=rr(18, 25, 92, 22, 4))
    I(g, "M 26 39.5 H 82", "#9CA8D6", w=3)
    win = rr(18, 54, 92, 48, 7)
    P(g, win, "glass", sh=False, bbox=(18, 54, 110, 102), gloss=False)
    I(g, "M 47 97.5 L 91.6 90.6", "#6E3A26", w=2.6)  # tape running between the reels
    # a full and an empty reel: two equal ones read as a pair of eyes
    for x, y, r_ in ((44, 78, 21), (90, 80, 12)):
        P(g, circ(x, y, r_), "brown", sh=True, bbox=(x - r_, y - r_, x + r_, y + r_), gloss=False, shadow=RAMPS["glass"]["deep"])
        P(g, circ(x, y, 7), "pearl", sh=False, gloss=False)
        for k in range(3):
            a = math.radians(k * 120 - 90)
            I(g, f"M {f(x + 3 * math.cos(a))} {f(y + 3 * math.sin(a))} L {f(x + 6 * math.cos(a))} {f(y + 6 * math.sin(a))}", "#5C678F", w=2)


@sym("1f5b7", "a silver fax machine with a slate handset resting along its left side, a small screen, a blue button, a keypad and a printed page feeding out of a slot in the top")
def _(g):
    P(g, rr(50, 8, 52, 52, 3), "pearl", hem=True, sh=True, bbox=(50, 8, 102, 60), gloss=False)
    I(g, strk("M 58 20 H 94 M 58 30 H 94 M 58 40 H 82", 2.6), "#9CA8D6", op=0.9)
    P(g, rr(8, 50, 112, 62, 14), "silver", sh=True, bbox=(8, 50, 120, 112), gloss=True)
    P(g, rr(45, 47, 62, 12, 5), "slate", sh=True)
    hand = Shape().fill(rr(19, 52, 12, 44, 6)).fill(rr(14, 42, 24, 21, 8)).fill(rr(14, 85, 24, 21, 8))
    P(g, hand, "slate", sh=True, bbox=(14, 42, 38, 106))
    dark_rim(g, hand, op=0.5, k=(1.8, 2.1))
    P(g, rr(50, 68, 26, 12, 3), "lime", sh=False, bbox=(50, 68, 76, 80), gloss=True)
    keys = Shape()
    for j in range(2):
        for i in range(3):
            keys.fill(rr(82 + i * 10, 68 + j * 12, 8, 8, 2.5))
    P(g, keys, "pearl", sh=False, bbox=(82, 68, 110, 96), gloss=False)
    P(g, rr(50, 86, 26, 8, 4), "blue", sh=False, bbox=(50, 86, 76, 94), gloss=True)


@sym("1f5b8", "an optical disc icon: a silver disc with faint rainbow bands and a pearl centre ring on a navy rounded square")
def _(g):
    P(g, rr(10, 10, 108, 108, 24), "navy", sh=True, bbox=(10, 10, 118, 118), gloss=True)
    P(g, circ(64, 64, 42), "silver", sh=True, bbox=(22, 22, 106, 106), gloss=True, shadow=RAMPS["navy"]["deep"])
    for a0, a1, c, op in ((-60, -10, "#DE6BFF", 0.4), (-10, 30, "#5CEAD4", 0.36), (120, 170, "#FF6BA6", 0.32), (170, 215, "#9CA8FF", 0.36)):
        I(g, arc(64, 64, 40.5, a0, a1) + " L 64 64 Z", c, op=op)
    P(g, circ(64, 64, 15), "pearl", sh=False, bbox=(49, 49, 79, 79), gloss=False)
    P(g, circ(64, 64, 6), "navy", sh=False, bbox=(58, 58, 70, 70), gloss=False, flat=True)


def frame(g):
    P(g, Shape().fill(rr(8, 16, 112, 96, 12), 0), "gold", sh=True, bbox=(8, 16, 120, 112), gloss=True)
    # the mitre joints of 1f5bc
    I(g, "M 14 22 L 25 33 M 114 22 L 103 33 M 14 106 L 25 95 M 114 106 L 103 95", "#A64E29", w=1.4, op=0.5)
    for x, y in ((14, 22), (114, 22), (14, 106), (114, 106)):
        P(g, circ(x, y, 7), "gold", sh=True, bbox=(x - 7, y - 7, x + 7, y + 7), gloss=True)
    P(g, rr(24, 32, 80, 64, 4), "brown", sh=False, bbox=(24, 32, 104, 96), gloss=False, flat=True)


@sym("1f5bd", "a gold picture frame with mitred corners under round bosses, holding a grid of six glass tiles")
def _(g):
    frame(g)
    t = Shape()
    for j in range(2):
        for i in range(3):
            t.fill(rr(28 + i * 25, 36 + j * 29.5, 22, 26.5, 3))
    P(g, t, "glass", sh=False, bbox=(28, 36, 100, 92), gloss=True)


@sym("1f5be", "a gold picture frame with mitred corners under round bosses, around a pearl panel crossed by a red X")
def _(g):
    frame(g)
    P(g, rr(28, 36, 72, 56, 3), "pearl", sh=False, bbox=(28, 36, 100, 92), gloss=False)
    Z(g, ln(40, 44, 88, 84, 8) + ln(88, 44, 40, 84, 8), "red", bbox=(34, 40, 94, 88))


# ------------------------------------------------------------------------------ notes, documents and pages  U+1F5C5-1F5D0
def sheet(g, x, y, w, h, ramp, fold, lines, firm=False):
    pearl = ramp == "pearl"
    hem = BUBBLE_HEM if pearl else "#C9641E"  # keeps stacked yellow sheets apart
    ink = "#9CA8D6" if pearl else "#E8782A"
    k = 15
    if fold:
        P(g, rpoly([(x, y), (x + w - k, y), (x + w, y + k), (x + w, y + h), (x, y + h)], [4, 1, 1, 4, 4]), ramp, hem=hem, sh=True, bbox=(x, y, x + w, y + h), gloss=False)
    else:
        P(g, rr(x, y, w, h, 4), ramp, hem=hem, sh=True, bbox=(x, y, x + w, y + h), gloss=False)
    if firm:
        # a blank page has no marks, so a second hem and a lower-right band carry it on #FFFFFF at 16px
        edge = rpoly([(x, y), (x + w - k, y), (x + w, y + k), (x + w, y + h), (x, y + h)], [4, 1, 1, 4, 4]) if fold else rr(x, y, w, h, 4)
        I(g, Shape().stroke(edge, 3.6), BUBBLE_HEM, op=0.6, clip=edge)
        dark_rim(g, edge, op=0.6, k=(3.4, 3.8), color=BUBBLE_HEM)
    if fold:
        P(g, rpoly([(x + w - k, y), (x + w - k, y + k), (x + w, y + k)], [1, 2.5, 1]), "storm" if pearl else "orange", sh=True, shadow=RAMPS[ramp]["deep"],
          bbox=(x + w - k, y, x + w, y + k), gloss=False)
    if lines:
        n = max(2, int((h - 24) // 11))
        s = Shape()
        for i in range(n):
            yy = y + 16 + i * 11 + (6 if fold else 0)
            if yy > y + h - 10:
                break
            s = s + ln(x + 10, yy, x + w - (22 if i == n - 1 else 10), yy, 3.2)
        I(g, s, ink, op=0.9)


RAMPS["noteback1"] = dict(highlight="#FFD94A", core="#FFC22E", falloff="#F59A20", deep="#C9641E", bounce="#FF8C6B")
RAMPS["noteback2"] = dict(highlight="#FFC22E", core="#F7A424", falloff="#E38220", deep="#B8541E", bounce="#FF8C6B")


def paper(g, kind, form, lines):
    w, h, ramp = (96, 96, "yellow") if kind == "note" else (76, 106, "pearl")
    stack = form == "stack"
    if stack:
        w, h = (84, 84) if kind == "note" else (68, 92)
    off = 11 if stack else 0
    firm = ramp == "pearl" and not lines
    x0, y0 = (128 - w - 2 * off) / 2, (128 - h - 2 * off) / 2
    if stack:
        for k in (2, 1):
            sheet(g, x0 + k * off, y0 + (2 - k) * off, w, h, ramp if ramp == "pearl" else f"noteback{k}", False, False, firm)
    sheet(g, x0, y0 + 2 * off, w, h, ramp, form == "fold", lines, firm)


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
    sheet(g, 26, 10, 76, 108, "pearl", True, False)
    I(g, "M 38 28 H 76 M 38 40 H 90 M 44 64 H 84 M 38 88 H 90 M 38 100 H 74", "#9CA8D6", w=3.6, op=0.95)
    Z(g, strk(ell(64, 64, 31, 13), 5.5), "red", bbox=(30, 48, 98, 80), gloss=False)


# ------------------------------------------------------------------------------ window controls & font size
def button(g, ramp):
    P(g, rr(12, 12, 104, 104, 24), ramp, sh=True, bbox=(12, 12, 116, 116), gloss=True, crown=0.5)


@sym("1f5d5", "minimize: a blue window-control button with a pearl bar along the bottom")
def _(g):
    button(g, "blue")
    P(g, rr(34, 78, 60, 14, 6), "pearl", sh=False, bbox=(34, 78, 94, 92), gloss=False)


@sym("1f5d6", "maximize: a blue window-control button with a pearl window frame")
def _(g):
    button(g, "blue")
    P(g, Shape().stroke(rr_d(36, 36, 56, 56, 6), 7).fill(rr(32.5, 32.5, 63, 18, 6)), "pearl", sh=False, bbox=(32, 32, 96, 96), gloss=False)


@sym("1f5d7", "overlap: a blue window-control button with two overlapping pearl window frames")
def _(g):
    button(g, "blue")
    # the back frame stops short of the front one; covering it with a blue patch never matches the button's gradient
    P(g, Shape().stroke("M 50 43 V 35 Q 50 30 55 30 H 89 Q 94 30 94 35 V 67 Q 94 72 89 72 H 88", 6).fill(rr(47, 27, 50, 12, 5)), "pearl", sh=False, bbox=(46, 26, 98, 76), gloss=False)
    P(g, Shape().stroke(rr_d(34, 56, 42, 38, 5), 6).fill(rr(31, 53, 48, 12, 5)), "pearl", sh=False, bbox=(30, 52, 80, 98), gloss=False)


@sym("1f5d9", "cancellation X: a red window-control button with a bold pearl X")
def _(g):
    button(g, "red")
    P(g, ln(42, 42, 86, 86, 13) + ln(86, 42, 42, 86, 13), "pearl", sh=False, bbox=(34, 34, 94, 94), gloss=False)


def fontsize(g, grow):
    parts = [(36, "purple"), (80, "blue")] if grow else [(80, "purple"), (36, "blue")]
    shapes = [text_shape("A", 0, 106 - h / 2, h, "cap", 1.0) for h, _ in parts]
    boxes = [s.bbox() for s in shapes]
    gap = 5
    x = 64 - (sum(b[2] - b[0] for b in boxes) + gap) / 2
    for s, b, (h, ramp) in zip(shapes, boxes, parts):
        P(g, s.tf(objlib.T(x - b[0], 0)), ramp, sh=False, bbox=(x, 106 - h, x + (b[2] - b[0]) * 1.2, 106 + h * .2), gloss=False)
        x += b[2] - b[0] + gap


sym("1f5da", "increase font size: a small purple letter A followed by a large blue letter A on one baseline")(lambda g: fontsize(g, True))
sym("1f5db", "decrease font size: a large purple letter A followed by a small blue letter A on one baseline")(lambda g: fontsize(g, False))


# ------------------------------------------------------------------------------ bubbles
# The pearl ramp is too pale to hold an edge alone on #FFFFFF at 16px; this one matches the RGI 1f4ad / 1f5ef bodies.
RAMPS["bubble"] = dict(highlight="#FFFFFF", core="#F4F5FD", falloff="#C5CCE6", deep="#98A4D2", bounce="#9CA8FF")
BUBBLE_HEM = "#7E8BC4"


def flip(pts):
    return [(128 - x, y) for x, y in pts]


def speech_d(x, y, w, h, r, tip_y, right=False, tail=None):
    """Rounded bubble with the proportions of the RGI 1f4ac: its tail starts one corner radius, or `tail`, in from the lower left (or right) corner."""
    k, tail = r / 26, tail or r
    pts = [(0, 0), (w, 0), (w, h), (tail + 24 * k, h), (tail - 2 * k, tip_y - y), (tail, h), (0, h)]
    # rpoly() takes true radii: a blunt corner needs a larger one and the sharp tip a smaller one for the same cut
    return rpoly([(x + w - px if right else x + px, y + py) for px, py in pts], [r, r, r, 10 * k, 1.3 * k, 3 * k, r])


def scallop_d(lobes):
    """Outer outline of a clockwise ring of overlapping (x, y, r) lobes as one path, so the hem has no notches at the joins."""
    mx, my = (sum(l[i] for l in lobes) / len(lobes) for i in (0, 1))
    joins = []
    for (x0, y0, r0), (x1, y1, r1) in zip(lobes, lobes[1:] + lobes[:1]):
        dx, dy = x1 - x0, y1 - y0
        q = math.hypot(dx, dy)
        m = (r0 * r0 - r1 * r1 + q * q) / (2 * q)
        h = math.sqrt(r0 * r0 - m * m)
        joins.append(max(((x0 + (m * dx + s * h * dy) / q, y0 + (m * dy - s * h * dx) / q) for s in (1, -1)),
                         key=lambda p: math.hypot(p[0] - mx, p[1] - my)))
    out = []
    for i, (x, y, r) in enumerate(lobes):
        a0, a1 = (math.degrees(math.atan2(p[1] - y, p[0] - x)) for p in (joins[i - 1], joins[i]))
        out.append(arc(x, y, r, a0, a0 + (a1 - a0) % 360, move=(i == 0)))
    return " ".join(out) + " Z"


def qpoly(pts, rs):
    """Quadratic corners like round_poly() of the smileys generator: rpoly() rounds differently, and left/right partners must mirror."""
    out = []
    for i, (x, y) in enumerate(pts):
        ends = []
        for qx, qy in (pts[i - 1], pts[(i + 1) % len(pts)]):
            q = math.hypot(qx - x, qy - y)
            k = min(rs[i], math.dist((x, y), pts[i - 1]) / 2, math.dist((x, y), pts[(i + 1) % len(pts)]) / 2) / q
            ends.append(f"{objlib.f(x + (qx - x) * k)} {objlib.f(y + (qy - y) * k)}")
        out.append(f"{'L' if i else 'M'} {ends[0]} Q {objlib.f(x)} {objlib.f(y)} {ends[1]}")
    return " ".join(out) + " Z"


def soft_bubble(g, d, bbox=None, bounce="#B4BDF0", hem=(3.2, 0.54)):
    """Pearl body with the feathered inner hem of the RGI bubbles 1f5e8 and 1f5ef. The default bounce is quiet, because their glow stays in the tail."""
    name = f"p{g.k}"
    P(g, d, dict(RAMPS["bubble"], bounce=bounce), bbox=bbox, shadow=None)
    g.layer(f"{name}-hem", f'<g clip-path="url(#{g.i(name + "-mask")})"><path d="{d}" fill="none" stroke="{BUBBLE_HEM}" '
                           f'stroke-opacity="{hem[1]}" stroke-width="{hem[0]}" filter="url(#{g.blur(1.15)})" /></g>')


@sym("1f5e9", "right speech bubble: a pearl rounded speech bubble with its tail at the lower right and two slate text lines")
def _(g):
    soft_bubble(g, qpoly(flip([(10, 16), (118, 16), (118, 88), (60, 88), (34, 112), (36, 88), (10, 88)]), [26, 26, 26, 4, 3, 3, 26]))
    g.defs.append(f'<linearGradient id="{g.i("line")}" gradientUnits="userSpaceOnUse" x1="28" y1="0" x2="100" y2="0">'
                  '<stop offset="0%" stop-color="#7E88B5" /><stop offset="100%" stop-color="#5C678F" /></linearGradient>')
    I(g, ln(30, 40, 98, 40, 7) + ln(30, 62, 72, 62, 7), f'url(#{g.i("line")})')


@sym("1f5ea", "two speech bubbles: a blue speech bubble with its tail at the lower left in front of a pearl one with its tail at the lower right")
def _(g):
    soft_bubble(g, speech_d(44, 12, 76, 56, 22, 87, right=True))
    P(g, speech_d(8, 40, 80, 56, 22, 115), "blue", gloss=True)


@sym("1f5eb", "three speech bubbles: a blue bubble at the left in front of a purple one below, both with tails at the lower left, and a pearl one at the upper right with its tail at the lower right")
def _(g):
    # tails sit further out than on 1f4ac, or the blue one sinks into the purple bubble at 16px
    soft_bubble(g, speech_d(58, 10, 62, 46, 18, 72, right=True, tail=16))
    P(g, speech_d(32, 60, 62, 42, 18, 117, tail=16), "purple", gloss=True)
    P(g, speech_d(8, 22, 66, 46, 18, 83, tail=16), "blue", gloss=True)


CLOUD_LOBES = [(32, 54, 20), (50, 34, 22), (78, 32, 23), (98, 52, 20), (86, 70, 20), (61, 73, 20), (40, 69, 18)]


def thought(g, right):
    fl = (lambda x: 128 - x) if right else (lambda x: x)
    lobes = [(fl(x), y, r) for x, y, r in CLOUD_LOBES]
    soft_bubble(g, scallop_d(lobes[::-1] if right else lobes), bbox=(12, 9, 118, 93), bounce="#A6B1F8")
    for x, y, r in ((30, 101, 9), (15, 114, 6)):
        soft_bubble(g, circ(fl(x), y, r), bounce="#A6B1F8", hem=(2.2, 0.36))


sym("1f5ec", "left thought bubble: a pearl cloud-shaped bubble trailing two small pearl circles to the lower left")(lambda g: thought(g, False))
sym("1f5ed", "right thought bubble: a pearl cloud-shaped bubble trailing two small pearl circles to the lower right")(lambda g: thought(g, True))


@sym("1f5ee", "left anger bubble: a spiky pearl burst with its tail at the lower left and a red jagged mark inside")
def _(g):
    pts = star_pts(60, 54, 50, 37, 9)
    pts[8], pts[9] = (92, 114), (72, 90)
    soft_bubble(g, qpoly(flip(pts), [4.4] * 18))
    P(g, strk("M 82 40 L 64 56 L 78 62 L 56 78", 7.5), "red", gloss=False)


# Uneven spikes (angle, reach) keep the burst from reading as a gear or a badge.
MOOD = [(-102, 50), (-68, 60), (-36, 56), (-10, 60), (20, 54), (44, 62), (78, 50), (110, 60), (142, 56), (170, 60), (198, 53), (226, 61)]


def mood_d(cx=64, cy=64):
    pts = []
    for i, (a, reach) in enumerate(MOOD):
        b = MOOD[(i + 1) % len(MOOD)][0] + (360 if i == len(MOOD) - 1 else 0)
        for ang, rad in ((a, reach), ((a + b) / 2, 37)):
            t = math.radians(ang)
            pts.append((cx + rad * math.cos(t), cy + rad * 0.96 * math.sin(t)))
    return rpoly(pts, 2.4)


def mood_bolt_d(s=1.0, cx=64, cy=64):
    return rpoly([(cx + x * s, cy + y * s) for x, y in ((38, -54), (-48, 4), (-10, 14), (-38, 54), (48, -4), (10, -14))], 4 * s)


@sym("1f5f0", "mood bubble: a blue burst with uneven rounded spikes")
def _(g):
    P(g, mood_d(), "blue", gloss=True, crown=0.6)


@sym("1f5f1", "lightning mood bubble: an orange burst with uneven rounded spikes and a pearl lightning bolt inside")
def _(g):
    P(g, mood_d(), "orange", gloss=True, crown=0.6)
    P(g, mood_bolt_d(0.58), "pearl", shadow=RAMPS["orange"]["deep"])  # the pearl shadow glows on orange (spec 12.8)


@sym("1f5f2", "lightning mood: a plump slanted orange lightning bolt")
def _(g):
    P(g, mood_bolt_d(1.08), "orange", gloss=False, crown=0.6)


# ------------------------------------------------------------------------------ ballot marks
for _cp, _w, _bx in ((0x1F5F4, "", False), (0x1F5F5, "", True), (0x1F5F6, "bold ", False), (0x1F5F7, "bold ", True)):
    _src = 0x1F5F4 if not _w else 0x1F5F6

    def _bx_(g, src=_src, bx=_bx):
        if bx:
            box(g)
            Z(g, text_shape(chr(src), 64, 64, 60, "box", 7.0 if src == 0x1F5F6 else 1.2), "red")
        else:
            Z(g, text_shape(chr(src), 64, 64, 96 if src == 0x1F5F4 else 92, "box", 1.4 if src == 0x1F5F4 else 7.0), "red")
    sym(f"{_cp:x}", (f"a pearl rounded checkbox with a slate-blue border and a {_w}red script X" if _bx else f"a {_w}satin red script X"))(_bx_)


@sym("1f5f8", "light check mark: a slim satin green check mark")
def _(g):
    Z(g, strk("M 20 68 L 46 96 L 108 28", 9), "green", bbox=(14, 22, 114, 102))


# ------------------------------------------------------------------------------ Misc Symbols Supplement: alchemy, radicals, Leibniz, geometry
@sym("1ced2", "alchemical symbol for oil inverted: three satin gold rings, two above and one below")
def _(g):
    Z(g, Shape().ring(40, 44, 17, 8) + Shape().ring(88, 44, 17, 8) + Shape().ring(64, 88, 17, 8), "gold", bbox=(18, 22, 110, 110), shine=False)


@sym("1ced3", "alchemical symbol for moon-jupiter: a purple crescent moon bulging to the right, whose lower tip runs into a crossed bar")
def _(g):
    cres = Shape().fill("M 27 18 A 37.3 37.3 0 0 1 27 90 A 44.5 44.5 0 0 0 27 18 Z", 9)
    Z(g, cres + ln(27, 90, 107, 90, 9) + ln(87, 66, 87, 114, 9), "purple", bbox=(20, 12, 112, 118))


@sym("1ced4", "alchemical symbol for salt of tartar: a teal circle set halfway into the top edge of an open box, above a small cross")
def _(g):
    Z(g, strk(rr_d(30, 32, 68, 41, 4), 8) + Shape().ring(64, 32, 18, 8) + ln(64, 73, 64, 115, 8) + ln(46, 95, 82, 95, 8), "teal", bbox=(26, 10, 102, 119))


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
sym("1cef5", "leibnizian fraction reduction sign-2: a satin blue upright stroke under a small half circle that opens to the right")(
    lambda g: Z(g, strk("M 72 114 L 72 46 " + arc(72, 30, 16, 90, 270, move=False), 10), "blue", bbox=(44, 9, 88, 119)))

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
    for i in range(6):
        p = arc_pt(*_APEX, _RS + 6.4, -121 + 62 * i / 5)
        s = s + Shape().disc(p[0], p[1], 4)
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
