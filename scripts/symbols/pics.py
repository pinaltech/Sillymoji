"""Reusable pictogram parts (all return Shape, authored around the tile centre 64,64)."""
import math
import re
from symlib import *


def head_pts(hl, hw, r):
    """Triangle pointing +x with tip at the origin; vertices pulled in by r/2 so the round join lands on the box."""
    return [(-r / 2, 0), (-hl + r / 2, -(hw - r / 2)), (-hl + r / 2, hw - r / 2)]


def harrow(L=66, hw=22, hl=26, sw=10, both=False, r=9):
    """Right-pointing arrow centred on the origin."""
    sh = Shape()
    x1 = L / 2
    x0 = -L / 2
    sh.line(x0 + (hl - 4 if both else sw / 2), 0, x1 - hl + 5, 0, sw)
    sh.poly([(x1 + p[0], p[1]) for p in head_pts(hl, hw, r)], r=r)
    if both:
        sh.poly([(x0 - p[0], p[1]) for p in head_pts(hl, hw, r)], r=r)
    return sh


def at(shape, cx=64, cy=64, ang=0, sc=1.0):
    return shape.tf(mm(T(cx, cy), mm(R(ang, 0, 0), S(sc))))


def head_at(x, y, ang, hl=24, hw=21, r=9):
    """Arrow head with its tip at (x,y) pointing at angle ang (deg, clockwise from +x)."""
    return at(Shape().poly(head_pts(hl, hw, r), r=r), x, y, ang)


def tri_round(cx, cy, R_, ang, r=8):
    pts = [(cx + R_ * math.cos(math.radians(ang + 120 * i)), cy + R_ * math.sin(math.radians(ang + 120 * i))) for i in range(3)]
    return rpoly(pts, r)


def cross_d(cx, cy, a, b, r=2):
    """Plus sign with arm half-length a and half-thickness b."""
    pts = [(cx - b, cy - a), (cx + b, cy - a), (cx + b, cy - b), (cx + a, cy - b), (cx + a, cy + b), (cx + b, cy + b),
           (cx + b, cy + a), (cx - b, cy + a), (cx - b, cy + b), (cx - a, cy + b), (cx - a, cy - b), (cx - b, cy - b)]
    return rpoly(pts, r)


def man(cx, top, s=1.0):
    sh = Shape()
    sh.disc(cx, top + 7.5 * s, 7.4 * s)
    sh.rrect(cx - 8.2 * s, top + 18 * s, 16.4 * s, 23 * s, 5 * s)
    sh.stroke(f"M {f(cx - 14.2 * s)} {f(top + 22 * s)} L {f(cx - 14.2 * s)} {f(top + 38 * s)}", 5.6 * s)
    sh.stroke(f"M {f(cx + 14.2 * s)} {f(top + 22 * s)} L {f(cx + 14.2 * s)} {f(top + 38 * s)}", 5.6 * s)
    # legs start inside the torso, flush with its sides, so the hip has no pinched seam
    sh.stroke(f"M {f(cx - 4.7 * s)} {f(top + 35 * s)} L {f(cx - 4.7 * s)} {f(top + 59 * s)}", 7 * s)
    sh.stroke(f"M {f(cx + 4.7 * s)} {f(top + 35 * s)} L {f(cx + 4.7 * s)} {f(top + 59 * s)}", 7 * s)
    return sh


def woman(cx, top, s=1.0):
    sh = Shape()
    sh.disc(cx, top + 7.5 * s, 7.4 * s)
    sh.fill(rpoly([(cx - 5 * s, top + 18 * s), (cx + 5 * s, top + 18 * s), (cx + 15 * s, top + 44 * s), (cx - 15 * s, top + 44 * s)], 4 * s))
    sh.stroke(f"M {f(cx - 11.5 * s)} {f(top + 22 * s)} L {f(cx - 15.5 * s)} {f(top + 37 * s)}", 5.2 * s)
    sh.stroke(f"M {f(cx + 11.5 * s)} {f(top + 22 * s)} L {f(cx + 15.5 * s)} {f(top + 37 * s)}", 5.2 * s)
    sh.stroke(f"M {f(cx - 4.6 * s)} {f(top + 39 * s)} L {f(cx - 4.6 * s)} {f(top + 59 * s)}", 6.4 * s)
    sh.stroke(f"M {f(cx + 4.6 * s)} {f(top + 39 * s)} L {f(cx + 4.6 * s)} {f(top + 59 * s)}", 6.4 * s)
    return sh


