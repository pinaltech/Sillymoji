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
from activities.game import TILE_WALL, joker_card  # noqa: E402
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
RAMPS["kanjiamber"] = dict(highlight="#E07800", core="#D46A00", falloff="#C25A00", deep="#8A3A00", bounce="#FFB04A")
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


CHESS_FOOT = rr(28, 98, 72, 18, 8)
CHESS_SKIRT = "M 50 58 C 52 78 46 90 36 100 H 92 C 82 90 76 78 78 58 Z"
CHESS_RIM = (1.8, 2.1)  # the queen's points and the king's cross are only 6px wide
# per side: ramp, hem, rim options, ink
CHESS_STYLE = {True: ("chessw", "#B8945C", dict(op=0.5, color="#A87C45", k=CHESS_RIM), INKC),
               False: ("plum", "#B7A9D9", dict(op=0.8, k=CHESS_RIM), "#C9B8E8"),
               "n": ("chessn", "#2E7A70", dict(op=0.5, color="#1F5C5A", k=CHESS_RIM), "#E6FFF8")}
CHESS_SIDE = {True: ("an ivory", "a warm tan"), False: ("a dark plum", "a lilac"), "n": ("a teal", "a deep teal")}
CHESS_LOOK = {"king": "a flared crown topped by a cross", "queen": "a crown of five points tipped with balls",
              "rook": "a battlement of three merlons", "bishop": "a slanted cut in its oval mitre and a ball on top",
              "knight": "a horse head and a mane line down its neck", "pawn": "a round head"}


def chess_text(kind, side):
    body, rim = CHESS_SIDE[side]
    stand = "on a wide rounded base" if kind == "knight" else "on a collar, a tapering body and a wide rounded base"
    return f"{body} {kind} with {CHESS_LOOK[kind]}, {stand}, edged with {rim} rim"


KNIGHT_JAW = "C 50 58 56 58 62 54 C 54 68 42 82 40 100"


def knight_head(s, jaw=KNIGHT_JAW):
    """Left-facing horse head and neck, to be set on a foot."""
    return s.fill(f"M 90 100 C 92 78 96 58 84 42 C 78 34 68 28 60 24 L 54 10 L 46 22 C 34 30 22 46 18 62 C 17 68 24 70 30 66 L 44 54 {jaw} Z", 5)


def knight_marks(g, ink):
    I(g, Shape().disc(50, 35, 3.4), ink)
    I(g, Shape().fill("M 61.5 24.5 C 77.5 32 88 46 85.5 70 C 84 50 76.5 36.5 61.5 24.5 Z", 0.8), ink, op=0.4)
    I(g, Shape().fill(ell(24, 61, 2.4, 1.7)), ink, op=0.8)


def bishop_mark(g, ink):
    I(g, "M 60 36 L 82 14", ink, w=4.2, clip=ell(64, 38, 18, 24))


