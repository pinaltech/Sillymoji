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
add([0x21BA, 0x21BB, 0x21B6, 0x21B7, 0x21AF, 0x21F1, 0x21F2, 0x21DE, 0x21DF, 0x219C, 0x219D], MATH, "blue", "bare", 100, 2.0, "arrow")
add(0x21B5, MATH, "blue", "bare", 100, 1.6, "arrow")  # like 21b0-21b4 in wave 10
for c, r in ((0x221E, "purple"), (0x2205, "red"), (0x2211, "blue"), (0x220F, "blue"), (0x222B, "teal"), (0x221A, "green"), (0x2206, "orange"), (0x2207, "orange"),
             (0x2260, "red"), (0x2248, "teal"), (0x2234, "blue"), (0x2235, "blue"), (0x220E, "blue"), (0x2295, "green"), (0x2296, "red"), (0x2297, "red"), (0x2298, "orange"),
             (0x2299, "gold"), (0x22C8, "purple")):
    add(c, MATH, r, "bare", 92, 3.0, "math")
for c, r in ((0x2126, "orange"), (0x212B, "blue"), (0x212A, "red")):
    add(c, NSB, r, "bare", 92, 1.0, "math")
add([0x1F77B, 0x1F77C, 0x1F77D, 0x1F77E, 0x1F77F], S2, ["purple", "orange", "blue", "teal", "red"], "bare", 100, 1.4, "dwarf-planet")
add([0x1F774, 0x1F775, 0x1F776], S2, ["gold", "purple", "orange"], "bare", 100, 1.4, "sky-event")
add([0x1F7C2, 0x1F7C6], S2, "gold", "bare", 100, 1.4, "geometric")
add([0x1F7D5, 0x1F7D6, 0x1F7D7, 0x1F7D8], S2, ["blue", "blue", "teal", "teal"], "bare", 100, 1.4, "geometric")
add(list(range(0x1D372, 0x1D379)), S2, "navy", "tab", 74, 2.0, "tally")
for c in range(0x1D2C0, 0x1D2D4):  # single strokes are scaled up most, so they get less extra weight
    add(c, S2, "navy", "tab", 78, 1.4 if c in (0x1D2C0, 0x1D2C5, 0x1D2CA, 0x1D2CF) else 3.2, "kaktovik")
for c in (0x337E, 0x337D, 0x337C, 0x337B, 0x32FF):
    add(c, CJK, "brown", "tile", 78, 0, "era-seal")
add(0x337F, CJK, "gold", "tile", 78, 0, "business")
for c, r in ((0x33C2, "navy"), (0x33D8, "navy"), (0x32CF, "teal")):
    add(c, CJK, r, "tile", 84, 1.2, "business")
add([0x339D, 0x339E, 0x33A1, 0x338F, 0x3390, 0x3392, 0x3393, 0x3371, 0x3376], CJK, "navy", "tile", 84, 1.2, "unit")  # like the other units in wave 10
add(list(range(0x32C0, 0x32CC)), CJK, "red", "tile", 78, 0.5, "telegraph-month")
add(list(range(0x33E0, 0x33FF)), CJK, "orange", "tile", 78, 0.5, "telegraph-day")
add([0x2440, 0x2441, 0x2442, 0x2443, 0x2445, 0x2447, 0x2449, 0x244A], S2, "navy", "tab", 74, 2.0, "ocr")
for c, s, g in ((0x10196, 92, 1.5), (0x10198, 90.5, 3.0), (0x1019A, 92, 1.5), (0x1019C, 92, 1.5), (0x101A0, 90.5, 3.0)):
    add(c, S2, "brown", "bare", s, g, "roman")
RUNES = [0x16A0, 0x16A2, 0x16A6, 0x16A8, 0x16B1, 0x16B2, 0x16B7, 0x16B9, 0x16BA, 0x16BE, 0x16C1, 0x16C3, 0x16C7, 0x16C8, 0x16C9, 0x16CA, 0x16CF, 0x16D2, 0x16D6, 0x16D7, 0x16DA, 0x16DC, 0x16DE, 0x16DF]
RUNE_SIZE = 78
# (size, centre y): small letters, punctuation and short-twig staves would otherwise be blown up to the height and weight of a full letter
RUNE_FIT = {0x16B2: (62, 64), 0x16C3: (68, 64), 0x16CC: (40, 45), 0x16CD: (47, 49), 0x16CE: (60, 64), 0x16DC: (50, 64), 0x16E7: (40, 83), 0x16EB: (28, 64),
            0x16EC: (61, 64), 0x16ED: (47, 64)}
