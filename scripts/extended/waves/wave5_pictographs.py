"""Sillymoji Extended set, wave 5 (Spec 27.2): skipped official-block pictographs, tech badges, stars & florals, retro office/webdings,
keyboard & circuit glyphs, sheet music, world currencies, I Ching trigrams and Phaistos pictographs.

Pictograph outlines come from SIL OFL fonts (see extract_fonts2.py / font_data2.py); the satin colour, tablets, coins and badges are drawn here."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d
from waves.wave2_board_astro import Z, ln, strk, pol  # noqa: F401
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from data import font_data2
from data import wave5_table as T
import unicodedata

symlib.GLYPHS.update(font_data2.GLYPHS)


def look(cp, what):
    return f"{unicodedata.name(chr(cp)).lower()}: {what}"


def tablet(g, ramp="pearl"):
    P(g, rr(8, 8, 112, 112, 26), ramp, hem=(ramp == "pearl"), sh=True, bbox=(8, 8, 120, 120), gloss=(ramp != "pearl"), crown=0.45)


def fglyph(g, cp, ramp, size, grow):
    Z(g, text_shape(chr(cp), 64, 64, size, "box", grow), ramp)


# ------------------------------------------------------------------------------ official-block pictographs, office & retro tech on pearl tablets
for _cp, _r in T.PICTO + T.OFFICE + T.KEYS:
    def _pl(g, cp=_cp, r=_r):
        tablet(g)
        fglyph(g, cp, r, 74, 0.8)
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} pictograph on a pearl rounded tablet"))(_pl)


# ------------------------------------------------------------------------------ tech badges
for _cp, (_txt, _r, _sz) in T.BADGES.items():
    def _bd(g, txt=_txt, r=_r, sz=_sz):
        P(g, rr(8, 8, 112, 112, 26), r, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        P(g, text_shape(txt, 64, 64, sz * 1.1 if len(txt) > 3 else sz, "box", 1.6), "pearl", sh=False, bbox=(14, 40, 114, 88), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, f"a glossy {_r} rounded-square button with the pearl lettering {_txt}"))(_bd)


@sym("1f12d", "circled cd: a pearl disc with a plum ring around the letters CD")
def _(g):
    P(g, circ(64, 64, 54), "pearl", hem=True, sh=True, bbox=(10, 10, 118, 118), gloss=False)
    Z(g, Shape().ring(64, 64, 45, 8) + text_shape("CD", 64, 64, 38, "box", 2.0), "plum", bbox=(14, 14, 114, 114))


# ------------------------------------------------------------------------------ stars, florals, ornaments
for _cp, _r, _sz, _gr in T.STARS:
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} ornament glyph"))(lambda g, cp=_cp, r=_r, sz=_sz, gr=_gr: fglyph(g, cp, r, sz, gr))


# ------------------------------------------------------------------------------ media triangles
for _cp, _a in zip(T.TRI, (180, 0, 270, 90)):
    def _tri(g, a=_a):
        P(g, rr(8, 8, 112, 112, 26), "blue", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        P(g, Shape().fill(rpoly([(46, 34), (46, 94), (98, 64)], 6)).tf(R(a, 64, 64)), "pearl", sh=False, bbox=(40, 28, 104, 100), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, "a pearl rounded triangle on a glossy blue rounded-square button"))(_tri)


# ------------------------------------------------------------------------------ sheet music
for _cp, _r, _sz in T.MUSIC:
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} music notation glyph"))(lambda g, cp=_cp, r=_r, sz=_sz: fglyph(g, cp, r, sz, 1.0))


# ------------------------------------------------------------------------------ currencies
for _cp, _r in T.COINS:
    def _coin(g, cp=_cp, r=_r):
        ball(g, 64, 64, 56, r, sh=False, crown=0.6)
        Z(g, Shape().ring(64, 64, 47, 3.2), "pearl", bbox=(14, 14, 114, 114), op=0.5)
        P(g, text_shape(chr(cp), 64, 64, 58, "box", 1.4), "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, f"a glossy {_r} coin with a pearl currency sign"))(_coin)


# ------------------------------------------------------------------------------ I Ching trigrams
for _cp, _bits in T.TRIGRAMS.items():
    def _tg(g, bits=_bits):
        P(g, rr(8, 8, 112, 112, 26), "plum", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.5)
        for i, yang in enumerate(bits):          # bits are bottom -> top
            y = 88 - i * 30
            if yang:
                P(g, rr(26, y - 8, 76, 16, 5), "gold", sh=False, bbox=(26, y - 8, 102, y + 8), gloss=True)
            else:
                for x in (26, 70):
                    P(g, rr(x, y - 8, 32, 16, 5), "gold", sh=False, bbox=(x, y - 8, x + 32, y + 8), gloss=True)
    sym(f"{_cp:x}", look(_cp, "three gold bars, solid or broken, on a plum rounded tablet"))(_tg)


# ------------------------------------------------------------------------------ Phaistos disc pictographs
for _cp in T.PHAISTOS:
    def _ph(g, cp=_cp):
        P(g, circ(64, 64, 56), "terra", hem=False, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        Z(g, Shape().ring(64, 64, 48, 2.6), "plum", bbox=(14, 14, 114, 114), op=0.35)
        P(g, text_shape(chr(cp), 64, 64, 66, "box", 2.0), "plum", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, "a plum stamped pictograph on a terracotta Phaistos-style disc"))(_ph)
