"""Pure data for wave 11 of the Extended set (shared by waves/wave11_legacy_drawn.py, extract.py --target fonts7 and the worklist).

Finishes the blocks of wave 10: Legacy Computing Supplement glyphs that Noto lacks (Adwaita Mono outlines, SIL OFL 1.1, or drawn),
the Musical Symbols combining marks and beam/tie/slur/phrase controls, and the Unicode 17.0/18.0 additions to the wave-10 blocks.
Python's unicodedata stops at 16.0, so names for the newer characters are copied from UCD 18.0 UnicodeData.txt."""
import unicodedata

ADW_FONT = "/usr/share/fonts/Adwaita/AdwaitaMono-Regular.ttf"
MUSIC_FONT = "/usr/share/fonts/noto/NotoMusic-Regular.ttf"
MATH_FONT = "/usr/share/fonts/noto/NotoSansMath-Regular.ttf"
CJK_FONT = "/usr/share/fonts/noto-cjk/NotoSansCJK-Black.ttc"
ADW_CELL = (0, -965, 600, 285)  # Adwaita Mono full-block cell, y-down font units
# Pieces of a larger picture whose ink stops short of the cell edge
ADW_KEEP = (0x1CE03, 0x1CE04, 0x1CE0E, 0x1CE49, 0x1CE4A, 0x1CE4B, 0x1CE4D, 0x1CE4E, 0x1CE4F, 0x1FBCC)
# Whole pictographs that touch the cell edge (the cell would double their width); value = drawn (w, h) per the chart, None = as in the font
ADW_WHOLE = {0x1CC81: None, 0x1CC83: None, 0x1CDFB: (80, 61), 0x1CDFC: (80, 61)}

_ADW = """
    1fbcc 1fbd0 1fbd1 1fbd2 1fbd3 1fbd4 1fbd5 1fbd6 1fbd7 1fbd8 1fbd9 1fbda
    1fbdb 1fbdc 1fbdd 1fbde 1fbdf 1fbe0 1fbe1 1fbe2 1fbe3 1fbe4 1fbe5 1fbe6
    1fbe7 1fbe8 1fbe9 1fbea 1fbeb 1fbec 1fbed 1fbee 1fbef 1cc05 1cc06 1cc07
    1cc09 1cc0a 1cc0b 1cc0c 1cc0d 1cc0e 1cc0f 1cc12 1cc13 1cc14 1cc17 1cc18
    1cc19 1cc1a 1cc1b 1cc1c 1cc1d 1cc1e 1cc1f 1cc20 1cc30 1cc31 1cc32 1cc33
    1cc34 1cc35 1cc36 1cc37 1cc38 1cc39 1cc3a 1cc3b 1cc3c 1cc3d 1cc3e 1cc3f
    1cc40 1cc41 1cc42 1cc43 1cc44 1cc45 1cc5a 1cc5b 1cc5c 1cc5d 1cc5e 1cc5f
    1cc78 1cc79 1cc7a 1cc7b 1cc7c 1cc7d 1cc7e 1cc7f 1cc80 1cc81 1cc82 1cc83
    1cc84 1cc85 1cc86 1cc87 1cc88 1cc89 1cc8a 1cc8b 1cc8c 1cc8d 1cc8e 1cc8f
    1cc90 1cc91 1cc97 1cc98 1cc99 1cc9a 1cc9b 1cc9c 1cc9d 1cca6 1cca7 1cca8
    1cca9 1ccaa 1ccab 1ccac 1ccad 1ccae 1ccaf 1ccb0 1ccb1 1ccb2 1ccb3 1ccb4
    1ccb5 1ccb6 1ccb7 1ccb8 1ccb9 1ccd2 1ccd3 1ccd4 1ccd5 1cdf0 1cdf1 1cdf2
    1cdf3 1cdf4 1cdf5 1cdf6 1cdf7 1cdfb 1cdfc 1ce00 1ce01 1ce02 1ce03 1ce04
    1ce05 1ce06 1ce07 1ce08 1ce09 1ce0a 1ce0b 1ce0c 1ce0d 1ce0e 1ce0f 1ce10
    1ce11 1ce12 1ce13 1ce14 1ce15 1ce16 1ce17 1ce18 1ce19 1ce1a 1ce1b 1ce1c
    1ce1d 1ce1e 1ce1f 1ce20 1ce21 1ce22 1ce23 1ce24 1ce25 1ce26 1ce27 1ce28
    1ce29 1ce2a 1ce2b 1ce2c 1ce2d 1ce2e 1ce2f 1ce30 1ce31 1ce32 1ce33 1ce34
    1ce35 1ce36 1ce37 1ce38 1ce39 1ce3a 1ce3b 1ce3c 1ce3d 1ce3e 1ce3f 1ce40
    1ce41 1ce42 1ce43 1ce44 1ce45 1ce46 1ce47 1ce48 1ce49 1ce4a 1ce4b 1ce4c
    1ce4d 1ce4e 1ce4f 1ce50 1ceb0 1ceb1 1ceb3
"""
ADW = [int(c, 16) for c in _ADW.split()]

# combining marks and invisible controls; the controls (1D173-1D17A) have no outline and are drawn
_MARKS = """
    1d165 1d166 1d167 1d168 1d169 1d16d 1d16e 1d16f 1d170 1d171 1d172 1d173
    1d174 1d175 1d176 1d177 1d178 1d179 1d17a 1d17b 1d17c 1d17d 1d17e 1d17f
    1d180 1d181 1d182 1d185 1d186 1d187 1d188 1d189 1d18a 1d18b 1d1aa 1d1ab
    1d1ac 1d1ad
"""
MARKS = [int(c, 16) for c in _MARKS.split()]
CONTROLS = list(range(0x1D173, 0x1D17B))

