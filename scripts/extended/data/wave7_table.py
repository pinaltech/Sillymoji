"""Pure data for wave 7 of the Extended set (shared by glyphs_more6.py, extract_fonts3.py and the worklist writer)."""
import unicodedata
N = "/usr/share/fonts/noto/"
S2, SB, NSB = N + "NotoSansSymbols2-Regular.ttf", N + "NotoSansSymbols-Black.ttf", N + "NotoSans-Black.ttf"
SM = N + "NotoSansSymbols-Medium.ttf"  # Black fills the counters of the technical and alchemical signs
GUR, LB = N + "NotoSansGurmukhi-Black.ttf", N + "NotoSansLinearB-Regular.ttf"

# (cp, font, ramp, style, size, grow)    style: bare | term (dark terminal tablet) | disc (terracotta disc)
FONTED = [
    (0x2E18, NSB, "orange", "bare", 92, 1.0), (0x2E2E, NSB, "orange", "bare", 92, 1.0), (0x203B, NSB, "red", "bare", 92, 1.0), (0x2042, NSB, "gold", "bare", 108, 1.0),
    (0x2103, NSB, "blue", "bare", 96, 1.0), (0x2109, NSB, "red", "bare", 96, 1.0), (0x2120, NSB, "teal", "bare", 96, 1.0), (0x2116, NSB, "purple", "bare", 96, 1.0),
    (0x212E, NSB, "green", "bare", 92, 1.0),
    # lettered control pictures share the size of wave 13
    (0x2400, S2, "lime", "term", 88, 1.2), (0x2407, S2, "lime", "term", 88, 1.2), (0x2408, S2, "lime", "term", 88, 1.2), (0x241B, S2, "lime", "term", 88, 1.2),
    (0x2421, S2, "lime", "term", 88, 1.2), (0x2423, S2, "lime", "term", 70, 0.8), (0x2424, S2, "lime", "term", 88, 1.2),
    (0x232B, S2, "blue", "bare", 100, 1.4), (0x2326, S2, "blue", "bare", 100, 1.4), (0x2327, S2, "blue", "bare", 100, 1.4), (0x23CE, S2, "blue", "bare", 100, 1.4),
    (0x2397, SM, "blue", "bare", 100, 1.4), (0x2398, SM, "blue", "bare", 100, 1.4), (0x2316, S2, "red", "bare", 100, 3.4), (0x2315, SM, "blue", "bare", 100, 1.4),
    (0x237E, S2, "gold", "bare", 100, 1.4), (0x23DB, SM, "orange", "bare", 100, 1.4), (0x2300, SM, "blue", "bare", 100, 1.4),
    (0x2627, SB, "purple", "bare", 100, 1.0), (0x262B, SB, "green", "bare", 100, 1.0), (0x262C, GUR, "orange", "bare", 100, 1.0),
    (0x2607, S2, "gold", "bare", 100, 5.0), (0x2608, S2, "blue", "bare", 100, 4.5),
    (0x260A, SB, "purple", "bare", 96, 1.2), (0x260B, SB, "purple", "bare", 96, 1.2), (0x260C, SB, "orange", "bare", 96, 1.2), (0x260D, SB, "orange", "bare", 96, 1.2),
    (0x26A6, SB, "blue", "bare", 100, 1.2), (0x26A8, SB, "blue", "bare", 100, 1.2), (0x26A9, SB, "blue", "bare", 100, 1.2),
    (0x1F765, SM, "orange", "bare", 100, 1.2), (0x1F76A, SM, "teal", "bare", 100, 1.2), (0x1F76D, SM, "blue", "bare", 100, 1.2), (0x1F76C, SM, "blue", "bare", 100, 1.2),
    (0x1F76E, SM, "gold", "bare", 100, 1.2), (0x1F76F, SM, "blue", "bare", 100, 1.2), (0x1F770, SM, "purple", "bare", 100, 1.2), (0x1F771, SM, "alloy", "bare", 100, 1.2),
    (0x1F751, SM, "teal", "bare", 100, 1.2), (0x1F754, SM, "pink", "bare", 100, 1.2), (0x1F746, SM, "yellow", "bare", 100, 1.2), (0x1F74A, SM, "honey", "bare", 100, 1.2),
    (0x1F757, SM, "purple", "bare", 100, 1.2), (0x1F759, SM, "brick", "bare", 100, 1.2), (0x1F755, SM, "yellow", "bare", 100, 1.2), (0x1F756, SM, "brown", "bare", 100, 1.2),
]
for _c in (0x10080, 0x10081, 0x10082, 0x10085, 0x10087, 0x10089, 0x1008B, 0x1008D, 0x1008E, 0x10090, 0x10096, 0x1009A, 0x1009B, 0x1009D, 0x100CC, 0x100CF, 0x100D8, 0x100DE, 0x100E0, 0x100E6):
    FONTED.append((_c, LB, "plum", "disc", 78, 2.0))

