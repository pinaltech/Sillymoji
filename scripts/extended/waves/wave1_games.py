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
from activities.game import joker_card  # noqa: E402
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
RAMPS["alloy"] = dict(highlight="#C3CCEA", core="#8593C4", falloff="#5F6DA3", deep="#3D477A", bounce="#8C9CFF")  # silver that holds on #FFFFFF and #1E1F22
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
    sh = Shape().disc(cx, cy, 0.3 * s).disc(cx, cy - 0.55 * s, 0.56 * s).disc(cx - 0.62 * s, cy + 0.2 * s, 0.56 * s).disc(cx + 0.62 * s, cy + 0.2 * s, 0.56 * s)
    return sh + Shape().fill(rpoly([(cx - 0.5 * s, cy + 1.4 * s), (cx + 0.5 * s, cy + 1.4 * s), (cx, cy - 0.1 * s)], 0.12 * s))


PIP = {"spades": spade_shape, "hearts": heart_shape, "diamonds": diamond_shape, "clubs": club_shape}


def text_shape(txt, cx, cy, size, mode="cap", grow=0.9):
    return Shape().glyphs(txt, cx, cy, size, mode=mode, grow=grow)


def spaced(txt, cx, cy, size, gap, grow):
    """Letters centred by their outlines with equal gaps between them."""
    parts = [text_shape(c, 0, cy, size, "cap", grow) for c in txt]
    boxes = [p.bbox() for p in parts]
    x = cx - (sum(b[2] - b[0] for b in boxes) + gap * (len(txt) - 1)) / 2
    out = Shape()
    for p, b in zip(parts, boxes):
        out = out + p.tf((1, 0, 0, 1, x - b[0], 0))
        x += b[2] - b[0] + gap
    return out


# ------------------------------------------------------------------------------ chess (U+2654-265E)
CHESS = [("king", True), ("queen", True), ("rook", True), ("bishop", True), ("knight", True), ("pawn", True),
         ("king", False), ("queen", False), ("rook", False), ("bishop", False), ("knight", False)]


def neck_d(top, w, foot):
    """Turned body that keeps a real width under the collar, so the head never balances on a point."""
    return (f"M {64 - w} {top} C {64 - w + 2} {(top + 100) / 2 + 4} {64 - foot + 9} 90 {64 - foot} 101 H {64 + foot} "
            f"C {64 + foot - 9} 90 {64 + w - 2} {(top + 100) / 2 + 4} {64 + w} {top} Z")


def chess_style(white):
    """(ramp, hem, ink) per side; the black side shares the plum and lilac rim of the RGI pawn 265f."""
    return {True: ("chessw", True, INKC), False: ("plum", "#9C8CC4", "#C9B8E8"), "n": ("chessn", False, "#E6FFF8")}[white]


def chess_kit(g, white):
    ramp, hem, ink = chess_style(white)
    body = []

    def part(d, bbox, r=0, sh=True, gloss=True):
        P(g, d, ramp, r=r, sh=sh, hem=hem, bbox=bbox, gloss=gloss)
        body.append(sh_of(d, r))

    def rim():
        if white is False:
            u = body[0]
            for s in body[1:]:
                u = u + s
            dark_rim(g, u, op=0.6, k=(2.2, 2.6))
    return part, rim, ink


def plinth(part):
    part(rr(26, 100, 76, 16, 8), (26, 100, 102, 116))
    part(ell(64, 100, 34, 6), (30, 94, 98, 106), sh=False, gloss=False)


