"""Pure data for wave 8 of the Extended set (shared by glyphs_more7.py, extract_fonts4.py and the worklist writer)."""
import unicodedata
N = "/usr/share/fonts/noto/"
NSB, MATH, S2 = N + "NotoSans-Black.ttf", N + "NotoSansMath-Regular.ttf", N + "NotoSansSymbols2-Regular.ttf"
RUNIC, EGY, ANA, SIGN = N + "NotoSansRunic-Regular.ttf", N + "NotoSansEgyptianHieroglyphs-Regular.ttf", N + "NotoSansAnatolianHieroglyphs-Regular.ttf", N + "NotoSansSignWriting-Regular.ttf"
CJK = "/usr/share/fonts/noto-cjk/NotoSansCJK-Black.ttc"

ITEMS = []   # (cp, font, ramp, style, size, grow, sub)


def add(cps, font, ramp, style, size, grow, sub):
    for c in (cps if isinstance(cps, (list, tuple, range)) else [cps]):
        ITEMS.append((c, font, ramp if isinstance(ramp, str) else ramp[len(ITEMS) % len(ramp)], style, size, grow, sub))


for c, r in ((0x2047, "orange"), (0x2048, "orange"), (0x2020, "red"), (0x2021, "red"), (0xA7, "purple"), (0xB6, "blue"), (0x204B, "blue"), (0x2055, "pink"), (0x2030, "teal"), (0x2031, "teal")):
    add(c, NSB, r, "bare", 92, 1.0, "punctuation")
for c, r in ((0x21BA, "green"), (0x21BB, "green"), (0x21B6, "blue"), (0x21B7, "blue"), (0x21B5, "navy"), (0x21AF, "orange"), (0x21F1, "navy"), (0x21F2, "navy"),
             (0x21DE, "navy"), (0x21DF, "navy"), (0x219C, "teal"), (0x219D, "teal")):
    add(c, MATH, r, "tab", 76, 3.0, "arrow")
for c, r in ((0x221E, "purple"), (0x2205, "red"), (0x2211, "blue"), (0x220F, "blue"), (0x222B, "teal"), (0x221A, "green"), (0x2206, "orange"), (0x2207, "orange"),
             (0x2260, "red"), (0x2248, "teal"), (0x2234, "navy"), (0x2235, "navy"), (0x220E, "plum"), (0x2295, "green"), (0x2296, "red"), (0x2297, "red"), (0x2298, "orange"),
             (0x2299, "gold"), (0x22C8, "purple")):
    add(c, MATH, r, "bare", 92, 3.0, "math")
for c, r in ((0x2126, "orange"), (0x212B, "blue"), (0x212A, "red")):
    add(c, NSB, r, "bare", 92, 1.0, "math")
add([0x1F77B, 0x1F77C, 0x1F77D, 0x1F77E, 0x1F77F], S2, ["purple", "orange", "blue", "teal", "red"], "bare", 100, 1.4, "dwarf-planet")
add([0x1F774, 0x1F775, 0x1F776], S2, ["gold", "navy", "orange"], "bare", 100, 1.4, "sky-event")
add([0x1F7C2, 0x1F7C6], S2, "gold", "bare", 100, 1.4, "geometric")
add([0x1F7D5, 0x1F7D6, 0x1F7D7, 0x1F7D8], S2, ["blue", "blue", "teal", "teal"], "bare", 100, 1.4, "geometric")
add(list(range(0x1D372, 0x1D379)), S2, "navy", "tab", 74, 2.0, "tally")
add(list(range(0x1D2C0, 0x1D2D4)), S2, "teal", "tab", 74, 2.0, "kaktovik")
for c in (0x337E, 0x337D, 0x337C, 0x337B, 0x32FF):
    add(c, CJK, "brown", "tile", 78, 0.5, "era-seal")
for c, r in ((0x33C2, "blue"), (0x33D8, "navy"), (0x337F, "gold"), (0x32CF, "teal")):
    add(c, CJK, r, "tile", 78, 0.5, "business")
add([0x339D, 0x339E, 0x33A1, 0x338F, 0x3390, 0x3392, 0x3393, 0x3371, 0x3376], CJK, "purple", "tile", 78, 0.5, "unit")
add(list(range(0x32C0, 0x32CC)), CJK, "red", "tile", 78, 0.5, "telegraph-month")
add(list(range(0x33E0, 0x33FF)), CJK, "orange", "tile", 78, 0.5, "telegraph-day")
add([0x2440, 0x2441, 0x2442, 0x2443, 0x2445, 0x2447, 0x2449, 0x244A], S2, "navy", "tab", 74, 2.0, "ocr")
add([0x10196, 0x10198, 0x1019A, 0x1019C, 0x101A0], S2, "brown", "bare", 92, 1.5, "roman")
RUNES = [0x16A0, 0x16A2, 0x16A6, 0x16A8, 0x16B1, 0x16B2, 0x16B7, 0x16B9, 0x16BA, 0x16BE, 0x16C1, 0x16C3, 0x16C7, 0x16C8, 0x16C9, 0x16CA, 0x16CF, 0x16D2, 0x16D6, 0x16D7, 0x16DA, 0x16DC, 0x16DE, 0x16DF]
add(RUNES, RUNIC, "yellow", "rune", 66, 2.0, "rune")
add([0x131A3, 0x131B8, 0x131F3, 0x132FE, 0x13305, 0x13197, 0x1315E, 0x130E2, 0x130FB, 0x1318C, 0x130EF, 0x130EC, 0x131A4, 0x13184], EGY, "gold", "egy", 76, 1.2, "hieroglyph")
ANA_PICKS = [(0x14400 + o, n) for o, n in ((0xDA, "winged sun disk"), (0x74, "stag"), (0x8C, "hare"), (0x9D, "eagle"), (0xE3, "lightning"), (0x143, "chariot"), (0x13A, "sword"), (0x10F, "house"))]
add([c for c, _ in ANA_PICKS], ANA, "plum", "disc", 66, 2.0, "anatolian")
add([c for c in range(0x1D800, 0x1DAB0)], SIGN, "plum", "tab", 82, 0.6, "signwriting")

SUBS = {c: s for c, *_, s in ITEMS}
MAXSIGN = None


def name_of(cp):
    try:
        return unicodedata.name(chr(cp)).lower()
    except ValueError:
        return f"symbol u+{cp:04x}"


def all_stems(present_sign):
    """present_sign: set of SignWriting code points actually in the font"""
    out = [(c, s) for c, *_, s in ITEMS if not (0x1D800 <= c < 0x1DAB0) or c in present_sign]
    out += [(0x1FBFA, "alarm-bell")]
    out += [(c, "geometric") for c in GEOM_DRAWN]
    out += [(0x1D300 + i, "tai-xuan-jing") for i in range(87)]
    out += [(0x2800 + i, "braille") for i in range(256)]
    return out


GEOM_DRAWN = [0x25CE, 0x25C9, 0x1F78B, 0x1F796, 0x1F79C, 0x25D0, 0x25D1, 0x25D2, 0x25D3, 0x25D4, 0x25D5, 0x25CC, 0x25E7, 0x25E8, 0x25E9, 0x25EA, 0x25CA]
