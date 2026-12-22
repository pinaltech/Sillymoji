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


# No gloss ellipse: the art on these tablets reaches the upper-left corner and collides with it.
def tablet(g, ramp="pearl"):
    P(g, rr(8, 8, 112, 112, 26), ramp, hem=(ramp == "pearl"), sh=True, bbox=(8, 8, 120, 120), gloss=False, crown=0.45)


def fglyph(g, cp, ramp, size, grow, **kw):
    Z(g, text_shape(chr(cp), 64, 64, size, "box", grow), ramp, **kw)


# ------------------------------------------------------------------------------ official-block pictographs, office & retro tech on pearl tablets
DRAWN = (0x1F6D4, 0x1F6F2)  # font outlines too fine at 48px; drawn below


for _cp, _r in T.PICTO + T.OFFICE + T.KEYS:
    if _cp in DRAWN:
        continue

    def _pl(g, cp=_cp, r=_r):
        if cp in T.TERMINAL:
            tablet(g, "plum")
            fglyph(g, cp, r, 74, 0.8, gloss=False)
        elif cp in T.BARE:
            fglyph(g, cp, r, 100, 1.4)
        else:
            tablet(g)
            fglyph(g, cp, r, 74, 0.8)
    _on = " on a plum terminal tablet" if _cp in T.TERMINAL else "" if _cp in T.BARE else " on a pearl rounded tablet"
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} pictograph{_on}"))(_pl)


# Three tiers on a 24px pitch: each roof and wall gets its own pixel rows at 16px, where five blurred into stripes.
@sym("1f6d4", look(0x1F6D4, "a red pagoda with three upswept roofs and a gold spire on a pearl rounded tablet"))
def _(g):
    tablet(g)
    P(g, rr(61, 14, 6, 20, 3), "gold", sh=False)
    P(g, rr(28, 104, 72, 8, 3), "rock", sh=False)
    for i in (2, 1, 0):
        y, w = 40 + i * 24, 14 + i * 6
        P(g, rr(64 - w, y, 2 * w, 17, 1), "cream", sh=False, flat=True)
        for dx in ((-w * 0.5, w * 0.5) if i else (0,)):
            I(g, rr(64 + dx - 2.5, y + 6, 5, 8, 1.5), "#8E1048")
        e, t = w + 14, w - 5
        P(g, f"M {64 - e} {y + 1} Q {64 - w} {y - 1} {64 - t} {y - 12} H {64 + t} Q {64 + w} {y - 1} {64 + e} {y + 1} Q 64 {y + 5} {64 - e} {y + 1} Z", "red", r=2.5, sh=False, gloss=True)


@sym("1f6f2", look(0x1F6F2, "a blue diesel locomotive with a stepped nose, glass cab windows and four wheels on a rail, on a pearl rounded tablet"))
def _(g):
    tablet(g)
    P(g, rr(17, 91, 94, 5, 2.5), "rock", sh=False)
    P(g, rpoly([(21, 86), (21, 60), (36, 56), (39, 40), (107, 40), (107, 86)], 5), "blue", sh=False, bbox=(21, 40, 107, 86), gloss=True)
    P(g, Shape().fill(rpoly([(42, 56), (44, 46), (52, 46), (52, 56)], 2)).fill(rr(56, 46, 10, 10, 2)), "navy", sh=False, flat=True)
    P(g, rr(21, 66, 86, 6, 1), "pearl", sh=False, flat=True)
    for x in (76, 86, 96):
        I(g, ln(x, 47, x, 57, 3), "#14164F", op=0.45)
    P(g, circ(27, 63, 4), "yellow", sh=False, flat=True)
    for x in (34, 52, 76, 94):
        P(g, circ(x, 84, 7.5), "slate", sh=False)
        P(g, circ(x, 84, 3), "steel", sh=False, flat=True)


# ------------------------------------------------------------------------------ tech badges
for _cp, (_txt, _r, _sz) in T.BADGES.items():
    def _bd(g, txt=_txt, r=_r, sz=_sz):
        P(g, rr(8, 8, 112, 112, 26), r, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        if len(txt) == 8:  # one line of eight letters is under 3px tall at 24px
            sh = text_shape(txt[:4], 64, 45, sz, "box", 2.0) + text_shape(txt[4:], 64, 83, sz, "box", 2.0)
        else:
            sh = text_shape(txt, 64, 64, sz * 1.1 if len(txt) > 3 else sz, "box", 1.6)
        P(g, sh, "pearl", sh=False, bbox=(14, 40, 114, 88), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, f"a glossy {_r} rounded-square button with the pearl lettering {_txt}"))(_bd)


@sym("1f12d", "circled cd: a pearl disc with a plum ring around the letters CD")
def _(g):
    P(g, circ(64, 64, 54), "pearl", hem=True, sh=True, bbox=(10, 10, 118, 118), gloss=False)
    Z(g, Shape().ring(64, 64, 45, 8) + text_shape("CD", 64, 64, 58, "box", 2.4), "plum", bbox=(14, 14, 114, 114), gloss=False, crown=0.15)


# ------------------------------------------------------------------------------ stars, florals, ornaments
# The gloss ellipse is sized for one solid body; on thin arms and split petals it lands as a hard-edged patch.
MATTE = (0x269D, 0x273F, 0x2740, 0x2741, 0x2745, 0x2746, 0x2756)
for _cp, _r, _sz, _gr in T.STARS:
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} ornament glyph"))(lambda g, cp=_cp, r=_r, sz=_sz, gr=_gr: fglyph(g, cp, r, sz, gr, gloss=cp not in MATTE))


# ------------------------------------------------------------------------------ media triangles
for _cp, _a in zip(T.TRI, (180, 0, 270, 90)):
    def _tri(g, a=_a):
        P(g, rr(8, 8, 112, 112, 26), "blue", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        P(g, Shape().fill(rpoly([(46, 34), (46, 94), (98, 64)], 6)).tf(R(a, 64, 64)), "pearl", sh=False, bbox=(40, 28, 104, 100), gloss=False, flat=True)
    sym(f"{_cp:x}", look(_cp, "a pearl rounded triangle on a glossy blue rounded-square button"))(_tri)


# ------------------------------------------------------------------------------ sheet music
for _cp, _r, _sz in T.MUSIC:
    sym(f"{_cp:x}", look(_cp, f"a satin {_r} music notation glyph"))(lambda g, cp=_cp, r=_r, sz=_sz: fglyph(g, cp, r, sz, 2.0 if cp == 0x1D15E else 3.0 if cp == 0x1D11E or cp > 0x1D15E else 1.0, gloss=False))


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
        tablet(g, "plum")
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