def chess_piece(g, kind, white, base=True):
    part, rim, ink = chess_kit(g, white)
    if base:
        plinth(part)
    if kind == "pawn":
        part(neck_d(50, 11, 26), (40, 50, 88, 100))
        part(rr(45, 45, 38, 10, 5), (45, 45, 83, 55))
        part(circ(64, 30, 17), (47, 13, 81, 47))
    elif kind == "rook":
        part("M 48 54 H 80 L 86 100 H 42 Z", (42, 54, 86, 100))
        part(rr(44, 44, 40, 11, 4), (44, 44, 84, 55))
        part("M 40 14 H 52 V 24 H 58 V 14 H 70 V 24 H 76 V 14 H 88 V 46 H 40 Z", (40, 14, 88, 46), r=2)
        I(g, "M 50 34 L 78 34", ink, w=2.2, op=0.5)
    elif kind == "bishop":
        part(neck_d(62, 10, 24), (42, 62, 86, 100))
        part(rr(44, 58, 40, 9, 4.5), (44, 58, 84, 67))
        part(ell(64, 38, 17, 24), (47, 14, 81, 62))
        part(circ(64, 11, 6), (58, 5, 70, 17))
        I(g, "M 58 38 L 72 24", ink, w=4.2)
    elif kind == "queen":
        part(neck_d(56, 12, 26), (40, 56, 88, 100))
        part("M 38 22 L 46 56 H 82 L 90 22 L 77 40 L 64 18 L 51 40 Z", (38, 18, 90, 56), r=2)
        part(rr(42, 52, 44, 9, 4.5), (42, 52, 86, 61))
        for x, y in ((38, 20), (51, 14), (64, 10), (77, 14), (90, 20)):
            if x in (51, 77):
                part(ln_d(x, 14, x, 40, 3), (x - 2, 14, x + 2, 40), sh=False, gloss=False)
            part(circ(x, y, 5.2), (x - 6, y - 6, x + 6, y + 6), sh=False)
    elif kind == "king":
        part(neck_d(52, 12, 26), (40, 52, 88, 100))
        part(Shape().fill(rr(60, 4, 8, 26, 2.5)).fill(rr(51, 11, 26, 8, 2.5)), (51, 4, 77, 30))
        part("M 40 50 C 36 32 48 26 64 26 C 80 26 92 32 88 50 Z", (36, 26, 92, 50))
        part(rr(42, 48, 44, 9, 4.5), (42, 48, 86, 57))
        I(g, "M 46 40 Q 64 32 82 40", ink, w=2.4, op=0.45)
    else:  # knight: left-facing horse head
        part("M 90 100 C 92 78 96 58 84 42 C 78 34 68 28 60 24 L 54 10 L 46 22 C 34 30 22 46 18 62 C 17 68 24 70 30 66 L 44 54 C 50 58 56 58 62 54 C 54 68 42 82 40 100 Z",
             (17, 8, 96, 100), r=5)
        I(g, Shape().disc(50, 35, 3.4), ink)
        I(g, "M 64 23 C 79 31 88 46 86 66", ink, w=3.4, op=0.4)
        I(g, Shape().fill(ell(24, 61, 2.4, 1.7)), ink, op=0.8)
    rim()


def ln_d(x0, y0, x1, y1, w):
    return Shape().line(x0, y0, x1, y1, w)


for _i, (_k, _w) in enumerate(CHESS):
    _stem = f"{0x2654 + _i:x}"

    def _mk(k=_k, w=_w):
        def b(g):
            chess_piece(g, k, w)
        return b
    sym(_stem, f"{'white' if _w else 'black'} chess {_k}: a lineless {'ivory' if _w else 'plum-black'} chess {_k} standing on a round plinth, satin shaded from the upper left")(_mk())


# ------------------------------------------------------------------------------ playing cards
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "C", "Q", "K"]
CARD_INK = {"cardred": dict(RAMPS["cardred"], highlight="#FF6F62"), "cardblack": dict(RAMPS["cardblack"], highlight="#5E4A7C")}  # pips must share one colour across the card
PIP_XY = {
    2: [(64, 30), (64, 98)], 3: [(64, 30), (64, 64), (64, 98)], 4: [(51, 32), (77, 32), (51, 96), (77, 96)],
    5: [(51, 32), (77, 32), (64, 64), (51, 96), (77, 96)], 6: [(51, 30), (77, 30), (51, 64), (77, 64), (51, 98), (77, 98)],
    7: [(50, 29), (78, 29), (64, 46), (50, 63), (78, 63), (50, 99), (78, 99)],
    8: [(50, 29), (78, 29), (64, 46), (50, 63), (78, 63), (64, 82), (50, 99), (78, 99)],
    9: [(50, 27), (78, 27), (50, 51), (78, 51), (64, 64), (50, 77), (78, 77), (50, 101), (78, 101)],
    10: [(50, 27), (78, 27), (64, 39), (50, 51), (78, 51), (50, 77), (78, 77), (64, 89), (50, 101), (78, 101)],
}