SUB = {}
for _i, _r in enumerate(FONTED):
    c = _r[0]
    SUB[c] = ("editorial" if c < 0x2200 else "control" if 0x2400 <= c < 0x2430 else "keycap" if 0x2300 <= c < 0x2400 else "religion-weather-astrology" if c < 0x2700
              else "alchemy" if 0x1F700 <= c < 0x1F800 else "linearb")

NEG_LETTERS = [c for c in range(0x1F172, 0x1F17E)] + [c for c in range(0x1F180, 0x1F18A)]

# circled / squared / tortoise CJK badges: (cp, ramp, kind)
CJK = [(0x328A, "blue", "circle"), (0x328B, "red", "circle"), (0x328C, "blue", "circle"), (0x328D, "green", "circle"), (0x328E, "gold", "circle"), (0x328F, "brown", "circle"), (0x3290, "orange", "circle"),
       (0x3295, "red", "circle"), (0x3296, "gold", "circle"), (0x329A, "blue", "circle"), (0x329B, "pink", "circle"), (0x329D, "orange", "circle"), (0x329E, "red", "circle"),
       (0x329F, "orange", "circle"), (0x32A1, "teal", "circle"), (0x32A3, "green", "circle"), (0x32A9, "red", "circle"), (0x32AB, "purple", "circle"), (0x32B0, "navy", "circle"),
       (0x1F211, "blue", "square"), (0x1F213, "purple", "square"), (0x1F214, "teal", "square"), (0x1F219, "red", "square"), (0x1F21F, "orange", "square"),
       (0x1F221, "navy", "square"), (0x1F222, "red", "square"), (0x1F224, "pink", "square"), (0x1F225, "green", "square")]
CJK += [(c, "honey", "shell") for c in range(0x1F240, 0x1F249)]


def cjk_char(cp):
    s = unicodedata.normalize("NFKD", chr(cp)).strip("〔〕")
    return s


GEO = {"populus": "2222", "tristitia": "2221", "albus": "2212", "fortuna major": "2211", "rubeus": "2122", "acquisitio": "2121", "conjunctio": "2112",
       "caput draconis": "2111", "laetitia": "1222", "carcer": "1221", "amissio": "1212", "puella": "1211", "fortuna minor": "1122", "puer": "1121",
       "cauda draconis": "1112", "via": "1111"}
ASTER = ["hebe", "iris", "flora", "metis", "parthenope", "victoria", "egeria", "irene", "eunomia", "psyche", "thetis", "melpomene", "fortuna", "proserpina", "bellona", "amphitrite", "leukothea"]
CIRCLED_NUM = [0x24EA] + list(range(0x2460, 0x246A))
NEG_NUM = [0x24FF] + list(range(0x2776, 0x2780))


def name_of(cp):
    try:
        return unicodedata.name(chr(cp)).lower()
    except ValueError:
        if 0x1CEE0 <= cp <= 0x1CEEF:
            return "geomantic figure " + list(GEO)[cp - 0x1CEE0]
        if 0x1CEC0 <= cp <= 0x1CED0:
            return "historical asteroid symbol " + ASTER[cp - 0x1CEC0]
        raise


def all_stems():
    out = [(c, "negsquared") for c in NEG_LETTERS] + [(c, "cjk") for c, *_ in CJK]
    out += [(c, "arcade") for c in (0x1CC65, 0x1CC66, 0x1CC67, 0x1CC68, 0x1CC69, 0x1CC6A)]
    out += [(0x1CEE0 + i, "geomantic") for i in range(16)] + [(0x1CEC0 + i, "asteroid") for i in range(17)]
    out += [(r[0], SUB[r[0]]) for r in FONTED]
    out += [(0x1D2E0 + i, "mayan") for i in range(20)] + [(c, "number") for c in CIRCLED_NUM + NEG_NUM]
    return out
