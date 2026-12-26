import math
import re
"""Amphibian, reptiles, dragons, dinosaurs and marine life (27)."""
from animals.kit import *
from reg import sym

# Custom ramps for crisp light-mode and dark-mode separation across reptiles & sea life
RAMP_GOLD_HORN = dict(highlight="#FFF0A6", core="#F0B240", falloff="#C47B1A", deep="#7A440C", bounce="#FFD678")
RAMP_CLAW = dict(highlight="#FFF6DC", core="#E6CFA0", falloff="#B89968", deep="#6E5535", bounce="#F2DFB8")
RAMP_ICE_BELLY = dict(highlight="#EEF6FF", core="#CFE5FF", falloff="#9BC2F2", deep="#6B98D8", bounce="#C0DCFF")
RAMP_ORCA = dict(highlight="#5B658A", core="#2C3048", falloff="#181A2B", deep="#0F101C", bounce="#4A5478")
RAMP_SEAL_FAR = dict(highlight="#A3AED6", core="#838FC0", falloff="#6C78AA", deep="#4F5A88", bounce="#98A4D0")
RAMP_SHARK = dict(highlight="#B0C4E0", core="#748EB8", falloff="#4B6691", deep="#2B3E61", bounce="#96AED4")
RAMP_SHELL_WARM = dict(highlight="#FFF0D8", core="#F0C79C", falloff="#CF9568", deep="#945B3C", bounce="#F7D8B6")
RAMP_APERTURE = dict(highlight="#FF9AC2", core="#D64982", falloff="#8F1E50", deep="#520D2E", bounce="#E872A4")
RAMP_FAR_GREEN = dict(highlight="#78CF8E", core="#209B6A", falloff="#0E735E", deep="#084745", bounce="#4CB88C")


def _shift(d, dx, dy):
    """Translate an absolute M/L/C/Q/Z path."""
    n = iter(range(10 ** 6))
    return re.sub(r"-?\d+(?:\.\d+)?", lambda m: f(float(m.group()) + (dy if next(n) % 2 else dx)), d)


def _but(belly, dx=0, dy=1.5):
    """Clip for the coat above a pale belly: it ends 1.5px under the seam, so no dark hairline shows along the shared outline (12.10).
    `belly` runs clockwise and leaves the silhouette everywhere but at the seam."""
    return outside(_shift(belly, dx, dy))


def _taper_pts(pts, w0, w1):
    return ribbon_d(pts, w0, w1)


def _sample_catmull(pts, segs=6):
    """Sample smooth polyline points along a Catmull-Rom spline through pts."""
    out = []
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[max(0, i - 1)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(n - 1, i + 2)]
        for k in range(segs):
            t = k / segs
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-1])
    return out


@sym("1f438", "frog: a bright green frog face with two bulging glossy eyes on top of the head, a wide smiling mouth, two nostrils, darker skin spots and a paler chin")
def _(g):
    for s in (-1, 1):
        P(g, circ(64 + s * 26, 34, 20), "green", sh=True, bbox=(18, 14, 110, 54), gloss=True)
    head(g, "green", cy=76, rx=52, ry=40)
    spots = Shape().fill(ell(63, 45.5, 4.8, 3.3)).fill(ell(57, 54.5, 3, 2.3)).fill(ell(70.5, 55, 3.8, 2.8))
    for s in (-1, 1):
        spots.fill(ell(64 + s * 39, 65, 4.6, 3.6)).fill(ell(64 + s * 30, 60.4, 2.6, 2)).fill(ell(64 + s * 44.6, 74, 2.6, 2.6))
    I(g, spots, "#0D8259", op=0.5)
    P(g, ell(64, 94, 36, 18), "lime", sh=False, flat=False)
    for s in (-1, 1):
        P(g, circ(64 + s * 26, 34, 14), "pearl", sh=False, hem=True)
        eye(g, 64 + s * 26, 34, 8)
    I(g, Shape().disc(58, 68, 2) + Shape().disc(70, 68, 2), "#0D696B")
    I(g, "M 26 86 Q 64 112 102 86", INKC, w=3.4)


@sym("1f40a", "crocodile: a sleek low-slung green crocodile in left-facing side view with embedded dorsal scutes, elongated snout with framed teeth, sweeping banded tail and rounded reptilian feet with toe lines")
def _(g):
    def leg(x, y, ramp, sh):
        foot = Shape().fill(ribbon_d([(x + 4, y - 16), (x, y - 5), (x - 2, y)], 15, 11)).fill(ell(x - 6, y + 2, 11, 5.4))
        for dx in (-13, -8):
            foot.disc(x + dx, y + 3.5, 3.0)
        P(g, foot, ramp, sh=sh, bbox=(x - 18, y - 24, x + 14, y + 9), gloss=False, crown=0.55)
    leg(48, 98, RAMP_FAR_GREEN, False)
    leg(92, 96, RAMP_FAR_GREEN, False)
    for x, y in ((56, 52), (68, 52), (80, 55)):
        P(g, rpoly([(x - 7, y + 8), (x, y - 5), (x + 7, y + 8)], 3.4), "leaf", sh=False, bbox=(x - 7, y - 5, x + 7, y + 8))
    leg(62, 104, "green", True)
    leg(100, 101, "green", True)
    for x, y in ((62, 104), (100, 101)):
        I(g, f"M {x - 12.6} {y + 0.4} Q {x - 13.6} {y + 2} {x - 13} {y + 4} M {x - 7.4} {y + 0.6} Q {x - 8.6} {y + 2.8} {x - 7.8} {y + 5}", "#0A5A52", w=1.6, op=0.65)
    mouth = "M 9 68 L 52 70 L 46 82 L 12 80 Z"
    P(g, mouth, "plum", sh=False, bbox=(9, 68, 52, 82), gloss=False)
    jaw_lo = "M 10 79 C 24 79 36 78 50 72 L 60 80 C 52 92 26 89 14 87 C 8 86 6 80 10 79 Z"
    jaw_up = ("M 7 66 C 7 57 16 56 22 60 C 30 62 36 60 40 54 C 44 45 58 45 62 54 C 76 52 88 55 96 63 "
              "C 100 67 106 67 106.5 61 C 107 55 104 52 99.5 51.5 C 94 51 94 43.5 100 42.5 "
              "C 112 40 120 52 119.5 66 C 119 82 104 92 76 92 C 62 92 52 86 46 72 L 12 71 C 8 71 7 69 7 66 Z")
    for x in (18, 28, 38):
        I(g, rpoly([(x - 3, 81), (x + 3, 81), (x, 74.5)], 0.8), "#FFFFFF")
    P(g, Shape().fill(jaw_up).fill(jaw_lo), "green", sh=True, bbox=(6, 38, 121, 92), gloss=True, crown=0.68)
    for x in (15, 24, 33, 42):
        lip = 70.5 + (x - 9) * 1.5 / 38
        I(g, rpoly([(x - 3, lip + 0.4), (x + 3, lip + 0.4), (x, lip + 6.6)], 0.8), "#FFFFFF")
    I(g, "M 9 70.5 L 47 72", "#0A4A48", w=2.6)
    P(g, "M 52 84 C 62 90 82 90 92 84 C 88 90 82 92 74 92 C 64 92 58 90 52 84 Z", "lime", sh=False, flat=True)
    tail_a, tail_b = ((100, 42.5), (112, 40), (120, 52), (119.5, 66)), ((119.5, 66), (119, 82), (104, 92), (76, 92))
    for tp, t, ln in ((tail_a, 0.3, 7), (tail_a, 0.56, 7.6), (tail_a, 0.8, 8.4), (tail_b, 0.05, 9.4), (tail_b, 0.22, 10)):
        (ax, ay), (x, y), (bx, by) = (bez(*tp, max(0, t + e)) for e in (-0.02, 0, 0.02))
        n = math.hypot(bx - ax, by - ay)
        nx, ny = -(by - ay) / n, (bx - ax) / n
        I(g, ribbon_d([(x - nx, y - ny), (x + nx * ln, y + ny * ln)], 3, 0.9), "#0D696B", op=0.45, clip=jaw_up)
    for x, y in ((68, 66), (80, 68), (74, 76)):
        I(g, ell(x, y, 4, 3), "#0D696B", op=0.45)
    P(g, circ(51, 56, 7.4), "yellow", sh=False, bbox=(43, 48, 59, 64), gloss=True)
    I(g, ell(50, 56, 2.2, 5.4), INKC)
    I(g, Shape().disc(48.6, 53.6, 1.3), "#FFFFFF")
    I(g, Shape().disc(13.5, 62.5, 1.9), "#0D5A58")


