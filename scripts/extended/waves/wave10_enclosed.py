"""Wave-10 enclosed characters and unit squares that need their own layout."""
import re

from objlib import *  # noqa: F401,F403
from food.kit import ball
from glyph_data import GLYPHS as LATIN
from pics import place, word
from waves.wave2_board_astro import BADGE_SIZE, badge_line
import symlib
from data import font_data6

HOURS = range(0x3358, 0x3371)
# the usual form of circled WZ has a small z
PAIRS = {0x1F12E: "Wz", 0x1F14A: "HV", 0x1F14B: "MV", 0x1F14F: "WC"}
# units whose letters stand less than 2px apart in the font
UNITS = (0x3371, 0x3374, 0x3381, 0x3382, 0x3383, 0x3384, 0x3389, 0x3391, 0x3392, 0x3393, 0x3394, 0x3396, 0x339B, 0x339E, 0x33A2, 0x33A6,
         0x33A7, 0x33A8, 0x33AA, 0x33AB, 0x33AC, 0x33AD, 0x33AE, 0x33AF, 0x33B2, 0x33B3, 0x33B9, 0x33BD, 0x33BE, 0x33BF, 0x33C0, 0x33C1,
         0x33C2, 0x33C6, 0x33C7, 0x33CB, 0x33CE, 0x33CF, 0x33D3, 0x33D6, 0x33D8, 0x33D9, 0x33DF, 0x33FF)
DATES = (0x32C1, 0x32CB, 0x33F5, 0x33F6, 0x33F7, 0x33F8, 0x33FB, 0x33FC, 0x33FD)  # months and days whose digits stand less than 1.6px apart

# the regular set registered these four from its rounded font; badges want the square-cut Noto outlines of their neighbours
SQUARE_CUT = {ord(c): chr(0xF0000 + ord(c)) for c in "中有コサ"}
for _c, _alias in SQUARE_CUT.items():
    symlib.GLYPHS[_alias] = font_data6.GLYPHS[chr(_c)]


def _points(d, step=12):
    """Outline flattened to points; font_data6 paths only use absolute M L H V Q C Z."""
    pts, cur, start = [], (0.0, 0.0), (0.0, 0.0)
    for cmd, args in re.findall(r"([MLHVQCZ])([^MLHVQCZ]*)", d):
        a = [float(v) for v in re.findall(r"-?\d*\.?\d+", args)]
        n = {"M": 2, "L": 2, "H": 1, "V": 1, "Q": 4, "C": 6, "Z": 0}[cmd]
        if cmd == "Z":
            a, n = [start[0], start[1]], 2
            cmd = "L"
        for i in range(0, len(a), n):
            s = a[i:i + n]
            if cmd == "H":
                ctl = [cur, (s[0], cur[1])]
            elif cmd == "V":
                ctl = [cur, (cur[0], s[0])]
            else:
                ctl = [cur] + [(s[j], s[j + 1]) for j in range(0, n, 2)]
            if cmd == "M":
                cur = start = ctl[-1]
                pts.append(cur)
                cmd = "L"
                continue
            for k in range(1, step + 1):
                t, q = k / step, ctl
                while len(q) > 1:
                    q = [(p[0] + (r[0] - p[0]) * t, p[1] + (r[1] - p[1]) * t) for p, r in zip(q, q[1:])]
                pts.append(q[0])
            cur = ctl[-1]
    return pts


def _box(d):
    xs, ys = zip(*_points(d))
    return (min(xs), min(ys), max(xs), max(ys))


def _groups(contours):
    """Contours joined into letters: counters go with their outline, exponents with the letter below them."""
    boxed = sorted(((_box(c), c) for c in contours), key=lambda b: -(b[0][2] - b[0][0]) * (b[0][3] - b[0][1]))
    groups, raised = [], []
    for b, c in boxed:
        host = next((g for g in groups if g[0][0] <= b[0] and g[0][1] <= b[1] and g[0][2] >= b[2] and g[0][3] >= b[3]), None)
        if host:
            host[1].append(c)
        elif b[3] < -400:
            raised.append((b, c))
        else:
            groups.append((b, [c]))
    for b, c in raised:
        max(groups, key=lambda g: min(g[0][2], b[2]) - max(g[0][0], b[0]))[1].append(c)
    return [" ".join(g[1]) for g in sorted(groups, key=lambda g: g[0][0])]


