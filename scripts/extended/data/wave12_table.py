"""Pure data for wave 12 of the Extended set (shared by waves/wave12_leibniz.py and the worklist).

Released: U+1DB00-1DB1C Leibnizian operators (Unicode 18.0) -> extended/.
Accepted for Unicode 19.0 (UTC #189, L2/26-232) -> extended-preview/: U+20C5 Belarusian ruble sign (L2/26-089), U+1CED1 calx-2
(L2/26-017), U+1CED5 retort-2 (L2/25-131), U+1DB1D-1DB21 letterlike symbols (L2/26-142, order of L2/26-259), U+1DB22-1DB2B
miscellaneous symbols (L2/26-140R) and U+1DC00-1DC35 Leibnizian Ambiguous Signs (L2/26-143).

STROKES are stem/bar centrelines measured from the rectilinear proposal chart glyphs (x0, y0, x1, y1 in chart units, y down); the
glyphs are redrawn from them with round-capped satin strokes.  LADDERS and FORKS give the ambiguous signs in cells of 8 units
instead, so every bar and gap fills whole pixels at 16px.  Curved signs are drawn by hand in the wave module."""

NAMES = {
    0x20C5: 'belarusian ruble sign',
    0x1CED1: 'alchemical symbol for calx-2',
    0x1CED5: 'alchemical symbol for retort-2',
    0x1DB00: 'leibnizian equals sign',
    0x1DB01: 'leibnizian equals sign with double verticals',
    0x1DB02: 'leibnizian equals sign with small s',
    0x1DB03: 'leibnizian greater-than',
    0x1DB04: 'leibnizian less-than',
    0x1DB05: 'leibnizian greater-than with small p',
    0x1DB06: 'leibnizian less-than with small p',
    0x1DB07: 'leibnizian greater-than or less-than',
    0x1DB08: 'inverted square left open box operator',
    0x1DB09: 'inverted square right open box operator',
    0x1DB0A: 'two-line greater-than',
    0x1DB0B: 'two-line less-than',
    0x1DB0C: 'commensurability',
    0x1DB0D: 'incommensurability',
    0x1DB0E: 'commensurability in square',
    0x1DB0F: 'incommensurability in square',
    0x1DB10: 'cartesian equals sign',
    0x1DB11: 'leibnizian congruence',
    0x1DB12: 'leibnizian congruence with vertical bar',
    0x1DB13: 'leibnizian congruence-2',
    0x1DB14: 'leibnizian congruence-2 inverted',
    0x1DB15: 'leibnizian congruence-2 with horizontal bar',
    0x1DB16: 'leibnizian congruence-2 with horizontal and vertical bar',
    0x1DB17: 'leibnizian coincidence',
    0x1DB18: 'inverted lazy s over lazy s',
    0x1DB19: 'leibnizian similarity',
    0x1DB1A: 'leibnizian similarity-2',
    0x1DB1B: 'leibnizian dissimilarity',
    0x1DB1C: 'facit symbol',
    0x1DB1D: 'alpha x symbol',
    0x1DB1E: 'greek omicron upsilon symbol',
    0x1DB1F: 'double small sigma symbol',
    0x1DB20: 'functio differentiata symbol',
    0x1DB21: 'double x symbol',
    0x1DB22: 'casting out nines',
    0x1DB23: 'lunate encircled digit one',
    0x1DB24: 'proportion with one stroke',
    0x1DB25: 'proportion with two strokes',
    0x1DB26: 'infinity with two dots',
    0x1DB27: 'involved',
    0x1DB28: 'leibnizian encircled v',
    0x1DB29: 'leibnizian encircled v in box',
    0x1DB2A: 'horizontal wavy line',
    0x1DB2B: 'horizontal wavy line with bar above',
    0x1DC00: 'leibnizian system one and two plus-minus ambiguous sign',
    0x1DC01: 'leibnizian system one minus-plus ambiguous sign',
    0x1DC02: 'leibnizian system one plus or plus-minus ambiguous sign',
    0x1DC03: 'leibnizian system one plus or minus-plus ambiguous sign',
    0x1DC04: 'leibnizian system one minus or plus-minus ambiguous sign',
    0x1DC05: 'leibnizian system one minus or minus-plus ambiguous sign',
    0x1DC06: 'leibnizian system one plus-minus times plus-minus ambiguous sign',
    0x1DC07: 'leibnizian system one minus-plus times plus-minus ambiguous sign',
    0x1DC08: 'leibnizian system two minus-plus ambiguous sign',
    0x1DC09: 'leibnizian system two plus or plus-minus ambiguous sign',
    0x1DC0A: 'leibnizian system two plus or minus-plus ambiguous sign',
    0x1DC0B: 'leibnizian system two minus or minus-plus ambiguous sign',
    0x1DC0C: 'leibnizian system two negated plus or plus-minus ambiguous sign',
    0x1DC0D: 'leibnizian system two negated plus or minus-plus ambiguous sign',
    0x1DC0E: 'leibnizian system two negated minus or plus-minus ambiguous sign',
    0x1DC0F: 'leibnizian system two plus-minus or plus ambiguous sign',
    0x1DC10: 'leibnizian system two plus-minus or minus ambiguous sign',
    0x1DC11: 'leibnizian system two negated plus-minus or plus ambiguous sign',
    0x1DC12: 'leibnizian system two negated plus or minus-plus partial ambiguous sign',
    0x1DC13: 'leibnizian system two negated minus or minus-plus partial ambiguous sign',
    0x1DC14: 'leibnizian system two negated plus-minus or plus partial ambiguous sign',
    0x1DC15: 'leibnizian system five-one plus or plus-minus ambiguous sign',
    0x1DC16: 'leibnizian system five-two plus-minus or plus ambiguous sign',
    0x1DC17: 'leibnizian system five-two minus-plus or plus ambiguous sign',
    0x1DC18: 'leibnizian system five-three plus-minus or plus ambiguous sign',
    0x1DC19: 'leibnizian system five-three minus-plus or plus ambiguous sign',
    0x1DC1A: 'leibnizian system five-four plus or minus ambiguous sign',
    0x1DC1B: 'leibnizian system five-four minus or plus ambiguous sign',
    0x1DC1C: 'leibnizian system five-four plus or plus-minus ambiguous sign',
    0x1DC1D: 'leibnizian system five-four plus or minus-plus ambiguous sign',
    0x1DC1E: 'leibnizian system five-four plus-minus or plus ambiguous sign',
    0x1DC1F: 'leibnizian system five-four minus-plus or plus ambiguous sign',
    0x1DC20: 'leibnizian system five-five inverted minus-plus ambiguous sign',
    0x1DC21: 'leibnizian system five-five inverted plus-minus ambiguous sign',
    0x1DC22: 'leibnizian system five-five inverted plus or plus-minus ambiguous sign',
    0x1DC23: 'leibnizian system five-five inverted plus-minus or plus ambiguous sign',
    0x1DC24: 'leibnizian system five plus-minus ambiguous sign',
    0x1DC25: 'leibnizian system five minus-plus ambiguous sign',
    0x1DC26: 'leibnizian system five plus-plus-minus ambiguous sign',
    0x1DC27: 'leibnizian system five plus-minus-plus ambiguous sign',
    0x1DC28: 'leibnizian system five minus-plus-plus ambiguous sign',
    0x1DC29: 'leibnizian system five plus-minus-minus ambiguous sign',
    0x1DC2A: 'leibnizian system five minus-plus-minus ambiguous sign',
    0x1DC2B: 'leibnizian system five minus-minus-plus ambiguous sign',
    0x1DC2C: 'leibnizian system five plus-plus-plus-minus ambiguous sign',
    0x1DC2D: 'leibnizian system five plus-plus-minus-plus ambiguous sign',
    0x1DC2E: 'leibnizian system five plus-minus-plus-plus ambiguous sign',
    0x1DC2F: 'leibnizian system five minus-plus-plus-plus ambiguous sign',
    0x1DC30: 'leibnizian system five plus-plus-minus-minus ambiguous sign',
    0x1DC31: 'leibnizian system five minus-plus-plus-minus ambiguous sign',
    0x1DC32: 'leibnizian system five minus-minus-plus-plus ambiguous sign',
    0x1DC33: 'leibnizian system five minus-plus-minus-minus ambiguous sign',
    0x1DC34: 'leibnizian system five-four minus or plus-minus ambiguous sign',
    0x1DC35: 'leibnizian system five-four minus or minus-plus ambiguous sign',
}
RELEASED = [c for c in NAMES if 0x1DB00 <= c <= 0x1DB1C]
PREVIEW = [c for c in NAMES if c not in RELEASED]