@sym("1f40d", "snake: a green snake coiled in an S tapering smoothly to a pointed tail tip, with diamond markings, dark cross bands between them, rounded head, snout nostril and forked red tongue")
def _(g):
    pts = [(34, 34), (60, 24), (92, 30), (104, 50), (86, 66), (54, 68), (30, 80), (30, 98), (52, 108), (84, 106), (102, 100), (116, 88)]
    body = _taper_pts(_sample_catmull(pts, segs=6), 24, 6)
    L(g, "M 14 39 L 9 40 L 5 36 M 9 40 L 6 45", 3.0, "red", sh=False, flat=True)
    head_d = "M 12 36 C 12 24 22 17 34 18 C 46 19 52 26 50 34 C 48 44 38 48 28 47 C 18 46 12 43 12 36 Z"
    # the bend is tighter than the body is wide: a round fillet covers the cusp on its inner edge
    fillet = "M 91.45 42.91 C 93.7 45.6 92.8 51.5 90.09 53.69 L 98 57 L 100 44 Z"
    P(g, Shape().fill(body).fill(head_d).fill(fillet), "green", sh=True, bbox=(12, 14, 118, 118), gloss=True, crown=0.62)
    dense = _sample_catmull(pts, segs=6)
    for i in (5, 13, 23, 32, 46, 57, 62):
        (ax, ay), (x, y), (bx, by) = dense[i - 1], dense[i], dense[i + 1]
        n = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / n, (by - ay) / n
        hw = 12 - 9 * i / (len(dense) - 1)
        at = lambda k, v: f"{f(x + ux * k - uy * v * hw * 1.15)} {f(y + uy * k + ux * v * hw * 1.15)}"
        w = 0.6 + hw * 0.2
        I(g, f"M {at(-w, -1)} Q {at(w * 0.6, 0)} {at(-w, 1)} L {at(w, 1)} Q {at(w * 2.6, 0)} {at(w, -1)} Z", "#0D696B", op=0.4, clip=body)
    # Diamonds ride the spine and shrink with the body, so the outline never cuts one
    for i in (9, 19, 27, 39, 51):
        (ax, ay), (x, y), (bx, by) = dense[i - 1], dense[i], dense[i + 1]
        h = min(7.5, 0.88 * (12 - 9 * i / (len(dense) - 1)))
        I(g, Shape().fill(rpoly([(x - 1.2 * h, y), (x, y - h), (x + 1.2 * h, y), (x, y + h)], 0.32 * h)).tf(R(math.degrees(math.atan2(by - ay, bx - ax)), x, y)), "#E4F76A", clip=body)
        I(g, Shape().disc(x, y, 0.35 * h), "#0D696B", clip=body)
    eye(g, 29, 29, 5.6)
    I(g, Shape().disc(16.5, 33, 1.7), "#0D5A58")
    I(g, "M 13.5 40 Q 22 44 31 40", INKC, w=2.2)


@sym("1f432", "dragon face: a green dragon head with rich gold-amber curved horns with ridges, a scaled forehead, embedded swept ears, brow ridges, snout whiskers, sharp fangs and golden slit eyes")
def _(g):
    # Rich warm gold-amber horns popping boldly on #FFFFFF (inside y>=10)
    for s in (-1, 1):
        horn_pts = [(64 + s * 22, 38), (64 + s * 34, 24), (64 + s * 31, 10)]
        P(g, _taper_pts(horn_pts, 10.5, 4.2), RAMP_GOLD_HORN, sh=True, bbox=(22, 9, 106, 42), gloss=True)
        for x, y, w in ((29.4, 30.6, 5.4), (33.2, 23.6, 5), (33.8, 17, 4.4)):
            tilt = {30.6: -0.62, 23.6: -0.22, 17: 0.12}[y]
            I(g, f"M {f(64 + s * (x - w))} {f(y + tilt * w)} Q {f(64 + s * x)} {f(y + 2)} {f(64 + s * (x + w))} {f(y - tilt * w)}", "#8A500E", w=1.8, op=0.55, clip=_taper_pts(horn_pts, 9.5, 3.2))
        # Embedded swept dragon ears overlapping deeply into head sides (ZERO floating gaps!)
        ear_pt(g, 64 + s * 37, 52, 18, 22, s * 66, "green", "lime")
    # Small fiery golden-orange forehead crest tuft
    P(g, rpoly([(57, 35), (64, 21), (71, 35)], 2.5), "orange", sh=False, bbox=(56, 20, 72, 36))
    # Head & flared snout
    muz_d, head_d = ell(64, 93, 31, 20), ell(64, 72, 44, 40)
    head(g, "green", cy=72, rx=44, ry=40, clip=outside(ell(64, 93.5, 29.5, 19)))
    for x, y in ((55, 40), (64, 40), (73, 40), (59.5, 46.4), (68.5, 46.4), (64, 52.8)):
        I(g, arc(x, y, 3.7, 15, 165), "#0D7F5E", w=1.9, op=0.55)
    P(g, muz_d, "lime", sh=False, clip=head_d, bbox=(33, 73, 95, 111), gloss=False)
    # Golden slit dragon eyes with sculpted green brow ridges
    for s in (-1, 1):
        P(g, ell(64 + s * 18, 60, 10.5, 7.8), "yellow", sh=False, bbox=(34, 52, 94, 68), gloss=True)
        I(g, ell(64 + s * 18, 60, 2.4, 6.8), "#26111F")
        I(g, Shape().disc(64 + s * 18 - 2.2, 57.5, 1.5), "#FFFFFF", op=0.9)
        L(g, f"M {64 + s * 8} 54 Q {64 + s * 18} 47 {64 + s * 30} 53", 4.2, "green", sh=False, flat=True)
        I(g, ell(64 + s * 12, 90, 4.2, 5.0), "#0D5A58")
    mouth = "M 42 98 Q 64 105 86 98 Q 64 122 42 98 Z"
    P(g, mouth, "plum", sh=False, bbox=(42, 98, 86, 111), gloss=False)
    for x in (52, 60, 68, 76):
        I(g, rpoly([(x - 3, 99), (x + 3, 99), (x, 108)], 0.8), "#FFFFFF", clip=mouth)
    I(g, "M 41 97.6 Q 64 105.6 87 97.6", INKC, w=3.0)
    I(g, "M 43 99 Q 64 120 85 99", INKC, w=2.2)
    for s in (-1, 1):
        L(g, f"M {64 + s * 22} 87 C {64 + s * 34} 82 {64 + s * 46} 88 {64 + s * 46} 101", 3.8, RAMP_GOLD_HORN, sh=True, flat=True)
        L(g, f"M {64 + s * 24} 94 C {64 + s * 32} 93 {64 + s * 37} 98 {64 + s * 36} 107", 3.0, RAMP_GOLD_HORN, sh=False, flat=True)