def suitcase(cx, cy, w, h, solid=True, sw=7.0):
    sh = Shape()
    x, y = cx - w / 2, cy - h / 2
    hw = w * 0.26
    sh.stroke(f"M {f(cx - hw)} {f(y + 1)} V {f(y - 6)} Q {f(cx - hw)} {f(y - 9)} {f(cx - hw + 3)} {f(y - 9)} H {f(cx + hw - 3)} Q {f(cx + hw)} {f(y - 9)} {f(cx + hw)} {f(y - 6)} V {f(y + 1)}", 6.0)
    if solid:
        sh.rrect(x, y, w, h, 8)
    else:
        sh.stroke(rrect_d(x + sw / 2, y + sw / 2, w - sw, h - sw, 6), sw)
    return sh


def drop_d(cx, cy, r):
    """Teardrop with round bottom radius r, tip r*1.9 above cy."""
    tip = (cx, cy - r * 2.1)
    return (f"M {f(tip[0])} {f(tip[1])} C {f(cx + r * .35)} {f(cy - r * 1.35)} {f(cx + r)} {f(cy - r * .65)} {f(cx + r)} {f(cy)} "
            f"C {f(cx + r)} {f(cy + r * .55)} {f(cx + r * .55)} {f(cy + r)} {f(cx)} {f(cy + r)} "
            f"C {f(cx - r * .55)} {f(cy + r)} {f(cx - r)} {f(cy + r * .55)} {f(cx - r)} {f(cy)} "
            f"C {f(cx - r)} {f(cy - r * .65)} {f(cx - r * .35)} {f(cy - r * 1.35)} {f(tip[0])} {f(tip[1])} Z")


def star5(cx, cy, Ro, rot=-90, k=0.5):
    return poly_d(star_pts(cx, cy, Ro, Ro * k, 5, rot))


def sun_rays(cx, cy, r0, r1, n=8, w=7.0, rot=0):
    sh = Shape()
    for i in range(n):
        a = math.radians(rot + 360 / n * i)
        sh.line(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a), w)
    return sh


def check_d(cx, cy, s=1.0):
    return f"M {f(cx - 15 * s)} {f(cy + 1 * s)} L {f(cx - 5 * s)} {f(cy + 12 * s)} L {f(cx + 16 * s)} {f(cy - 13 * s)}"


def catmull(pts, closed=False, t=0.5):
    """Smooth cubic path through points (Catmull-Rom)."""
    n = len(pts)
    P = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    d = f"M {f(pts[0][0])} {f(pts[0][1])}"
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3 * 2 / 2, p1[1] + (p2[1] - p0[1]) * t / 3 * 2 / 2)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3 * 2 / 2, p2[1] - (p3[1] - p1[1]) * t / 3 * 2 / 2)
        d += f" C {f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
    return d + (" Z" if closed else "")


def circ_arrow(cx, cy, rx, ry, a0, a1, sw=9, hl=21, hw=20, r=8):
    """Arc from a0 to a1 (deg; a1>a0 clockwise) ending in an arrow head along the tangent."""
    sh = Shape().stroke(arc(cx, cy, rx, a0, a1, ry=ry), sw)
    th = math.radians(a1)
    sgn = 1 if a1 > a0 else -1
    tx, ty = -rx * math.sin(th) * sgn, ry * math.cos(th) * sgn
    ang = math.degrees(math.atan2(ty, tx))
    px, py = cx + rx * math.cos(th), cy + ry * math.sin(th)
    L = math.hypot(tx, ty)
    sh = sh + head_at(px + tx / L * (hl - 6), py + ty / L * (hl - 6), ang, hl=hl, hw=hw, r=r)
    return sh


