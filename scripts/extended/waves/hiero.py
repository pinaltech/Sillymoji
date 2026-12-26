"""Heavier outlines for hairline pictograph fonts. Every Egyptian hieroglyph of waves 4, 8 and 18 shares one size and weight."""
import math
import re
from waves.wave2_board_astro import Z
from objlib import *  # noqa: F401,F403
import symlib

SIZE, LINE = 84, 6.4
# Busy figures whose counters all close at this weight.
SOLID = (0x13000, 0x130D3, 0x130D7, 0x130E0, 0x130E2, 0x130E5, 0x130EC, 0x130ED, 0x130EE, 0x130EF, 0x130F0, 0x130F2, 0x130F8, 0x13160,
         0x13188, 0x13189, 0x1318C, 0x1318F, 0x1319B, 0x1319D, 0x131A3, 0x131A4, 0x131A6, 0x1329B, 0x133E2, 0x130FB, 0x13171)
# Smaller where the full size crowds the rounded corners of the tile.
SMALL = {0x130A7: 76, 0x13153: 73}
GOLD, NAVY = "#FFCF38", "#2C2E8C"


def _points(d):
    toks = re.findall(r"[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?", d)
    pts, i, cmd, p = [], 0, None, (0.0, 0.0)
    while i < len(toks):
        if toks[i].isalpha():
            cmd, i = toks[i], i + 1
            continue
        if cmd == "M":
            p, i = (float(toks[i]), float(toks[i + 1])), i + 2
            cmd = "L"
        elif cmd == "H":
            p, i = (float(toks[i]), p[1]), i + 1
        elif cmd == "V":
            p, i = (p[0], float(toks[i])), i + 1
        else:
            k = {"L": 1, "Q": 2, "C": 3}[cmd]
            ctl = [p] + [(float(toks[i + 2 * n]), float(toks[i + 2 * n + 1])) for n in range(k)]
            i += 2 * k
            for s in range(1, 9):
                q = ctl
                while len(q) > 1:
                    q = [((1 - s / 8) * a[0] + s / 8 * b[0], (1 - s / 8) * a[1] + s / 8 * b[1]) for a, b in zip(q, q[1:])]
                pts.append(q[0])
            p = ctl[-1]
            continue
        pts.append(p)
    return pts


def _width(poly):
    ring = list(zip(poly, poly[1:] + poly[:1]))
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in ring) / 2
    return abs(2 * area) / sum(math.dist(a, b) for a, b in ring)


def _seg(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1)))
    return math.dist(p, (a[0] + t * dx, a[1] + t * dy))


def _area(poly):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1])) / 2


def _cuts(polys, counters, rim, sc):
    """Inner walls of the line art: stretches of a counter boundary that are not on the sign's own rim."""
    out = []
    for i in counters:
        run = []
        for pt in polys[i] + polys[i][:1]:
            if min(_seg(pt, a, b) for a, b in rim) * sc > 3.4:
                run.append(pt)
            else:
                out.append(run)
                run = []
        out.append(run)
    return [r for r in out if len(r) > 1 and sum(math.dist(a, b) for a, b in zip(r, r[1:])) * sc > 4]


def disc_size(cp, size=78, reach=47):
    """Box size for a sign on a round disc: corners and wing tips stop short of the ring, so long diagonals shrink."""
    _, d = symlib.GLYPHS[chr(cp)]
    x0, y0, x1, y1 = symlib.path_bbox(d)
    far = max(math.dist(p, ((x0 + x1) / 2, (y0 + y1) / 2)) for s in re.split(r"(?=M)", d) if s.strip() for p in _points(s))
    return min(size, round(reach / far * max(x1 - x0, y1 - y0), 1))


def disc(g):
    """Terracotta disc of the Phaistos and Linear B signs."""
    P(g, circ(64, 64, 56), "terra", hem=False, sh=True, bbox=(8, 8, 120, 120), gloss=True, crown=0.55)
    Z(g, symlib.Shape().ring(64, 64, 52, 2.6), "plum", bbox=(10, 10, 118, 118), op=0.35)


# Lighter line where the full weight would close the eye or merge the harp strings.
OPEN = {0x13079: 4.6, 0x13080: 4.8, 0x13124: 4.6, 0x131B8: 4.4}


