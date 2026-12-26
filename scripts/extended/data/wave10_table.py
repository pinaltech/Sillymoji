"""Pure data for wave 10 of the Extended set (shared by waves/wave10_block_fill2.py, extract.py --target fonts6 and the worklist).

Every glyph is classified from its Unicode name into a style:
  bare     satin font outline                       squared  rounded square with a pearl abbreviation
  term     Legacy Computing cell art on the plum terminal tablet, placed in its true character cell
  ball     disc with pearl text (circled)    ball2    disc with an inner pearl ring (double circled)
  sq       rounded square with pearl text    sqglyph  rounded square with the pearl compatibility glyph (CJK units)
  cells    procedural block mosaics (octants, separated sextants/quadrants, sixteenths, fractional blocks)
  outlined procedural outlined Latin letters and digits"""
import re
import unicodedata

from data.wave10_inventory import FONTS, ITEMS as INVENTORY, NOFONT

FONTS = {**FONTS, "SM": FONTS["SB"].replace("-Black", "-Medium")}

LEGACY_CELL = (0, -839, 1000, 161)  # Noto Sans Symbols 2 Legacy Computing cell, y-down font units

NUM = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                                  "seventeen eighteen nineteen twenty".split())}
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50}


def name(cp):
    return unicodedata.name(chr(cp)).lower()


def _number(words):
    w = words.replace("-", " ").split()
    if len(w) == 1 and w[0] in NUM:
        return str(NUM[w[0]])
    if len(w) == 1 and w[0] in TENS:
        return str(TENS[w[0]])
    if len(w) == 2 and w[0] in TENS and w[1] in NUM:
        return str(TENS[w[0]] + NUM[w[1]])
    return None


def _jamo(c):
    # conjoining initials are narrow position forms; a lone letter in a badge wants the compatibility jamo
    if 0x1100 <= ord(c) <= 0x11FF:
        try:
            return unicodedata.lookup(unicodedata.name(c).replace("HANGUL CHOSEONG ", "HANGUL LETTER "))
        except KeyError:
            return c
    return c


def badge_text(cp):
    """Short text for circled/squared badges, or None when the glyph should stay a plain outline."""
    s = unicodedata.normalize("NFKC", chr(cp))
    s = "".join(_jamo(c) for c in s if unicodedata.category(c)[0] in "LN")
    if not s or s == chr(cp):
        n = name(cp)
        m = re.search(r"letter (\w)$", n)
        if m:
            s = m.group(1).upper() if "capital" in n or "negative" in n or "squared" in n else m.group(1)
        else:
            m = re.search(r"(?:digit|number) ([a-z -]+)$", n)
            s = _number(m.group(1)) if m else None
    if s and len(s) <= 3:
        return s
    return None


def is_cjk(ch):
    o = ord(ch)
    return 0x1100 <= o <= 0x11FF or 0x3040 <= o <= 0x30FF or 0x3130 <= o <= 0x318F or 0x4E00 <= o <= 0x9FFF or 0xAC00 <= o <= 0xD7AF


RAMP_WORDS = [
    (("sun", "star", "sparkle", "spark", "lightning", "crown"), "gold"),
    (("heart", "diamond suit", "fire", "flame", "cross mark", "ballot x", "saltire", "multiplication x", "x mark"), "red"),
    (("spade", "club", "chess", "draughts"), "purple"),
    (("note", "notes", "music", "clef", "rest", "flat sign", "sharp sign", "natural sign", "beamed"), "purple"),
    (("index", "hand", "finger"), "orange"),
    (("telephone", "phone"), "red"),
    (("scissors", "blade", "knife"), "alloy"),
    (("pencil", "nib", "pen "), "gold"),
    (("check mark", "check", "tick"), "green"),
    (("asterisk", "florette", "floret", "flower", "rosette", "propeller", "snowflake", "sparkle"), "pink"),
    (("leaf", "vine", "aster", "tree", "hedera"), "green"),
    (("ampersand", "quotation", "ornament", "bracket", "parenthesis"), "purple"),
    (("arrow", "arrows", "arrowhead", "harpoon", "pointer", "chevron"), "blue"),
    (("circle", "ellipse", "ring", "bullseye"), "orange"),
    (("square", "rectangle", "box", "block"), "teal"),
    (("triangle", "pentagon", "hexagon", "octagon"), "green"),
    (("lozenge", "rhombus", "diamond"), "purple"),
    (("cross",), "red"),
    (("gold",), "gold"), (("silver", "tin", "mercury", "quicksilver", "antimony", "lead", "platinum"), "alloy"),
    (("copper", "brass", "bronze", "cinnabar"), "orange"), (("iron", "rust", "regulus"), "brick"),
    (("sulfur", "sulphur", "arsenic"), "yellow"), (("water", "aqua", "aquafortis"), "blue"), (("salt", "alum", "borax"), "teal"),
    (("vinegar", "spirit", "wine"), "purple"),
]
CYCLE = ["teal", "purple", "orange", "blue", "green", "pink", "gold", "red"]