# lit() draws its hem only on shapes of up to 8 parts with a rounding of 0 or at least 3.5: the queen's balls share one path, and
# battlements and coronet round their corners in the path itself
def chess_shape(kind):
    s = Shape().fill(CHESS_FOOT)
    if kind == "pawn":
        s.fill(CHESS_SKIRT).disc(64, 30, 20).fill(rr(42, 48, 44, 12, 6))
    elif kind == "rook":
        s.fill("M 49 46 H 79 C 79 72 82 90 92 100 H 36 C 46 90 49 72 49 46 Z")
        s.fill(rpoly([(37, 14), (51, 14), (51, 25), (57.5, 25), (57.5, 14), (70.5, 14), (70.5, 25), (77, 25), (77, 14), (91, 14), (91, 47), (37, 47)],
                     [1.4, 1.4, 0.4, 0.4, 1.4, 1.4, 0.4, 0.4, 1.4, 1.4, 1.4, 1.4])).fill(rr(43, 44, 42, 11, 5))
    elif kind == "bishop":
        s.fill(CHESS_SKIRT).disc(64, 11, 6.5).fill(ell(64, 38, 18, 24)).fill(rr(42, 56, 44, 12, 6))
    elif kind == "queen":
        s.fill(CHESS_SKIRT).fill(rr(39, 50, 50, 11, 5.5))
        s.fill(rpoly([(47, 54), (27, 25), (33, 22), (42, 37), (45, 17), (50, 17), (55.5, 35), (61.5, 13), (66.5, 13), (72.5, 35), (78, 17), (83, 17), (86, 37), (95, 22), (101, 25), (81, 54)], 1.5))
        s.fill(" ".join(circ(x, y, 6.2) for x, y in ((30, 23), (47, 16), (64, 12), (81, 16), (98, 23))))
    elif kind == "king":
        s.fill(CHESS_SKIRT).fill(rr(39, 49, 50, 11, 5.5))
        s.fill(rr(59.5, 5, 9, 27, 3)).fill(rr(50, 11, 28, 9, 3))
        s.fill("M 48 53 C 47 45 39 43 39 36 C 39 28 51 26.5 64 26.5 C 77 26.5 89 28 89 36 C 89 43 81 45 80 53 Z")
    else:
        knight_head(s)
    return s


def chess_paint(g, s, white, name="piece"):
    """Pour one piece silhouette, turned by g.xf so the light stays upper left; returns the side's ink."""
    ramp, hem, rim, ink = CHESS_STYLE[white]
    lit_s = s.tf(g.xf) if g.xf else s
    symlib.lit(g, name, lit_s, ramp, bbox=lit_s.bbox(), shadow=None, hem=hem)
    dark_rim(g, s, **rim)  # objlib.dark_rim applies g.xf itself
    return ink


def chess_union(g, kind, white):
    """One silhouette per piece, on the foot of the RGI pawn 265f."""
    ink = chess_paint(g, chess_shape(kind), white)
    if kind == "bishop":
        bishop_mark(g, ink)
    elif kind == "knight":
        knight_marks(g, ink)


for _i, (_k, _w) in enumerate(CHESS):
    _stem = f"{0x2654 + _i:x}"

    def _mk(k=_k, w=_w):
        def b(g):
            chess_union(g, k, w)
        return b
    sym(_stem, f"{'white' if _w else 'black'} chess {_k}: {chess_text(_k, _w)}")(_mk())


# ------------------------------------------------------------------------------ playing cards
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "C", "Q", "K"]
CARD_INK = {"cardred": dict(RAMPS["cardred"], highlight="#FF6F62"), "cardblack": dict(RAMPS["cardblack"], highlight="#5E4A7C")}
# narrower than CARD_INK: one pour covers the whole card, and both corner indices must stay the same colour
PIP_INK = {"cardred": dict(highlight="#F85456", core="#F0384A", falloff="#D92A4B", deep="#C21B4B", bounce="#F4486A"),
           "cardblack": dict(highlight="#4E3C6A", core="#3E2E58", falloff="#35244C", deep="#2B1A40", bounce="#523A6C")}
PIP_SCALE = {"clubs": 0.92}  # three lobes and a stem fill more than the other suits at the same size
# rank: (pip size, column offset from x=64, row centres of the columns, row centres in the middle)
PIP_ROWS = {
    "2": (10.5, 0, (), (30, 98)), "3": (10.5, 0, (), (30, 64, 98)),
    "4": (8.8, 13, (30, 98), ()), "5": (8.8, 13, (30, 98), (64,)), "6": (8.8, 13, (30, 64, 98), ()),
    "7": (7.8, 14.8, (28, 64, 100), (46,)), "8": (7.8, 14.8, (28, 64, 100), (46, 82)),
    "9": (6.6, 15.2, (28, 52, 76, 100), (64,)), "10": (6.6, 15.2, (28, 52, 76, 100), (40, 88)),
}