# no font covers these: drawn in waves/wave11_legacy_drawn.py
_DRAWN = """
    332c 1fbcb 1fbcd 1cc46 1cc47 1cc48 1cc49 1cc9e 1cc9f 1cca0 1cca1 1cca2
    1cca3 1cca4 1cca5 1ccba 1ccbb 1ccbc 1ccbd 1ccbe 1ccbf 1ccc0 1ccc1 1ccc2
    1ccc3 1ccc4 1ccc5 1ccc6 1ccc7 1ccc8 1ccc9 1ccca 1cccb 1cccc 1cccd 1ccce
    1cccf 1ccd0 1ccd1 1cde6 1cde7 1cde8 1cde9 1cdea 1cdeb 1cdec 1cded 1cdee
    1cdef 1cdf8 1cdf9 1cdfa 1cdfd 1cdfe 1cdff 1ceb2
"""
DRAWN = [int(c, 16) for c in _DRAWN.split()]

NAMES = {
    0x2B96: 'equals sign with infinity above',
    0x1CCFA: 'snake symbol',
    0x1CCFB: 'flying saucer symbol',
    0x1CCFC: 'nose symbol',
    0x1CEBA: 'fragile symbol',
    0x1CEBB: 'office building symbol',
    0x1CEBC: 'tree symbol',
    0x1CEBD: 'apple symbol',
    0x1CEBE: 'cherry symbol',
    0x1CEBF: 'strawberry symbol',
    0x1D127: 'musical symbol combining stress',
    0x1D128: 'musical symbol combining unstress',
    0x1D1EB: 'musical symbol half sharp',
    0x1D1EC: 'musical symbol one and a half sharp',
    0x1D1ED: 'musical symbol reversed flat',
    0x1D1EE: 'musical symbol reversed flat and flat',
    0x1D1EF: 'musical symbol half sharp up',
    0x1D1F0: 'musical symbol half sharp down',
    0x1D1F1: 'musical symbol one and a half sharp up',
    0x1D1F2: 'musical symbol one and a half sharp down',
    0x1D1F3: 'musical symbol reversed flat up',
    0x1D1F4: 'musical symbol reversed flat down',
    0x1D1F5: 'musical symbol reversed flat and flat up',
    0x1D1F6: 'musical symbol reversed flat and flat down',
    0x1D1F7: 'musical symbol digit two with stroke',
    0x1D1F8: 'musical symbol digit four with stroke',
    0x1D1F9: 'musical symbol digit five with stroke',
    0x1D1FA: 'musical symbol digit six with stroke',
    0x1D1FB: 'musical symbol digit seven with stroke',
    0x1D1FC: 'musical symbol digit nine with stroke',
    0x1D1FD: 'musical symbol digit five with low stroke',
    0x1D1FE: 'musical symbol digit seven with low stroke',
    0x1D1FF: 'musical symbol longa rest',
    0x1F1AE: 'tomobiki symbol',
    0x1F777: 'vesta form two',
    0x1F778: 'astraea form two',
    0x1F779: 'hygiea form two',
    0x1F77A: 'parthenope form two',
    0x1F7DA: 'black circle with white vertical bar',
    0x1F7DB: 'bullet in double circle',
    0x1F7F1: 'circle with double vertical and horizontal line',
    0x1F7F2: 'double circle with double horizontal line',
    0x1F7F3: 'circled bottom right oblique half black circle',
    0x1F7F4: 'left half white circle',
    0x1F7F5: 'right half white circle',
    0x1F7F6: 'transparent cube',
    0x1F7F7: 'white cube',
    0x1F7F8: 'horizontal double white small square',
    0x1F7F9: 'vertical double white small square',
    0x1F7FA: 'white square with bottom half bisected',
    0x1F7FB: 'white square with top half bisected',
    0x1F7FC: 'white square with horizontal and vertical bisecting lines',
    0x1F7FD: 'lower left flattened right triangle',
    0x1F7FE: 'lower right flattened right triangle',
    0x1F7FF: 'rhombus',
}
NEW = sorted(NAMES)

EXTRA_CHARS = {"パ": CJK_FONT, "ー": CJK_FONT, "ツ": CJK_FONT, "友": CJK_FONT, "引": CJK_FONT, "∞": MATH_FONT}


def name(cp):
    return NAMES.get(cp) or unicodedata.name(chr(cp)).lower()


def group(cp):
    return ("Objects", "music") if 0x1D100 <= cp <= 0x1D1FF else ("Symbols", "legacy" if 0x1CC00 <= cp <= 0x1CEBF or 0x1FB00 <= cp <= 0x1FBFF
                                                                   else "geometric" if 0x1F780 <= cp <= 0x1F7FF else "astronomy" if 0x1F700 <= cp <= 0x1F77F
                                                                   else "cjk-unit" if cp >= 0x3300 and cp < 0x3400 else "badge" if 0x1F100 <= cp <= 0x1F1FF else "math")


def font_items():
    return [(c, ADW_FONT) for c in ADW] + [(c, MUSIC_FONT) for c in MARKS if c not in CONTROLS] + [(ord(ch), p) for ch, p in EXTRA_CHARS.items()]


def stems():
    return ADW + MARKS + DRAWN + NEW
