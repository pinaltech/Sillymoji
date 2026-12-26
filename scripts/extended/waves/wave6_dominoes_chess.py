"""Sillymoji Extended set, wave 6 (Spec 27.2): mega-pack blocks - Domino Tiles (U+1F030-1F093), Neutral & Rotated Fairy Chess Pieces
(U+1FA00-1FA53) and the I Ching 64 Hexagrams (U+4DC0-4DFF).  Everything is generated parametrically."""
import math, unicodedata
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, chess_paint, chess_shape, chess_text, chess_union, knight_head, knight_marks, rr_d, CHESS_FOOT, CHESS_SIDE
from waves.wave2_board_astro import Z, ln, strk, pol, crown_d  # noqa: F401
from objlib import *  # noqa: F401,F403
from reg import sym
from symlib import IDENT, mm
from data import wave5_table as T

# ------------------------------------------------------------------------------ dominoes
PIPXY = {0: [], 1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (0, -1), (1, -1), (-1, 1), (0, 1), (1, 1)]}


def domino(g, a, b, vertical, back=False):
    g.xf = R(90, 64, 64) if vertical else None
    P(g, rr(6, 26, 116, 76, 16), "cardback" if back else "pearl", hem=False if back else "#7E8BC4", sh=True, bbox=(6, 26, 122, 102), gloss=back, crown=0.5)
    if not back:
        dark_rim(g, rr(6, 26, 116, 76, 16), op=0.7, color="#7E8BC4")
        I(g, Shape().stroke(rr_d(6, 26, 116, 76, 16), 7), "#7E8BC4", op=0.6, clip=rr_d(6, 26, 116, 76, 16))
    if back:
        I(g, Shape().stroke(rr_d(18, 38, 92, 52, 8), 2.4), "#DDE3F3", op=0.7)
        P(g, rpoly([(64, 44), (82, 64), (64, 84), (46, 64)], 3), "gold", sh=False, bbox=(46, 44, 82, 84), gloss=True)
    else:
        I(g, rr(62.4, 29.5, 3.2, 69, 0), "#9CA8D6", op=0.8)
        for side, n in ((-1, a), (1, b)):
            cx = 64 + side * 28    # midway between the groove and the inner edge of the hem
            for dx, dy in PIPXY[n]:
                x, y = cx + dx * (16.5 if n == 6 else 15), 64 + dy * 16
                P(g, circ(x, y, 6.6), "plum", sh=False, bbox=(x - 7, y - 7, x + 7, y + 7), gloss=True)
        P(g, circ(64, 64, 3.4), "gold", sh=False, bbox=(60, 60, 68, 68), gloss=True)
    g.xf = None


def _dom(vertical):
    base = 0x1F062 if vertical else 0x1F030
    ori = "vertical" if vertical else "horizontal"
    sym(f"{base:x}", f"domino tile {ori} back: an indigo domino tile back with a gold diamond inside a pearl line frame")(lambda g: domino(g, 0, 0, vertical, True))
    k = 1
    for a in range(7):
        for b in range(7):
            sym(f"{base + k:x}", f"domino tile {ori} {a}-{b}: a pearl {ori} domino with {a} and {b} plum pips divided by a groove and a gold pivot")(lambda g, a=a, b=b: domino(g, a, b, vertical))
            k += 1


_dom(False)
_dom(True)

# ------------------------------------------------------------------------------ fairy chess  U+1FA00-1FA53
NUM = {"FORTY-FIVE": 45, "NINETY": 90, "ONE HUNDRED THIRTY-FIVE": 135, "TWO HUNDRED TWENTY-FIVE": 225, "TWO HUNDRED SEVENTY": 270, "THREE HUNDRED FIFTEEN": 315}


def parse(cp):
    n = unicodedata.name(chr(cp))
    col = {"WHITE": True, "BLACK": False, "NEUTRAL": "n"}[n.split()[0]]
    rest = n.split("CHESS ", 1)[1]
    ang = 0
    if "TURNED" in rest:
        ang = 180
        rest = rest.replace("TURNED ", "")
    if " ROTATED " in rest:
        piece, deg = rest.split(" ROTATED ")
        ang = NUM[deg.replace(" DEGREES", "")]
    else:
        piece = rest
    return col, piece.lower(), ang, n.lower()


def equihopper_shape():
    """Chart geometry: a bow tie with end plates, on plates as thick as the chess foot."""
    s = Shape()
    for m in (IDENT, S(-1, 1, 64, 64)):
        s = s + Shape().fill(rpoly([(20, 27), (64, 57), (64, 71), (20, 101)], 4)).fill(rr(8, 20, 18, 88, 8)).tf(m)
    return s.fill(rr(54, 46, 20, 36, 8))


def queen_knight(g, col):
    """Chart form: a whole knight in front of a queen's coronet fanned above its ears."""
    def at(a, r):
        return (60 + r * math.cos(math.radians(a)), 62 + r * math.sin(math.radians(a)))
    tips = (-154, -122, -90, -58, -26)
    pts = [(72, 76), at(-160, 20)]
    for i, a in enumerate(tips):
        pts += [at(a - 3.5, 48), at(a + 3.5, 48)]
        if i < 4:
            pts.append(at(a + 16, 32))
    pts += [at(-6, 32), (76, 84)]
    crown = Shape().fill(rpoly(pts, 1.5))
    crown.fill(" ".join(circ(*at(a, 50), 6.4) for a in tips))
    place = S(0.84, 0.84, 56, 101)
    jaw = "C 50 58 61 56 58 63 C 52 74 42 84 40 100"    # one tangent through the jaw, no kink
    head = Shape().fill(CHESS_FOOT) + knight_head(Shape(), jaw=jaw).tf(place)
    chess_paint(g, crown, col, name="crown")
    mid, blur = g.i("behind"), g.blur(1.6)
    g.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">{crown.render("#FFFFFF")}</mask>')
    shade = head.render("#8F6C3E" if col else "#1E1129", grow=2.0)
    g.layer("contact", f'<g mask="url(#{mid})"><g transform="translate(1 1)" filter="url(#{blur})" opacity="{0.45 if col else 0.8}">{shade}</g></g>')
    ink = chess_paint(g, head, col)
    g.xf = place
    knight_marks(g, ink)