def pip(suit, x, y, s, turned=False):
    """Suit sign whose box is centred on (x, y), so upright and turned pips keep equal gaps."""
    s *= PIP_SCALE.get(suit, 1)
    b = PIP[suit](0, 0, 1).bbox()
    shp = PIP[suit](x, y - s * (b[1] + b[3]) / 2, s)
    return shp.tf(R(180, x, y)) if turned else shp


def card_rank(rank, cx, cy, cap, grow):
    """Rank whose body, not the tail of the Q, is centred on cy."""
    if rank == "10":
        return spaced(rank, cx, cy, cap, 1.6, grow - 0.1).tf(S(0.72, 1, cx, cy))
    return spaced(rank, cx, cy + (cap * 70 / 712 if rank == "Q" else 0), cap, 0, grow)


def card_face(g, suit, rank):
    red = suit in ("hearts", "diamonds")
    ramp = "cardred" if red else "cardblack"
    flat = PIP_INK[ramp]
    P(g, rr(22, 6, 84, 116, 11), "pearl", hem=True, bbox=(22, 6, 106, 122), gloss=False)
    # Index and pips own separate columns: index x 25..39, pips x 41..87.
    idx = card_rank(rank, 32.5, 20, 11.5, 0.6) + pip(suit, 32.5, 35.6, 4.7)
    marks = idx + idx.tf(R(180, 64, 64))
    if rank == "A":
        P(g, pip(suit, 64, 64, 23), ramp, sh=False, bbox=(40, 36, 88, 94), gloss=True)
    elif rank in ("J", "C", "Q", "K"):
        panel, frame = ("#FFE3E4", "#F8A0AB") if red else ("#E2DEF6", "#9C93B8")
        I(g, rr(42, 13, 44, 102, 9), frame)
        I(g, rr(44, 15, 40, 98, 7), panel)
        P(g, card_rank(rank, 64, 64, 32, 1.4), ramp, sh=False, bbox=(44, 46, 92, 92) if rank == "Q" else (44, 46, 84, 82), gloss=True)
        marks = marks + pip(suit, 64, 29.5, 7.5) + pip(suit, 64, 98.5, 7.5, turned=True)
    else:
        s, dx, rows, middle = PIP_ROWS[rank]
        for x, y in [(64 + k * dx, y) for y in rows for k in (-1, 1)] + [(64, y) for y in middle]:
            marks = marks + pip(suit, x, y, s, turned=y > 64)
    P(g, marks, flat, sh=False, bbox=(22, 12, 106, 116), gloss=False, flat=True)


def rr_d(x, y, w, h, r):
    return rrect_d(x, y, w, h, r)


def _mkcard(suit, rank):
    def b(g):
        card_face(g, suit, rank)
    return b


_names = {"A": "ace", "J": "jack", "C": "knight", "Q": "queen", "K": "king"}


def _card_desc(suit, rank):
    one, ink, tint = suit[:-1], *(("red", "pink") if suit in ("hearts", "diamonds") else ("plum-black", "lilac"))
    if rank == "A":
        art = f"one large {ink} {one}"
    elif rank in _names:
        art = f"a framed {tint} panel holding a large {ink} {rank} between two {suit}, the lower one turned"
    else:
        art = f"{rank} {ink} {suit}, those in the lower half turned"
    return f"{_names.get(rank, rank)} of {suit}: a pearl playing card with {art}, the rank {rank} over a small {one} in the upper left corner and turned in the lower right"


for _s, _base in (("spades", 0x1F0A0), ("hearts", 0x1F0B0), ("diamonds", 0x1F0C0), ("clubs", 0x1F0D0)):
    for _i, _r in enumerate(RANKS):
        sym(f"{_base + 1 + _i:x}", _card_desc(_s, _r))(_mkcard(_s, _r))


