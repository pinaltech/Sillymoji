"""Sillymoji Extended set, wave 6 (Spec 27.2): mega-pack blocks - Domino Tiles (U+1F030-1F093), Neutral & Rotated Fairy Chess Pieces
(U+1FA00-1FA53) and the I Ching 64 Hexagrams (U+4DC0-4DFF).  Everything is generated parametrically."""
import math, unicodedata
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, chess_piece, rr_d
from waves.wave2_board_astro import Z, ln, strk, pol, crown_d  # noqa: F401
from objlib import *  # noqa: F401,F403
from reg import sym
from symlib import mm
from data import wave5_table as T

# ------------------------------------------------------------------------------ dominoes
PIPXY = {0: [], 1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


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
                x, y = cx + dx * 15 * (0.85 if n == 6 else 1.0), 64 + dy * 16
                if n == 6 and dx:
                    x = cx + dx * 13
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
    ramp = {True: "chessw", False: "chessb", "n": "chessn"}[col]
    scale = 1.0
    if ang % 90:
        scale = 0.72
    elif ang in (90, 270):
        scale = 0.9
    g.xf = mm(R(ang, 64, 64), S(scale, scale, 64, 64)) if ang else None
    hem = col is True
    if piece == "equihopper":
        P(g, rr(26, 100, 76, 16, 8), ramp, hem=hem, bbox=(26, 100, 102, 116), gloss=True)
        P(g, ell(64, 100, 34, 6), ramp, sh=False, hem=hem, bbox=(30, 94, 98, 106), gloss=False)
        P(g, "M 44 100 C 44 78 54 62 64 54 C 74 62 84 78 84 100 Z", ramp, hem=hem, bbox=(44, 54, 84, 100), gloss=True)
        P(g, ell(64, 46, 30, 12), ramp, hem=hem, bbox=(34, 34, 94, 58), gloss=True)
        ink = INKC if col is True else ("#C9B8E8" if col is False else "#E6FFF8")
        I(g, "M 44 24 Q 64 8 84 24", ink, w=4)
        I(g, "M 40 22 L 46 30 L 52 20 M 88 22 L 82 30 L 76 20", ink, w=3.2)
        I(g, "M 40 46 H 88", ink, w=3, op=0.6)
    elif "-" in piece:
        base, extra = piece.split("-")
        g.xf = mm(g.xf or (1, 0, 0, 1, 0, 0), S(0.82, 0.82, 64, 106))
        chess_piece(g, "knight", col)
        g.xf = mm(R(ang, 64, 64), S(scale, scale, 64, 64)) if ang else None
        hemw = hem
        if extra == "queen":
            P(g, "M 44 24 L 48 8 L 56 16 L 64 4 L 72 16 L 80 8 L 84 24 Z", ramp, hem=hemw, bbox=(44, 4, 84, 24), gloss=True, r=1.5)
        elif extra == "rook":
            P(g, "M 44 24 V 6 H 52 V 12 H 60 V 6 H 68 V 12 H 76 V 6 H 84 V 24 Z", ramp, hem=hemw, bbox=(44, 6, 84, 24), gloss=True, r=1)
        else:
            P(g, ell(64, 15, 11, 14), ramp, hem=hemw, bbox=(53, 1, 75, 29), gloss=True)
    else:
        chess_piece(g, piece, col)
    g.xf = None


for _cp in range(0x1FA00, 0x1FA54):
    _col, _pc, _ang, _nm = parse(_cp)
    if "-" in _pc and _pc != "equihopper":
        # knight-<x>: the knight is scaled inside fairy(); handled by its own xf
        pass
    sym(f"{_cp:x}", f"{_nm}: a lineless {_col if isinstance(_col, str) else ('ivory' if _col else 'plum-black')} fairy chess piece{(' turned or rotated ' + str(_ang) + ' degrees') if _ang else ''}, satin shaded")(
        lambda g, c=_col, p=_pc, a=_ang: fairy(g, c, p, a))

# ------------------------------------------------------------------------------ I Ching hexagrams  U+4DC0-4DFF (King Wen order)
TRI = {"H": (1, 1, 1), "L": (1, 1, 0), "F": (1, 0, 1), "T": (1, 0, 0), "W": (0, 1, 1), "A": (0, 1, 0), "M": (0, 0, 1), "E": (0, 0, 0)}
KW = ("HH EE AT MA AH HA EA AE WH HL EH HE HF FH EM TE LT MW EL WE FT MF ME ET HT MH MT LW AA FF LM TW HM TH FE EF WF FL AM TA ML WT LH HW LE EW LA AW LF FW TT MM WM TL TF FM WW LL WA AL WL TM AF FA").split()
assert len(KW) == 64
for _i, _p in enumerate(KW):
    bits = TRI[_p[1]] + TRI[_p[0]]          # lower trigram first (bottom -> top), then upper

    def _hx(g, bits=bits):
        P(g, rr(8, 8, 112, 112, 26), "plum", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.5)
        for i, yang in enumerate(bits):
            y = 96 - i * 15.5
            if yang:
                P(g, rr(26, y - 5, 76, 10, 3.5), "gold", sh=False, bbox=(26, y - 5, 102, y + 5), gloss=True)
            else:
                for x in (26, 70):
                    P(g, rr(x, y - 5, 32, 10, 3.5), "gold", sh=False, bbox=(x, y - 5, x + 32, y + 5), gloss=True)
    sym(f"{0x4DC0 + _i:x}", f"{unicodedata.name(chr(0x4DC0 + _i)).lower()}: six gold bars, solid or broken, stacked on a plum rounded tablet")(_hx)