def thick(cp, size, line, fill_below, solid=False, grow=None):
    """A font outline sign with its lines brought to `line` and counters narrower than `fill_below` filled."""
    _, d = symlib.GLYPHS[chr(cp)]
    subs = [s.strip() for s in re.split(r"(?=M)", d) if s.strip()]
    polys = [_points(s) for s in subs]
    bb = symlib.path_bbox(d)
    sc = size / max(bb[2] - bb[0], bb[3] - bb[1])
    areas = [_area(p) for p in polys]
    main = max(areas, key=abs)
    counters = [i for i, a in enumerate(areas) if a * main < 0]
    length = sum(math.dist(a, b) for p in polys for a, b in zip(p, p[1:] + p[:1]))
    if grow is None:
        grow = line - abs(2 * sum(areas)) / length * sc
    sh = symlib.Shape().glyphs(chr(cp), 64, 64, size, mode="box", grow=grow)
    tf = sh.prims[0][4]
    # Each sub-path again on its own: the union of the parts is the silhouette, a counter alone closes it.
    for i, (s, p) in enumerate(zip(subs, polys)):
        if solid or i in counters and _width(p) * sc - grow < fill_below:
            sh.prims.append(("fill", f'd="{s}"', symlib.path_bbox(s), grow / sc, tf))
    return sh, polys, areas, counters, tf, sc


def _marks(cp):
    """Features in font units that the automatic cuts lose: (shape, colour) pairs."""
    S = symlib.Shape
    if cp == 0x13153:
        eyes, pupils = S(), S()
        for x in (167, 304):
            eyes.disc(x, -897, 55)
            pupils.disc(x, -897, 23)
        return [(eyes, NAVY), (pupils, GOLD), (S().fill("M 198 -832 H 273 L 236 -748 Z", 14), NAVY),
                (S().fill("M 334 -239 L 429 -165 V -55 H 334 Z", 10), NAVY)]
    if cp == 0x130FB:
        cuts = S()
        for d in ("M 490 -909 C 454 -894 439 -800 451 -740 C 469 -679 517 -670 547 -670 C 585 -672 620 -687 641 -728",
                  "M 230 -332 L 487 -284 Q 610 -265 746 -277",
                  "M 208 -249 L 260 -250 L 457 -188 Q 548 -161 586 -194 Q 604 -216 601 -250",
                  "M 525 138 C 610 150 660 152 723 148 Q 751 115 757 68",
                  "M 260 -787 Q 320 -790 371 -811"):
            cuts.stroke(d, 34)
        return [(cuts, NAVY), (S().disc(398, -872, 36), NAVY)]
    if cp == 0x13171:
        return [(S().disc(208, -913, 38), NAVY),
                (S().stroke("M 414 -713 C 300 -725 243 -705 243 -647 C 250 -560 330 -475 388 -470 C 428 -470 430 -500 424 -525", 32), NAVY),
                (S().fill("M 392 -268 L 468 -185 L 418 -52 H 342 L 394 -178 Z", 8), NAVY)]
    return []


def tile(g, cp):
    """The sign is laid out on a 104px tile and enlarged with it to the 112px of the set."""
    P(g, rr(8, 8, 112, 112, 26), "navy", sh=True, bbox=(8, 8, 120, 120), gloss=True)
    g.xf = symlib.S(112 / 104, None, 64, 64)
    sign(g, cp)
    g.xf = None


def sign(g, cp, size=SIZE, line=LINE, fill_below=2.4):
    """Gold sign on the tile. Signs in SOLID are filled, with their inner walls cut in navy."""
    solid = cp in SOLID
    if cp in OPEN:
        line, fill_below = OPEN[cp], 0.4
    sh, polys, areas, counters, tf, sc = thick(cp, SMALL.get(cp, size), line, fill_below, solid, 2.4 if solid else None)
    Z(g, sh, "gold", bbox=(22, 22, 106, 106), shine=False, gloss=False)
    marks = _marks(cp)
    if solid and not marks:
        main = max(areas, key=abs)
        rim = [(a, b) for p, x in zip(polys, areas) if x * main > 0 and abs(x) > abs(main) / 4 for a, b in zip(p, p[1:] + p[:1])]
        cut = symlib.Shape()
        for run in _cuts(polys, counters, rim, sc):
            cut.stroke("M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in run), 2.0 / sc)
        if cut.prims:
            I(g, cut.tf(tf), NAVY)
    for shape, colour in marks:
        I(g, shape.tf(tf), colour)