@sym("1f409", "dragon: a green Chinese-style long dragon facing left coiled in tapered S curves with gold horns, front and hind clawed legs, orange dorsal ridge, plated belly stripe and flame-tufted tail")
def _(g):
    pts = [(40, 40), (62, 36), (90, 34), (105, 52), (92, 72), (62, 74), (36, 82), (34, 100), (54, 110), (80, 106), (98, 92)]
    dense = _sample_catmull(pts, segs=6)

    def leg(x0, y0, x1, y1, ramp, sh, bend=3, w=(13, 9)):
        P(g, ribbon_d([(x0, y0), ((x0 + x1) / 2 - bend, (y0 + y1) / 2), (x1, y1)], *w), ramp, sh=sh, bbox=(x1 - 12, y0 - 8, x0 + 12, y1 + 10), gloss=False)
        for dx in (-6, 0, 6):
            L(g, f"M {x1} {y1 + 1} L {x1 + dx - 1} {y1 + 8}", 3.4, RAMP_GOLD_HORN, sh=False, flat=True)

    for t, side in ((0.10, -1), (0.19, -1), (0.28, -1), (0.37, -1), (0.66, 1), (0.75, 1), (0.83, 1), (0.91, 1)):
        k = round(t * (len(dense) - 1))
        (ax, ay), (cx, cy) = dense[k - 1], dense[k + 1]
        ln = math.hypot(cx - ax, cy - ay)
        nx, ny = -(cy - ay) / ln * side, (cx - ax) / ln * side
        off = (23 - 15 * t) / 2 - 2
        g.xf = mm(T(dense[k][0] + nx * off, dense[k][1] + ny * off), R(math.degrees(math.atan2(nx, -ny)), 0, 0))
        P(g, rpoly([(-7, 3), (1, -9), (7, 3)], 2.6), "orange", sh=False, bbox=(-7, -9, 7, 3))
        g.xf = None
    P(g, "M 94 96 C 92 84 98 78 104 76 C 103 80 105 82 108 81 C 108 74 113 68 119 66 C 117 74 122 80 118 90 C 114 99 104 102 94 96 Z",
      "orange", sh=True, bbox=(92, 66, 122, 102))
    P(g, "M 98 94 C 99 88 103 85 108 85 C 109 81 111 79 114 77 C 113 84 116 88 112 93 C 109 97 103 98 98 94 Z", "yellow", sh=False, flat=True)
    body = _taper_pts(dense, 23, 8)
    P(g, body, "green", sh=True, bbox=(22, 22, 118, 122), gloss=True, crown=0.62)
    I(g, smooth_d(pts), "#9CF568", w=4.6, op=0.7, clip=body)
    for i in range(8, len(dense) - 3, 2):
        (ax, ay), (x, y), (bx, by) = dense[i - 1], dense[i], dense[i + 1]
        n = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / n * 0.8, (by - ay) / n * 0.8
        nx, ny = -uy * 2.8, ux * 2.8
        I(g, rpoly([(x - nx - ux, y - ny - uy), (x + nx - ux, y + ny - uy), (x + nx + ux, y + ny + uy), (x - nx + ux, y - ny + uy)], 0.3), "#12A05F", op=0.75)
    leg(58, 74, 52, 90, "green", True)
    leg(92, 102, 100, 112, "green", True, bend=0, w=(12.4, 10.4))
    for d in ("M 40 24 C 48 10 58 8 66 12", "M 46 32 C 56 22 64 22 72 26"):
        L(g, d, 5.4, RAMP_GOLD_HORN, sh=True, flat=False)
    P(g, "M 38 22 C 52 20 60 26 64 34 C 58 34 56 36 60 44 C 52 42 50 44 50 52 C 42 46 36 40 38 22 Z", "orange", sh=True, bbox=(36, 20, 64, 52))
    head_d = ("M 7 38 C 6 29 15 27 22 29 C 24 19 32 14 42 16 C 54 18 58 28 55 38 C 52 50 40 52 30 50 "
              "C 20 52 8 48 7 38 Z")
    P(g, head_d, "green", sh=True, bbox=(7, 15, 57, 52), gloss=True, crown=0.68)
    I(g, "M 9 42 Q 22 49 36 43", INKC, w=2.6)
    I(g, rpoly([(15, 44), (20, 45.5), (17.5, 50)], 0.6), "#FFFFFF")
    I(g, "M 9 42 Q 22 49 36 43", INKC, w=2.6)
    eye(g, 38, 28, 6.0)
    L(g, "M 31 20 Q 38 16 46 20", 3.4, "lime", sh=False, flat=True)
    I(g, Shape().disc(13, 34, 1.9), "#0D5A58")
    L(g, "M 14 36 C 6 40 7 50 10 58", 3.0, RAMP_GOLD_HORN, sh=False, flat=True)
    L(g, "M 26 40 C 24 50 26 56 30 62", 3.0, RAMP_GOLD_HORN, sh=True, flat=True)


@sym("1f995", "sauropod: a green long-necked dinosaur in left-facing side view with a distinct rounded snout, sweeping tapered tail, darker back spots, ivory toenails, depth-shaded far legs and unified body")
def _(g):
    # Far-side legs (darker teal-green shifted slightly higher/left for crisp depth)
    for x in (48, 80):
        P(g, rr(x - 6, 78, 12, 29, 5), RAMP_FAR_GREEN, sh=False, bbox=(x - 6, 78, x + 6, 108))
    # Unified head with distinct snout + graceful neck + plump torso + sweeping tapered outward tail (ZERO drooping seam!)
    body_d = (
        "M 10 24 C 10 17 18 14 28 14 C 36 14 40 19 40 26 "
        "C 40 37 46 53.9 55 55.4 C 63 56.7 92 50 106 72 "
        "C 112 78 117 82 120 78 C 117 88 106 94 94 92 "
        "C 76 96 58 94 50 86 C 42 74 36 62 30 50 "
        "C 25 40 24 34 22 32 C 15 32 10 29 10 24 Z"
    )
    body = Shape().fill(body_d)
    for x in (58, 90):
        body.fill(rr(x - 7, 74, 14, 36, 6.5))
    P(g, body, "green", sh=True, bbox=(10, 14, 120, 110), gloss=True, crown=0.68)
    # Distinct head features: eye, snout nostril & friendly gentle smile
    eye_s(g, 25, 20, 2.8)
    I(g, Shape().disc(14, 22, 1.4), "#0D5A58")
    I(g, "M 13 27 Q 19 30 25 27", INKC, w=1.8)
    for cx, cy, k in ((66, 65, 1), (80, 62, 1), (92, 69, 1), (73, 72, 0.62), (103, 77.6, 0.66), (52.6, 60.4, 0.72), (43.6, 50.4, 0.64), (37.4, 39.6, 0.56)):
        I(g, ell(cx, cy, 4 * k, 3 * k), "#0D696B", op=0.48)
    for x in (58, 90):
        I(g, Shape().fill(ell(x - 3.7, 105.4, 1.5, 1.8)).fill(ell(x, 106.4, 1.6, 1.9)).fill(ell(x + 3.7, 105.4, 1.5, 1.8)), RAMP_CLAW["core"])


@sym("1f996", "T-Rex: a green tyrannosaur in left-facing side view with a filled dark mouth cavity and teeth, two tiny bent arms, smooth hip/thigh legs with ivory claws, tapered back stripes and a long tail")
def _(g):
    # Rear leg with proper footed ankle & warm-ivory claws (readable on #FFFFFF and #1E1F22!)
    P(g, rpoly([(44, 82), (42, 100), (30, 102), (30, 108), (60, 108), (62, 84)], 3), RAMP_FAR_GREEN, sh=False, bbox=(32, 82, 54, 108))
    for cx_ in (34, 39):
        P(g, rpoly([(cx_, 103), (cx_ - 3, 108), (cx_ + 2, 107)], 0.8), RAMP_CLAW, sh=False, bbox=(cx_ - 4, 102, cx_ + 3, 109))
    # Far tiny bent T-Rex arm peeking from chest
    L(g, "M 46 66 L 36 70 L 33 74", 4.6, RAMP_FAR_GREEN, sh=False, flat=True)
    # Unified tail + torso + neck + lower jaw + upper head silhouette (with filled burgundy mouth cavity!)
    # Draw dark burgundy mouth throat & pink tongue FIRST behind jaws so ZERO transparent gap cuts through!
    P(g, "M 19 36 L 54 36 L 54 58 L 19 54 Q 15 45 19 36 Z", "plum", sh=False, bbox=(14, 34, 54, 58), gloss=False)
    P(g, ell(32, 50, 12, 4.5), "tongue", sh=False, bbox=(20, 45, 44, 55), gloss=False)
    for k in range(4):
        x, y = bez((13, 39), (25, 44), (40, 48), (52, 48), 0.2 + k * 0.145)
        I(g, rpoly([(x - 2.8, y - 3), (x + 2.8, y - 3), (x + 0.2, y + 5.4)], 0.8), "#FFFFFF")
    # Unified body + sweeping tail + neck + jaws
    parts = [
        "M 74 50.7 C 84 60 108 70 119 95 C 120 98 117 97 114 95 C 100 90 88 89 72 91 Z",
        "M 40 48 C 52 38 74 44 84 62 C 89 78 80 96 64 98 C 54 99 47 95 44 87 C 39 76 38 60 40 48 Z",
        "M 8 26 C 8 14 26 8 43 10 C 57 12 62 23 59 36 C 58 42 56 46 52 48 C 40 48 25 44 13 39 C 9 37 8 32 8 26 Z",
        "M 16 46 C 26 51.4 40 53.4 51.5 47 L 56 47 C 54 62 34 65 21 58 C 14 54 9 48 11 45.5 C 12 44 14 45 16 46 Z",
        ell(66, 82, 14, 15),
        "M 55 84 L 53 101 C 51 105 43 105 42 109 C 42 112 45 113 48 113 H 67 C 72 113 73 109 72 104 L 79 84 Z",
    ]
    trex_body = Shape()
    for d in parts:
        trex_body = trex_body.fill(d)
    P(g, trex_body, "green", sh=True, bbox=(8, 8, 120, 113), gloss=True, crown=0.68)
    soft(g, "M 61 70 C 73 68 81 76 79 86 C 78 91 75 94 72 96 C 77 85 74 74 61 70 Z", "#0D696B", 0.26, 1.2, clip=" ".join(parts))
    back = ((74, 50.7), (84, 60), (108, 70), (119, 95))
    for t, ln in ((-0.18, 12), (0.02, 14), (0.21, 14), (0.4, 12), (0.58, 9.6), (0.75, 7)):
        (ax, ay), (x, y), (bx, by) = (bez(*back, t + e) if t > 0 else (74 + (t + e) * 62, 50.7 + (t + e) * 38) for e in (-0.02, 0, 0.02))
        n = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / n, (by - ay) / n
        at = lambda k, v: (x + ux * k * ln - uy * v * ln, y + uy * k * ln + ux * v * ln)
        I(g, ribbon_d([at(0, -0.12), at(-0.1, 0.45), at(-0.34, 0.95)], 4.4, 1), "#0D696B", op=0.42, clip=" ".join(parts))
    for cx_ in (46, 52, 58):
        P(g, rpoly([(cx_, 108), (cx_ - 3.5, 114), (cx_ + 2.2, 113)], 0.8), RAMP_CLAW, sh=False, bbox=(cx_ - 4, 108, cx_ + 3, 115))
    # Near tiny bent T-Rex arm extending forward from chest with tiny 2-finger hand
    L(g, "M 54 68 L 43 73 L 39 78", 5.2, "leaf", sh=True, flat=False)
    I(g, "M 39 78 L 35 79 M 39 78 L 37 82", "#0D5A58", w=1.8)
    eye_s(g, 41, 22, 3.4)
    I(g, Shape().disc(14, 23, 1.7), "#0D5A58")