@sym("1f0a0", "playing card back: a pearl-bordered playing card whose back is a deep indigo field with a pearl diamond lattice and a gold disc in the middle bearing an eight-pointed indigo star")
def _(g):
    P(g, rr(22, 6, 84, 116, 11), "pearl", hem=True, bbox=(22, 6, 106, 122), gloss=False)
    P(g, rr(30, 14, 68, 100, 7), "cardback", sh=False, bbox=(30, 14, 98, 114), gloss=True)
    # one path: separate translucent lines add up to bright dots where they cross
    lattice = " ".join(f"M {64 + k * 14 - e} 14 L {64 + k * 14 + e} 114" for k in range(-5, 6) for e in (40, -40))
    I(g, lattice, "#DDE3F3", w=1.6, op=0.5, clip=rr_d(30, 14, 68, 100, 7))
    P(g, circ(64, 64, 15), "gold", sh=False, bbox=(49, 49, 79, 79), shine=False)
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
    P(g, TILE_WALL, "green", bbox=(26, 14, 106, 120), gloss=True)
    P(g, rr(22, 8, 80, 104, 10), "jade" if back else "pearl", hem=not back, sh=back, bbox=(22, 8, 102, 112), gloss=True)
    g.xf = T(-2, 0)


def kanji(g, ch, cx, cy, size, ramp, grow=1.2):
    P(g, text_shape(ch, cx, cy, size, "box", grow), ramp, sh=False, bbox=(cx - size / 2, cy - size / 2, cx + size / 2, cy + size / 2), gloss=False, flat=True)


def dots_layout(n):
    L = {1: [(64, 60)], 2: [(64, 34), (64, 86)], 3: [(43, 31), (64, 60), (85, 89)], 4: [(44, 32), (84, 32), (44, 88), (84, 88)],
         5: [(44, 32), (84, 32), (64, 60), (44, 88), (84, 88)], 6: [(46, 28), (82, 28), (46, 60), (82, 60), (46, 92), (82, 92)],
         7: [(40, 25), (64, 34), (88, 43), (46, 71), (82, 71), (46, 95), (82, 95)], 8: [(46, 24), (82, 24), (46, 48), (82, 48), (46, 72), (82, 72), (46, 96), (82, 96)],
         9: [(38, 30), (64, 30), (90, 30), (38, 60), (64, 60), (90, 60), (38, 90), (64, 90), (90, 90)]}
    return L[n]


def circles_tile(g, n):
    tile(g)
    cols = ["blue", "green", "red"]
    pts = dots_layout(n)
    r = 31 if n == 1 else 19 if n == 2 else (14 if n == 3 else (11.5 if n <= 6 else 9.6))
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
        for x, y in ((66, 22), (76, 17), (86, 21)):
            L(g, f"M 77 32 L {x} {y}", 2.4, "green", sh=False, flat=True)
            P(g, circ(x, y, 3.4), "red", sh=False, flat=True)
        P(g, "M 44 84 C 40 60 52 40 70 38 C 86 37 94 50 92 64 C 90 90 66 100 44 84 Z", "green", sh=False, bbox=(40, 36, 108, 100), gloss=True, r=2)
        P(g, "M 51 83 C 52 66 62 57 73 57 C 83 57 86 66 80 74 C 73 83 62 86 51 83 Z", "blue", sh=False, r=2, flat=True)
        P(g, rpoly([(86, 38), (106, 46), (88, 54)], 3), "orange", sh=False, flat=True)
        P(g, circ(78, 42, 14), "green", sh=False, bbox=(64, 28, 92, 56), gloss=True)
        I(g, Shape().disc(82, 40, 3.2), INK)
        return
    lay = {2: [(64, 34), (64, 86)], 3: [(64, 34), (44, 86), (84, 86)], 4: [(44, 34), (84, 34), (44, 86), (84, 86)], 5: [(42, 34), (86, 34), (64, 60), (42, 86), (86, 86)],
           6: [(40, 34), (64, 34), (88, 34), (40, 86), (64, 86), (88, 86)], 7: [(64, 27), (40, 60), (64, 60), (88, 60), (40, 93), (64, 93), (88, 93)],
           8: [(36, 34), (53.2, 34, -16), (74.8, 34, 16), (92, 34), (36, 86), (53.2, 86, 16), (74.8, 86, -16), (92, 86)],
           9: [(40, 27), (64, 27), (88, 27), (40, 60), (64, 60), (88, 60), (40, 93), (64, 93), (88, 93)]}[n]
    h, w = (24, 5) if n in (7, 9) else (38, 5) if n in (6, 8) else (36, 8.5) if n == 5 else (42, 9.5)
    for i, (x, y, *rot) in enumerate(lay):
        rp = "green"
        if (n in (5, 7) and i == (2 if n == 5 else 0)) or (n == 9 and i in (1, 4, 7)):
            rp = "red"
        if n == 9 and i in (0, 3, 6):
            rp = "blue"
        # cane with raised nodes: a plain capsule reads as a pill
        inset, node = (2.4, 6) if n <= 5 else (1.4, 4)
        s = Shape().fill(rr(x - w + inset, y - h / 2, 2 * w - 2 * inset, h, 2))
        for k in (-1, 0, 1):
            s.fill(rr(x - w, y + k * (h / 2 - node / 2) - node / 2, 2 * w, node, node / 2))
        if rot:
            s = s.tf(R(rot[0], x, y))
        P(g, s, rp, sh=False, bbox=(x - w, y - h / 2, x + w, y + h / 2), gloss=False, crown=0.7)


