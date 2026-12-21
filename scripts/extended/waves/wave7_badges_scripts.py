"""Sillymoji Extended set, wave 7 (Spec 27.2): negative squared letters, circled/squared CJK badges, more arcade sprites, Unicode 17 geomantic
figures and historical asteroid symbols, editorial/control/keycap symbols, religion/weather/astrology, alchemical labware, Linear B, Mayan and
circled numbers.  Outlines for the font-based glyphs come from SIL OFL Noto fonts (extract_fonts3.py -> font_data3.py)."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d, kanji
from waves.wave2_board_astro import Z, ln, strk, pol  # noqa: F401
from waves.wave4_tarot_arcade import sprite, arrowhead  # noqa: F401
from waves.wave5_pictographs import tablet
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from data import font_data3
from data import wave7_table as T

symlib.GLYPHS.update(font_data3.GLYPHS)
N = T.name_of

# ------------------------------------------------------------------------------ 1. negative squared letters
for _cp in T.NEG_LETTERS:
    def _nl(g, ch=chr(0x41 + (_cp - 0x1F170))):
        P(g, rr(8, 8, 112, 112, 26), "red", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        P(g, text_shape(ch, 64, 64, 62, "cap", 2.2), "pearl", sh=False, bbox=(30, 28, 98, 100), gloss=False, flat=True)
    sym(f"{_cp:x}", f"{N(_cp)}: a glossy red rounded square with a bold pearl capital letter, matching the blood-type squares")(_nl)

# ------------------------------------------------------------------------------ 2. circled / squared / tortoise-shell CJK badges
for _cp, _r, _k in T.CJK:
    def _cj(g, cp=_cp, r=_r, k=_k):
        ch = T.cjk_char(cp)
        if k == "circle":
            ball(g, 64, 64, 56, r, sh=False, crown=0.6)
            Z(g, Shape().ring(64, 64, 47, 3.4), "pearl", bbox=(14, 14, 114, 114), op=0.55)
            kanji(g, ch, 64, 64, 58, "pearl", 1.8)
        elif k == "square":
            P(g, rr(8, 8, 112, 112, 26), r, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
            kanji(g, ch, 64, 64, 70, "pearl", 1.8)
        else:
            P(g, rr(8, 8, 112, 112, 30), "honey", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
            I(g, Shape().stroke("M 22 38 Q 16 38 16 44 V 84 Q 16 90 22 90", 4) + Shape().stroke("M 106 38 Q 112 38 112 44 V 84 Q 112 90 106 90", 4), "#6E3A26", op=0.75)
            kanji(g, ch, 64, 64, 58, "chessb", 1.6)
    sym(f"{_cp:x}", f"{N(_cp)}: a {'glossy ' + _r + ' ball' if _k == 'circle' else 'glossy ' + _r + ' rounded square' if _k == 'square' else 'honey tortoise-shell tile with brackets'} carrying the character {T.cjk_char(_cp)}")(_cj)

# ------------------------------------------------------------------------------ 3. more arcade sprites
RIFLE = [".....##.....", ".....##.....", ".....##.....", ".....##.....", ".....##.....", ".....##.....", "....####....", "....####....", "....oooo....", "...oooooo...", "...oooooo...", "...oo..oo..."]
for _k, (_n, _r) in enumerate((("left", 3), ("up", 0), ("right", 1), ("down", 2))):
    sym(f"{0x1CC65 + _k:x}", f"{_n}-pointing rifle: a chunky pixel-art rifle in satin steel and wood blocks")(
        lambda g, r=_r: sprite(g, RIFLE, {"#": "steel", "o": "wood"}, r))


def rays(g, inward):
    s = Shape()
    for i in range(8):
        a = math.radians(i * 45)
        r0, r1 = (30, 54) if not inward else (22, 50)
        s = s + ln(64 + r0 * math.cos(a), 64 + r0 * math.sin(a), 64 + r1 * math.cos(a), 64 + r1 * math.sin(a), 9)
    Z(g, s, "orange", bbox=(8, 8, 120, 120))
    if inward:
        for i in range(8):
            a = math.radians(i * 45)
            Z(g, arrowhead(64 + 36 * math.cos(a), 64 + 36 * math.sin(a), -math.cos(a), -math.sin(a), 16, 10), "yellow", bbox=(8, 8, 120, 120))
    else:
        P(g, circ(64, 64, 10), "yellow", sh=False, bbox=(54, 54, 74, 74), gloss=True)


sym("1cc69", "eight rays inward: eight orange rays converging on the centre, each ending in a yellow arrowhead")(lambda g: rays(g, True))
sym("1cc6a", "eight rays outward: eight orange rays radiating from a yellow centre dot")(lambda g: rays(g, False))

# ------------------------------------------------------------------------------ 4. geomantic figures & asteroid symbols (Unicode 17.0)
for _i, (_nm, _pat) in enumerate(T.GEO.items()):
    def _geo(g, pat=_pat):
        P(g, rr(8, 8, 112, 112, 26), "plum", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.5)
        for row, c in enumerate(pat):
            y = 30 + row * 23
            for x in ((64,) if c == "1" else (44, 84)):
                P(g, circ(x, y, 8), "gold", sh=False, bbox=(x - 8, y - 8, x + 8, y + 8), gloss=True)
    sym(f"{0x1CEE0 + _i:x}", f"geomantic figure {_nm}: four rows of gold dots, one or two per row, on a plum rounded tablet")(_geo)


def star_(g, x, y, r=8):
    P(g, star_d(x, y, r, 0.45, 5, 1), "yellow", sh=False, bbox=(x - r, y - r, x + r, y + r), gloss=True)


def A_hebe(g):
    P(g, "M 38 30 H 90 C 90 62 76 70 64 70 C 52 70 38 62 38 30 Z", "gold", sh=True, bbox=(38, 30, 90, 70), gloss=True)
    Z(g, ln(64, 70, 64, 96, 7) + ln(46, 100, 82, 100, 8), "gold", bbox=(40, 66, 88, 106))


def A_iris(g):
    for r_, c in ((38, "red"), (28, "yellow"), (18, "teal")):
        Z(g, strk(arc(64, 90, r_, 180, 360), 8), c, bbox=(20, 40, 108, 96))


def A_flora(g):
    Z(g, ln(64, 66, 64, 108, 6), "green", bbox=(58, 62, 70, 110))
    P(g, "M 64 94 C 80 86 90 88 94 78 C 82 74 70 80 64 94 Z", "green", sh=False, bbox=(64, 74, 94, 94), gloss=True)
    for i in range(5):
        a = math.radians(-90 + i * 72)
        x, y = 64 + 14 * math.cos(a), 46 + 14 * math.sin(a)
        P(g, circ(x, y, 10), "pink", sh=False, bbox=(x - 10, y - 10, x + 10, y + 10), gloss=True)
    P(g, circ(64, 46, 7), "yellow", sh=False, bbox=(57, 39, 71, 53), gloss=True)


def A_metis(g):
    P(g, "M 22 64 Q 64 28 106 64 Q 64 100 22 64 Z", "pearl", sh=False, bbox=(22, 36, 106, 92), gloss=False)
    ball(g, 64, 64, 14, "teal", sh=False, crown=0.5)
    P(g, circ(64, 64, 6), "plum", sh=False, bbox=(58, 58, 70, 70), flat=True)


def A_parthenope(g):
    Z(g, strk("M 40 28 C 36 70 48 96 64 96 C 80 96 92 70 88 28", 8) + ln(64, 36, 64, 96, 5) + ln(52, 36, 52, 90, 3.5) + ln(76, 36, 76, 90, 3.5) + ln(40, 28, 88, 28, 7), "gold", bbox=(30, 20, 98, 104))


def A_victoria(g):
    Z(g, strk(arc(64, 66, 32, 100, 440), 9), "green", bbox=(26, 28, 102, 104))
    star_(g, 64, 66, 16)


def A_egeria(g):
    P(g, "M 64 24 C 80 34 92 34 98 34 C 98 70 88 92 64 104 C 40 92 30 70 30 34 C 36 34 48 34 64 24 Z", "blue", sh=True, bbox=(30, 24, 98, 104), gloss=True)
    star_(g, 64, 62, 16)


def A_irene(g):
    Z(g, strk("M 28 92 C 50 84 76 70 98 40", 6), "green", bbox=(24, 36, 102, 96))
    for x, y, a in ((50, 82, -40), (66, 72, 40), (80, 58, -40), (88, 48, 40)):
        P(g, Shape().fill(ell(x, y, 10, 4.5)).tf(R(a, x, y)), "green", sh=False, bbox=(x - 12, y - 12, x + 12, y + 12), gloss=True)
    star_(g, 38, 40, 10)


def A_eunomia(g):
    P(g, Shape().fill(heart_d(64, 66, 30)), "red", sh=True, bbox=(30, 36, 98, 100), gloss=True)
    star_(g, 64, 64, 12)


def A_psyche(g):
    for sx in (-1, 1):
        P(g, circ(64 + sx * 18, 48, 17), "purple", sh=False, bbox=(0, 0, 128, 128), gloss=True)
        P(g, circ(64 + sx * 14, 80, 13), "pink", sh=False, bbox=(0, 0, 128, 128), gloss=True)
    P(g, rr(60, 36, 8, 56, 4), "plum", sh=False, bbox=(60, 36, 68, 92), flat=True)


def A_thetis(g):
    P(g, "M 24 82 C 30 40 70 24 100 40 C 84 40 72 50 70 62 C 66 82 46 94 24 82 Z", "teal", sh=True, bbox=(24, 24, 100, 94), gloss=True)
    P(g, "M 62 36 L 72 16 L 80 40 Z", "teal", sh=False, bbox=(62, 16, 80, 40), gloss=True)
    P(g, circ(46, 54, 3.4), "plum", sh=False, bbox=(42, 50, 50, 58), flat=True)


def A_melpomene(g):
    P(g, "M 64 14 L 72 78 H 56 Z", "silver", sh=True, bbox=(56, 14, 72, 78), gloss=True)
    Z(g, ln(44, 80, 84, 80, 9) + ln(64, 84, 64, 108, 8), "gold", bbox=(40, 74, 88, 112))


def A_fortuna(g):
    Z(g, Shape().ring(64, 64, 34, 8) + Shape().ring(64, 64, 8, 6) + ln(64, 30, 64, 98, 5) + ln(30, 64, 98, 64, 5) + ln(40, 40, 88, 88, 5) + ln(88, 40, 40, 88, 5), "gold", bbox=(22, 22, 106, 106))


def A_proserpina(g):
    ball(g, 64, 70, 30, "red", sh=True, crown=0.5)
    P(g, "M 50 42 L 54 30 L 60 38 L 64 28 L 68 38 L 74 30 L 78 42 Z", "red", sh=False, bbox=(50, 28, 78, 42), gloss=True, r=1)
    P(g, circ(64, 70, 8), "yellow", sh=False, bbox=(56, 62, 72, 78), gloss=True)


def A_bellona(g):
    Z(g, ln(44, 104, 44, 30, 6), "gold", bbox=(40, 26, 48, 108))
    P(g, "M 44 14 L 54 36 H 34 Z", "silver", sh=True, bbox=(34, 14, 54, 36), gloss=True)
    Z(g, strk("M 86 100 C 70 80 100 70 84 50 C 76 38 90 32 92 24", 6), "brown", bbox=(66, 20, 100, 104))


def A_amphitrite(g):
    for i in range(-3, 4):
        a = math.radians(-90 + i * 24)
        Z(g, ln(64, 98, 64 + 52 * math.cos(a), 98 + 52 * math.sin(a), 8), "pink", bbox=(8, 36, 120, 104))
    P(g, rr(48, 94, 32, 12, 5), "pink", sh=False, bbox=(48, 94, 80, 106), gloss=True)


def A_leukothea(g):
    P(g, "M 48 108 L 54 52 H 74 L 80 108 Z", "pearl", sh=True, bbox=(48, 52, 80, 108), gloss=True)
    P(g, rr(52, 36, 24, 18, 4), "yellow", sh=False, bbox=(52, 36, 76, 54), gloss=True)
    P(g, "M 48 36 L 64 20 L 80 36 Z", "red", sh=False, bbox=(48, 20, 80, 36), gloss=True)
    Z(g, ln(30, 44, 44, 44, 5) + ln(84, 44, 98, 44, 5), "yellow", bbox=(26, 40, 102, 48))


ASTER_FN = [A_hebe, A_iris, A_flora, A_metis, A_parthenope, A_victoria, A_egeria, A_irene, A_eunomia, A_psyche, A_thetis, A_melpomene, A_fortuna,
            A_proserpina, A_bellona, A_amphitrite, A_leukothea]
for _i, _fn in enumerate(ASTER_FN):
    def _as(g, fn=_fn):
        P(g, rr(8, 8, 112, 112, 26), "navy", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.5)
        fn(g)
    sym(f"{0x1CEC0 + _i:x}", f"historical asteroid symbol {T.ASTER[_i]}: a small emblem in satin colour on a night-blue rounded tablet")(_as)

# ------------------------------------------------------------------------------ 5-8 + Linear B: font-based glyphs
for _cp, _f, _r, _st, _sz, _gr in T.FONTED:
    def _fg(g, cp=_cp, r=_r, st=_st, sz=_sz, gr=_gr):
        if st == "tab":
            tablet(g)
        elif st == "term":
            tablet(g, "plum")
        elif st == "disc":
            P(g, circ(64, 64, 56), "terra", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
            Z(g, Shape().ring(64, 64, 48, 2.6), "plum", bbox=(14, 14, 114, 114), op=0.35)
            P(g, text_shape(chr(cp), 64, 64, sz, "box", gr), "plum", sh=False, bbox=(24, 24, 104, 104), gloss=False, flat=True)
            return
        Z(g, text_shape(chr(cp), 64, 64, sz if st == "bare" else 70, "box", gr), r, bbox=(14, 14, 114, 114))
    sym(f"{_cp:x}", f"{N(_cp)}: a satin {_r} glyph" + (" on a tablet" if _st in ("tab", "term") else ""))(_fg)

# ------------------------------------------------------------------------------ Mayan numerals U+1D2E0-1D2F3
for _n in range(20):
    def _my(g, n=_n):
        P(g, rr(8, 8, 112, 112, 26), "sand", hem=False, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.5)
        if n == 0:
            P(g, ell(64, 64, 38, 24), "brick", sh=False, bbox=(26, 40, 102, 88), gloss=True)
            for dx in (-18, 0, 18):
                I(g, Shape().stroke(f"M {64 + dx} 48 Q {64 + dx + 4} 64 {64 + dx} 80", 4), "#F7DC96", op=0.8)
            return
        bars, dots = divmod(n, 5)
        rows = (1 if dots else 0) + bars
        h = rows * 24
        y = 64 - h / 2 + 12
        if dots:
            xs = [64 + (i - (dots - 1) / 2) * 24 for i in range(dots)]
            for x in xs:
                P(g, circ(x, y, 9.5), "brick", sh=False, bbox=(x - 10, y - 10, x + 10, y + 10), gloss=True)
            y += 24
        for _ in range(bars):
            P(g, rr(22, y - 8, 84, 16, 8), "brick", sh=False, bbox=(22, y - 8, 106, y + 8), gloss=True)
            y += 24
    sym(f"{0x1D2E0 + _n:x}", f"mayan numeral {_n}: " + ("a brick-red shell glyph" if _n == 0 else f"{_n // 5} bar(s) and {_n % 5} dot(s)") + " on a sand stone tablet")(_my)

# ------------------------------------------------------------------------------ circled & negative circled numbers
for _k, _cp in enumerate(T.CIRCLED_NUM):
    def _cn(g, k=_k):
        P(g, circ(64, 64, 54), "pearl", hem=True, sh=True, bbox=(10, 10, 118, 118), gloss=False)
        Z(g, Shape().ring(64, 64, 45, 7), "plum", bbox=(14, 14, 114, 114))
        P(g, text_shape(str(k), 64, 64, 44 if k < 10 else 36, "cap", 2.4), "plum", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
    sym(f"{_cp:x}", f"{N(_cp)}: a pearl disc with a plum ring around the numeral {_k}")(_cn)
for _k, _cp in enumerate(T.NEG_NUM):
    def _nn(g, k=_k):
        ball(g, 64, 64, 56, "navy", sh=False, crown=0.6)
        P(g, text_shape(str(k), 64, 64, 44 if k < 10 else 36, "cap", 2.4), "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
    sym(f"{_cp:x}", f"{N(_cp)}: a glossy navy ball with the pearl numeral {_k}")(_nn)