@sym("1f433", "spouting whale: a blue whale in left-facing side view with an ice-blue shaded belly, graceful tailstock and flukes, and a two-armed water fountain")
def _(g):
    # Water fountain spout
    for s in (-1, 1):
        L(g, f"M 44 45 C {44 + s * 1} 26 {44 + s * 6} 13 {44 + s * 15} 14 C {44 + s * 22} 15 {44 + s * 25} 21 {44 + s * 26} 27", 5.2, "glass", sh=False, flat=False, bbox=(16, 10, 72, 48))
        I(g, f"M {44 + s * 0.6} 42 C {44 + s * 1.8} 27 {44 + s * 6.6} 14.2 {44 + s * 14.8} 15 C {44 + s * 21} 16 {44 + s * 23.6} 21 {44 + s * 24.6} 25.4", "#E6FCFF", w=1.6, op=0.8)
        P(g, drop_d(44 + s * 28, 33, 3.4), "glass", sh=False, bbox=(44 + s * 28 - 4, 28, 44 + s * 28 + 4, 38))
        P(g, drop_d(44 + s * 21, 36, 2.3), "glass", sh=False, bbox=(44 + s * 21 - 3, 32, 44 + s * 21 + 3, 40))
    P(g, drop_d(44, 12, 2.4), "glass", sh=False, bbox=(41, 8, 47, 16))
    # Unified whale body + graceful upward-curving tailstock + symmetric fanning flukes!
    whale_d = (
        "M 10 78 C 10 48 38 40 62 42 C 86 44 94 58 96 72 "
        f"{fluke_path(106, 59, 22, '107 67')} "
        "C 104 82 96 96 78 102 C 58 108 36 106 24 100 C 14 96 10 88 10 78 Z"
    )
    belly = "M 4 77.8 L 10 82 C 30 96 72 98 96 86 L 108 80 L 112 124 L 0 124 Z"
    P(g, whale_d, "blue", sh=True, clip=_but(belly), bbox=(10, 40, 120, 108), gloss=True, crown=0.7)
    # Cool ice-blue shaded belly clipped cleanly inside whale_d (separates cleanly on #FFFFFF!)
    P(g, belly, RAMP_ICE_BELLY, sh=False, clip=whale_d, bbox=(10, 82, 98, 108), gloss=False, crown=0.45)
    P(g, Shape().fill(ell(62, 84, 15, 7)).tf(R(-20, 62, 84)), "navy", sh=True, bbox=(46, 74, 78, 94), gloss=True)
    eye_s(g, 29, 70, 3.4)
    I(g, "M 14 82 Q 22 90 34 88", INKC, w=2.4)


@sym("1f40b", "whale: a big blue whale in left-facing side view with a tapered tailstock, balanced flukes, a mottled back and an ice-blue grooved throat clipped cleanly inside the body")
def _(g):
    # Unified sleek whale silhouette with tapered tail peduncle & balanced twin flukes!
    whale_d = (
        "M 8 80 C 8 50 34 38 62 40 C 84 42 94 56 98 68 "
        f"{fluke_path(106, 56, 20, '106 68')} "
        "C 102 84 90 100 68 106 C 48 110 30 108 18 100 C 10 95 8 88 8 80 Z"
    )
    belly = "M 0 78.4 L 8 84 C 28 98 72 100 98 84 L 110 76.6 L 114 124 L 0 124 Z"
    P(g, whale_d, "blue", sh=True, clip=_but(belly), bbox=(8, 36, 122, 110), gloss=True, crown=0.7)
    for x, y, rx, ry in ((40, 52, 4.4, 2.8), (52, 47.6, 2.8, 1.9), (54, 57.4, 3.4, 2.3), (67, 50.4, 4.8, 3), (79, 56.4, 3, 2.1), (73, 64, 4, 2.7), (86, 66.4, 3.8, 2.6)):
        I(g, ell(x, y, rx, ry), "#1558CC", op=0.42)
    # Ice-blue belly strictly clipped inside whale_d (crisp lower edge on #FFFFFF!)
    P(g, belly, RAMP_ICE_BELLY, sh=False, clip=whale_d, bbox=(8, 82, 100, 110), gloss=False, crown=0.45)
    # All baleen belly grooves strictly clipped inside whale_d (ZERO vertical seam at x=16!)
    for y in (91, 96, 101):
        I(g, f"M 6 {y - 1} Q 52 {y + 10} 104 {y - 4.6}", "#6E8EC4", w=1.6, op=0.68, clip=whale_d)
    P(g, Shape().fill(ell(58, 85, 16, 7)).tf(R(-24, 58, 85)), "navy", sh=True, bbox=(42, 74, 74, 96), gloss=True)
    eye_s(g, 24, 68, 3.4)
    I(g, "M 10 82 Q 20 86 34 82", INKC, w=2.4)


@sym("1f42c", "dolphin: an arching leaping bottlenose dolphin in left-facing view with a rounded forehead melon, protruding beak, swept crescent dorsal fin, tapered tailstock and sky-blue belly, clear of the water")
def _(g):
    # Unified arching leaping bottlenose dolphin: rounded melon (26,34) -> protruding bottlenose beak (10,48) -> swept crescent dorsal fin -> slender tapered tailstock -> swept flukes!
    dolph_d = (
        "M 10 47 C 10 43 16 42 21 41 C 22 30 34 22 48 24 C 54 24 60 27 64 30 "
        "C 68 20 76 14 82 14 C 78 22 76 30 78 36 "
        "C 92 46 102 64 106 82 "
        "C 111 76 118 72 120 74 C 118 82 114 86 108 87 "
        "C 112 92 112 98 106 98 C 102 94 100 90 99 86 "
        "C 84 74 70 62 56 54 C 44 56 30 56 20 52 C 13 52 10 50 10 47 Z"
    )
    belly = "M 4 48.9 L 14 50 C 32 52 46 50 58 48 C 72 56 88 71 99.3 86.3 L 88 124 L 0 124 Z"
    P(g, dolph_d, "blue", sh=True, clip=_but(belly, -0.6, 1.4), bbox=(10, 14, 120, 98), gloss=True, crown=0.68)
    # Soft sky-blue belly clipped strictly inside dolph_d (crisp contour on #FFFFFF!)
    P(g, belly, RAMP_ICE_BELLY, sh=False, clip=dolph_d, bbox=(14, 48, 104, 96), gloss=False, crown=0.45)
    # Smooth downward-sweeping pectoral flipper integrated into lower flank
    P(g, "M 47.6 50 C 44 62 45.6 73.6 56 76 C 58.4 68 58.4 58 55.4 50 C 53.6 45.4 49.2 45.4 47.6 50 Z", "blue", sh=True, bbox=(44, 46, 60, 76), gloss=False)
    eye_s(g, 31, 37, 2.8)
    I(g, "M 13 48 Q 22 50 30 46", INKC, w=2.0)


