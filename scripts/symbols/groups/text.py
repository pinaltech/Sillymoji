"""Keycaps (13) and alphanumeric / Japanese buttons (39): satin tiles with outlined white lettering."""
from symlib import *
from pics import *
from reg import sym


def txt(g, ramp, sh, op=0.4):
    tile(g, ramp)
    pict(g, "pict", sh, ramp, op=op)


# ----------------------------------------------------------------- keycaps
for _ch in "0123456789":
    sym(f"3{_ch}-20e3", f"a blue tile with a large bold white numeral {_ch}")(
        (lambda c: lambda g: txt(g, "blue", Shape().glyphs(c, 64, 64, 46, grow=3.4)))(_ch))


@sym("23-20e3", "a blue tile with a bold white number sign")
def _(g):
    txt(g, "blue", Shape().glyphs("#", 64, 64, 52, mode="box", grow=3.2))


@sym("2a-20e3", "a blue tile with a bold white asterisk")
def _(g):
    sh = Shape()
    import math
    for a in range(3):
        a_ = math.radians(90 + 60 * a)
        sh.line(64 + 21.8 * math.cos(a_), 64 + 21.8 * math.sin(a_), 64 - 21.8 * math.cos(a_), 64 - 21.8 * math.sin(a_), 12)
    txt(g, "blue", sh)


@sym("1f51f", "a blue tile with the bold white numerals 10")
def _(g):
    txt(g, "blue", Shape().glyphs("10", 64, 64, 40, grow=3.2, track=-0.045))


# ----------------------------------------------------------------- input buttons
def two_rows(a, b, size, ramp="blue", y1=45, y2=83, gap=3.2):
    return lambda g: txt(g, ramp, word(a, 64, y1, size, gap=gap, grow=1.6) + word(b, 64, y2, size, gap=gap, grow=1.6))


sym("1f520", "blue tile with the white capital letters AB over CD for uppercase input")(two_rows("AB", "CD", 25))
sym("1f521", "blue tile with the white lowercase letters ab over cd for lowercase input")(two_rows("ab", "cd", 27, gap=3.8))
sym("1f522", "blue tile with the white numerals 12 over 34 for number input")(two_rows("12", "34", 25))
sym("1f523", "blue tile with the white marks 〒 ♪ over % & for symbol input")(
    # the note is drawn much thinner than the other three marks, and the counters of % and & close up when thickened
    lambda g: txt(g, "blue", word("〒", 52.2, 45, 25, grow=1.6) + word("♪", 81.2, 44.8, 24.5, grow=2.2) + word("%&", 64, 83, 25.3, gap=3.4, grow=1.3)))


@sym("1f524", "blue tile with the white lowercase letters abc for letter input")
def _(g):
    txt(g, "blue", word("abc", 64, 62, 36, maxw=84, grow=2.0))


def wide(ramp, text, cap, gap=3.0, grow=2.2, maxw=82, tall=1.0):
    return lambda g: txt(g, ramp, word(text, 64, 64, cap, maxw=maxw, gap=gap, grow=grow, tall=tall))


def big(ramp, word, size, grow=3.2, track=0.0):
    return lambda g: txt(g, ramp, Shape().glyphs(word, 64, 64, size, grow=grow, track=track))


sym("1f170", "red blood-type tile with a huge white letter A")(big("red", "A", 56))
sym("1f171", "red blood-type tile with a huge white letter B")(big("red", "B", 56))
sym("1f17e", "red blood-type tile with a huge white letter O")(big("red", "O", 56))
sym("1f18e", "red blood-type tile with the large white letters AB")(big("red", "AB", 44, track=0.026))
sym("1f17f", "blue tile with a huge white letter P for parking")(big("blue", "P", 56))
sym("1f191", "red tile with the bold white letters CL for clear")(wide("red", "CL", 40, gap=4.0, grow=3.0))
sym("1f192", "blue tile with the bold white word COOL")(wide("blue", "COOL", 24, gap=3.0, grow=1.6, maxw=83, tall=1.6))
sym("1f193", "green tile with the bold white word FREE")(wide("green", "FREE", 26, gap=3.4, grow=1.6, maxw=81, tall=1.5))
sym("1f194", "purple tile with the large white letters ID")(big("purple", "ID", 42))
sym("1f195", "orange tile with the bold white word NEW")(wide("orange", "NEW", 28, gap=3.0, grow=1.6, maxw=84, tall=1.18))
sym("1f196", "red tile with the large white letters NG")(wide("red", "NG", 42, gap=4.0, grow=2.8))
sym("1f197", "blue tile with the large white letters OK")(wide("blue", "OK", 42, gap=4.0, grow=2.8))
sym("1f198", "red tile with the bold white letters SOS")(wide("red", "SOS", 32, gap=3.2, grow=2.0, maxw=84))
sym("1f199", "blue tile with the bold white letters UP and an exclamation mark")(wide("blue", "UP!", 34, gap=3.8, grow=1.8))
sym("1f19a", "orange tile with the large white letters VS")(big("orange", "VS", 44))