def characters_tile(g, n):
    tile(g)
    kanji(g, "一二三四五六七八九"[n - 1], 64, 35, 38, "chessb", 1.0)
    kanji(g, "萬", 64, 84, 44, CARD_INK["cardred"], 0.3)


# A pale upper left sinks into the pearl face, and more growth than this closes the counters of the dense characters.
TILE_INK = {"red": CARD_INK["cardred"], "green": dict(RAMPS["green"], highlight="#58C94A"), "blue": dict(RAMPS["blue"], highlight="#55BEFF"), "amber": "kanjiamber"}
TILE_GROW = 0.3


def wind_tile(g, ch):
    tile(g)
    kanji(g, ch, 64, 60, 53 if ch == "西" else 60, "chessb", TILE_GROW)


MJ = {}
for _i, _c in enumerate("東南西北"):
    MJ[0x1F000 + _i] = lambda g, c=_c: wind_tile(g, c)
MJ[0x1F005] = lambda g: (tile(g), kanji(g, "發", 64, 60, 62, TILE_INK["green"], TILE_GROW))


def white_dragon(g):
    tile(g)
    I(g, Shape().stroke(rr_d(38, 24, 52, 72, 6), 5.2), "#3A62C8", op=0.95)
    I(g, Shape().stroke(rr_d(46, 32, 36, 56, 3), 2), "#8CA8FF", op=0.8)


MJ[0x1F006] = white_dragon
for _n in range(9):
    MJ[0x1F007 + _n] = lambda g, n=_n + 1: characters_tile(g, n)
    MJ[0x1F010 + _n] = lambda g, n=_n + 1: bamboo_tile(g, n)
    MJ[0x1F019 + _n] = lambda g, n=_n + 1: circles_tile(g, n)
for _i, (_c, _r) in enumerate(zip("梅蘭竹菊春夏秋冬", ("red", "green", "green", "amber", "green", "red", "amber", "blue"))):
    MJ[0x1F022 + _i] = lambda g, c=_c, r=TILE_INK[_r]: (tile(g), kanji(g, c, 64, 60, 60, r, TILE_GROW))


def joker_tile(g):
    tile(g)
    P(g, star_d(64, 62, 36, 0.5, 5, 5), "gold", sh=False, bbox=(28, 26, 100, 98), shine=False)
    P(g, text_shape("J", 64, 64, 24, "cap", 1.0), "cardred", sh=False, bbox=(52, 50, 76, 78), gloss=False, flat=True)