@sym("1facd", "orca: a sleek charcoal-black and white orca in left-facing side view with a unified swept dorsal fin, tapered tailstock, downward paddle flipper, crisp eye patch and flank saddle")
def _(g):
    # Single CRISP unified orca silhouette: sleek torso + backward-swept dorsal fin (ZERO seam!) + tapered tailstock + gracefully swept flukes!
    orca_d = (
        "M 8 76 C 8 52 30 42 54 42 "
        "C 58 28 65 16 74 14 C 72 26 73 36 78 44 "
        "C 90 50 98 62 104 72 "
        "C 109 64 114 56 118 54 C 118 64 115 70 110 74 "
        "C 116 76 120 80 118 88 C 112 86 106 82 102 78 "
        "C 90 92 72 102 48 104 C 28 104 14 96 10 88 C 8 84 8 80 8 76 Z"
    )
    belly_flank = (
        "M 4 75.4 L 10 80 C 26 90 48 92 62 84 C 72 74 84 70 92 75 "
        "C 90 84 80 92 67.5 100.6 L 62 124 L 0 124 Z"
    )
    # belly_flank inset by 1.5: the saddle turns back on itself, so a shifted copy would open a gap behind it
    under = "M 4 77 L 9.4 81.6 C 26 91.6 48 93.6 62.8 85.6 C 72.8 75.9 83 72.2 90.1 76.2 C 88 83.2 78.8 90.6 66.2 99.2 L 60 124 L 0 124 Z"
    P(g, orca_d, RAMP_ORCA, sh=True, clip=_but(under, 0, 0), bbox=(8, 14, 120, 104), gloss=False, crown=0.58)
    # Iconic white lower belly sweeping smoothly up into classic rear flank saddle patch (ice-blue shaded bottom so crisp on #FFFFFF!)
    rim_all(g, op=0.52, k=(2.4, 2.8), color="#B8C8FF")
    P(g, belly_flank, RAMP_ICE_BELLY, sh=False, clip=orca_d, bbox=(10, 70, 94, 106), gloss=False, crown=0.45)
    # Crisp oval white eye patch positioned accurately just behind & slightly above the eye!
    P(g, Shape().fill(ell(40, 56, 9.5, 4.8)).tf(R(-12, 40, 56)), "white_fur", sh=False, bbox=(30, 50, 50, 62), gloss=False)
    # Rounded downward-and-backward sweeping pectoral paddle flipper
    P(g, "M 36 80 C 38 94 48 104 58 102 C 58 92 54 84 46 78 Z", RAMP_ORCA, sh=True, bbox=(36, 78, 58, 104), gloss=False, crown=0.55)
    eye_s(g, 24, 64, 3.0)
    I(g, "M 10 78 Q 20 82 30 78", "#E6EEFF", w=1.6, op=0.45)


@sym("1f9ad", "seal: a streamlined curved grey seal in left-facing view with a unified smooth neck, a tapered rear lifting into two small hind flippers, short swept-back front flippers, plump muzzle pads and subtle whiskers")
def _(g):
    seal_d = (
        "M 24 44 C 24 28 42 22 52 30 C 58 36 60 48 66 56 "
        "C 73 67 82 79 95 80 L 99 90 "
        "C 93 100 86 106 68 106 C 50 106 34 104 24 88 C 18 76 22 58 24 44 Z"
    )
    P(g, "M 32 90 C 27 94 23 98 20.5 101.5 C 18.5 105 21 107 25 106.8 C 33 106.4 40 104 46 100 Z", RAMP_SEAL_FAR, sh=True, bbox=(18, 88, 46, 108))
    # Hind flippers and body are one silhouette so no seam shows at the ankle
    paddle = "M 90 80 C 100 80 105 76 113 76 C 121 76 125 81 123 86 C 120 92 106 91 90 90 Z"
    hind = Shape().fill(paddle).tf(R(-58, 96, 85)) + Shape().fill(paddle).tf(R(-8, 96, 85))
    belly = "M 10 66 L 14 72 C 26 90 54 99 92 97 L 104 96.4 L 96 124 L 0 124 Z"
    P(g, Shape().fill(seal_d) + hind, "fur_gray", sh=True, clip=_but(belly), bbox=(18, 22, 134, 122), gloss=True, crown=0.68)
    P(g, belly, "white_fur", sh=False, clip=seal_d, bbox=(18, 72, 100, 112), gloss=False, crown=0.45)
    for x, y in ((58, 60), (68, 71), (81, 84), (62, 81)):
        I(g, ell(x, y, 3.2, 2.4), "#5C678F", op=0.52, clip=seal_d)
    # The root fades into the coat: a closed outline at the shoulder reads as an arm
    fin_d = "M 42 87 C 49 85 55 89 59.5 95 C 63 99.5 67 102 70.5 104.5 C 73 107 71.5 109 68 109 C 57 109.4 47 106 43 98 C 41 94 40.5 90 42 87 Z"
    fid = g.i("fin")
    g.defs.append(f'<linearGradient id="{fid}" gradientUnits="userSpaceOnUse" x1="47" y1="85" x2="64" y2="109"><stop offset="0%" stop-color="#A3AED6" stop-opacity="0" /><stop offset="38%" stop-color="#94A0CC" /><stop offset="100%" stop-color="#707CAE" /></linearGradient>')
    g.layer("fin", f'<path d="{fin_d}" fill="url(#{fid})" />')
    # Cute plump seal muzzle pads, glossy nose, big eyes & fine subtle whiskers
    P(g, ell(29.5, 48, 9, 6.4), "white_fur", sh=False, bbox=(20, 41, 39, 55), gloss=False)
    P(g, ell(24, 44.6, 3.9, 2.9), "fur_dark", sh=False, bbox=(20, 41, 28, 48))
    eye(g, 37, 36.5, 4.6)
    I(g, "M 24.5 51 Q 29 53.6 34 50.4", INKC, w=2.0)
    whiskers_side(g, 34, 48.5, 10, 3.4, col="#4A3B61", op=0.55)