def ramp_for(cp, default=None):
    n = name(cp)
    if cp in (0x2758, 0x2759, 0x275A):
        return "purple"
    for words, r in RAMP_WORDS:
        if any(re.search(r"\b" + re.escape(w.strip()) + r"\b", n) for w in words):
            return r
    return default or CYCLE[cp % len(CYCLE)]


def block(cp):
    for a, b, k in ((0x2600, 0x26FF, "misc"), (0x2700, 0x27BF, "ding"), (0x1F650, 0x1F67F, "orn"), (0x2300, 0x23FF, "tech"),
                    (0x2190, 0x21FF, "arrows"), (0x2B00, 0x2BFF, "msa"), (0x25A0, 0x25FF, "geo"), (0x1F780, 0x1F7FF, "geo"),
                    (0x1F700, 0x1F77F, "alch"), (0x1D100, 0x1D1FF, "music"), (0x2460, 0x24FF, "encl"), (0x1F100, 0x1F1FF, "encl"),
                    (0x3200, 0x32FF, "cjk"), (0x3300, 0x33FF, "cjk"), (0x1FB00, 0x1FBFF, "legacy"), (0x1CC00, 0x1CEBF, "legacy")):
        if a <= cp <= b:
            return k
    raise KeyError(hex(cp))


# Noto Sans Symbols Black fills in the counters of these dense signs
ITEMS = [(cp, "SM" if k == "SB" and (block(cp) == "alch" or block(cp) == "tech" and "apl" not in name(cp)) else k) for cp, k in INVENTORY if cp not in (0x261a, 0x261b)]  # the black indexes are hands (wave 14)

SUB = {"misc": "misc-symbol", "ding": "dingbat", "orn": "ornament", "tech": "tech", "arrows": "arrow", "msa": "arrow", "geo": "geometric",
       "alch": "alchemy", "music": "music", "encl": "enclosed", "cjk": "cjk", "legacy": "legacy"}
KEYBOARD = ("key", "keyboard", "eject", "return", "enter", "command", "option", "shift", "backspace", "erase", "delete", "clear",
            "escape", "tab", "alternative", "place of interest", "print screen", "power", "insertion", "scroll", "cancellation", "page")


# squared abbreviations the font only draws as cut-outs: (text, ramp)
SQUARED = {0x1F18B: ("IC", "red"), 0x1F18C: ("PA", "red"), 0x1F18D: ("SA", "red"), 0x1F18F: ("WC", "red"), 0x1F190: ("DJ", "orange"),
           0x1F1A2: ("22.2", "navy"), 0x1F1A6: ("HC", "teal"), 0x1F1AA: ("SHV", "purple")}


# kana and hour squares whose ticks and characters weld when the Black outline is grown
OPEN_SQUARES = {
    0x3301, 0x3302, 0x3336, 0x333A,
    0x3304, 0x3307, 0x330E, 0x330F, 0x3310, 0x3311, 0x3313, 0x3315, 0x3316, 0x3318, 0x3319, 0x331A,
    0x331B, 0x331F, 0x3321, 0x3324, 0x3325, 0x3326, 0x332B, 0x332D, 0x332E, 0x3331, 0x3332, 0x3334,
    0x333B, 0x333C, 0x333E, 0x3340, 0x334A, 0x334B, 0x334C, 0x334E, 0x3354, 0x3356, 0x3358, 0x3359,
    0x335A, 0x335B, 0x335C, 0x335D, 0x335E, 0x335F, 0x3360, 0x3361, 0x3362, 0x3363, 0x3364, 0x3365,
    0x3366, 0x3367, 0x3368, 0x3369, 0x336A, 0x336B, 0x336C, 0x336D, 0x336E, 0x336F, 0x3370,
}