def compound_knight(g, col, extra):
    """Chart forms: the knight with a queen's coronet behind the head, or on a rook's or bishop's foot."""
    if extra == "queen":
        return queen_knight(g, col)
    place = mm((1, 0, 0, 1, 0, -8), S(0.9, 0.9, 64, 100))
    s = knight_head(Shape()).tf(place)
    if extra == "rook":
        s.fill(rr(32, 89, 64, 13, 5)).fill(rpoly([(25.5, 97.5), (102.5, 97.5), (102.5, 120.5), (83.5, 120.5), (83.5, 112.5), (73.5, 112.5),
                                                     (73.5, 120.5), (54.5, 120.5), (54.5, 112.5), (44.5, 112.5), (44.5, 120.5), (25.5, 120.5)],
                     [1.6, 1.6, 1.6, 1.6, 0.4, 0.4, 1.6, 1.6, 0.4, 0.4, 1.6, 1.6]))
    else:
        s.fill(rr(36, 89, 56, 16, 5)).fill("M 17 108 C 31.5 97 52 108 64 100.2 C 76 108 96.5 97 111 108 Q 115.2 111.2 112.8 113 L 109.5 116 Q 108 117.6 105.5 116 "
                                           "C 95 109 81 118.8 71.6 113.2 L 64 105.6 L 56.4 113.2 C 47 118.8 33 109 22.5 116 Q 20 117.6 18.5 116 L 15.2 113 Q 12.8 111.2 17 108 Z", 4)
    ink = chess_paint(g, s, col)
    g.xf = place
    knight_marks(g, ink)


def fairy(g, col, piece, ang):
    turn = R(ang, 64, 64) if ang else None
    if piece == "equihopper":
        g.xf = turn
        chess_paint(g, equihopper_shape(), col)
    elif "-" in piece:
        compound_knight(g, col, piece.split("-")[1])
    else:
        g.xf = mm(turn, S(0.88, 0.88, 64, 64)) if ang % 90 else turn
        chess_union(g, piece, col)
    g.xf = None


FAIRY_LOOK = {"queen": "in front of a crown of five points tipped with balls", "rook": "on an upturned battlement", "bishop": "on the two curled ribbons of a bishop's foot"}


def fairy_text(piece, side, ang):
    body, rim = CHESS_SIDE[side]
    if piece == "equihopper":
        text = f"{body} bow tie with a small knot and a rounded bar at each end, edged with {rim} rim"
    elif "-" in piece:
        text = f"{body} horse head with a mane line down its neck, {FAIRY_LOOK[piece.split('-')[1]]}, edged with {rim} rim"
    else:
        text = chess_text(piece, side)
    return text + (f", turned {ang} degrees{'' if ang == 180 else ' clockwise'}" if ang else "")


for _cp in range(0x1FA00, 0x1FA54):
    _col, _pc, _ang, _nm = parse(_cp)
    sym(f"{_cp:x}", f"{_nm}: {fairy_text(_pc, _col, _ang)}")(lambda g, c=_col, p=_pc, a=_ang: fairy(g, c, p, a))

# ------------------------------------------------------------------------------ I Ching hexagrams  U+4DC0-4DFF (King Wen order)
TRI = {"H": (1, 1, 1), "L": (1, 1, 0), "F": (1, 0, 1), "T": (1, 0, 0), "W": (0, 1, 1), "A": (0, 1, 0), "M": (0, 0, 1), "E": (0, 0, 0)}
KW = ("HH EE AT MA AH HA EA AE WH HL EH HE HF FH EM TE LT MW EL WE FT MF ME ET HT MH MT LW AA FF LM TW HM TH FE EF WF FL AM TA ML WT LH HW LE EW LA AW LF FW TT MM WM TL TF FM WW LL WA AL WL TM AF FA").split()
assert len(KW) == 64
for _i, _p in enumerate(KW):
    bits = TRI[_p[1]] + TRI[_p[0]]          # lower trigram first (bottom -> top), then upper

    def _hx(g, bits=bits):
        tile = rr(8, 4, 112, 112, 26)
        P(g, tile, "plum", sh=True, bbox=(8, 4, 120, 116), crown=0.45)
        I(g, Shape().stroke(tile, 5.0), "#9C8CC4", op=0.6, clip=tile)
        dark_rim(g, tile)
        for i, yang in enumerate(bits):
            y = 96 - i * 16          # top edges and height on the 8-unit grid: whole pixels at 16px
            for x, w in ((24, 80),) if yang else ((24, 32), (72, 32)):
                P(g, rr(x, y, w, 8, 2), "gold", sh=False, bbox=(x, y, x + w, y + 8), shine=False)
    sym(f"{0x4DC0 + _i:x}", f"{unicodedata.name(chr(0x4DC0 + _i)).lower()}: six gold bars, solid or broken, stacked on a plum rounded tablet")(_hx)