def fluke_path(x, y, rot, end):
    """Whale-tail lobes around (x, y) turned by rot degrees, continuing the body path and landing on `end`."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    at = lambda dx, dy: f"{f(x + dx * c - dy * s)} {f(y + dx * s + dy * c)}"
    return (f"C {at(-3, -7)} {at(-7, -10)} {at(-13, -12)} C {at(-21, -15)} {at(-19, -25)} {at(-11, -23)} "
            f"C {at(-5, -22)} {at(-1.5, -19)} {at(0, -16)} C {at(1.5, -19)} {at(5, -22)} {at(11, -23)} "
            f"C {at(19, -25)} {at(21, -15)} {at(13, -12)} C {at(7, -10)} {at(3, -7)} {end}")


def fish_shape(g, ramp, belly=None, stripes=None, rx=40, ry=24, tail_c=None, cx=58, cy=64, fin=None, size=1.0):
    P(g, f"M {cx + rx - 8} {cy} L {cx + rx + 18} {cy - 22} C {cx + rx + 13} {cy - 6} {cx + rx + 13} {cy + 6} {cx + rx + 18} {cy + 22} Z", tail_c or ramp, sh=True, bbox=(cx + rx - 8, cy - 22, cx + rx + 18, cy + 22))
    if fin:
        P(g, rpoly([(cx - 10, cy - ry + 4), (cx + 14, cy - ry - 14), (cx + 22, cy - ry + 6)], 4), fin, sh=True)
    cl = ell(cx, cy, rx, ry)
    P(g, cl, ramp, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), gloss=True, crown=0.7)
    if belly:
        P(g, ell(cx, cy + ry * 0.5, rx * 0.9, ry * 0.5), belly, sh=False, clip=cl, bbox=(cx - rx, cy, cx + rx, cy + ry), gloss=False, crown=0.45)
    eye_s(g, cx - rx * 0.6, cy - ry * 0.2, 3.6)
    I(g, f"M {cx - rx + 6} {cy + 4} Q {cx - rx + 12} {cy + 8} {cx - rx + 18} {cy + 4}", INKC, w=2.2)
    return cl


@sym("1f41f", "fish: a blue fish in left-facing side view with an ice-blue shaded belly crisp on light mode, a gill cover, scale arcs, and a dorsal fin and fan tail with fin rays")
def _(g):
    P(g, "M 92 58 L 114 42 C 119 39 122 43 120 48 C 115 57 115 71 120 80 C 122 85 119 89 114 86 L 92 70 Z", "teal", sh=True, bbox=(92, 40, 121, 88))
    P(g, rpoly([(48, 44), (72, 25), (80, 46)], 5), "navy", sh=True)
    I(g, "M 100 63 L 113 51.4 M 100 64 H 113.4 M 100 65 L 113 76.6", "#0B7F9C", w=2, op=0.5)
    I(g, "M 63 41 L 68 33 M 70 42 L 72 33.6", "#191C66", w=2, op=0.6)
    body_d = ("M 16 64 C 16 48 36 39 58 39 C 76 39 86 56 100 59 C 103 61 103 67 100 69 C 86 72 76 89 58 89 "
              "C 36 89 16 80 16 64 Z")
    belly = "M 18 80 C 18 72.3 35.9 66 58 66 C 80.1 66 98 72.3 98 80 C 98 87.7 80.1 94 58 94 C 35.9 94 18 87.7 18 80 Z"
    P(g, body_d, "blue", clip=_but(belly), bbox=(16, 39, 103, 89), gloss=True, crown=0.7)
    P(g, belly, RAMP_ICE_BELLY, sh=False, clip=body_d, bbox=(16, 64, 98, 90), gloss=False, crown=0.45)
    for x, y in ((52, 50), (66, 50), (80, 56), (59, 61), (73, 62)):
        I(g, arc(x - 4, y, 6, -55, 55), "#E6FCFF", w=2.4, op=0.75, clip=body_d)
    eye_s(g, 31, 58, 4.0)
    I(g, "M 40.6 47.6 Q 46.4 56.6 42 64.2", "#1750C4", w=2.2, op=0.55, clip=body_d)
    I(g, "M 17 68 Q 23 73 30 69", INKC, w=2.2, clip=body_d)
    P(g, Shape().fill(ell(52, 73, 11, 5.5)).tf(R(20, 52, 73)), "blue", sh=True)


@sym("1f420", "tropical fish: a yellow-orange angelfish in left-facing side view with shaded cream and blue vertical stripes, an orange side fin, tall rayed dorsal and anal fins and a rayed fan tail")
def _(g):
    P(g, rpoly([(56, 36), (80, 8), (86, 40)], 4), "orange", sh=True)
    P(g, rpoly([(56, 92), (78, 118), (86, 90)], 4), "orange", sh=True)
    I(g, "M 68.6 35 L 76.6 19.4 M 76 35 L 80 22 M 68.6 95 L 75.4 108.6 M 76 95 L 78.2 105", "#C73A1C", w=2, op=0.5)
    cl = fish_shape(g, "yellow", None, rx=36, ry=30, tail_c="orange", cx=56)
    I(g, "M 93.6 62 L 103.6 52.4 M 93.6 64 H 103.6 M 93.6 66 L 103.6 75.6", "#C73A1C", w=2, op=0.5)
    for x in (42, 60, 76):
        I(g, f"M {x} 34 Q {x + 6} 64 {x} 94", "#FFF8E8", w=5.6, clip=cl, op=0.92)
        I(g, f"M {x + 6} 34 Q {x + 12} 64 {x + 6} 94", "#2EA6FF", w=2.6, clip=cl, op=0.9)
    # Soft warm golden-amber bottom & top contour shading over stripes so contour stays unbroken on #FFFFFF!
    soft(g, "M 20 84 Q 56 102 92 84 L 92 98 H 20 Z", "#E37A1E", 0.36, 3.0, clip=cl)
    soft(g, "M 20 34 Q 56 26 92 34 L 92 38 Q 56 32 20 38 Z", "#F2A52C", 0.25, 1.8, clip=cl)
    P(g, Shape().fill(ell(54, 72, 10, 5.4)).tf(R(24, 54, 72)), "orange", sh=True)


@sym("1f421", "blowfish: a round puffed-up yellow-orange pufferfish in left-facing side view ringed with short orange spikes that grow from under the skin, with a big glossy eye, a small fin, a pale belly, a pursed mouth and a fan tail on a short thick root")
def _(g):
    P(g, "M 95 55 C 104 59 111 55 118 46.6 C 120.4 44 123.6 45.6 123 49 C 121 59 121 69 123 79 C 123.6 82.4 120.4 84 118 81.4 C 111 73 104 69 95 73 Z", "orange", sh=True)
    I(g, "M 103 62 Q 111 60 117 54 M 104 64 H 117.4 M 103 66 Q 111 68 117 74", "#C73A1C", w=2, op=0.5)
    # the spikes root under the skin; none sits where the tail does
    for i in range(1, 18):
        a = math.radians(i * 20)
        ca, sa = math.cos(a), math.sin(a)
        P(g, rpoly([(60 + 36 * ca - 4.8 * sa, 64 + 36 * sa + 4.8 * ca), (60 + 36 * ca + 4.8 * sa, 64 + 36 * sa - 4.8 * ca), (60 + 53 * ca, 64 + 53 * sa)], 1), "orange", sh=False, flat=True)
    P(g, circ(60, 64, 42), "yellow", bbox=(18, 22, 102, 106), gloss=True, crown=0.7)
    P(g, ell(60, 86, 32, 14), "cream", sh=False, clip=circle_d(60, 64, 42), flat=True)
    for deg, r_ in ((-116, 27), (-90, 27), (-64, 27), (-38, 27), (-12, 27), (-72, 13), (-28, 14)):
        ca, sa = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        x, y = 60 + r_ * ca, 64 + r_ * sa
        I(g, rpoly([(x - 2.7 * sa, y + 2.7 * ca), (x + 2.7 * sa, y - 2.7 * ca), (x + 8.4 * ca, y + 8.4 * sa)], 0.9), "#F2901F", op=0.85)
    eye(g, 40, 54, 7.5)
    P(g, ell(26, 71, 5.6, 6.8), "rose", sh=True, bbox=(20, 64, 32, 78))
    I(g, ell(25.4, 71, 2.0, 3.0), INKC)
    P(g, Shape().fill(ell(62, 74, 10, 6)).tf(R(30, 62, 74)), "orange", sh=True)
    blush(g, 36, 76, 6, 3.6)


@sym("1f988", "shark: a medium slate-blue shark in left-facing side view with a unified swept dorsal fin, tapered tailstock, ice-blue belly, dark mouth with crisp teeth and gill slits")
def _(g):
    # Unified sleek shark body + seamlessly merged curved dorsal fin + tapered tailstock + crescent tail inside x<=118!
    shark_d = (
        "M 8 74 C 24 54 42 46 56 46 "
        "C 60 32 66 18 74 14 C 75 28 78 40 82 48 "
        "C 90 54 96 60 102 64 "
        "C 109 54 115 44 118 36 C 115 54 115 70 118 90 "
        "C 110 84 104 78 98 76 "
        "C 78 92 48 98 22 88 C 14 84 10 79 8 74 Z"
    )
    belly = "M 0 73 L 8 78 C 34 94 70 96 98 76 L 104 124 L 0 124 Z"
    P(g, shark_d, RAMP_SHARK, sh=True, clip=_but(belly), bbox=(8, 14, 118, 98), gloss=True, crown=0.65)
    # Cool ice-blue underbelly strictly clipped inside shark_d (crisp contour on #FFFFFF!)
    P(g, belly, RAMP_ICE_BELLY, sh=False, clip=shark_d, bbox=(8, 74, 100, 98), gloss=False, crown=0.45)
    # Swept pectoral fin
    P(g, "M 54 82 C 62 94 72 106 78 106 C 78 96 76 86 70 80 Z", RAMP_SHARK, sh=True, bbox=(54, 80, 78, 106), gloss=False)
    for x in (40, 45, 50):
        I(g, f"M {x} 62 q 2.5 7 0 13", "#364A70", w=1.9, op=0.72)
    mouth_d = "M 12 77 Q 26 81 41 77 Q 29 93 12 77 Z"
    P(g, mouth_d, "plum", sh=False, bbox=(12, 77, 41, 90), gloss=False)
    for x in (18, 24.5, 31):
        I(g, rpoly([(x - 2.6, 78), (x + 2.6, 78), (x, 84.5)], 0.5), "#FFFFFF", clip=mouth_d)
    I(g, "M 11 76.6 Q 26 81.6 42 76.6", INKC, w=2.4)
    eye_s(g, 24, 68, 3.0)


@sym("1f419", "octopus: a purple octopus with a tall rounded domed head mottled with darker spots, glossy eyes, rosy blush and gracefully S-curved tapered tentacles staying cleanly inside the safe zone")
def _(g):
    left = (
        [(34, 72), (22, 82), (14, 94), (13, 105), (20, 108)],
        [(43, 76), (34, 90), (28, 103), (30, 113), (36, 112)],
        [(52, 78), (46, 94), (43, 107), (45, 115), (50, 114)],
        [(60, 78), (58, 94), (57, 106), (58.5, 116)],
    )
    for pts in left + tuple([(128 - x, y) for x, y in p] for p in left):
        dense = _sample_catmull(pts, segs=5)
        P(g, _taper_pts(dense, 9.6, 4.6), "purple", sh=True, bbox=(8, 68, 120, 120), gloss=False, crown=0.58)
        for idx in (6, 10, 14):
            if idx < len(dense):
                I(g, Shape().disc(*dense[idx], 1.6), "#F0C8FF", op=0.88)
    # Taller, rounder bulbous octopus mantle raised to cy=46 (y=14..78)
    mantle = "M 24 54 C 22 14 106 14 104 54 C 102 74 86 80 64 80 C 42 80 26 74 24 54 Z"
    P(g, mantle, "purple", sh=True, bbox=(22, 14, 106, 80), gloss=True, crown=0.7)
    for x, y, rx, ry in ((48, 33.4, 5.2, 3.8), (61.4, 30, 3, 2.3), (77, 32.6, 5.8, 4.1), (64, 39.6, 3.6, 2.7), (91.6, 41.6, 2.9, 3.4), (36.4, 42.6, 2.7, 3.3)):
        I(g, ell(x, y, rx, ry), "#5A1FC4", op=0.42)
    eyes(g, 54, 17, 8.0)
    I(g, "M 53 69 Q 64 76 75 69", INKC, w=3.0)
    for x in (37, 91):
        soft(g, ell(x, 65, 7.5, 4.5), "#FF6BA6", 0.4, 1.6, clip=mantle)


@sym("1f41a", "spiral shell: a warm sand sea-snail shell tilted with its tip to the upper right, plump whorls tapering up the spire, a terracotta spiral band and a wide rose opening framed by a cream lip")
def _(g):
    # Built upright on x=64, then tilted; P() applies g.xf to geometry only, so the key light stays at 315 degrees
    g.xf = mm(T(5, 1), mm(R(35, 64, 64), S(1.08, 1.08, 64, 64)))
    band = "#C4623F"
    body = ("M 64 48 C 88 48 101 63 100 82 C 99 98 87 108 76 116 C 71 120 64 119 60 115 "
            "C 48 109 29 100 28 82 C 27 63 42 48 64 48 Z")
    P(g, body, RAMP_SHELL_WARM, sh=True, bbox=(28, 48, 100, 118), gloss=True, crown=0.6)
    I(g, "M 24 78 Q 60 92 104 68", band, w=6, op=0.7, clip=body)
    # Largest whorl first: each smaller one then drops its contact shadow on the whorl below, which draws the suture
    for cy, rx, ry, w in ((54, 27, 15, 4.6), (38, 19, 11.5, 3.6), (25, 12.5, 8.5, 2.8), (13, 7.5, 9, 0)):
        d = ell(64, cy, rx, ry) if w else "M 56.5 17 C 57 11 60.5 4 64 4 C 67.5 4 71 11 71.5 17 C 71 22 57 22 56.5 17 Z"
        P(g, d, RAMP_SHELL_WARM, sh=True, bbox=(64 - rx, cy - ry, 64 + rx, cy + ry), gloss=False, crown=0.6)
        if w:
            I(g, f"M {64 - rx - 2} {cy + 1} Q 62 {cy + ry * 0.75} {64 + rx + 2} {cy - ry * 0.3}", band, w=w, op=0.7, clip=d)
    P(g, "M 58 66 C 74 60 92 68 93 84 C 94 99 82 111 73 117 C 65 117 55 106 51 94 C 47 82 49 70 58 66 Z",
      "cream", sh=True, bbox=(48, 62, 94, 117), gloss=False, crown=0.5)
    mouth = "M 62 71 C 74 67 87 73 87 85 C 87 97 78 106 72 111 C 66 109 59 101 56 92 C 53 82 55 74 62 71 Z"
    P(g, mouth, RAMP_APERTURE, sh=False, bbox=(54, 69, 88, 111), gloss=False, crown=0.0)
    # The throat is a one-sided blurred shadow: a hard inner ring turns the opening into an eye
    soft(g, "M 60 66 C 78 62 92 72 90 90 C 84 80 74 78 66 84 C 60 90 60 98 62 104 C 50 94 48 74 60 66 Z", "#3B1A2E", 0.85, 2.6, clip=mouth)
    g.xf = None


def pincer_d(cx, s):
    return (
        f"M {f(cx)} 34 "
        f"C {f(cx + s * 13)} 32 {f(cx + s * 15)} 18 {f(cx + s * 4)} 10 "
        f"C {f(cx + s * 7)} 16 {f(cx + s * 5)} 22 {f(cx + s * 1)} 23 "
        f"C {f(cx - s * 3)} 22 {f(cx - s * 6)} 16 {f(cx - s * 3)} 11 "
        f"C {f(cx - s * 12)} 19 {f(cx - s * 11)} 32 {f(cx)} 34 Z"
    )


@sym("1f980", "crab: a red crab seen from above with a speckled shell, organic rounded open pincer claws, stalked glossy eyes, symmetrical cheek blushes and three cleanly separated curved legs per side")
def _(g):
    # Three cleanly separated curved jointed red crab legs per side (ZERO fused A-frame ladder truss!)
    for s in (-1, 1):
        legs_d = [
            f"M {64 + s * 28} 72 Q {64 + s * 46} 70 {64 + s * 54} 82",
            f"M {64 + s * 26} 82 Q {64 + s * 44} 86 {64 + s * 51} 100",
            f"M {64 + s * 22} 91 Q {64 + s * 36} 98 {64 + s * 41} 113",
        ]
        for ld in legs_d:
            L(g, ld, 5.2, "red", sh=True, flat=False)
        # Claw arm & organic rounded open pincer claw
        L(g, f"M {64 + s * 28} 60 C {64 + s * 44} 54 {64 + s * 46} 40 {64 + s * 40} 30", 7, "red", sh=True, flat=False)
        cx = 64 + s * 40
        claw = pincer_d(cx, s)
        P(g, claw, "red", sh=True, bbox=(min(cx - 14, cx + 14), 10, max(cx - 14, cx + 14), 35), gloss=True, crown=0.65)
        L(g, f"M {64 + s * 11} 50 V 39", 3.6, "red", sh=False, flat=True)
    # Wide domed crab shell, over the stalk roots
    P(g, ell(64, 74, 37, 27), "red", bbox=(27, 47, 101, 101), gloss=True, crown=0.7)
    for x, y, rx, ry in ((0, 55, 3.6, 2.4), (9, 58.6, 2.1, 1.6), (18, 57.4, 2.9, 2.1)):
        for s in (-1, 1) if x else (1,):
            I(g, ell(64 + s * x, y, rx, ry), "#A8122F", op=0.42)
    # Stalked glossy eyes with crisp white_fur globes
    for s in (-1, 1):
        P(g, circ(64 + s * 11, 37, 6), "white_fur", sh=False, hem=True, bbox=(64 + s * 11 - 6, 31, 64 + s * 11 + 6, 43))
        I(g, Shape().disc(64 + s * 11, 37, 3), INKC)
        I(g, Shape().disc(64 + s * 11 - 1.0, 36, 1.0), "#FFFFFF")
    I(g, "M 53 74 Q 64 82 75 74", INKC, w=2.6)
    # Clean symmetrical soft cheek blushes (no asymmetrical stray dots!)
    blush(g, 45, 72, 6, 3.6, "#FF9A8A", 0.55)
    blush(g, 83, 72, 6, 3.6, "#FF9A8A", 0.55)


@sym("1f99e", "lobster: a red lobster seen from above with two big pincer claws, antennae, six firmly attached walking legs, a grooved carapace, segmented tail with a ribbed fan and sparkling eyes")
def _(g):
    L(g, "M 56 34 Q 44 16 28 12 M 72 34 Q 84 16 100 12", 2.6, "red", sh=False, flat=True)
    for s in (-1, 1):
        L(g, f"M {64 + s * 14} 58 C {64 + s * 36} 56 {64 + s * 42} 40 {64 + s * 44} 30", 7, "red", sh=True, flat=False)
        cx = 64 + s * 42
        P(g, Shape().fill(pincer_d(cx, s)).tf(mm(R(s * 8, cx, 24), S(1.05, 1.4, cx, 24))), "red", sh=True, gloss=True)
        # All 6 walking legs extended deeply inward to x=56 / x=72 BEHIND body so ZERO gap appears!
        for k in range(3):
            L(g, f"M {64 + s * 8} {64 + k * 8} L {64 + s * 34} {74 + k * 10}", 3.8, "red", sh=False, flat=True)
    P(g, ell(64, 50, 20, 26), "red", bbox=(44, 24, 84, 76), gloss=True)
    I(g, "M 64 44 V 68 M 53.4 42 Q 59.4 52 54.4 64 M 74.6 42 Q 68.6 52 73.6 64", "#A8122F", w=2, op=0.5)
    for k in range(4):
        P(g, rr(52, 70 + k * 11, 24, 12, 5), "red", sh=(k == 0), gloss=False)
    P(g, Shape().fill(ell(52, 116, 10, 7)).fill(ell(64, 118, 10, 7)).fill(ell(76, 116, 10, 7)), "red", sh=True)
    I(g, "M 54.6 114 L 46.6 118.6 M 60.6 115 L 58.6 120.4 M 67.4 115 L 69.4 120.4 M 73.4 114 L 81.4 118.6", "#A8122F", w=1.9, op=0.5)
    for s in (-1, 1):
        ex = 64 + s * 9
        I(g, Shape().disc(ex, 30, 3.0), INKC)
        I(g, Shape().disc(ex - 1.0, 29.0, 1.1), "#FFFFFF", op=0.92)


RAMP_SHRIMP_LEG = dict(highlight="#FF9A50", core="#F0702E", falloff="#D9501F", deep="#A83218", bounce="#FF8A5C")


@sym("1f990", "shrimp: a coral-orange curled shrimp in left-facing side view with a row of five short swimming legs along its inner curve, two long antennae, a segmented body that tapers to a point in the middle of a red tail fan")
def _(g):
    # Cohesive warm coral-orange antennae
    L(g, "M 28 38 C 18 24 14 14 10 10", 2.4, "orange", sh=False, flat=True)
    L(g, "M 26 42 C 16 32 10 26 8 24", 2.0, "orange", sh=False, flat=True)
    spine = ((33, 44), (68, 8), (124, 58), (46, 105))
    # row of short swimming legs, rooted under the inner edge of the body
    for t, ln in ((0.3, 9), (0.45, 9), (0.6, 10), (0.695, 10.4), (0.78, 9)):
        (ax, ay), (x, y), (bx, by) = bez(*spine, t - 0.02), bez(*spine, t), bez(*spine, t + 0.02)
        n = math.hypot(bx - ax, by - ay)
        ux, uy, h = (bx - ax) / n, (by - ay) / n, (32 - 28 * t) / 2 - 3
        at = lambda a, b: f"{f(x - uy * a + ux * b)} {f(y + ux * a + uy * b)}"
        L(g, f"M {at(h, 0)} Q {at(h + ln * 0.6, 0.6)} {at(h + ln, 3)}", 3.8, RAMP_SHRIMP_LEG, sh=False, flat=True)
    body = ribbon_d(bez_pts(*spine, 24), 32, 4)
    fan = ("M 64 95 C 56 96 44 86 36 91 C 30 96 33 103 41 104 C 32 106 31 116 40 117 C 45 118 48 115 51 113 "
           "C 48 121 57 125 63 119 C 69 113 72 108 72 102 C 72 97 69 94.4 64 95 Z")
    P(g, fan, "red", sh=True, bbox=(30, 86, 74, 123), gloss=False)
    I(g, "M 56 96.6 L 41 94 M 66 108 L 57 117", "#FFD0C0", w=2.2, op=0.75, clip=fan)
    P(g, body, "orange", sh=True, bbox=(16, 20, 110, 112), gloss=True, crown=0.7)
    # Clean single curved segment stripes (fixed bottom stripe — no U-loop!)
    for d in (
        "M 72 16 C 70 38 63 52 58 62",
        "M 98 25 C 85 50 75 61 68 68",
        "M 98 58 C 88 68 80 74 72 78",
        "M 96 76 C 87 83 78 88 58 95",
    ):
        I(g, d, "#FFD0C0", w=4.2, op=0.85, clip=body)
        I(g, d, "#C93B2B", w=1.6, op=0.45, clip=body)
    P(g, ell(29, 45, 21, 20), "orange", sh=False, bbox=(16, 26, 50, 62), gloss=True, clip=body)
    I(g, "M 37 17 Q 56 40 45 60", "#C93B2B", w=1.8, op=0.45, clip=body)
    eye_s(g, 28, 40, 3.6)


@sym("1f991", "squid: a pink-purple squid with classic triangular arrow side fins, a rounded collar base, big glossy eyes and gracefully S-curved tapered tentacles")
def _(g):
    # Gracefully S-curved tapered tentacles ALL rooted cleanly inside x=48..80 BEHIND the rounded collar!
    tent_specs = [
        ([(50, 76), (40, 90), (34, 102), (38, 112)], 5.6, 2.2, "purple"),
        ([(55, 78), (50, 94), (48, 106), (52, 114)], 5.6, 2.2, "pink"),
        ([(61, 79), (59, 94), (60, 108), (58, 115)], 5.6, 2.2, "purple"),
        ([(67, 79), (69, 94), (68, 108), (70, 115)], 5.6, 2.2, "pink"),
        ([(73, 78), (78, 94), (80, 106), (76, 114)], 5.6, 2.2, "purple"),
        ([(78, 76), (88, 90), (94, 102), (90, 112)], 5.6, 2.2, "pink"),
    ]
    for pts, w0, w1, rmp in tent_specs:
        P(g, _taper_pts(_sample_catmull(pts, segs=4), w0, w1), rmp, sh=False, bbox=(30, 74, 98, 118), gloss=False)
    for s in (-1, 1):
        fpts = [(64 + s * 14, 75), (64 + s * 28, 86), (64 + s * 36, 98), (64 + s * 35, 108)]
        arm = Shape().fill(_taper_pts(_sample_catmull(fpts, segs=4), 4.8, 4.0))
        arm = arm.fill(ell(64 + s * 35.6, 109, 4.8, 9.4))
        P(g, arm, "pink", sh=False, bbox=(22, 74, 106, 120), gloss=False)
        for y in (104, 110):
            I(g, Shape().disc(64 + s * 36, y, 1.5), "#FBD6FF")
    # Classic triangular arrow squid fins flanking the pointed apex (consistent 315-degree lighting, NOT floppy ears!)
    P(g, "M 64 8 L 96 32 C 88 38 78 36 74 30 Z", "purple", sh=True, bbox=(32, 8, 96, 38), gloss=False)
    P(g, "M 64 8 L 32 32 C 40 38 50 36 54 30 Z", "purple", sh=True, bbox=(32, 8, 96, 38), gloss=False)
    # Pointed squid mantle transitioning cleanly into a rounded head/collar base beneath eyes (ZERO flat horizontal chop!)
    mantle = "M 64 6 C 90 22 90 58 84 74 C 78 82 50 82 44 74 C 38 58 38 22 64 6 Z"
    P(g, mantle, "pink", sh=True, bbox=(38, 6, 90, 82), gloss=True, crown=0.7)
    eyes(g, 64, 15, 7.2)
    for x, y in ((64, 24), (56, 36), (72, 36), (64, 46)):
        I(g, Shape().disc(x, y, 2.4), "#E6BAFF", op=0.8)


@sym("1f9aa", "oyster: an open fluted fan-shaped bivalve oyster shell with scalloped upper and lower halves and a pearly lilac interior cradling a luminous white pearl")
def _(g):
    upper = "M 64 82 C 38 78 20 62 18 46 C 18 34 26 26 36 28 C 40 16 52 12 64 18 C 76 12 88 16 92 28 C 102 26 110 34 110 46 C 108 62 90 78 64 82 Z"
    P(g, upper, "rock", sh=True, bbox=(18, 12, 110, 82), gloss=True, crown=0.6)
    inner_u = "M 64 78 C 42 74 28 60 27 47 C 28 38 34 32 42 33 C 46 24 55 21 64 26 C 73 21 82 24 86 33 C 94 32 100 38 101 47 C 100 60 86 74 64 78 Z"
    P(g, inner_u, "pearl", hem=True, sh=False, bbox=(26, 20, 102, 78), gloss=True, crown=0.5)
    soft(g, ell(64, 52, 30, 18), "#E6BAFF", 0.45, 3.5, clip=inner_u)
    for a in (-44, -22, 0, 22, 44):
        rad = math.radians(a - 90)
        I(g, f"M 64 76 L {f(64 + 44 * math.cos(rad))} {f(76 + 44 * math.sin(rad))}", "#7E88B5", w=1.8, op=0.45, clip=inner_u)
    lower = "M 14 72 C 12 60 26 56 38 60 C 48 56 80 56 90 60 C 102 56 116 60 114 72 C 110 100 88 114 64 114 C 40 114 18 100 14 72 Z"
    P(g, lower, "rock", sh=True, bbox=(14, 56, 114, 114), gloss=True, crown=0.5)
    # One path: separate translucent ribs add up to a dot at the hinge
    I(g, " ".join(f"M 64 112 L {f(64 + 44 * math.cos(math.radians(a + 90)))} {f(112 - 36 * math.sin(math.radians(a + 90)))}" for a in (-42, -20, 0, 20, 42)),
      "#3C3258", w=2.0, op=0.35, clip=lower)
    cup = ell(64, 78, 42, 18)
    P(g, cup, "pearl", hem=True, sh=False, bbox=(22, 60, 106, 96), gloss=True, crown=0.5)
    soft(g, ell(64, 80, 32, 12), "#E6BAFF", 0.55, 3, clip=cup)
    P(g, circ(64, 72, 15.5), "pearl", hem=True, sh=True, bbox=(48, 56, 80, 88), gloss=True, crown=0.9)
    HL(g, arc(64, 72, 9.5, 200, 255), 3.4, 0.95)