@sym("2139", "a blue tile with a white lowercase i, a round dot over a rounded stem")
def _(g):
    sh = Shape().disc(64, 34, 8.5)
    sh.fill(rpoly([(46, 50), (73, 50), (73, 90), (55, 90), (55, 62), (46, 62)], [5, 8, 0, 0, 0, 5]))
    sh.rrect(46, 84, 36, 12, 5)
    txt(g, "blue", sh)


@sym("24c2", "blue tile with a solid white disc and a large bold blue letter M cut into it")
def _(g):
    txt(g, "blue", Shape().disc(64, 64, 42))
    lit(g, "letter", Shape().stroke("M 44.5 82 V 46 L 64 70 L 83.5 46 V 82", 10.5), "blue", bbox=(15, 15, 113, 113), shadow=None, gloss=False, crown=0)


DISC_SCALE = 1.4
STROKE_W = 7 / DISC_SCALE


def iwai():
    """祝, drawn stroke by stroke to match 秘 on its disc."""
    sh = Shape().stroke("M 48.5 41.5 L 51.5 46", STROKE_W)
    sh.stroke("M 41 53 H 57 C 54 62 48 69 40.5 74", STROKE_W).stroke("M 50.5 66 V 86.5", STROKE_W).stroke("M 55 67 L 59 71.5", STROKE_W)
    sh.stroke("M 65.5 45 H 85 V 62 H 65.5 Z", STROKE_W)
    return sh.stroke("M 70 63 C 70 74 67.5 81 60.5 86", STROKE_W).stroke("M 79 63 V 79 C 79 84 80 85 83.5 85 C 87.5 85 88.5 83 88.8 78", STROKE_W)


def himitsu():
    """秘 drawn stroke by stroke: the ExtraBold outline fuses its two halves into one blob."""
    sh = Shape().stroke("M 56 41.5 C 51.5 44 46.5 45.5 41 46", STROKE_W)
    sh.stroke("M 39 55.5 H 57", STROKE_W).stroke("M 49 46 V 87", STROKE_W)
    sh.stroke("M 48 58 C 46 64.5 42.5 70 38.5 73.5", STROKE_W).stroke("M 52.5 64 L 55.5 68", STROKE_W)
    sh.stroke("M 71 40.5 L 76.5 46", STROKE_W).stroke("M 85.5 47 C 82 62 74 77 61 86", STROKE_W)
    sh.stroke("M 70 54.5 V 78 C 70 84 72 86 77 86 C 82.5 86 84.5 84 85 78", STROKE_W)
    return sh.stroke("M 63.5 59.5 L 61.8 69.5", STROKE_W).stroke("M 88 60 L 90 67", STROKE_W)


DENSE = "有指得割無禁空営満"  # openings under 4px: not thickened, so that they stay open


def kanji(ch, ramp, size=60.9):
    grow = 0 if ch in DENSE else 0.9
    return lambda g: txt(g, ramp, Shape().glyphs(ch, 64, 64, size - grow, mode="box", grow=grow))


def circled(sh):
    """The red disc is the circle of the character: a ring inside a tile leaves no room for the strokes at 16px."""
    def fn(g):
        sphere(g, "red")
        pict(g, "pict", center(sh, 64, 64, DISC_SCALE), "red")
    return fn


sym("1f201", "blue tile with the katakana koko in bold white rounded strokes")(wide("blue", "ココ", 36, gap=7.5, grow=1.2, maxw=74, tall=1.1))
for _stem, _ch, _ramp, _nm in (("1f202", "サ", "blue", "the katakana sa"),
                               ("1f237", "月", "orange", "the kanji for moon or month"), ("1f236", "有", "orange", "the kanji for having"),
                               ("1f22f", "指", "green", "the kanji for pointing"), ("1f250", "得", "red", "the kanji for gain"),
                               ("1f239", "割", "orange", "the kanji for discount"), ("1f21a", "無", "orange", "the kanji for nothing"),
                               ("1f232", "禁", "red", "the kanji for prohibit"), ("1f251", "可", "green", "the kanji for permitted"),
                               ("1f238", "申", "orange", "the kanji for apply"), ("1f234", "合", "green", "the kanji for pass"),
                               ("1f233", "空", "blue", "the kanji for empty"), ("1f23a", "営", "orange", "the kanji for operating"),
                               ("1f235", "満", "red", "the kanji for full")):
    sym(_stem, f"{_ramp} tile with {_nm} in bold white rounded strokes")(kanji(_ch, _ramp))
sym("3297", "red disc with the large white kanji for congratulations")(circled(iwai()))
sym("3299", "red disc with the large white kanji for secret")(circled(himitsu()))