STROKES = {
    0x1DB00: [[3.0, -5.83, 11.98, -5.83], [3.51, -6.34, 3.51, 3.8], [11.48, -6.34, 11.48, 3.8]],
    0x1DB01: [[2.3, -5.83, 13.67, -5.83], [2.8, -6.34, 2.8, 3.59], [5.33, -6.34, 5.33, 3.59], [10.7, -6.34, 10.7, 3.59], [13.16, -6.34, 13.16, 3.59]],
    0x1DB02: [[2.72, -5.83, 12.23, -5.83], [3.24, -6.34, 3.24, 3.8], [11.73, -6.34, 11.73, 3.8]],
    0x1DB03: [[3.0, -5.83, 11.98, -5.83], [3.51, -6.34, 3.51, 6.09], [11.48, -6.34, 11.48, 0.05]],
    0x1DB04: [[2.97, -5.86, 11.98, -5.86], [3.24, -6.34, 3.24, 0.05], [11.48, -6.34, 11.48, 6.09]],
    0x1DB05: [[2.8, -5.71, 12.55, -5.71], [3.07, -6.34, 3.07, 6.09], [12.04, -6.34, 12.04, 0.05]],
    0x1DB06: [[2.45, -5.71, 12.19, -5.71], [2.96, -6.34, 2.96, 0.05], [11.92, -6.34, 11.92, 6.09]],
    0x1DB07: [[2.2, -12.7, 9.75, -12.7], [5.59, -5.83, 13.06, -5.83], [2.71, -13.2, 2.71, 0.23], [6.1, -6.34, 6.1, 0.22], [9.23, -13.2, 9.23, -7.61], [12.55, -6.34, 12.55, 5.03]],
    0x1DB08: [[1.3, -9.23, 9.58, -9.23], [1.31, -2.45, 19.27, -2.45], [1.82, -9.75, 1.82, -1.92]],
    0x1DB09: [[10.22, -9.23, 18.52, -9.23], [0.59, -2.45, 18.52, -2.45], [18.01, -9.75, 18.01, -1.92]],
    0x1DB0A: [[1.39, -9.23, 19.27, -9.23], [1.53, -2.45, 10.53, -2.45]],
    0x1DB0B: [[1.39, -9.23, 10.39, -9.23], [1.39, -2.45, 19.27, -2.45]],
    0x1DB0C: [[0.58, -9.23, 18.55, -9.23], [5.33, -2.45, 23.41, -2.45], [5.83, -9.75, 5.83, -1.94], [18.02, -9.75, 18.02, -1.94]],
}

