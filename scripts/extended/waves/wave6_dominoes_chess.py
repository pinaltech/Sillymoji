"""Sillymoji Extended set, wave 6 (Spec 27.2): mega-pack blocks - Domino Tiles (U+1F030-1F093), Neutral & Rotated Fairy Chess Pieces
(U+1FA00-1FA53) and the I Ching 64 Hexagrams (U+4DC0-4DFF).  Everything is generated parametrically."""
import math, unicodedata
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, chess_kit, chess_piece, plinth, rr_d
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
    P(g, rr(6, 26, 116, 76, 16), "cardback" if back else "pearl", hem=not back, sh=True, bbox=(6, 26, 122, 102), gloss=back, crown=0.5)
    if back:
        P(g, rr(14, 34, 100, 60, 10), "cardback", sh=False, bbox=(14, 34, 114, 94), gloss=True)
        I(g, Shape().stroke(rr_d(18, 38, 92, 52, 8), 2.4), "#DDE3F3", op=0.7)
        P(g, rpoly([(64, 44), (82, 64), (64, 84), (46, 64)], 3), "gold", sh=False, bbox=(46, 44, 82, 84), gloss=True)
    else:
        I(g, Shape().stroke("M 64 36 V 92", 3.2), "#9CA8D6", op=0.8)
        for side, n in ((-1, a), (1, b)):
            cx = 64 + side * 29
            for dx, dy in PIPXY[n]:
                x, y = cx + dx * (16.5 if n == 6 else 15), 64 + dy * 16
                P(g, circ(x, y, 6.6), "plum", sh=False, bbox=(x - 7, y - 7, x + 7, y + 7), gloss=True)
        P(g, circ(64, 64, 3.4), "gold", sh=False, bbox=(60, 60, 68, 68), gloss=True)
    g.xf = None


def _dom(vertical):
    base = 0x1F062 if vertical else 0x1F030
    ori = "vertical" if vertical else "horizontal"
    sym(f"{base:x}", f"domino tile {ori} back: an indigo domino tile back with a gold diamond")(lambda g: domino(g, 0, 0, vertical, True))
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


def fairy(g, col, piece, ang):
    turn = R(ang, 64, 64) if ang else (1, 0, 0, 1, 0, 0)
    if piece == "equihopper":       # chart geometry: a bow tie with end plates, an hourglass once rotated
        g.xf = turn
        part, rim, ink = chess_kit(g, col)
        for m in (IDENT, S(-1, 1, 64, 64)):
            part(Shape().fill(rpoly([(20, 28), (64, 58), (64, 70), (20, 100)], 4)).tf(m), (20, 28, 64, 100) if m is IDENT else (64, 28, 108, 100))
            part(Shape().fill(rr(10, 20, 13, 88, 6)).tf(m), (10, 20, 23, 108) if m is IDENT else (105, 20, 118, 108))
        part(rr(55, 46, 18, 36, 7), (55, 46, 73, 82))
        rim()
    elif "-" in piece:              # compound knights as in the chart: a queen's coronet behind the head, or a rook or bishop foot
        extra = piece.split("-")[1]
        part, rim, ink = chess_kit(g, col)
        if extra == "queen":
            s = Shape()
            for a in (-160, -125, -90, -55, -20):
                s = s + Shape().fill(rpoly([(74, 53), (106, 58.5), (106, 61.5), (74, 67)], 1.2)).tf(R(a, 60, 60))
            part(s, (10, 10, 110, 60), gloss=False)
            for a in (-160, -125, -90, -55, -20):
                x, y = 60 + 48 * math.cos(math.radians(a)), 60 + 48 * math.sin(math.radians(a))
                part(circ(x, y, 6), (x - 6, y - 6, x + 6, y + 6), sh=False)
        elif extra == "rook":
            part("M 26 100 H 102 V 118 H 86 V 110 H 74 V 118 H 54 V 110 H 42 V 118 H 26 Z", (26, 100, 102, 118), r=2)
            part(rr(32, 92, 64, 10, 4), (32, 92, 96, 102))
        else:
            part(Shape().stroke("M 20 112 C 40 116 58 112 64 98 C 70 112 88 116 108 112", 10), (14, 98, 114, 118))
            part(rr(36, 92, 56, 10, 5), (36, 92, 92, 102))
        rim()
        g.xf = S(0.86, 0.86, 64, 116) if extra == "queen" else mm((1, 0, 0, 1, 0, -7), S(0.88, 0.88, 64, 100))
        chess_piece(g, "knight", col, base=extra == "queen")
    else:
        g.xf = mm(turn, S(0.88, 0.88, 64, 64)) if ang % 90 else turn
        chess_piece(g, piece, col)
    g.xf = None


for _cp in range(0x1FA00, 0x1FA54):
    _col, _pc, _ang, _nm = parse(_cp)
    sym(f"{_cp:x}", f"{_nm}: a lineless {_col if isinstance(_col, str) else ('ivory' if _col else 'plum-black')} fairy chess piece{(' turned or rotated ' + str(_ang) + ' degrees') if _ang else ''}, satin shaded")(
        lambda g, c=_col, p=_pc, a=_ang: fairy(g, c, p, a))

# ------------------------------------------------------------------------------ I Ching hexagrams  U+4DC0-4DFF (King Wen order)
TRI = {"H": (1, 1, 1), "L": (1, 1, 0), "F": (1, 0, 1), "T": (1, 0, 0), "W": (0, 1, 1), "A": (0, 1, 0), "M": (0, 0, 1), "E": (0, 0, 0)}
KW = ("HH EE AT MA AH HA EA AE WH HL EH HE HF FH EM TE LT MW EL WE FT MF ME ET HT MH MT LW AA FF LM TW HM TH FE EF WF FL AM TA ML WT LH HW LE EW LA AW LF FW TT MM WM TL TF FM WW LL WA AL WL TM AF FA").split()
assert len(KW) == 64
for _i, _p in enumerate(KW):
    bits = TRI[_p[1]] + TRI[_p[0]]          # lower trigram first (bottom -> top), then upper

    def _hx(g, bits=bits):
        P(g, rr(8, 8, 112, 112, 26), "plum", sh=True, bbox=(8, 8, 120, 120), crown=0.45)
        for i, yang in enumerate(bits):
            y = 96 - i * 15.5
            if yang:
                P(g, rr(26, y - 5, 76, 10, 3.5), "gold", sh=False, bbox=(26, y - 5, 102, y + 5), gloss=True)
            else:
                for x in (26, 70):
                    P(g, rr(x, y - 5, 32, 10, 3.5), "gold", sh=False, bbox=(x, y - 5, x + 32, y + 5), gloss=True)
    sym(f"{0x4DC0 + _i:x}", f"{unicodedata.name(chr(0x4DC0 + _i)).lower()}: six gold bars, solid or broken, stacked on a plum rounded tablet")(_hx)
