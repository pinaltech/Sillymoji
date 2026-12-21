"""Keycaps (13) and alphanumeric / Japanese buttons (39): satin tiles with outlined white lettering."""
from symlib import *
from pics import *
from reg import sym


def txt(g, ramp, sh, op=0.4):
    tile(g, ramp)
    pict(g, "pict", sh, ramp, op=op)


# ----------------------------------------------------------------- keycaps
for _ch in "0123456789":
    sym(f"3{_ch}-20e3", f"blue keycap tile with a large bold white numeral {_ch}")(
        (lambda c: lambda g: txt(g, "blue", Shape().glyphs(c, 64, 64, 46, grow=3.4)))(_ch))


@sym("23-20e3", "blue keycap tile with a bold white number sign")
def _(g):
    txt(g, "blue", Shape().glyphs("#", 64, 64, 52, mode="box", grow=3.2))


@sym("2a-20e3", "blue keycap tile with a bold white asterisk")
def _(g):
    sh = Shape()
    import math
    for a in range(3):
        a_ = math.radians(90 + 60 * a)
        sh.line(64 + 24 * math.cos(a_), 64 + 24 * math.sin(a_), 64 - 24 * math.cos(a_), 64 - 24 * math.sin(a_), 12)
    txt(g, "blue", sh)


@sym("1f51f", "blue keycap tile with the bold white numerals 10")
def _(g):
    txt(g, "blue", Shape().glyphs("10", 64, 64, 40, grow=3.2, track=0.02))


# ----------------------------------------------------------------- input buttons
def two_rows(a, b, size, ramp="blue", y1=45, y2=83):
    return lambda g: txt(g, ramp, Shape().glyphs(a, 64, y1, size, grow=2.0) + Shape().glyphs(b, 64, y2, size, grow=2.0))


sym("1f520", "blue tile with the white capital letters AB over CD for uppercase input")(two_rows("AB", "CD", 25))
sym("1f521", "blue tile with the white lowercase letters ab over cd for lowercase input")(two_rows("ab", "cd", 31))
sym("1f522", "blue tile with the white numerals 12 over 34 for number input")(two_rows("12", "34", 25))
sym("1f523", "blue tile with the white marks 〒 ♪ over % & for symbol input")(two_rows("〒♪", "%&", 25))


@sym("1f524", "blue tile with the white lowercase letters abc for letter input")
def _(g):
    txt(g, "blue", Shape().glyphs("abc", 64, 64, 36, grow=2.8))


def big(ramp, word, size, grow=3.2, track=0.0):
    return lambda g: txt(g, ramp, Shape().glyphs(word, 64, 64, size, grow=grow, track=track))


sym("1f170", "red blood-type tile with a huge white letter A")(big("red", "A", 56))
sym("1f171", "red blood-type tile with a huge white letter B")(big("red", "B", 56))
sym("1f17e", "red blood-type tile with a huge white letter O")(big("red", "O", 56))
sym("1f18e", "red blood-type tile with the large white letters AB")(big("red", "AB", 44))
sym("1f17f", "blue tile with a huge white letter P for parking")(big("blue", "P", 56))
sym("1f191", "red tile with the bold white letters CL for clear")(big("red", "CL", 40))
sym("1f192", "blue tile with the bold white word COOL")(big("blue", "COOL", 21.36, 2.2))
sym("1f193", "green tile with the bold white word FREE")(big("green", "FREE", 24, 2.6))
sym("1f194", "purple tile with the large white letters ID")(big("purple", "ID", 42))
sym("1f195", "orange tile with the bold white word NEW")(big("orange", "NEW", 25.5, 2.6))
sym("1f196", "pink-red tile with the large white letters NG")(big("red", "NG", 42))
sym("1f197", "blue tile with the large white letters OK")(big("blue", "OK", 42))
sym("1f198", "red tile with the bold white letters SOS")(big("red", "SOS", 28.48, 2.6))
sym("1f199", "blue tile with the bold white letters UP and an exclamation mark")(big("blue", "UP!", 34, 3.0))
sym("1f19a", "orange tile with the large white letters VS")(big("orange", "VS", 44))


@sym("2139", "blue tile with a white lowercase i: a round dot over a rounded stem")
def _(g):
    sh = Shape().disc(64, 34, 8.5).rrect(55, 50, 18, 46, 8)
    sh.rrect(46, 50, 18, 12, 3.5)
    sh.rrect(46, 84, 36, 12, 5)
    txt(g, "blue", sh)


@sym("24c2", "blue tile with a white ring around a bold white letter M")
def _(g):
    txt(g, "blue", Shape().ring(64, 64, 38, 6.5) + Shape().glyphs("M", 64, 64, 36, grow=3.0))


def kanji(ch, ramp, ring=False, size=62):
    def fn(g):
        sh = Shape().glyphs(ch, 64, 64, size if not ring else 46, mode="box", grow=0.9 if not ring else 0.5)
        if ring:
            sh = sh + Shape().ring(64, 64, 38.5, 5.5)
        txt(g, ramp, sh)
    return fn


for _stem, _ch, _ramp, _nm in (("1f201", "ココ", "blue", "the katakana koko"), ("1f202", "サ", "blue", "the katakana sa"),
                               ("1f237", "月", "orange", "the kanji for moon or month"), ("1f236", "有", "orange", "the kanji for having"),
                               ("1f22f", "指", "green", "the kanji for pointing"), ("1f250", "得", "red", "the kanji for gain"),
                               ("1f239", "割", "orange", "the kanji for discount"), ("1f21a", "無", "orange", "the kanji for nothing"),
                               ("1f232", "禁", "red", "the kanji for prohibit"), ("1f251", "可", "green", "the kanji for permitted"),
                               ("1f238", "申", "orange", "the kanji for apply"), ("1f234", "合", "green", "the kanji for pass"),
                               ("1f233", "空", "blue", "the kanji for empty"), ("1f23a", "営", "orange", "the kanji for operating"),
                               ("1f235", "満", "red", "the kanji for full")):
    sym(_stem, f"{_ramp} tile with {_nm} in bold white rounded strokes")(kanji(_ch, _ramp, size=(60 if len(_ch) == 1 else 66)))
sym("3297", "red tile with a white ring around the kanji for congratulations")(kanji("祝", "red", ring=True))
sym("3299", "red tile with a white ring around the kanji for secret")(kanji("秘", "red", ring=True))