# One stem with evenly spaced bars, top to bottom: full, left half, right half or . for a skipped place.
LADDERS = {
    0x1DC00: "ff", 0x1DC01: "fff", 0x1DC1A: "f.l", 0x1DC1B: "l.f", 0x1DC1C: "f.fl", 0x1DC1D: "f.lf", 0x1DC1E: "fl.f", 0x1DC1F: "lf.f",
    0x1DC20: "rf", 0x1DC21: "fr", 0x1DC22: "f.fr", 0x1DC23: "fr.f", 0x1DC24: "fl", 0x1DC25: "lf", 0x1DC26: "ffl", 0x1DC27: "flf",
    0x1DC28: "lff", 0x1DC29: "fll", 0x1DC2A: "lfl", 0x1DC2B: "llf", 0x1DC2C: "fffl", 0x1DC2D: "fflf", 0x1DC2E: "flff", 0x1DC2F: "lfff",
    0x1DC30: "ffll", 0x1DC31: "lffl", 0x1DC32: "llff", 0x1DC33: "lfll", 0x1DC34: "l.fl", 0x1DC35: "l.lf",
}

# (bars, stems): a bar is (left, right, row), a stem (column, top, bottom); each is one cell thick.  The chart's bar pitch is 3 cells.
# A half bar ends inside its stem (.5) so its cap adds no nub on the far side.
FORKS = {
    0x1DC02: ([(8, 15, 4), (1, 15, 7)], [(4, 4, 11), (11, 1, 15)]),
    0x1DC03: ([(8, 15, 4), (1, 15, 7), (8, 15, 10)], [(4, 4, 11), (11, 1, 15)]),
    0x1DC04: ([(8, 15, 4), (1, 15, 7)], [(11, 1, 15)]),
    0x1DC05: ([(8, 15, 4), (1, 15, 7), (8, 15, 10)], [(11, 1, 15)]),
    0x1DC08: ([(5, 12, 5), (5, 12, 8), (4, 13, 14)], [(8, 1, 15)]),
    0x1DC09: ([(1, 15, 3), (8, 15, 6)], [(4, 1, 7), (11, 1, 15)]),
    0x1DC0A: ([(1, 15, 4), (8, 15, 7), (8, 15, 10)], [(4, 1, 8), (11, 1, 15)]),
    0x1DC0B: ([(1, 15, 4), (8, 15, 7), (8, 15, 10)], [(11, 1, 15)]),
    0x1DC0C: ([(1, 14, 3), (7, 14, 6), (6, 15, 14)], [(3, 1, 7), (10, 1, 15)]),
    0x1DC0D: ([(1, 14, 3), (7, 14, 6), (7, 14, 9), (6, 15, 14)], [(3, 1, 7), (10, 1, 15)]),
    0x1DC0E: ([(1, 14, 3), (7, 14, 6), (6, 15, 14)], [(10, 1, 15)]),
    0x1DC0F: ([(1, 15, 3), (1, 8, 6)], [(4, 1, 15), (11, 1, 7)]),
    0x1DC10: ([(1, 15, 3), (1, 8, 6)], [(4, 1, 15)]),
    0x1DC11: ([(2, 15, 3), (2, 9, 6), (1, 10, 14)], [(5, 1, 15), (12, 1, 7)]),
    0x1DC12: ([(1, 15, 3), (8, 15, 6), (8, 15, 9), (8, 15, 13)], [(4, 1, 7), (11, 1, 15)]),
    0x1DC13: ([(1, 15, 3), (8, 15, 6), (8, 15, 9), (8, 15, 13)], [(11, 1, 15)]),
    0x1DC14: ([(1, 15, 3), (1, 8, 6), (1, 8, 11)], [(4, 1, 15), (11, 1, 7)]),
    0x1DC15: ([(1, 15, 4), (7, 11.5, 11)], [(4, 1, 8), (11, 1, 15)]),
    0x1DC16: ([(4, 13, 3), (4, 8.5, 6), (4, 13, 12)], [(4, 1, 7), (8, 1, 15)]),
    0x1DC17: ([(4, 8.5, 3), (4, 13, 6), (4, 13, 12)], [(4, 1, 7), (8, 1, 15)]),
    0x1DC18: ([(4, 13, 3), (4, 8.5, 6), (4, 13, 12)], [(4, 3, 7), (8, 1, 15)]),
    0x1DC19: ([(4, 8.5, 3), (4, 13, 6), (4, 13, 12)], [(4, 3, 7), (8, 1, 15)]),
}


def name(cp):
    return NAMES[cp]


def group(cp):
    if cp == 0x20C5:
        return ("Symbols", "currency")
    if cp in (0x1CED1, 0x1CED5):
        return ("Symbols", "alchemy")
    return ("Symbols", "math")
