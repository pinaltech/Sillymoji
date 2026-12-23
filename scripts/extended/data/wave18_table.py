"""Pure data for wave 18 of the Extended set (shared by waves/wave18_currency_scripts.py, extract.py --target fonts9 and the worklist)."""
import unicodedata

N = "/usr/share/fonts/noto/"
NSB, SBK, MATH, S2 = N + "NotoSans-Black.ttf", N + "NotoSansSymbols-Black.ttf", N + "NotoSansMath-Regular.ttf", N + "NotoSansSymbols2-Regular.ttf"
RUNIC, EGY = N + "NotoSansRunic-Regular.ttf", N + "NotoSansEgyptianHieroglyphs-Regular.ttf"

# neighbours in the block never share a colour
COINS = {0x20A0: "blue", 0x20A1: "green", 0x20A2: "orange", 0x20A3: "purple", 0x20A4: "teal", 0x20A5: "red", 0x20A7: "orange", 0x20A8: "purple",
         0x20AD: "blue", 0x20AE: "red", 0x20AF: "teal", 0x20B0: "orange", 0x20B2: "red", 0x20B3: "blue", 0x20B5: "orange", 0x20B6: "purple",
         0x20B7: "teal", 0x20B8: "blue", 0x20BB: "red", 0x20BC: "teal", 0x20BE: "purple", 0x20C0: "red"}
# newer than the Noto fonts: drawn in the wave module from the Unicode 18.0 chart
COINS_DRAWN = {0x20C1: ("saudi riyal sign", "green"), 0x20C2: ("rufiyaa sign", "blue"), 0x20C3: ("uae dirham sign", "orange"), 0x20C4: ("omani rial sign", "red")}

FRACTIONS = [*range(0x2150, 0x2160), 0x2189]
ROMAN_UPPER = [*range(0x2160, 0x2170), 0x2180, 0x2181, 0x2182, 0x2183, 0x2185, 0x2186, 0x2187, 0x2188]
ROMAN_LOWER = [*range(0x2170, 0x2180), 0x2184]
TURNED = [0x218A, 0x218B]
ARROWS = list(range(0x27F0, 0x2800))
# drawn in the wave module: (left head, right head, bar at the plain end)
SINGLE = {0x27F5: (1, 0, 0), 0x27F6: (0, 1, 0), 0x27F7: (1, 1, 0), 0x27FB: (1, 0, 1), 0x27FC: (0, 1, 1)}
RUNES_DONE = {0x16A0, 0x16A2, 0x16A6, 0x16A8, 0x16B1, 0x16B2, 0x16B7, 0x16B9, 0x16BA, 0x16BE, 0x16C1, 0x16C3, 0x16C7, 0x16C8, 0x16C9, 0x16CA, 0x16CF, 0x16D2,
              0x16D6, 0x16D7, 0x16DA, 0x16DC, 0x16DE, 0x16DF}  # wave 8
RUNES = [c for c in range(0x16A0, 0x16F9) if c not in RUNES_DONE]
RODS = list(range(0x1D360, 0x1D372))
HIEROGLYPHS = {
    0x13000: "seated man", 0x13050: "seated woman", 0x13079: "eye", 0x1308B: "mouth", 0x130A7: "hand", 0x130BB: "walking legs", 0x130C0: "foot",
    0x130D3: "bull", 0x130D7: "horse", 0x130E5: "jackal", 0x130ED: "lying lion", 0x130EE: "leopard", 0x130F0: "elephant", 0x130F2: "oryx", 0x130F8: "monkey",
    0x13124: "heart and windpipe", 0x1313F: "vulture", 0x13143: "falcon", 0x13160: "ibis", 0x13166: "ostrich", 0x1316D: "duck", 0x13171: "quail chick",
    0x13191: "horned viper", 0x13193: "cobra", 0x1319B: "tilapia", 0x131A6: "fly", 0x131AD: "tree", 0x131CB: "reed", 0x131D3: "sedge", 0x131F6: "sun with rays",
    0x131FA: "crescent moon", 0x13209: "hills", 0x13216: "water", 0x13250: "house", 0x1329B: "boat", 0x133E2: "harp",
}

# signs of a few long lines carry a heavier outline, so they survive at 16px; it would close the detail of the animals
SPARSE = (0x13079, 0x1308B, 0x130A7, 0x130BB, 0x130C0, 0x13191, 0x13193, 0x131AD, 0x131CB, 0x131F6, 0x131FA, 0x13209, 0x13216, 0x13250)


def name(cp):
    if cp in COINS_DRAWN:
        return COINS_DRAWN[cp][0]
    if cp in HIEROGLYPHS:
        return f"egyptian hieroglyph {HIEROGLYPHS[cp]}"
    return unicodedata.name(chr(cp)).lower()


def font_items():
    out = []
    for cps, font in ((COINS, NSB), (FRACTIONS + [0x2183, 0x2184], NSB), ([c for c in ROMAN_UPPER + ROMAN_LOWER if c not in (0x2183, 0x2184)] + TURNED, SBK),
                      ([c for c in ARROWS if c not in SINGLE], MATH), (RUNES, RUNIC), (RODS, S2), (HIEROGLYPHS, EGY)):
        out += [(c, font) for c in cps]
    return out


def worklist():
    groups = (("currency", [*COINS, *COINS_DRAWN]), ("number-form", FRACTIONS + ROMAN_UPPER + ROMAN_LOWER + TURNED), ("arrow", ARROWS), ("rune", RUNES),
              ("counting-rod", RODS), ("hieroglyph", HIEROGLYPHS))
    return [(f"{c:x}", name(c), "Symbols", sub) for sub, cps in groups for c in cps]
