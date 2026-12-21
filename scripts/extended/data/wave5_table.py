"""Pure data for wave 5 of the Extended set (shared by glyphs_more4.py and the one-off extractor/worklist writers)."""
N = "/usr/share/fonts/noto/"
S2 = N + "NotoSansSymbols2-Regular.ttf"
SB = N + "NotoSansSymbols-Black.ttf"
NSB = N + "NotoSans-Black.ttf"
MUS = N + "NotoMusic-Regular.ttf"
ADW = "/usr/share/fonts/Adwaita/AdwaitaMono-Bold.ttf"
MONO = N + "NotoSansMono-Black.ttf"

# (codepoint, ramp) -> glyph on a pearl tablet                                           sub-group
PICTO = [(0x1F4FE, "red"), (0x1F398, "purple"), (0x1F6F2, "blue"), (0x1F6D3, "gold"), (0x1F6D4, "red"), (0x1F6C9, "blue"), (0x1F6CA, "pink"),
         (0x1F5E0, "green"), (0x1F322, "blue"), (0x1F323, "orange"), (0x1F394, "red"), (0x1F395, "pink"), (0x1F39C, "purple"), (0x1F39D, "purple"),
         (0x1F3F1, "teal"), (0x1F3F2, "navy"), (0x1F3F6, "gold"), (0x1F5F0, "blue"), (0x1F5F1, "orange")]
# (text, ramp, size)
BADGES = {0x1F19B: ("3D", "purple", 62), 0x1F19D: ("2K", "blue", 62), 0x1F19E: ("4K", "blue", 62), 0x1F19F: ("8K", "blue", 62), 0x1F1A3: ("60P", "teal", 70),
          0x1F1A4: ("120P", "teal", 76), 0x1F1A7: ("HDR", "orange", 76), 0x1F1AB: ("UHD", "red", 76), 0x1F1AC: ("VOD", "green", 76),
          0x1F1A0: ("5.1", "navy", 66), 0x1F1A1: ("7.1", "navy", 66), 0x1F1A8: ("HI-RES", "purple", 84), 0x1F1A9: ("LOSSLESS", "teal", 88),
          0x1F19C: ("SS", "pink", 62)}
# (codepoint, ramp, size, grow)  -> bare satin glyph
STARS = [(0x2726, "yellow", 104, 3.0), (0x2727, "yellow", 104, 0.8), (0x2BE8, "gold", 100, 2.0), (0x2BE9, "gold", 100, 2.0), (0x272A, "orange", 100, 1.0),
         (0x272F, "gold", 100, 1.5), (0x2730, "orange", 100, 0.8), (0x269D, "yellow", 100, 0.8), (0x273F, "pink", 100, 2.0), (0x2740, "rose", 100, 0.8),
         (0x2741, "purple", 100, 1.0), (0x2745, "teal", 100, 1.0), (0x2746, "blue", 100, 1.0), (0x2756, "teal", 100, 1.5), (0x1F67E, "slate", 100, 0.6)]
OFFICE = [(0x1F568, "slate"), (0x1F569, "slate"), (0x1F56A, "slate"), (0x1F57B, "red"), (0x1F57C, "red"), (0x1F57D, "red"), (0x1F57E, "teal"), (0x1F57F, "teal"),
          (0x2706, "green"), (0x2707, "slate"), (0x1F5AA, "navy"), (0x1F5AC, "blue"), (0x1F5AE, "slate"), (0x1F5AF, "slate"), (0x1F5B0, "slate"),
          (0x1F5B5, "blue"), (0x1F5B6, "slate"), (0x1F582, "blue"), (0x1F583, "blue"), (0x1F586, "blue"), (0x1F5B9, "orange"), (0x1F5BA, "orange"),
          (0x1F5BB, "orange"), (0x1F5BF, "gold"), (0x1F5C0, "gold"), (0x1F5C1, "gold"), (0x1F5D8, "green"), (0x1F5EA, "blue"), (0x1F5EB, "blue"),
          (0x1F5ED, "purple"), (0x1F5E4, "orange"), (0x1F5E5, "orange"), (0x1F5E6, "orange"), (0x1F5E7, "orange"), (0x1F66C, "red"), (0x1F66D, "red"),
          (0x1F66E, "red"), (0x1F66F, "red")]
KEYS = [(0x2302, "red"), (0x2399, "navy"), (0x239A, "navy"), (0x2B7E, "navy"), (0x2B90, "navy"), (0x2388, "navy"), (0x23DA, "slate"), (0x1CC08, "teal"),
        (0x1CC10, "teal"), (0x1CC11, "teal"), (0x1CC15, "teal"), (0x1CC16, "teal")]
TRI = [0x23F4, 0x23F5, 0x23F6, 0x23F7]
MUSIC = [(0x1D11E, "purple", 108), (0x1D122, "purple", 100), (0x1D121, "purple", 100), (0x1D110, "blue", 90), (0x1D10B, "blue", 100), (0x1D10C, "blue", 100),
         (0x1D15D, "purple", 56), (0x1D15E, "purple", 96), (0x1D15F, "purple", 96), (0x1D160, "purple", 96), (0x1D161, "purple", 96)]
COINS = [(0x20AC, "blue"), (0x20B9, "orange"), (0x20A9, "red"), (0x20BD, "navy"), (0x20BA, "red"), (0x20B1, "green"), (0x20AA, "blue"), (0x20B4, "teal"),
         (0x20A6, "green"), (0x20AB, "purple")]
TRIGRAMS = {0x2630: (1, 1, 1), 0x2631: (1, 1, 0), 0x2632: (1, 0, 1), 0x2633: (1, 0, 0), 0x2634: (0, 1, 1), 0x2635: (0, 1, 0), 0x2636: (0, 0, 1), 0x2637: (0, 0, 0)}
PHAISTOS = [0x101EC, 0x101EE, 0x101EF, 0x101F1, 0x101E8, 0x101D6, 0x101DB, 0x101DA, 0x101E1, 0x101F8]
CIRCLED_CD = 0x1F12D

FONT_FOR = {0x2302: SB, 0x2399: SB, 0x239A: SB, 0x2388: SB, 0x23DA: SB, 0x269D: SB, 0x1F67E: MONO,
            0x1CC08: ADW, 0x1CC10: ADW, 0x1CC11: ADW, 0x1CC15: ADW, 0x1CC16: ADW}
for _c, *_ in COINS:
    FONT_FOR[_c] = NSB
for _c, *_ in MUSIC:
    FONT_FOR[_c] = MUS
for _c in (ord("."), ord("-")):
    FONT_FOR[_c] = NSB


def glyph_cps():
    cps = [c for c, _ in PICTO] + [c for c, *_ in STARS] + [c for c, _ in OFFICE] + [c for c, _ in KEYS] + [c for c, *_ in MUSIC] + [c for c, _ in COINS] + PHAISTOS + [ord("."), ord("-")]
    return cps


def all_stems():
    out = [(c, "pictograph") for c, _ in PICTO] + [(c, "badge") for c in BADGES] + [(CIRCLED_CD, "badge")] + [(c, "star") for c, *_ in STARS]
    out += [(c, "office") for c, _ in OFFICE] + [(c, "keyboard") for c, _ in KEYS] + [(c, "keyboard") for c in TRI] + [(c, "music") for c, *_ in MUSIC]
    out += [(c, "currency") for c, _ in COINS] + [(c, "trigram") for c in TRIGRAMS] + [(c, "phaistos") for c in PHAISTOS]
    return out