# one scale for a series whose members would each fit their box at another: numbers with a full stop, parenthesized 3229 and
# 323F, months and days (wave 8)
SERIES_SCALE = {0x1F100: 0.1969, 0x3229: 0.1044, 0x323F: 0.1044}
for _a, _b, _s in ((0x2488, 0x2490, 0.1969), (0x2491, 0x249B, 0.1218), (0x32C0, 0x32CB, 0.0822), (0x33E0, 0x33FE, 0.0822)):
    SERIES_SCALE.update({_cp: _s for _cp in range(_a, _b + 1)})

# characters with an opening under 4px at badge size
DENSE_KANJI = "資優終適箏演監項後遊勝協配新料解安盗投医双多印幼問夜初株販交金財敗宗休労捕学写点特男有"


def kanji_grow(text, other=0.9):
    """Spec 19.2: kanji grow by 0.9 at most, and dense ones not at all. Kana and jamo take `other`."""
    if not any(0x4E00 <= ord(c) <= 0x9FFF for c in text):
        return other
    return 0 if any(c in DENSE_KANJI for c in text) else 0.9


# circled sans-serif digits, one teal family apart from the blue 2460 and navy 2776 series
RESTYLED = {cp: ("dingnum" if cp < 0x278A else "dingneg", "teal") for cp in range(0x2780, 0x2794)}
RESTYLED.update({0x327C: ("ball", "teal"), 0x327D: ("ball", "teal")})  # Korean words, in the teal of the circled Hangul
RESTYLED.update({0x1F10B: ("dingnum", "teal"), 0x1F10C: ("dingneg", "teal")})
RESTYLED.update({cp: ("sqnum", "navy") for cp in range(0x3248, 0x3250)})
RESTYLED.update({0x1F12B: ("italic", "teal"), 0x1F12C: ("italic", "teal"), 0x1F18A: ("xsq", "red")})


def classify(cp):
    """(style, ramp, size, grow, sub, group) for one codepoint."""
    st, ramp, size, grow, sub, group = _classify(cp)
    st, ramp = RESTYLED.get(cp, (st, ramp))
    if cp in OPEN_SQUARES or 0x3200 <= cp <= 0x3243:
        grow = 0
    return (st, ramp, size, grow, sub, group)


def _classify(cp):
    n, b = name(cp), block(cp)
    if cp in SQUARED:
        return ("squared", SQUARED[cp][1], 0, 0, SUB[b], "Symbols")
    sub, group = SUB[b], ("Objects" if b == "music" else "Symbols")
    if b == "music":
        return ("bare", "purple", 100, 1.2, sub, group)
    if b == "legacy":
        return ("term", "lime", 0, 0.8, sub, group)
    if b == "tech":
        if "apl" in n:
            return ("bare", "blue", 96, 1.4, "apl", group)
        if any(re.search(r"\b" + k + r"\b", n) for k in KEYBOARD):
            return ("bare", "blue", 100, 1.4, "keyboard", group)
        return ("bare", ramp_for(cp, "teal"), 96, 1.4, sub, group)
    if b in ("encl", "cjk"):
        t = badge_text(cp)
        if 0x3300 <= cp <= 0x33FF or 0x32C0 <= cp <= 0x32CF or (0x3200 <= cp <= 0x32FF and "square" in n):
            return ("sqglyph", "orange" if "telegraph" in n else "navy", 84, 1.2, "cjk-unit", group)
        if t and "double circled" in n:
            return ("ball2", "purple", 0, 0, sub, group)
        if t and "circled" in n and "parenthesized" not in n:
            if "negative" in n:
                r = "red"
            elif any(is_cjk(c) for c in t):
                r = "teal" if "hangul" in n else "purple" if "katakana" in n else "red"
            else:
                r = "teal" if t.isalpha() else "blue"
            return ("ball", r, 0, 0, sub, group)
        if t and "squared" in n and t.isalnum():
            return ("sq", "red" if "negative" in n else "orange", 0, 0, sub, group)
        return ("bare", "teal" if b == "encl" else "red", 100, 1.2, sub, group)
    if b == "alch":
        return ("bare", ramp_for(cp), 100, 1.4, sub, group)
    if b in ("arrows", "msa"):
        return ("bare", ramp_for(cp, "blue"), 100, 1.6, sub, group)
    if b == "geo":
        return ("bare", ramp_for(cp, "teal"), 96, 1.2, sub, group)
    if b == "orn":
        return ("bare", ramp_for(cp, "green"), 100, 1.2, sub, group)
    return ("bare", ramp_for(cp), 100, 1.2, sub, group)