def turn_arrow(cx, cy, r, a0, a1, sw=9, hl=21, hw=16, rh=8):
    """Circular arrow whose head follows the curve: it starts on the arc end and aims along the chord it covers."""
    sgn = 1 if a1 > a0 else -1
    bx, by = arc_pt(cx, cy, r, a1)
    ang = a1 + sgn * (90 + math.degrees(hl / r) / 2)
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    sh = Shape().stroke(arc(cx, cy, r, a0, a1 + sgn * 4), sw)
    return sh + head_at(bx + ux * hl, by + uy * hl, ang, hl=hl, hw=hw, r=rh)


# optical kerning in em for pairs whose bounding boxes sit too far apart
KERN = {"AT": -0.10, "TO": -0.05, "OP": 0.0, "TM": -0.02, "CK": -0.01, "AC": -0.03, "BA": -0.02, "VS": -0.04, "%&": 0.0}


def place(d, sc, dx, dy, sy=None):
    """Scale and move glyph path data. Baked in because Shape matrices keep two decimals, too coarse for letter fitting."""
    out, axis = [], 0
    sy = sc if sy is None else sy
    for tok in re.findall(r"[MLHVQCZ]|-?\d*\.?\d+", d):
        if tok.isalpha():
            cmd, axis = tok, 0
            out.append(tok)
            continue
        is_y = cmd == "V" or (cmd != "H" and axis % 2 == 1)
        out.append(f(float(tok) * sy + dy if is_y else float(tok) * sc + dx))
        axis += 1
    return " ".join(out)


def word(text, cx, cy, cap, maxw=82.0, gap=3.0, grow=2.0, tall=1.0):
    """Lettering with a guaranteed clear gap (px) between the thickened letters, scaled down to fit `maxw`.
    `tall` stretches it vertically: four-letter words run out of width, and height is what keeps them legible at 16px."""
    from glyph_data import GLYPHS
    boxes = [path_bbox(GLYPHS[c][1]) for c in text]
    ink = sum(b[2] - b[0] for b in boxes) / 712.0
    kern = [KERN.get(text[i:i + 2], 0.0) for i in range(len(text) - 1)]
    fixed = grow * len(text) + gap * (len(text) - 1)
    cap = min(cap, (maxw - fixed) / (ink + sum(kern)))
    sc = cap / 712.0
    y0, y1 = min(b[1] for b in boxes), max(b[3] for b in boxes)
    total = (ink + sum(kern)) * cap + fixed
    x = cx - total / 2 + grow / 2
    sh = Shape()
    for i, (c, b) in enumerate(zip(text, boxes)):
        sh.fill(place(GLYPHS[c][1], sc, x - b[0] * sc, cy - (y0 + y1) / 2 * sc * tall, sc * tall), r=grow)
        x += (b[2] - b[0]) * sc + grow + gap + (kern[i] * cap if i < len(kern) else 0)
    return sh


def slate_tile(g):
    """Dark badge with the lilac hem and lower-right rim of the black squares, so its edge holds on #1E1F22 (spec 19.1)."""
    tile(g, "slate", hem="#9C8CC4")
    dark_rim(g, shape_rrect(15, 15, 98, 98, 22))


def tri_dir(cx, cy, w, h, ang, r=7):
    """Rounded triangle pointing along ang (0 = right) with bounding w (along) x h (across), centred."""
    pts = [(w / 2, 0), (-w / 2, -h / 2), (-w / 2, h / 2)]
    rp = [(cx + x * math.cos(math.radians(ang)) - y * math.sin(math.radians(ang)),
           cy + x * math.sin(math.radians(ang)) + y * math.cos(math.radians(ang))) for x, y in pts]
    return rpoly(rp, r)


def center(sh, cx=64, cy=64, sc=1.0):
    x0, y0, x1, y1 = sh.bbox()
    return sh.tf(mm(T(cx, cy), mm(S(sc), T(-(x0 + x1) / 2, -(y0 + y1) / 2))))