def card_face(g, suit, rank):
    red = suit in ("hearts", "diamonds")
    ramp = "cardred" if red else "cardblack"
    flat = CARD_INK[ramp]
    P(g, rr(22, 6, 84, 116, 11), "pearl", hem=True, bbox=(22, 6, 106, 122), gloss=False)
    mk = PIP[suit]
    # Index and pips own separate columns: index x 25..39, pips x 41..87.
    ten = rank == "10"
    idx = spaced(rank, 32.8 if ten else 32.5, 20, 10 if ten else 11.5, 2, 0.2 if ten else 0.6) + mk(32.5, 34, 5)
    P(g, idx, flat, sh=False, bbox=(25, 12, 40, 42), gloss=False, flat=True)
    P(g, idx.tf(R(180, 64, 64)), flat, sh=False, bbox=(88, 86, 103, 116), gloss=False, flat=True)
    if rank == "A":
        P(g, mk(64, 62, 23), ramp, sh=False, bbox=(40, 36, 88, 94), gloss=True)
    elif rank in ("J", "C", "Q", "K"):
        panel = "#FFE3E4" if red else "#E2DEF6"
        P(g, rr(43, 14, 42, 100, 8), dict(highlight=panel, core=panel, falloff=panel, deep=panel, bounce=panel), sh=False, flat=True)
        I(g, Shape().stroke(rr_d(43, 14, 42, 100, 8), 2), flat["core"], op=0.45)
        P(g, spaced(rank, 64, 64, 32, 0, 1.4), ramp, sh=False, bbox=(44, 46, 84, 82), gloss=True)
        for s in (mk(64, 29, 7.5), mk(64, 29, 7.5).tf(R(180, 64, 64))):
            P(g, s, flat, sh=False, gloss=False, flat=True)
    else:
        n = int(rank)
        s = 10.5 if n <= 3 else 9 if n <= 6 else 8 if n <= 8 else 6.7
        sh = Shape()
        for x, y in PIP_XY[n]:
            shp = mk(x, y, s)
            sh = sh + (shp.tf(R(180, x, y)) if y > 64 else shp)
        P(g, sh, flat, sh=False, bbox=(36, 18, 92, 110), gloss=False, flat=True)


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


@sym("1f0bf", "playing card red joker: a pearl playing card with a smiling jester in a red hat with gold bells and red J corner indices")
def _(g):
    joker_card(g, "red", "orange", "red", "#E53650")


@sym("1f0df", "playing card white joker: a pearl playing card with a smiling jester in a pale silver and plum hat with gold bells and plum J corner indices")
def _(g):
    joker_card(g, "steel", "slate", "steel", "#46365F")


# ------------------------------------------------------------------------------ mahjong tiles
def tile(g, back=False):
    """Same body as the RGI red dragon 1f004; leaves g.xf on the face, whose centre is x=62."""
    P(g, rr(26, 14, 80, 106, 10), "green", bbox=(26, 14, 106, 120), gloss=True)
    P(g, rr(22, 8, 80, 104, 10), "jade" if back else "pearl", hem=not back, sh=back, bbox=(22, 8, 102, 112), gloss=True)
    g.xf = T(-2, 0)


def kanji(g, ch, cx, cy, size, ramp, grow=1.2):
    P(g, text_shape(ch, cx, cy, size, "box", grow), ramp, sh=False, bbox=(cx - size / 2, cy - size / 2, cx + size / 2, cy + size / 2), gloss=False, flat=True)