# ------------------------------------------------------------------------------ procedural Legacy Computing cells (no Noto coverage)
ROWS16 = [("upper middle", 1), ("lower middle", 2), ("upper", 0), ("lower", 3)]
COLS16 = [("centre left", 1), ("centre right", 2), ("left", 0), ("right", 3)]
FRAC = {"half": 0.5, "three quarters": 0.75, "two thirds": 2 / 3, "one third": 1 / 3, "one quarter": 0.25}


def _span(side, frac):
    return (0.0, frac) if side in ("left", "upper") else (1.0 - frac, 1.0)


def cell_rects(cp):
    """Filled rects in a unit cell as (x0, y0, x1, y1, gap) or None; gap > 0 for separated mosaics."""
    n = name(cp)
    m = re.fullmatch(r"block octant-(\d+)", n)
    if m:
        return [(((int(d) - 1) % 2) / 2, ((int(d) - 1) // 2) / 4, ((int(d) - 1) % 2 + 1) / 2, ((int(d) - 1) // 2 + 1) / 4, 0) for d in m.group(1)]
    m = re.fullmatch(r"separated block (sextant|quadrant)-(\d+)", n)
    if m:
        rows = 3 if m.group(1) == "sextant" else 2
        return [(((int(d) - 1) % 2) / 2, ((int(d) - 1) // 2) / rows, ((int(d) - 1) % 2 + 1) / 2, ((int(d) - 1) // 2 + 1) / rows, 1) for d in m.group(2)]
    m = re.fullmatch(r"(.+) one sixteenth block", n)
    if m:
        rest = m.group(1)
        for rw, r in ROWS16:
            if rest.startswith(rw + " "):
                col = rest[len(rw) + 1:]
                c = dict(COLS16).get(col)
                if c is not None:
                    return [(c / 4, r / 4, (c + 1) / 4, (r + 1) / 4, 0)]
        return None
    fr = "|".join(FRAC)
    m = re.fullmatch(rf"(left|right|upper|lower) ({fr})(?: (left|right|upper|lower) ({fr}))? block", n)
    if m:
        x, y = (0.0, 1.0), (0.0, 1.0)
        for side, frac in ((m.group(1), m.group(2)), (m.group(3), m.group(4))):
            if side:
                if side in ("left", "right"):
                    x = _span(side, FRAC[frac])
                else:
                    y = _span(side, FRAC[frac])
        return [(x[0], y[0], x[1], y[1], 0)]
    return None


def outlined_char(cp):
    n = name(cp)
    m = re.fullmatch(r"outlined latin capital letter (\w)", n)
    if m:
        return m.group(1).upper()
    m = re.fullmatch(r"outlined digit (\w+)", n)
    return str(NUM[m.group(1)]) if m else None


PROC = [cp for cp in NOFONT if cell_rects(cp) or outlined_char(cp)]
SKIPPED = [cp for cp in NOFONT if cp not in PROC]


def proc_style(cp):
    return ("cells" if cell_rects(cp) else "outlined", "lime" if cell_rects(cp) else "blue", 0, 0, "legacy", "Symbols")


def all_rows():
    """(cp, font_key or None, classify tuple) for every wave-10 glyph."""
    return [(cp, k, classify(cp)) for cp, k in ITEMS] + [(cp, None, proc_style(cp)) for cp in PROC]


def text_chars():
    """Badge-text characters that need CJK outlines (Latin and digits come from scripts/symbols/glyph_data.py)."""
    out = set()
    for cp, k, (st, *_rest) in all_rows():
        if st in ("ball", "ball2", "sq"):
            out |= {c for c in badge_text(cp) if is_cjk(c)}
    return sorted(out)