add(RUNES, RUNIC, "yellow", "rune", RUNE_SIZE, 2.0, "rune")
add([0x131A3, 0x131B8, 0x131F3, 0x132FE, 0x13305, 0x13197, 0x1315E, 0x130E2, 0x130FB, 0x1318C, 0x130EF, 0x130EC, 0x131A4, 0x13184], EGY, "gold", "egy", 76, 1.2, "hieroglyph")
ANA_PICKS = [(0x14400 + o, n) for o, n in ((0xDA, "winged sun disk"), (0x74, "stag"), (0x8C, "hare"), (0x9D, "eagle"), (0xE3, "lightning"), (0x143, "chariot"), (0x13A, "sword"), (0x10F, "house"))]
add([c for c, _ in ANA_PICKS], ANA, "plum", "disc", 66, 2.0, "anatolian")
add([c for c in range(0x1D800, 0x1DAB0)], SIGN, "plum", "tab", 82, 0.6, "signwriting")

# (box size, grow) per SignWriting sign: strokes of about 6px with double lines still open, one scale per small-to-large
# series, and limb lengths 1-6 at one font scale. 1DA01-1DA03, 1DA4D, 1DA75 and 1DA7D land on a two-decimal scale: symlib rounds
# matrices over 0.5 to that, and any other size would push them off centre
SIGN_FIT = {
    0x1D802: (86, 2.8), 0x1D803: (86, 2.8), 0x1D804: (86, 2.8), 0x1D805: (86, 2.8), 0x1D856: (82, 2.2), 0x1D867: (82, 1.9), 0x1D86A: (82, 1.6),
    0x1D86C: (82, 1.7), 0x1D86E: (82, 2.2), 0x1D86F: (82, 2.1), 0x1D870: (82, 1.6), 0x1D872: (82, 1.6), 0x1D877: (82, 1.6), 0x1D878: (82, 2.5),
    0x1D879: (82, 1.6), 0x1D87A: (82, 1.6), 0x1D87B: (82, 2.7), 0x1D87C: (82, 1.9), 0x1D87D: (82, 2.1), 0x1D87E: (82, 2.1), 0x1D87F: (86, 2.8),
    0x1D880: (82, 2.8), 0x1D881: (86, 2.8), 0x1D882: (82, 2.1), 0x1D883: (82, 2.1), 0x1D884: (82, 2.1), 0x1D885: (82, 2.1), 0x1D888: (86, 2.8),
    0x1D889: (86, 2.8), 0x1D88A: (86, 2.8), 0x1D88F: (96, 1.8), 0x1D895: (82, 1.9), 0x1D896: (82, 2.1), 0x1D89B: (82, 2.8), 0x1D89D: (86, 2.8),
    0x1D8A2: (86, 2.8), 0x1D8A3: (86, 2.8), 0x1D8A6: (86, 2.8), 0x1D8A7: (86, 2.8), 0x1D8A8: (86, 2.8), 0x1D8AC: (82, 1.2), 0x1D8AD: (82, 1.6),
    0x1D8B2: (86, 2.8), 0x1D8B3: (86, 2.8), 0x1D8BD: (86, 2.8), 0x1D8BE: (86, 2.8), 0x1D8BF: (86, 2.8), 0x1D8C0: (86, 2.8), 0x1D8C1: (86, 2.8),
    0x1D8C2: (86, 2.8), 0x1D8C3: (86, 2.8), 0x1D8C5: (86, 2.8), 0x1D8D0: (86, 2.8), 0x1D8D1: (86, 2.8), 0x1D8D2: (86, 2.8), 0x1D8D3: (86, 2.8),
    0x1D8D4: (86, 2.8), 0x1D8D6: (96, 2.5), 0x1D8D7: (96, 2.5), 0x1D8D8: (96, 2.2), 0x1D8D9: (96, 2.2), 0x1D8DA: (96, 2.2), 0x1D8DB: (96, 2.2),
    0x1D8DD: (86, 2.8), 0x1D8E9: (82, 2.4), 0x1D917: (61, 0.6), 0x1D919: (63, 0.6), 0x1D91A: (82, 2.0), 0x1D91C: (61, 0.6), 0x1D91E: (63, 1.2),
    0x1D91F: (82, 2.0), 0x1D920: (94, 2.8), 0x1D922: (64, 0.6), 0x1D923: (86, 1.8), 0x1D924: (86, 1.8), 0x1D926: (63, 0.6), 0x1D92A: (56, 0.6),
    0x1D92B: (71, 0.8), 0x1D92C: (77, 1.4), 0x1D92D: (82, 1.6), 0x1D938: (56, 0.9), 0x1D939: (69, 1.2), 0x1D93A: (82, 1.4), 0x1D93B: (56, 0.6),
    0x1D93C: (69, 0.6), 0x1D93E: (92, 2.2), 0x1D93F: (59, 1.3), 0x1D940: (73, 1.3), 0x1D941: (82, 1.3), 0x1D942: (59, 0.6), 0x1D943: (70, 0.6),
    0x1D945: (60, 1.2), 0x1D946: (76, 1.2), 0x1D947: (82, 1.2), 0x1D948: (56, 0.6), 0x1D949: (79, 0.6), 0x1D94A: (96, 0.7), 0x1D94B: (84, 2.3),
    0x1D94C: (96, 1.3), 0x1D94D: (96, 1.3), 0x1D94E: (82, 2.3), 0x1D94F: (94, 2.2), 0x1D950: (94, 2.8), 0x1D951: (94, 2.8), 0x1D955: (56, 0.6),
    0x1D956: (66, 1.1), 0x1D957: (75, 1.5), 0x1D958: (82, 1.6), 0x1D959: (56, 0.6), 0x1D95A: (66, 1.1), 0x1D95B: (75, 1.5), 0x1D95C: (82, 1.6),
    0x1D95D: (56, 0.6), 0x1D95E: (65, 1.2), 0x1D95F: (75, 1.5), 0x1D960: (82, 1.6), 0x1D961: (56, 0.6), 0x1D962: (66, 1.1), 0x1D963: (75, 1.5),
    0x1D964: (82, 1.6), 0x1D965: (56, 0.6), 0x1D966: (71, 0.8), 0x1D967: (77, 1.4), 0x1D968: (82, 1.6), 0x1D974: (57, 0.6), 0x1D975: (70, 0.6),
    0x1D978: (56, 0.6), 0x1D979: (69, 0.6), 0x1D97B: (60, 1.2), 0x1D97C: (76, 1.2), 0x1D97D: (82, 1.2), 0x1D97E: (60, 1.2), 0x1D97F: (71, 1.2),
    0x1D980: (82, 1.2), 0x1D981: (82, 2.3), 0x1D982: (94, 2.2), 0x1D983: (94, 2.8), 0x1D984: (84, 2.3), 0x1D985: (96, 1.3), 0x1D986: (96, 1.3),
    0x1D987: (94, 2.8), 0x1D988: (56, 0.9), 0x1D989: (68, 1.2), 0x1D98A: (76, 1.4), 0x1D98B: (96, 1.7), 0x1D98C: (56, 1.9), 0x1D98D: (75, 1.7),
    0x1D98E: (86, 1.7), 0x1D98F: (96, 1.9), 0x1D990: (60, 1.4), 0x1D991: (82, 1.6), 0x1D992: (73, 1.4), 0x1D993: (87, 1.9), 0x1D994: (96, 2.0),
    0x1D995: (73, 1.2), 0x1D996: (81, 2.6), 0x1D997: (96, 2.0), 0x1D998: (96, 0.7), 0x1D999: (70, 1.4), 0x1D99A: (88, 1.8), 0x1D99B: (96, 1.9),
    0x1D99C: (78, 0.6), 0x1D99D: (96, 0.6), 0x1D99E: (96, 0.6), 0x1D9A0: (59, 2.8), 0x1D9A1: (82, 1.3), 0x1D9A2: (82, 2.6), 0x1D9A3: (82, 2.6),
    0x1D9A4: (82, 2.6), 0x1D9A5: (82, 2.6), 0x1D9A8: (96, 0.6), 0x1D9AA: (82, 2.2), 0x1D9AB: (96, 1.2), 0x1D9AC: (96, 1.2), 0x1D9AF: (94, 2.1),
    0x1D9B0: (82, 2.1), 0x1D9B1: (82, 2.2), 0x1D9B2: (96, 1.2), 0x1D9B3: (96, 1.2), 0x1D9B4: (78, 0.6), 0x1D9B5: (96, 0.6), 0x1D9B6: (96, 0.6),
    0x1D9B7: (72, 1.2), 0x1D9B9: (69, 0.6), 0x1D9BB: (75, 1.2), 0x1D9BC: (82, 1.2), 0x1D9BD: (69, 0.7), 0x1D9BF: (74, 1.2), 0x1D9C0: (82, 1.2),
    0x1D9C1: (67, 1.0), 0x1D9C4: (96, 2.8), 0x1D9C5: (96, 1.4), 0x1D9C6: (72, 0.6), 0x1D9C8: (71, 0.6), 0x1D9CA: (72, 1.2), 0x1D9CB: (82, 1.2),
    0x1D9CC: (69, 0.7), 0x1D9CE: (74, 1.2), 0x1D9CF: (82, 1.2), 0x1D9D0: (59, 1.1), 0x1D9D3: (82, 2.1), 0x1D9D4: (96, 1.0), 0x1D9D5: (56, 1.1),
    0x1D9D6: (64, 1.5), 0x1D9D7: (74, 1.9), 0x1D9D8: (82, 2.1), 0x1D9DA: (82, 1.9), 0x1D9DB: (96, 2.8), 0x1D9DC: (82, 2.1), 0x1D9DD: (70, 2.3),
    0x1D9DE: (82, 2.1), 0x1D9DF: (82, 1.6), 0x1D9E0: (82, 2.7), 0x1D9E1: (82, 2.7), 0x1D9E2: (82, 2.6), 0x1D9E3: (60, 1.4), 0x1D9E4: (82, 1.6),
    0x1D9E5: (73, 0.6), 0x1D9E6: (96, 0.6), 0x1D9E7: (62, 0.6), 0x1D9E8: (71, 0.6), 0x1D9EA: (62, 0.6), 0x1D9EB: (71, 0.6), 0x1D9F5: (65, 0.6),
    0x1D9F8: (82, 1.6), 0x1DA01: (81.2, 0.6), 0x1DA02: (81.2, 0.6), 0x1DA03: (81.2, 0.6), 0x1DA04: (82, 1.7), 0x1DA05: (82, 1.5),
    0x1DA22: (96, 0.6), 0x1DA23: (96, 0.6), 0x1DA25: (96, 0.6), 0x1DA27: (96, 0.6), 0x1DA29: (96, 0.6), 0x1DA2B: (82, 1.5), 0x1DA2C: (82, 1.9),
    0x1DA30: (96, 1.2), 0x1DA35: (96, 0.6), 0x1DA36: (82, 1.9), 0x1DA4D: (81.4, 0.6), 0x1DA68: (96, 0.6), 0x1DA69: (94, 2.8), 0x1DA6C: (96, 2.8),
    0x1DA6F: (96, 0.6), 0x1DA70: (90, 2.8), 0x1DA72: (96, 0.6), 0x1DA73: (96, 0.8), 0x1DA74: (94, 0.9), 0x1DA75: (81.2, 0.6), 0x1DA77: (50, 4.0),
    0x1DA78: (64, 4.0), 0x1DA79: (80, 4.0), 0x1DA7A: (96, 4.0), 0x1DA7B: (32, 4.0), 0x1DA7C: (24, 4.0), 0x1DA7D: (81.6, 0.6), 0x1DA7F: (96, 1.4),
    0x1DA80: (96, 2.8), 0x1DA85: (82, 1.4), 0x1DA86: (84, 2.4), 0x1DA8B: (90, 1.2),
}

# font-unit offsets per contour, where the heavier weight would fuse strokes that are separate in the chart
SIGN_NUDGE = {
    0x1DA36: ((0, -42), (0, -42), (0, 0), (0, 0), (0, 42), (0, 42)),
    0x1DA70: ((50, 0), (50, 0), (0, 0)),
}

SUBS = {c: s for c, *_, s in ITEMS}
MAXSIGN = None


def name_of(cp):
    if cp == 0x1FBFA:  # Unicode 17, newer than Python's database
        return "alarm bell symbol"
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
