"""Pure data for wave 13 of the Extended set (shared by waves/wave13_tiles_phaistos.py, extract.py --target fonts8 and the worklist):
regional indicator letters, the remaining squared CJK ideographs, Phaistos Disc signs, Control Pictures, OCR and CJK leftovers."""
import unicodedata

N = "/usr/share/fonts/noto/"
S2 = N + "NotoSansSymbols2-Regular.ttf"
CJK = "/usr/share/fonts/noto-cjk/NotoSansCJK-Black.ttc"

RIS = list(range(0x1F1E6, 0x1F200))

# squared CJK ideographs without RGI emoji (the RGI ones live in src/regular/09-symbols); ramps follow the regular tiles:
# blue for kana, red for warnings/limits, green for go/positive, orange for everything else
SQ_CJK = {0x1F200: "blue", 0x1F210: "orange", 0x1F212: "orange", 0x1F215: "orange", 0x1F216: "green", 0x1F217: "blue", 0x1F218: "orange",
          0x1F21B: "orange", 0x1F21C: "blue", 0x1F21D: "blue", 0x1F21E: "green", 0x1F220: "green", 0x1F223: "orange", 0x1F226: "purple",
          0x1F227: "orange", 0x1F228: "red", 0x1F229: "orange", 0x1F22A: "orange", 0x1F22B: "purple", 0x1F22C: "blue", 0x1F22D: "orange",
          0x1F22E: "blue", 0x1F230: "green", 0x1F231: "red", 0x1F23B: "orange"}

PHAISTOS = [c for c in range(0x101D0, 0x101FE) if c not in (0x101D6, 0x101DA, 0x101DB, 0x101E1, 0x101E8, 0x101EC, 0x101EE, 0x101EF, 0x101F1, 0x101F8)]
CONTROL = [c for c in range(0x2400, 0x2427) if c not in (0x2400, 0x2407, 0x2408, 0x241B, 0x2421, 0x2423, 0x2424)]
OCR = [0x2444, 0x2446, 0x2448]
NSB = N + "NotoSans-Black.ttf"
CONTROL_DRAWN = [0x2427, 0x2428, 0x2429]  # Unicode 16.0, no font yet
_LL_HAVE = (0x2103, 0x2109, 0x2116, 0x2117, 0x211E, 0x2120, 0x2122, 0x2126, 0x212A, 0x212B, 0x212E, 0x2139)
LETTERLIKE = [c for c in range(0x2100, 0x2150) if unicodedata.category(chr(c)) != "Cn" and c not in _LL_HAVE]
TABLET = {0x2121: "navy", 0x213B: "navy", 0x2100: "blue", 0x2101: "blue", 0x2105: "blue", 0x2106: "blue", 0x214D: "teal"}


def letterlike_ramp(cp):
    n = name(cp)
    for words, r in ((("double-struck",), "teal"), (("script",), "purple"), (("black-letter",), "red"), (("turned", "reversed", "rotated", "inverted"), "orange"),
                     (("alef", "bet", "gimel", "dalet"), "gold"), (("response", "versicle", "ounce", "scruple", "l b bar"), "brick")):
        if any(w in n for w in words):
            return r
    return "blue"


CJK_MARKS = {0x3013: "blue", 0x3036: "red", 0x3037: "teal", 0x303E: "purple", 0x303F: "teal"}


def name(cp):
    return unicodedata.name(chr(cp)).lower()


def badge_text(cp):
    return unicodedata.normalize("NFKC", chr(cp))


def group(cp):
    if cp in RIS:
        return ("Flags", "regional-indicator")
    if cp in SQ_CJK:
        return ("Symbols", "cjk")
    if cp in PHAISTOS:
        return ("Symbols", "phaistos")
    if cp in CONTROL or cp in CONTROL_DRAWN:
        return ("Symbols", "control")
    if cp in LETTERLIKE:
        return ("Symbols", "letterlike")
    if cp in OCR:
        return ("Symbols", "ocr")
    return ("Symbols", "eastasian")


def stems():
    return RIS + list(SQ_CJK) + PHAISTOS + CONTROL + OCR + list(CJK_MARKS) + CONTROL_DRAWN + LETTERLIKE


def font_items():
    out = [(c, S2) for c in PHAISTOS + CONTROL + OCR] + [(c, CJK) for c in CJK_MARKS] + [(c, NSB) for c in LETTERLIKE]
    chars = sorted({ch for c in SQ_CJK for ch in badge_text(c)})
    return out + [(ord(ch), CJK) for ch in chars]