def _profile(d, sx, sy):
    rows = {}
    for x, y in _points(d, 48):
        k = int(y * sy // 1)
        lo, hi = rows.get(k, (x * sx, x * sx))
        rows[k] = (min(lo, x * sx), max(hi, x * sx))
    return rows


def respace(letters, sy, gap, maxw, grow, stretch=1.0):
    """Letters set side by side with `gap` px of clear tile between their outlines, condensed only if they exceed `maxw`."""
    sx = sy * stretch
    reach = int(gap + 2 * grow)
    while True:
        offs, placed = [], []
        for d in letters:
            prof = _profile(d, sx, sy)
            need = [hi + off - lo + gap + 2 * grow for off, p in placed for k, (lo, _) in prof.items()
                    for j in range(k - reach, k + reach + 1) if j in p for hi in [p[j][1]]]
            off = max(need) if need else -min(lo for lo, _ in prof.values())
            offs.append(off)
            placed.append((off, prof))
        left = min(off + min(lo for lo, _ in p.values()) for off, p in placed)
        right = max(off + max(hi for _, hi in p.values()) for off, p in placed)
        if right - left <= maxw or sx < 0.02:
            break
        sx *= 0.985
    ys = [y for d in letters for y in (_box(d)[1], _box(d)[3])]
    dy = 64 - (min(ys) + max(ys)) / 2 * sy
    sh = Shape()
    for d, off in zip(letters, offs):
        sh.fill(place(d, sx, off + 64 - (left + right) / 2, dy, sy), r=grow)
    return sh


def contours(ch):
    return re.findall(r"M[^M]*", symlib.GLYPHS[ch][1])


def cap_scale(ch, size=84):
    """The scale of the box fit of this glyph."""
    bb = symlib.path_bbox(symlib.GLYPHS[ch][1])
    return size / max(bb[2] - bb[0], bb[3] - bb[1])


def spaced_out(ch, size, grow, gap=3.0):
    """A letter group of the font at its box size, with even gaps."""
    return respace(_groups(contours(ch)), cap_scale(ch, size), gap, size, grow)


def parenthesized_m():
    """The font draws this M 14% taller than the other parenthesized capitals."""
    left, m, right = sorted(contours("\U0001f11c"), key=lambda c: _box(c)[0])
    cap = lambda d: _box(d)[3] - _box(d)[1]
    n = sorted(contours("\U0001f11d"), key=lambda c: _box(c)[0])[1]
    sc, k = cap_scale("\U0001f11c", 100), cap(n) / cap(m)
    x0, y0, x1, y1 = symlib.path_bbox(symlib.GLYPHS["\U0001f11c"][1])
    ox, oy = 64 - sc * (x0 + x1) / 2, 64 - sc * (y0 + y1) / 2
    base = oy + sc * _box(n)[3]
    a, _, b, bottom = _box(m)
    return (Shape().fill(place(left + right, sc, ox, oy), r=1.2)
            .fill(place(m, sc * k, ox + sc * (a + b) / 2 * (1 - k), base - sc * k * bottom), r=1.2))


def hour_square(ch):
    ten = [c for c in contours(ch) if _box(c)[0] >= 470]
    digits = _groups([c for c in contours(ch) if _box(c)[0] < 470])
    return respace(digits + [" ".join(ten)], round(cap_scale(ch), 2), 2.4, 96, 0)


def unit_square(ch):
    sy = cap_scale(ch)
    if ch == "\u33cb":  # the font welds H to P in one outline, so take them from kHz and GPa
        h = _groups(contours("\u3391"))[1]
        p = _groups(contours("\u33ac"))[1]
        return respace([h, p], sy, 4.0, 92, 0.5, stretch=1.45)
    return respace(_groups(contours(ch)), sy, 2.4, 100, 0.5)


def date_square(ch, scale):
    return respace(_groups(contours(ch)), scale, 2.4, 86, 0.5)


def badge_tile(g, style, ramp):
    if style == "sq":
        P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
    else:
        ball(g, 64, 64, 56, ramp, sh=False, crown=0.6)


def lettering(g, shape):
    P(g, shape, "pearl", sh=False, bbox=(30, 30, 98, 98), gloss=False, flat=True)


def italic(letter, slant=0.21):
    d = LATIN[letter][1]
    sc = BADGE_SIZE["upper"] / 712
    _, y0, _, y1 = _box(d)
    my = (y0 + y1) / 2
    xs = [x - slant * (y - my) for x, y in _points(d)]
    mx = (min(xs) + max(xs)) / 2
    out, cur = [], (0.0, 0.0)
    for cmd, args in re.findall(r"([MLHVQCZ])([^MLHVQCZ]*)", d):
        a = [float(v) for v in re.findall(r"-?\d*\.?\d+", args)]
        if cmd == "H":
            cmd, pts = "L", [(x, cur[1]) for x in a]
        elif cmd == "V":
            cmd, pts = "L", [(cur[0], y) for y in a]
        else:
            pts = list(zip(a[::2], a[1::2]))
        if pts:
            cur = pts[-1]
        out.append(cmd + " " + " ".join(f"{64 + sc * (x - slant * (y - my) - mx):.2f} {64 + sc * (y - my):.2f}" for x, y in pts))
    return Shape().fill(" ".join(out), r=1.8)


def ring_digit(g, ch, ramp):
    P(g, Shape().glyphs(ch, 64, 64, 110.7, mode="box", grow=1.3), ramp, sh=False, bbox=(8, 8, 120, 120), gloss=False)


def disc_digit(g, ch, ramp):
    parts = sorted(contours(ch), key=lambda c: _box(c)[0])
    disc, digits = parts[0], " ".join(parts[1:])
    x0, y0, x1, y1 = _box(disc)
    sc = 110.7 / (x1 - x0)
    at = (sc, 64 - sc * (x0 + x1) / 2, 64 - sc * (y0 + y1) / 2)
    P(g, Shape().fill(place(disc, *at), r=1.3), ramp, sh=False, bbox=(8, 8, 120, 120), gloss=False)
    lettering(g, Shape().fill(place(digits, *at), r=1.3))


def draw(g, cp, style, ramp):
    """Draws the glyph if it has its own layout here."""
    ch = chr(cp)
    if cp in HOURS or cp in UNITS:
        P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        P(g, hour_square(ch) if cp in HOURS else unit_square(ch), "pearl", sh=False, bbox=(14, 22, 114, 106), gloss=False, flat=True)
        return True
    if style in ("dingnum", "dingneg"):
        (ring_digit if style == "dingnum" else disc_digit)(g, ch, ramp)
    elif style == "sqnum":
        P(g, rr(8, 8, 112, 112, 26), ramp, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
        P(g, circ(64, 64, 48), "pearl", sh=True, bbox=(16, 16, 112, 112), gloss=False, shadow=RAMPS[ramp]["deep"])
        number = str(10 * (cp - 0x3247))
        I(g, word(number, 64, 64, 44, maxw=80, gap=4.0, grow=1.8), RAMPS[ramp]["falloff"])
    elif style == "italic":
        badge_tile(g, "ball", ramp)
        lettering(g, italic("C" if cp == 0x1F12B else "R"))
    elif style == "xsq":
        badge_tile(g, "sq", ramp)
        cross = Shape()
        for x, y in ((22, 22), (106, 22), (22, 106), (106, 106)):
            cross = cross.line(x, y, x + (12 if x < 64 else -12), y + (12 if y < 64 else -12), 10)
        lettering(g, cross + badge_line("P"))
    elif cp in PAIRS:
        badge_tile(g, style, ramp)
        lettering(g, word(PAIRS[cp], 64, 64, 40, maxw=84, gap=3.5, grow=1.8))
    elif cp == 0x1F1A5:
        badge_tile(g, style, ramp)
        lettering(g, Shape().glyphs("d", 64, 64, BADGE_SIZE["lower"], mode="cap", grow=1.8))
    elif cp == 0x1F11C:
        P(g, parenthesized_m(), ramp, sh=False, bbox=(14, 14, 114, 114), gloss=True)
    elif cp == 0x3250:
        P(g, spaced_out(ch, 100, 1.2), ramp, sh=False, bbox=(14, 14, 114, 114), gloss=True)
    else:
        return False
    return True