def back_tile(g):
    tile(g, back=True)
    I(g, Shape().stroke(rr_d(35, 20, 58, 80, 6), 3.6), "#FFFAE8", op=0.9)
    P(g, rpoly([(64, 34), (82, 60), (64, 86), (46, 60)], 4), "ivory", sh=False, bbox=(46, 34, 82, 86), gloss=False, op=0.9)


MJ[0x1F02A] = joker_tile
MJ[0x1F02B] = back_tile
COUNT = "one two three four five six seven eight nine".split()
MJ_FACE = {0x1F005: "the green character fa", 0x1F006: "a blue frame with a thin pale blue frame inside it", 0x1F010: "a green bird with a red-tipped crest, an orange beak, a blue wing and a blue and a red tail feather",
           0x1F014: "four green bamboo canes around a red one", 0x1F016: "a red bamboo cane over two rows of three green ones",
           0x1F017: "eight green bamboo canes, the inner ones leaning into an M above and a W below", 0x1F018: "nine bamboo canes in a blue, a red and a green column",
           0x1F019: "one large green circle with a pale ring and a red centre", 0x1F01A: "a blue circle above a green one, each with a pale ring and a red centre",
           0x1F02A: "a yellow star with a red letter J"}
for _i, _t in enumerate(("east", "south", "west", "north")):
    MJ_FACE[0x1F000 + _i] = f"the plum-black character for {_t}"
for _i, _t in enumerate(COUNT):
    MJ_FACE[0x1F007 + _i] = f"the plum-black numeral {_t} above the red character for ten thousand"
    MJ_FACE.setdefault(0x1F010 + _i, f"{_t} green bamboo canes with raised nodes")
    MJ_FACE.setdefault(0x1F019 + _i, f"{_t} blue, green and red circles with pale rings")
for _i, _t in enumerate(("red character for plum blossom", "green character for orchid", "green character for bamboo", "amber character for chrysanthemum",
                         "green character for spring", "red character for summer", "amber character for autumn", "blue character for winter")):
    MJ_FACE[0x1F022 + _i] = f"the {_t}"
for _cp, _fn in MJ.items():
    _d = f"a pearl tile with a green edge showing {MJ_FACE[_cp]}" if _cp != 0x1F02B else "the jade-green back of a tile with an ivory frame and an ivory diamond"
    sym(f"{_cp:x}", f"mahjong tile: {_d}")(lambda g, fn=_fn: (fn(g), setattr(g, "xf", None)))


# ------------------------------------------------------------------------------ classic dingbats
@sym("2605", "black star: a plump rounded five-point gold star with satin shading")
def _(g):
    P(g, star_d(64, 66, 58, 0.5, 5, 7), "gold", sh=False, bbox=(6, 8, 122, 120), shine=False)


@sym("2606", "white star: a five-point star drawn as a thick gold outline around a pearl centre")
def _(g):
    d = star_d(64, 66, 54, 0.5, 5, 7)
    P(g, d, "pearl", sh=False, bbox=(8, 10, 120, 120), gloss=False)
    P(g, Shape().stroke(d, 9), "gold", sh=False, bbox=(8, 10, 120, 120), shine=False)


HEART = "M 64 113.5 C 60.8 113.5 57.6 111.8 54.2 109.1 C 33.4 92.6 10.5 74.4 10.5 47.5 C 10.5 29 24.6 16.5 41.2 16.5 C 51.6 16.5 59.5 21.8 64 29.4 C 68.5 21.8 76.4 16.5 86.8 16.5 C 103.4 16.5 117.5 29 117.5 47.5 C 117.5 74.4 94.6 92.6 73.8 109.1 C 70.4 111.8 67.2 113.5 64 113.5 Z"  # the 2764 master (spec 14.4)