def dots_layout(n):
    L = {1: [(64, 60)], 2: [(64, 34), (64, 86)], 3: [(43, 31), (64, 60), (85, 89)], 4: [(44, 34), (84, 34), (44, 86), (84, 86)],
         5: [(44, 32), (84, 32), (64, 60), (44, 88), (84, 88)], 6: [(46, 28), (82, 28), (46, 60), (82, 60), (46, 92), (82, 92)],
         7: [(38, 26), (62, 36), (86, 46), (46, 76), (82, 76), (46, 98), (82, 98)], 8: [(46, 24), (82, 24), (46, 48), (82, 48), (46, 72), (82, 72), (46, 96), (82, 96)],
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
        g.xf = mm(T(-3, 0), S(0.84, 0.84, 66, 66))
        P(g, rpoly([(46, 80), (56, 90), (30, 112), (24, 106)], 4), "blue", sh=False)
        P(g, rpoly([(50, 86), (62, 92), (48, 116), (40, 112)], 4), "red", sh=False)
        P(g, "M 44 84 C 40 60 52 40 70 38 C 84 36 92 48 88 60 C 98 56 104 58 106 63 C 100 68 94 70 90 74 C 86 92 66 100 44 84 Z", "green", sh=False, bbox=(40, 36, 108, 100), gloss=True, r=2)
        P(g, "M 54 76 C 56 62 68 58 80 66 C 78 80 66 88 54 76 Z", "blue", sh=False, r=2, flat=True)
        P(g, rpoly([(86, 38), (106, 46), (88, 54)], 3), "orange", sh=False, flat=True)
        P(g, circ(78, 42, 14), "green", sh=False, bbox=(64, 28, 92, 56), gloss=True)
        for x, y in ((66, 22), (76, 17), (86, 21)):
            L(g, f"M 77 32 L {x} {y}", 2.4, "green", sh=False, flat=True)
            P(g, circ(x, y, 3.4), "red", sh=False, flat=True)
        I(g, Shape().disc(82, 40, 3.2), INK)
        return
    lay = {2: [(64, 34), (64, 86)], 3: [(64, 34), (44, 86), (84, 86)], 4: [(44, 34), (84, 34), (44, 86), (84, 86)], 5: [(42, 34), (86, 34), (64, 60), (42, 86), (86, 86)],
           6: [(40, 34), (64, 34), (88, 34), (40, 86), (64, 86), (88, 86)], 7: [(64, 27), (40, 60), (64, 60), (88, 60), (40, 93), (64, 93), (88, 93)],
           8: [(37, 34), (55, 34, -24), (73, 34, 24), (91, 34), (37, 86), (55, 86, 24), (73, 86, -24), (91, 86)],
           9: [(40, 27), (64, 27), (88, 27), (40, 60), (64, 60), (88, 60), (40, 93), (64, 93), (88, 93)]}[n]
    h, w = (24, 5) if n in (7, 9) else (38, 5) if n in (6, 8) else (32, 6) if n == 5 else (38, 6)
    for i, (x, y, *rot) in enumerate(lay):
        rp = "green"
        if (n in (5, 7) and i == (2 if n == 5 else 0)) or (n == 9 and i in (1, 4, 7)):
            rp = "red"
        if n == 9 and i in (0, 3, 6):
            rp = "blue"
        # cane with raised nodes: a plain capsule reads as a pill
        s = Shape().fill(rr(x - w + 1.4, y - h / 2, 2 * w - 2.8, h, 2))
        for k in (-1, 0, 1):
            s.fill(rr(x - w, y + k * (h / 2 - 2) - 2, 2 * w, 4, 2))
        if rot:
            s = s.tf(R(rot[0], x, y))
        P(g, s, rp, sh=False, bbox=(x - w, y - h / 2, x + w, y + h / 2), gloss=False, crown=0.7)


def characters_tile(g, n):
    tile(g)
    kanji(g, "一二三四五六七八九"[n - 1], 64, 35, 38, "chessb", 1.0)
    kanji(g, "萬", 64, 84, 44, CARD_INK["cardred"], 0.3)


def wind_tile(g, ch):
    tile(g)
    kanji(g, ch, 64, 60, 53 if ch == "西" else 60, "chessb", 1.2)


MJ = {}
for _i, _c in enumerate("東南西北"):
    MJ[0x1F000 + _i] = lambda g, c=_c: wind_tile(g, c)
MJ[0x1F005] = lambda g: (tile(g), kanji(g, "發", 64, 60, 62, "green", 0.8))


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
    MJ[0x1F022 + _i] = lambda g, c=_c, r=_r: (tile(g), kanji(g, c, 64, 60, 60, r, 0.8))


def joker_tile(g):
    tile(g)
    P(g, star_d(64, 62, 36, 0.5, 5, 5), "gold", sh=False, bbox=(28, 26, 100, 98), gloss=True)
    P(g, text_shape("J", 64, 64, 24, "cap", 1.0), "cardred", sh=False, bbox=(52, 50, 76, 78), gloss=False, flat=True)


def back_tile(g):
    tile(g, back=True)
    I(g, Shape().stroke(rr_d(35, 20, 58, 80, 6), 3.6), "#FFFAE8", op=0.9)
    P(g, rpoly([(64, 34), (82, 60), (64, 86), (46, 60)], 4), "ivory", sh=False, bbox=(46, 34, 82, 86), gloss=False, op=0.9)


MJ[0x1F02A] = joker_tile
MJ[0x1F02B] = back_tile
for _cp, _fn in MJ.items():
    sym(f"{_cp:x}", f"mahjong tile: an ivory mahjong tile with a jade-green back edge and its face artwork in bold outlined geometry")(lambda g, fn=_fn: (fn(g), setattr(g, "xf", None)))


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
    # outline = the grown heart behind the plain one: a centred stroke would put a round knob in the cleft
    d = heart_d(64, 64.5, 44.5)
    P(g, Shape().fill(d, 19), "pink", sh=False, bbox=(8, 13, 120, 114), gloss=True)
    P(g, d, "pearl", sh=False, gloss=False)


@sym("1f394", "heart with tip on the left: a plump glossy red heart whose rounded tip swings to the lower left")
def _(g):
    P(g, "M 63 33 C 59 20 48 12 36 12 C 20 12 8 25 8 43 C 8 70 34 78 32 102 C 31 111 36 117 46 115 C 86 106 120 80 120 44 C 120 25 107 12 91 12 C 77 12 67 20 63 33 Z", "red", sh=False, gloss=True, crown=0.6)


def note_head(g, x, y, ramp="purple"):
    P(g, Shape().fill(ell(x, y, 14, 10.5)).tf(R(-22, x, y)), ramp, sh=False, bbox=(x - 15, y - 12, x + 15, y + 12), gloss=True)


def beamed_stems(g, beams, foot, ramp="purple"):
    # one shape: separate parts each restart the ramp and leave a pale patch under every beam
    s = Shape().fill(rpoly([(42, 24), (51, 22), (51, foot), (42, foot)], 3)).fill(rpoly([(96, 12), (105, 10), (105, foot - 12), (96, foot - 12)], 3))
    for d in beams:
        s = s.fill(d)
    P(g, s, ramp, sh=False, bbox=(42, 8, 105, foot), gloss=False)


@sym("266a", "eighth note: a purple eighth note with a plump tilted oval head, a straight stem and a curved flag")
def _(g):
    s = Shape().fill(rr(50, 10, 10, 90, 4)).fill("M 52 12 C 72 18 96 32 93 62 C 86 48 74 45 52 45 Z", 2)
    P(g, s, "purple", sh=False, bbox=(50, 10, 95, 100), gloss=False)
    P(g, Shape().fill(ell(44, 99, 18, 13)).tf(R(-22, 44, 99)), "purple", sh=False, bbox=(26, 85, 62, 113), gloss=True)


@sym("266b", "beamed eighth notes: two purple notes with tilted oval heads and straight stems joined by a thick sloping beam")
def _(g):
    beamed_stems(g, [rpoly([(42, 22), (105, 8), (105, 30), (42, 44)], 2)], 97)
    note_head(g, 38, 98)
    note_head(g, 92, 86)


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


@sym("1f93b", "modern pentathlon: a ring of five large coloured discs, each with a white sport symbol: a runner, a target, a swimmer, a fencing foil and a horseshoe")
def _(g):
    def runner(s):
        s.disc(4, -10.5, 3.6)
        for d in ("M 2 -4.5 L -2 4", "M -9 -1 L -5 -5 L 2 -4.5 L 6 0 L 10 -1", "M -2 4 L 4 6.5 L 3 13", "M -2 4 L -5 9 L -12 9"):
            s.stroke(d, 4)

    def target(s):
        s.ring(0, 0, 10, 4.2)
        s.disc(0, 0, 3.6)

    def swimmer(s):
        s.disc(8, -5, 3.8)
        s.stroke("M -10 0 L -3 -7 L 3 0", 4.4)
        s.stroke("M -12 7 Q -8 3 -4 7 T 4 7 T 12 7", 4)

    def foil(s):
        s.stroke("M 11 -11 L -11 11", 3.4)
        s.stroke("M -9 1 Q -1 1 -1 9", 4.4)

    def horseshoe(s):
        s.stroke("M -6 10 C -13 -2 -9 -11 0 -11 C 9 -11 13 -2 6 10", 5.4)

    for i, (icon, ramp) in enumerate(((runner, "red"), (target, "green"), (swimmer, "teal"), (foil, "purple"), (horseshoe, "orange"))):
        a = math.radians(-90 + i * 72)
        s = Shape()
        icon(s)
        x, y = 64 + 36.5 * math.cos(a), 67.5 + 36.5 * math.sin(a)
        P(g, circ(x, y, 20.6), ramp, sh=False, bbox=(x - 20.6, y - 20.6, x + 20.6, y + 20.6), crown=0.4)
        P(g, s.tf(mm(T(x, y), S(1.12, 1.12, 0, 0))), "pearl", sh=False, gloss=False, flat=True)
