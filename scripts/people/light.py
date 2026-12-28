"""One light for people: every form gets a soft narrow edge towards the upper left and a deeper one away from it."""
import math
import re

LIGHT = (-0.7071, -0.7071)
_TOK = re.compile(r"[MLCQAZ]|-?\d*\.?\d+(?:e-?\d+)?")


def sample(d, n=7):
    """Polygon of the first closed subpath of an absolute M/L/C/Q path."""
    toks, i, pts = _TOK.findall(d), 0, []
    while i < len(toks):
        c = toks[i]
        i += 1
        if c == "Z" or (c == "M" and pts):
            break
        k = {"M": 2, "L": 2, "Q": 4, "C": 6}[c]
        while i < len(toks) and not toks[i].isalpha():
            v = [float(t) for t in toks[i:i + k]]
            i += k
            p = [pts[-1]] if pts else []
            p += list(zip(v[::2], v[1::2]))
            if len(p) < 3:
                pts.append(p[-1])
                continue
            for s in range(1, n + 1):
                t, q = s / n, p
                while len(q) > 1:
                    q = [tuple(a + (b - a) * t for a, b in zip(u, w)) for u, w in zip(q, q[1:])]
                pts.append(q[0])
    return [p for p, q in zip(pts, pts[1:] + pts[:1]) if math.dist(p, q) > 1e-6]


def even(poly, step=1.1, passes=3):
    """The outline resampled at equal steps and smoothed, so no corner shows where its parts meet."""
    out, left = [], 0.0
    for a, b in zip(poly, poly[1:] + poly[:1]):
        L = math.dist(a, b)
        while left < L:
            out.append(tuple(p + (q - p) * left / L for p, q in zip(a, b)))
            left += step
        left -= L
    for _ in range(passes):
        out = [tuple((p[j] + 2 * q[j] + r[j]) / 4 for j in (0, 1)) for p, q, r in zip(out[-1:] + out[:-1], out, out[1:] + out[:1])]
    return out


def facing(poly, way, least, skip=None):
    """Runs of the outline whose outward side points along way; points that skip() accepts are left out."""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))
    s, m, on = (1 if area > 0 else -1), len(poly), []
    for i, p in enumerate(poly):
        a, b = poly[i - 1], poly[(i + 1) % m]
        L = math.dist(a, b) or 1
        on.append(((b[1] - a[1]) * way[0] - (b[0] - a[0]) * way[1]) / L * s > least and not (skip and skip(p)))
    if all(on):
        return [poly]
    first, runs, run = on.index(False), [], []
    for k in range(m + 1):
        i = (first + k) % m
        if on[i]:
            run.append(poly[i])
        elif run:
            if len(run) > 2:
                runs.append(run)
            run = []
    return runs


def edges(poly, light, deep, blur, k=1.0, lit=0.7, shade=0.45, skip=None):
    """Edge strokes of an outline in canvas coordinates, to be clipped to it.  blur(std) names a filter; k scales the widths."""
    out = ""
    for way, col, op, wide, std, least in (((-LIGHT[0], -LIGHT[1]), deep, shade, 3.6 * k, 1.3 * k, 0.3), (LIGHT, light, lit, 2.2 * k, 0.7 * k, 0.5)):
        d = " ".join("M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in run) for run in facing(poly, way, least, skip))
        if d:
            out += (f'<path d="{d}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="{wide:.2f}" stroke-linecap="round" '
                    f'stroke-linejoin="round" filter="{blur(max(0.4, round(std, 1)))}" />')
    return out
