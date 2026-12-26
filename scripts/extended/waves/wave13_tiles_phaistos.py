"""Sillymoji Extended set, wave 13 (Spec 27.2): regional indicator letter tiles, the remaining squared CJK ideographs, the rest of the
Phaistos Disc, Control Pictures and the OCR / CJK-mark leftovers.  Each family reuses the look of its siblings from earlier waves.

Outlines are SIL OFL Noto glyphs (extract.py --target fonts8 -> font_data8.py); indicator letters use scripts/symbols/glyph_data.py."""
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import text_shape, kanji
from waves.wave2_board_astro import Z
from waves import hiero
from waves.wave5_pictographs import tablet
from waves.wave10_enclosed import SQUARE_CUT, spaced_out
from objlib import *  # noqa: F401,F403
from reg import sym
import symlib
from data import font_data8
from data import wave13_table as T
from data.wave10_table import kanji_grow

for _ch, _g in font_data8.GLYPHS.items():
    symlib.GLYPHS.setdefault(_ch, _g)


# Single indicators only render when a flag sequence is broken or unpaired; flag pairs still map to the 10-flags glyphs.
# Blue keeps them apart from the red negative squared letters.
def indicator(g, letter):
    P(g, rr(8, 8, 112, 112, 26), "blue", sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
    P(g, text_shape(letter, 64, 64, 62, "cap", 2.2), "pearl", sh=False, bbox=(30, 28, 98, 100), gloss=False, flat=True)


for _cp in T.RIS:
    _l = chr(0x41 + _cp - 0x1F1E6)
    sym(f"{_cp:x}", f"{T.name(_cp)}: a blue rounded tile with a bold pearl capital {_l}")(lambda g, l=_l: indicator(g, l))


def squared(g, text, ramp):
    P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
    kanji(g, text.translate(SQUARE_CUT), 64, 64, 70 if len(text) == 1 else 82, "pearl", kanji_grow(text))


for _cp, _r in T.SQ_CJK.items():
    _t = T.badge_text(_cp)
    sym(f"{_cp:x}", f"{T.name(_cp)}: a {_r} rounded square carrying {_t} in pearl")(lambda g, t=_t, r=_r: squared(g, t, r))


# outline weight where beads, stripes and folds would close at the 2.8 of the rest
PH_BUSY = {0x101F2: 1.6, 0x101D3: 2.4, 0x101D4: 2.4, 0x101D5: 1.6, 0x101DC: 1.8, 0x101E3: 2.0, 0x101E4: 1.8, 0x101E7: 1.4, 0x101F3: 1.8, 0x101F4: 2.0, 0x101F9: 1.8,
           0x101FA: 1.8, 0x101FC: 2.0}


def phaistos(g, cp):
    hiero.disc(g)
    # the combining oblique stroke is a tiny tick in the font; give it the size of a full sign
    size, grow = (40, 4.0) if cp == 0x101FD else (hiero.disc_size(cp), PH_BUSY.get(cp, 2.8))
    # the woman's face and the club's head would keep pinholes under 1px
    sign = hiero.thick(cp, size, 0, 1.0, grow=grow)[0] if cp in (0x101D5, 0x101D9) else text_shape(chr(cp), 64, 64, size, "box", grow)
    P(g, sign, "plum", sh=False, bbox=(24, 24, 104, 104), gloss=False, flat=True)


for _cp in T.PHAISTOS:
    sym(f"{_cp:x}", f"{T.name(_cp)}: a plum stamped pictograph on a terracotta Phaistos-style disc")(lambda g, cp=_cp: phaistos(g, cp))


def control(g, cp):
    tablet(g, "plum")
    size, grow = (88, 1.2) if cp <= 0x2420 else (70, 0.8)  # diagonal letter abbreviations need the whole tablet at 16px
    Z(g, text_shape(chr(cp), 64, 64, size, "box", grow), "lime", bbox=(14, 14, 114, 114), gloss=False)


for _cp in T.CONTROL:
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin lime control picture on a plum terminal tablet")(lambda g, cp=_cp: control(g, cp))


def ocr(g, cp):
    tablet(g)
    Z(g, text_shape(chr(cp), 64, 64, 74, "box", 2.0), "navy", bbox=(24, 24, 104, 104), gloss=False, crown=0.15)


for _cp in T.OCR:
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin navy OCR mark on a pearl tablet")(lambda g, cp=_cp: ocr(g, cp))

for _cp, _r in T.CJK_MARKS.items():
    sym(f"{_cp:x}", f"{T.name(_cp)}: a satin {_r} glyph")(
        lambda g, cp=_cp, r=_r: Z(g, spaced_out(chr(cp), 96, 1.4) if cp == 0x3037 else text_shape(chr(cp), 64, 64, 96, "box", 1.4), r, bbox=(14, 14, 114, 114)))


# ------------------------------------------------------------------------------ Unicode 16 delete forms (no font yet)
def checker(g, cols, rows, x0, y0, w, h, every=2):
    tablet(g, "plum")
    cw, ch = w / cols, h / rows
    s = Shape()
    for r in range(rows):
        for c in range(cols):
            if (r + c) % every == 0:
                s = s.fill(rr(x0 + c * cw + 0.6, y0 + r * ch + 0.6, cw - 1.2, ch - 1.2, 1.2))
    Z(g, s + Shape().stroke(rr(x0 - 4, y0 - 4, w + 8, h + 8, 4), 3.5), "lime", bbox=(14, 14, 114, 114), gloss=False)


sym("2427", f"{T.name(0x2427)}: a lime square checkerboard in a thin frame on a plum terminal tablet")(lambda g: checker(g, 4, 4, 30, 30, 68, 68))
sym("2428", f"{T.name(0x2428)}: a lime upright rectangular checkerboard in a thin frame on a plum terminal tablet")(lambda g: checker(g, 3, 5, 40, 26, 48, 76))


@sym("2429", f"{T.name(0x2429)}: a lime medium-shade checkerboard of wide bricks on a plum terminal tablet")
def _(g):
    tablet(g, "plum")
    s = Shape()
    for r in range(8):
        for c in range(r % 2, 4, 2):
            s = s.fill(rr(22 + c * 21, 22 + r * 10.5, 21, 10.5, 1))
    Z(g, s, "lime", bbox=(14, 14, 114, 114), gloss=False)


# ------------------------------------------------------------------------------ Letterlike Symbols
# the chart's script capitals are hairlines; the wide H and M are fitted smallest, so they need more
SCRIPT_WEIGHT = {0x210B: 2.4, 0x2110: 1.6, 0x2112: 1.6, 0x211B: 1.6, 0x212C: 1.6, 0x2131: 1.6, 0x2133: 1.7}


def letterlike(g, cp):
    r = T.TABLET.get(cp)
    if r:
        tablet(g)
        # the font sets A and X of FAX closer than the stroke grows
        Z(g, spaced_out(chr(cp), 76, 1.6, 2) if cp == 0x213B else text_shape(chr(cp), 64, 64, 76, "box", 1.6), r, bbox=(20, 20, 108, 108))
    else:
        ramp = T.letterlike_ramp(cp)
        grow = 1.6 + SCRIPT_WEIGHT.get(cp, 0)
        Z(g, text_shape(chr(cp), 64, 64, 92, "box", grow), ramp, bbox=(14, 14, 114, 114), shine=False if ramp == "gold" else None)


for _cp in T.LETTERLIKE:
    _look = f"a satin {T.TABLET[_cp]} sign on a pearl tablet" if _cp in T.TABLET else f"a satin {T.letterlike_ramp(_cp)} glyph"
    sym(f"{_cp:x}", f"{T.name(_cp)}: {_look}")(lambda g, cp=_cp: letterlike(g, cp))
