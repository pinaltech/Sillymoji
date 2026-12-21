"""Sillymoji Extended set (Spec 27.2): chess pieces, playing cards, mahjong tiles, classic dingbats and two pictograph orphans.

Drawn with the scripts/world part-stack kit.  Text on tiles and cards is outlined geometry (Spec 12.4): Latin/digits from
scripts/symbols/glyph_data.py, CJK from scripts/extended/cjk_data.py (Noto Sans CJK JP Black, OFL).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
EXT_DIR = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(EXT_DIR, "..", "world"))
import reg
for _f in ("worklist.txt", "worklist-preview.txt"):
    for _l in open(os.path.join(EXT_DIR, _f)):
        _p = _l.rstrip("\n").split("\t")
        if len(_p) >= 4:
            reg.WORK[_p[0]] = dict(name=_p[1], group=_p[2], sub=_p[3])
from objlib import *  # noqa: E402,F401,F403
import symlib  # noqa: E402
sys.path.insert(0, EXT_DIR)
from data import cjk_data  # noqa: E402
symlib.GLYPHS.update(cjk_data.GLYPHS)
from food.kit import ball  # noqa: E402
from food.ware import RAMPS as _R  # noqa: E402,F401  (cutlery ramp)
from reg import sym  # noqa: E402

RAMPS["chessw"] = dict(highlight="#FFFFFF", core="#F6E8C0", falloff="#DCC38C", deep="#8F6C3E", bounce="#F0B890")
RAMPS["chessb"] = dict(highlight="#8C7AA8", core="#4A3B61", falloff="#2E1E3D", deep="#1E1129", bounce="#7A4E94")
RAMPS["chessn"] = dict(highlight="#D9F2EC", core="#7FCFBF", falloff="#3E9A8F", deep="#1F5C5A", bounce="#8FE6D6")
RAMPS["ivory"] = dict(highlight="#FFFFFF", core="#FFFAE8", falloff="#F4E8CA", deep="#D9C39A", bounce="#FFD8A8")
RAMPS["jade"] = dict(highlight="#9DF0C8", core="#2FBF8A", falloff="#178A6A", deep="#0B5A55", bounce="#5CEAD4")
RAMPS["cardred"] = dict(highlight="#FFB58A", core="#F0384A", falloff="#C21B4B", deep="#8A1040", bounce="#FF78A8")
RAMPS["cardblack"] = dict(highlight="#7A6692", core="#3E2E58", falloff="#2B1A40", deep="#1E1129", bounce="#7A4E94")
RAMPS["cardback"] = dict(highlight="#8C9CFF", core="#4A5FE0", falloff="#2E3AA8", deep="#1B1F6E", bounce="#8A6BFF")
INK = "#3B1A2E"


# ------------------------------------------------------------------------------ shared helpers
def heart_shape(cx, cy, s):
    return Shape().fill(heart_d(cx, cy, s))


def diamond_shape(cx, cy, s):
    return Shape().fill(rpoly([(cx, cy - 1.15 * s), (cx + 0.82 * s, cy), (cx, cy + 1.15 * s), (cx - 0.82 * s, cy)], 0.16 * s))


def spade_shape(cx, cy, s):
    top = Shape().fill(heart_d(cx, cy, s)).tf(S(1, -1, cx, cy))
    return top + Shape().fill(rpoly([(cx - 0.5 * s, cy + 1.4 * s), (cx + 0.5 * s, cy + 1.4 * s), (cx, cy + 0.3 * s)], 0.12 * s))


def club_shape(cx, cy, s):
    sh = Shape().disc(cx, cy - 0.55 * s, 0.56 * s).disc(cx - 0.62 * s, cy + 0.2 * s, 0.56 * s).disc(cx + 0.62 * s, cy + 0.2 * s, 0.56 * s)
    return sh + Shape().fill(rpoly([(cx - 0.5 * s, cy + 1.4 * s), (cx + 0.5 * s, cy + 1.4 * s), (cx, cy - 0.1 * s)], 0.12 * s))


PIP = {"spades": spade_shape, "hearts": heart_shape, "diamonds": diamond_shape, "clubs": club_shape}


def text_shape(txt, cx, cy, size, mode="cap", grow=0.9):
    return Shape().glyphs(txt, cx, cy, size, mode=mode, grow=grow)


def tile_layout(g, face_rect, hem=True):
    pass


# ------------------------------------------------------------------------------ chess (U+2654-265E)
CHESS = [("king", True), ("queen", True), ("rook", True), ("bishop", True), ("knight", True), ("pawn", True),
         ("king", False), ("queen", False), ("rook", False), ("bishop", False), ("knight", False)]


def chess_piece(g, kind, white):
    ramp = {True: "chessw", False: "chessb", "n": "chessn"}[white]
    hem = white is True
    ink = INKC if white is True else ("#C9B8E8" if white is False else "#E6FFF8")
    P(g, rr(26, 100, 76, 16, 8), ramp, hem=hem, bbox=(26, 100, 102, 116), gloss=True)
    P(g, ell(64, 100, 34, 6), ramp, sh=False, hem=hem, bbox=(30, 94, 98, 106), gloss=False)
    bell = lambda top, w: f"M {64 - w} 100 C {64 - w} {100 - (100 - top) * .4} {64 - w * .5} {top + 8} 64 {top} C {64 + w * .5} {top + 8} {64 + w} {100 - (100 - top) * .4} {64 + w} 100 Z"
    if kind == "pawn":
        P(g, bell(56, 18), ramp, hem=hem, bbox=(44, 56, 84, 100), gloss=True)
        P(g, rr(46, 46, 36, 9, 4.5), ramp, hem=hem, bbox=(46, 46, 82, 55), gloss=True)
        P(g, circ(64, 32, 15), ramp, hem=hem, bbox=(49, 17, 79, 47), gloss=True)
    elif kind == "rook":
        P(g, "M 48 54 H 80 L 86 100 H 42 Z", ramp, hem=hem, bbox=(42, 54, 86, 100), gloss=True)
        P(g, rr(44, 44, 40, 11, 4), ramp, hem=hem, bbox=(44, 44, 84, 55), gloss=True)
        P(g, "M 40 14 H 52 V 24 H 58 V 14 H 70 V 24 H 76 V 14 H 88 V 46 H 40 Z", ramp, hem=hem, bbox=(40, 14, 88, 46), gloss=True, r=2)
        I(g, "M 50 34 L 78 34", ink, w=2.2, op=0.5)
    elif kind == "bishop":
        P(g, bell(66, 15), ramp, hem=hem, bbox=(48, 66, 80, 100), gloss=True)
        P(g, rr(44, 58, 40, 9, 4.5), ramp, hem=hem, bbox=(44, 58, 84, 67), gloss=True)
        P(g, ell(64, 38, 17, 24), ramp, hem=hem, bbox=(47, 14, 81, 62), gloss=True)
        P(g, circ(64, 11, 6), ramp, hem=hem, bbox=(58, 5, 70, 17), gloss=True)
        I(g, "M 58 38 L 72 24", ink, w=4.2)
    elif kind == "queen":
        P(g, bell(60, 20), ramp, hem=hem, bbox=(44, 60, 84, 100), gloss=True)
        P(g, rr(42, 52, 44, 9, 4.5), ramp, hem=hem, bbox=(42, 52, 86, 61), gloss=True)
        P(g, "M 38 22 L 46 56 H 82 L 90 22 L 77 40 L 64 18 L 51 40 Z", ramp, hem=hem, bbox=(38, 18, 90, 56), gloss=True, r=2)
        for x, y in ((38, 20), (51, 14), (64, 10), (77, 14), (90, 20)):
            P(g, circ(x, y, 5.2), ramp, sh=False, hem=hem, bbox=(x - 6, y - 6, x + 6, y + 6), gloss=True)
    elif kind == "king":
        P(g, bell(56, 20), ramp, hem=hem, bbox=(44, 56, 84, 100), gloss=True)
        P(g, rr(42, 48, 44, 9, 4.5), ramp, hem=hem, bbox=(42, 48, 86, 57), gloss=True)
        P(g, "M 40 50 C 36 32 48 26 64 26 C 80 26 92 32 88 50 Z", ramp, hem=hem, bbox=(36, 26, 92, 50), gloss=True)
        P(g, Shape().fill(rr(60, 4, 8, 26, 2.5)).fill(rr(51, 11, 26, 8, 2.5)), ramp, hem=hem, bbox=(51, 4, 77, 30), gloss=True)
        I(g, "M 46 40 Q 64 32 82 40", ink, w=2.4, op=0.45)
    else:  # knight: left-facing horse head
        P(g, "M 90 100 C 92 78 96 58 84 42 C 78 34 68 28 60 24 L 54 8 L 46 22 C 34 30 22 46 18 62 C 17 68 24 70 30 66 L 44 54 C 50 58 56 58 62 54 C 54 68 42 82 40 100 Z",
          ramp, hem=hem, bbox=(17, 8, 96, 100), gloss=True, r=3)
        I(g, Shape().disc(52, 34, 3.2), ink)
        I(g, "M 62 22 C 78 30 88 46 86 66", ink, w=3.4, op=0.4)
        I(g, Shape().fill(ell(24, 62, 2.4, 1.6)), ink, op=0.8)


for _i, (_k, _w) in enumerate(CHESS):
    _stem = f"{0x2654 + _i:x}"

    def _mk(k=_k, w=_w):
        def b(g):
            chess_piece(g, k, w)
        return b
    sym(_stem, f"{'white' if _w else 'black'} chess {_k}: a lineless {'ivory' if _w else 'plum-black'} chess {_k} standing on a round plinth, satin shaded from the upper left")(_mk())


# ------------------------------------------------------------------------------ playing cards
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "C", "Q", "K"]
PIP_XY = {
    2: [(64, 30), (64, 98)], 3: [(64, 30), (64, 64), (64, 98)], 4: [(52, 30), (76, 30), (52, 98), (76, 98)],
    5: [(52, 30), (76, 30), (64, 64), (52, 98), (76, 98)], 6: [(52, 30), (76, 30), (52, 64), (76, 64), (52, 98), (76, 98)],
    7: [(52, 30), (76, 30), (64, 47), (52, 64), (76, 64), (52, 98), (76, 98)],
    8: [(52, 30), (76, 30), (64, 47), (52, 64), (76, 64), (64, 81), (52, 98), (76, 98)],
    9: [(52, 27), (76, 27), (52, 50), (76, 50), (64, 64), (52, 78), (76, 78), (52, 101), (76, 101)],
    10: [(50, 27), (78, 27), (64, 39), (52, 50), (76, 50), (52, 78), (76, 78), (64, 89), (50, 101), (78, 101)],
}


def card_face(g, suit, rank):
    red = suit in ("hearts", "diamonds")
    ramp = "cardred" if red else "cardblack"
    ink = "#C21B4B" if red else "#2B1A40"
    P(g, rr(22, 6, 84, 116, 11), "pearl", hem=True, bbox=(22, 6, 106, 122), gloss=False)
    mk = PIP[suit]
    # corner indices (top-left and, rotated 180 degrees, bottom-right)
    idx = text_shape(rank, 36, 22, 12 if rank != "10" else 11, "cap", 0.6) + mk(36, 36, 5.2)
    P(g, idx, ramp, sh=False, bbox=(28, 12, 46, 44), gloss=False, flat=True)
    P(g, idx.tf(R(180, 64, 64)), ramp, sh=False, bbox=(82, 84, 100, 116), gloss=False, flat=True)
    if rank == "A":
        P(g, mk(64, 62, 22), ramp, sh=False, bbox=(40, 36, 88, 94), gloss=True)
    elif rank in ("J", "C", "Q", "K"):
        I(g, Shape().stroke(rr_d(34, 18, 60, 92, 8), 2.2), ink, op=0.35)
        P(g, text_shape(rank, 64, 62, 40, "cap", 1.4), ramp, sh=False, bbox=(40, 36, 88, 88), gloss=True)
        P(g, mk(64, 30, 6.5), ramp, sh=False, bbox=(54, 20, 74, 42), gloss=False, flat=True)
        P(g, mk(64, 98, 6.5).tf(R(180, 64, 98)), ramp, sh=False, bbox=(54, 88, 74, 110), gloss=False, flat=True)
    else:
        n = int(rank)
        s = 10 if n <= 5 else (8.6 if n <= 8 else 7.6)
        sh = Shape()
        for x, y in PIP_XY[n]:
            shp = mk(x, y, s)
            sh = sh + (shp.tf(R(180, x, y)) if y > 64 else shp)
        P(g, sh, ramp, sh=False, bbox=(36, 18, 92, 110), gloss=False, flat=True)


def rr_d(x, y, w, h, r):
    return rrect_d(x, y, w, h, r)


def _mkcard(suit, rank):
    def b(g):
        card_face(g, suit, rank)
    return b


_names = {"A": "ace", "J": "jack", "C": "knight", "Q": "queen", "K": "king"}
for _s, _base in (("spades", 0x1F0A0), ("hearts", 0x1F0B0), ("diamonds", 0x1F0C0), ("clubs", 0x1F0D0)):
    for _i, _r in enumerate(RANKS):
        sym(f"{_base + 1 + _i:x}", f"{_names.get(_r, _r)} of {_s}: a pearl playing card with {'red' if _s in ('hearts', 'diamonds') else 'plum-black'} {_s} pips, corner indices and a rounded edge")(_mkcard(_s, _r))


@sym("1f0a0", "playing card back: a pearl-bordered playing card whose back is a deep indigo field with a pearl diamond lattice and a central gold rosette")
def _(g):
    P(g, rr(22, 6, 84, 116, 11), "pearl", hem=True, bbox=(22, 6, 106, 122), gloss=False)
    P(g, rr(30, 14, 68, 100, 7), "cardback", sh=False, bbox=(30, 14, 98, 114), gloss=True)
    for k in range(-5, 6):
        I(g, f"M {64 + k * 14 - 40} 14 L {64 + k * 14 + 40} 114", "#DDE3F3", w=1.6, op=0.5, clip=rr_d(30, 14, 68, 100, 7))
        I(g, f"M {64 + k * 14 + 40} 14 L {64 + k * 14 - 40} 114", "#DDE3F3", w=1.6, op=0.5, clip=rr_d(30, 14, 68, 100, 7))
    P(g, circ(64, 64, 15), "gold", sh=False, bbox=(49, 49, 79, 79), gloss=True)
    P(g, star_d(64, 64, 11, 0.5, 8, 1.5), "cardback", sh=False, bbox=(53, 53, 75, 75), gloss=False, flat=True)


def joker(g, ramp, base):
    P(g, rr(22, 6, 84, 116, 11), "pearl", hem=True, bbox=(22, 6, 106, 122), gloss=False)
    P(g, "M 40 74 C 40 50 50 30 64 24 C 78 30 88 50 88 74 C 80 84 48 84 40 74 Z", ramp, sh=False, bbox=(40, 24, 88, 84), gloss=True)
    P(g, "M 40 74 C 28 70 22 56 30 44 C 34 56 40 62 46 66 Z", base, sh=False, bbox=(22, 44, 46, 74), gloss=True)
    P(g, "M 88 74 C 100 70 106 56 98 44 C 94 56 88 62 82 66 Z", base, sh=False, bbox=(82, 44, 106, 74), gloss=True)
    for x, y in ((30, 44), (98, 44), (64, 24)):
        P(g, circ(x, y, 6), "gold", sh=False, bbox=(x - 6, y - 6, x + 6, y + 6), gloss=True)
    P(g, ell(64, 94, 24, 9), base, sh=False, bbox=(40, 85, 88, 103), gloss=True)
    P(g, text_shape("J", 64, 50, 22, "cap", 1.0), "pearl", sh=False, bbox=(54, 38, 74, 62), gloss=False, flat=True)


@sym("1f0bf", "playing card red joker: a pearl playing card with a red-and-gold jester hat with three gold bells and a red ruff")
def _(g):
    joker(g, "cardred", "red")


@sym("1f0df", "playing card white joker: a pearl playing card with a plum-and-silver jester hat with three gold bells and a plum ruff")
def _(g):
    joker(g, "cardblack", "plum")


# ------------------------------------------------------------------------------ mahjong tiles
def tile(g, back=False):
    P(g, rr(20, 14, 88, 108, 13), "jade", bbox=(20, 14, 108, 122), gloss=False, crown=0.4)
    if back:
        P(g, rr(20, 8, 88, 104, 13), "jade", sh=False, bbox=(20, 8, 108, 112), gloss=True)
    else:
        P(g, rr(20, 8, 88, 104, 13), "ivory", hem=True, sh=False, bbox=(20, 8, 108, 112), gloss=True)


def kanji(g, ch, cx, cy, size, ramp, grow=1.2):
    P(g, text_shape(ch, cx, cy, size, "box", grow), ramp, sh=False, bbox=(cx - size / 2, cy - size / 2, cx + size / 2, cy + size / 2), gloss=False, flat=True)


def dots_layout(n):
    L = {1: [(64, 60)], 2: [(64, 34), (64, 86)], 3: [(42, 30), (64, 60), (86, 90)], 4: [(44, 34), (84, 34), (44, 86), (84, 86)],
         5: [(44, 32), (84, 32), (64, 60), (44, 88), (84, 88)], 6: [(46, 28), (82, 28), (46, 60), (82, 60), (46, 92), (82, 92)],
         7: [(38, 26), (62, 36), (86, 46), (46, 76), (82, 76), (46, 98), (82, 98)], 8: [(46, 24), (82, 24), (46, 49), (82, 49), (46, 71), (82, 71), (46, 96), (82, 96)],
         9: [(38, 30), (64, 30), (90, 30), (38, 60), (64, 60), (90, 60), (38, 90), (64, 90), (90, 90)]}
    return L[n]


def circles_tile(g, n):
    tile(g)
    cols = ["blue", "green", "red"]
    pts = dots_layout(n)
    r = 22 if n == 1 else (14 if n <= 3 else (11.5 if n <= 6 else 9.6))
    for i, (x, y) in enumerate(pts):
        rp = cols[i % 3] if n > 1 else "blue"
        if n == 1:
            rp = "green"
        ball(g, x, y, r, rp, sh=False, crown=0.5)
        I(g, Shape().ring(x, y, r * 0.55, r * 0.22), "#FFFFFF", op=0.85)
        I(g, Shape().disc(x, y, r * 0.22), "#E8402E" if rp != "red" else "#3A62C8", op=0.95)


def bamboo_tile(g, n):
    tile(g)
    if n == 1:
        P(g, "M 44 84 C 40 60 52 40 70 38 C 84 36 92 48 88 60 C 98 56 106 60 108 66 C 100 68 94 70 90 74 C 86 92 66 100 44 84 Z", "green", sh=False, bbox=(40, 36, 108, 100), gloss=True)
        P(g, circ(80, 46, 11), "green", sh=False, bbox=(69, 35, 91, 57), gloss=True)
        I(g, Shape().disc(83, 44, 2.6), INK)
        P(g, rpoly([(90, 46), (104, 50), (90, 54)], 1.5), "red", sh=False, flat=True)
        P(g, "M 40 84 C 30 92 26 102 24 110 C 36 106 46 98 52 88 Z", "blue", sh=False, bbox=(24, 84, 52, 110), flat=True)
        return
    lay = {2: [(64, 36), (64, 84)], 3: [(64, 30), (40, 88), (88, 88)], 4: [(42, 36), (86, 36), (42, 86), (86, 86)], 5: [(42, 32), (86, 32), (64, 60), (42, 88), (86, 88)],
           6: [(38, 34), (64, 34), (90, 34), (38, 88), (64, 88), (90, 88)], 7: [(64, 24), (38, 56), (64, 56), (90, 56), (38, 94), (64, 94), (90, 94)],
           8: [(34, 30), (94, 30), (52, 30), (76, 30), (34, 88), (94, 88), (50, 88), (78, 88)], 9: [(38, 28), (64, 28), (90, 28), (38, 60), (64, 60), (90, 60), (38, 92), (64, 92), (90, 92)]}[n]
    h = 30 if n <= 5 else (26 if n <= 7 else 24)
    for i, (x, y) in enumerate(lay):
        rp = "green"
        if (n in (5, 7) and i == (2 if n == 5 else 0)) or (n == 9 and i in (1, 4, 7)):
            rp = "red"
        if n == 9 and i in (0, 3, 6):
            rp = "blue"
        P(g, rr(x - 7, y - h / 2, 14, h, 7), rp, sh=False, bbox=(x - 7, y - h / 2, x + 7, y + h / 2), gloss=True)
        I(g, f"M {x - 7} {y} L {x + 7} {y}", "#FFFFFF", w=1.8, op=0.7)


def characters_tile(g, n):
    tile(g)
    kanji(g, "一二三四五六七八九"[n - 1], 64, 40, 40, "chessb")
    kanji(g, "萬", 64, 84, 40, "cardred")


def wind_tile(g, ch):
    tile(g)
    kanji(g, ch, 64, 60, 70, "chessb", 1.6)


MJ = {}
for _i, _c in enumerate("東南西北"):
    MJ[0x1F000 + _i] = lambda g, c=_c: wind_tile(g, c)
MJ[0x1F005] = lambda g: (tile(g), kanji(g, "發", 64, 60, 70, "green", 1.6))


def white_dragon(g):
    tile(g)
    I(g, Shape().stroke(rr_d(38, 24, 52, 72, 6), 5.2), "#3A62C8", op=0.95)
    I(g, Shape().stroke(rr_d(46, 32, 36, 56, 3), 2), "#8CA8FF", op=0.8)


MJ[0x1F006] = white_dragon
for _n in range(9):
    MJ[0x1F007 + _n] = lambda g, n=_n + 1: characters_tile(g, n)
    MJ[0x1F010 + _n] = lambda g, n=_n + 1: bamboo_tile(g, n)
    MJ[0x1F019 + _n] = lambda g, n=_n + 1: circles_tile(g, n)
for _i, (_c, _r) in enumerate((("梅", "cardred"), ("蘭", "green"), ("竹", "green"), ("菊", "gold"), ("春", "green"), ("夏", "cardred"), ("秋", "gold"), ("冬", "blue"))):
    MJ[0x1F022 + _i] = lambda g, c=_c, r=_r: (tile(g), kanji(g, c, 64, 60, 66, r, 1.6))


def joker_tile(g):
    tile(g)
    P(g, star_d(64, 62, 36, 0.5, 5, 5), "gold", sh=False, bbox=(28, 26, 100, 98), gloss=True)
    P(g, text_shape("J", 64, 64, 24, "cap", 1.0), "cardred", sh=False, bbox=(52, 50, 76, 78), gloss=False, flat=True)


def back_tile(g):
    tile(g, back=True)
    P(g, rr(32, 20, 64, 80, 8), "ivory", sh=False, bbox=(32, 20, 96, 100), gloss=False, op=0.9)
    P(g, rr(37, 25, 54, 70, 5), "jade", sh=False, bbox=(37, 25, 91, 95), gloss=False)
    P(g, rpoly([(64, 34), (82, 60), (64, 86), (46, 60)], 4), "ivory", sh=False, bbox=(46, 34, 82, 86), gloss=False, op=0.9)


MJ[0x1F02A] = joker_tile
MJ[0x1F02B] = back_tile
for _cp, _fn in MJ.items():
    sym(f"{_cp:x}", f"mahjong tile: an ivory mahjong tile with a jade-green back edge and its face artwork in bold outlined geometry")(_fn)


# ------------------------------------------------------------------------------ classic dingbats
@sym("2605", "black star: a plump rounded five-point gold star with satin shading and a bright highlight")
def _(g):
    P(g, star_d(64, 66, 58, 0.5, 5, 7), "gold", sh=False, bbox=(6, 8, 122, 120), gloss=True, crown=0.7)


@sym("2606", "white star: a five-point star drawn as a thick gold outline around a pearl centre")
def _(g):
    d = star_d(64, 66, 54, 0.5, 5, 7)
    P(g, d, "pearl", sh=False, bbox=(8, 10, 120, 120), gloss=False)
    P(g, Shape().stroke(d, 9), "gold", sh=False, bbox=(8, 10, 120, 120), gloss=True)


@sym("2661", "white heart suit: a plump heart drawn as a thick rose outline around a pearl centre")
def _(g):
    d = heart_d(64, 62, 50)
    P(g, d, "pearl", sh=False, bbox=(8, 10, 120, 114), gloss=False)
    P(g, Shape().stroke(d, 9), "pink", sh=False, bbox=(8, 10, 120, 114), gloss=True)


def note_head(g, x, y, ramp="purple"):
    P(g, Shape().fill(ell(x, y, 14, 10.5)).tf(R(-22, x, y)), ramp, sh=False, bbox=(x - 15, y - 12, x + 15, y + 12), gloss=True)


@sym("266a", "eighth note: a purple eighth note with a plump tilted oval head, a straight stem and a curved flag")
def _(g):
    note_head(g, 44, 94)
    P(g, rr(52, 18, 9, 78, 4), "purple", sh=False, bbox=(52, 18, 61, 96), gloss=True)
    P(g, "M 58 18 C 74 22 92 34 90 58 C 84 46 72 44 58 44 Z", "purple", sh=False, bbox=(58, 18, 92, 58), gloss=True)


@sym("266b", "beamed eighth notes: two purple notes with tilted oval heads and straight stems joined by a thick sloping beam")
def _(g):
    note_head(g, 34, 96)
    note_head(g, 88, 84)
    P(g, rr(42, 26, 9, 72, 4), "purple", sh=False, bbox=(42, 26, 51, 98), gloss=True)
    P(g, rr(96, 14, 9, 72, 4), "purple", sh=False, bbox=(96, 14, 105, 86), gloss=True)
    P(g, "M 42 22 L 105 8 L 105 30 L 42 44 Z", "purple", sh=False, bbox=(42, 8, 105, 44), gloss=True)


# ------------------------------------------------------------------------------ pictograph orphans
@sym("1f946", "rifle: a scoped hunting rifle in side profile, tilted upward, with a walnut stock and fore-end, a steel barrel and receiver and a brass front sight")
def _(g):
    g.xf = mm(T(4, 4), mm(R(-36, 64, 64), S(1.1, 1.1, 64, 64)))
    P(g, "M 46 55 L 10 60 C 6 60 4 62 4 66 L 4 80 C 4 84 8 86 12 84 L 34 73 C 38 71 42 70 46 70 Z", "wood", sh=True, bbox=(4, 55, 46, 86), gloss=True)
    P(g, rr(2, 60, 7, 25, 3), "plum", sh=False, bbox=(2, 60, 9, 85), gloss=False)
    P(g, rr(50, 60, 48, 9, 4.5), "wood", sh=True, bbox=(50, 60, 98, 69), gloss=True)
    P(g, rr(58, 56, 62, 7, 3.5), "steel", sh=True, bbox=(58, 56, 120, 63), gloss=True)
    P(g, rr(40, 52, 26, 16, 3), "steel", sh=True, bbox=(40, 52, 66, 68), gloss=True)
    P(g, Shape().fill(rr(47, 48, 5, 6, 1.5)).fill(rr(63, 48, 5, 6, 1.5)), "slate", sh=False, bbox=(47, 48, 68, 54), gloss=False)
    P(g, rr(40, 41, 36, 9, 4.5), "slate", sh=True, bbox=(40, 41, 76, 50), gloss=True)
    P(g, Shape().fill(rr(74, 40, 5, 11, 2)), "glass", sh=False, bbox=(74, 40, 79, 51), gloss=False)
    P(g, Shape().stroke(arc(54, 68, 6, 0, 180), 2.6).line(54, 68, 53, 73, 2.4), "steel", sh=False, bbox=(47, 66, 61, 75), gloss=True)
    P(g, rr(113, 52, 5, 5, 1.5), "gold", sh=False, bbox=(113, 52, 118, 57), gloss=False, flat=True)
    g.xf = None


@sym("1f93b", "modern pentathlon: a round gold-ringed blue badge with a pentagon of five small pictograms around a crossed fencing blade and pistol")
def _(g):
    ball(g, 64, 64, 56, "gold", sh=False, crown=0.7)
    ball(g, 64, 64, 46, "blue", sh=False, crown=0.6, gloss=False)
    for i in range(5):
        a = math.radians(-90 + i * 72)
        x, y = 64 + 34 * math.cos(a), 64 + 34 * math.sin(a)
        P(g, circ(x, y, 6.2), "pearl", sh=False, bbox=(x - 7, y - 7, x + 7, y + 7), gloss=False, flat=True)
    g.xf = R(-42, 64, 64)
    P(g, rr(60, 30, 8, 62, 4), "steel", sh=True, bbox=(60, 30, 68, 92), gloss=True)
    P(g, rr(50, 86, 28, 6, 3), "gold", sh=False, bbox=(50, 86, 78, 92), flat=True)
    g.xf = R(42, 64, 64)
    P(g, rr(60, 30, 8, 62, 4), "steel", sh=True, bbox=(60, 30, 68, 92), gloss=True)
    P(g, rr(50, 86, 28, 6, 3), "gold", sh=False, bbox=(50, 86, 78, 92), flat=True)
    g.xf = None