@sym("2661", "a plump heart drawn as a thick rose outline around a pearl centre")
def _(g):
    P(g, HEART, "pink", sh=False, gloss=True)
    # HEART offset 9.5px inwards, with the lobes run on to a point: a stroke would put a round knob in the cleft
    P(g, "M 64 103.6 C 61.8 103.6 59.7 101.4 57 99.2 C 41 86.4 20 70.5 20 47.5 C 20 35.1 28.9 26 41.2 26 C 52 26 61 33.5 64 45 C 67 33.5 76 26 86.8 26 C 99.1 26 108 35.1 108 47.5 C 108 70.5 87 86.4 71 99.2 C 68.3 101.4 66.2 103.6 64 103.6 Z", "pearl", sh=False, gloss=False)


@sym("1f394", "a plump red heart whose rounded tip swings to the lower left")
def _(g):
    # lobes and cleft of HEART; only the lower half swings
    P(g, "M 64 29.4 C 59.5 21.8 51.6 16.5 41.2 16.5 C 24.6 16.5 10.5 29 10.5 47.5 C 10.5 68 25.3 76.1 32.5 99 C 35.6 109 39 114.5 48 112.3 C 86 102.9 117.5 79 117.5 47.5 C 117.5 29 103.4 16.5 86.8 16.5 C 76.4 16.5 68.5 21.8 64 29.4 Z", dict(RAMPS["red"], mid="#EE2B47"), sh=False, gloss=True, crown=0.6)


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
    s = Shape().fill(rr(50, 10, 10, 89, 4)).fill("M 56 10 C 64 30 92 36 94 66 C 84 50 68 52 56 42 Z")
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
    P(g, "M 46 55 L 7.5 60.3 V 85 Q 9.8 85.1 12 84 L 34 73 C 38 71 42 70 46 70 Z", "wood", sh=True, bbox=(4, 55, 46, 86), gloss=True)
    P(g, "M 9 60.1 L 6.5 60.4 C 3.5 60.8 2 62.8 2 65.5 V 80 C 2 83.5 5 85.4 9 85.1 Z", "plum", sh=False, bbox=(2, 60, 9, 85), gloss=False)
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
        for d in ("M 2 -4.5 L -2 4", "M -9 -1 L -5 -5 L 2 -4.5 L 6 0 L 10 -1", "M -2 4 L 4 6.5 L 3 13", "M -2 4 L -5 9 L -10.5 9"):
            s.stroke(d, 4)

    def target(s):
        s.ring(0, 0, 10, 4.2)
        s.disc(0, 0, 3.6)

    def swimmer(s):
        s.disc(8, -5, 3.8)
        s.stroke("M -10 0 L -3 -7 L 3 0", 4.4)
        s.stroke("M -12 7 Q -8 3 -4 7 T 4 7 T 12 7", 4)

    def foil(s):
        # guard low on the blade and narrow, grip thicker than the blade: a wide guard at mid-blade read as an aircraft
        s.stroke("M 10 -10 L -5 5", 3)
        s.stroke("M -5 5 L -9.5 9.5", 4)
        s.fill("M -8.6 1.6 C -4.2 -1.7 1.7 4.2 -1.6 8.6 Z", 2)

    def horseshoe(s):
        s.stroke("M -6 10 C -13 -2 -9 -11 0 -11 C 9 -11 13 -2 6 10", 5.4)

    for i, (icon, ramp) in enumerate(((runner, "red"), (target, "green"), (swimmer, "teal"), (foil, "purple"), (horseshoe, "orange"))):
        a = math.radians(-90 + i * 72)
        s = Shape()
        icon(s)
        x, y = 64 + 36.5 * math.cos(a), 67.5 + 36.5 * math.sin(a)
        P(g, circ(x, y, 20.6), ramp, sh=False, bbox=(x - 20.6, y - 20.6, x + 20.6, y + 20.6), crown=0.4)
        P(g, s.tf(mm(T(x, y), S(1.12, 1.12, 0, 0))), "pearl", sh=False, gloss=False, flat=True)
