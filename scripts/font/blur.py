"""Gaussian blur as flat COLRv1 geometry.

A blurred ellipse becomes one ellipse with a radial gradient. Any other shape is rasterised, blurred and traced along evenly spaced
levels, so the steps follow the real falloff: weaker in thin parts and along the shape's own edge, which nested outline offsets miss.
"""
import math
from functools import lru_cache

import numpy as np
from fontTools.pens.basePen import BasePen

MAX_GRID = 640
STOP_ERROR = 0.008
MIN_AREA = 0.4


class _Edges(BasePen):
    def __init__(self):
        super().__init__(None)
        self.lines, self.start = [], None

    def _moveTo(self, p):
        self.start = p

    def _lineTo(self, p):
        self.lines.append((*self._getCurrentPoint(), *p))

    def _curveToOne(self, b, c, d):
        a = self._getCurrentPoint()
        n = max(2, min(40, math.ceil(math.sqrt((math.dist(a, b) + math.dist(b, c) + math.dist(c, d)) * 4))))
        prev = a
        for i in range(1, n + 1):
            t = i / n
            u = 1 - t
            p = tuple(u * u * u * a[k] + 3 * u * u * t * b[k] + 3 * u * t * t * c[k] + t * t * t * d[k] for k in (0, 1))
            self.lines.append((*prev, *p))
            prev = p

    def _closePath(self):
        p = self._getCurrentPoint()
        if p != self.start:
            self.lines.append((*p, *self.start))

    _endPath = _closePath


def _coverage(lines, x0, y0, h, nx, ny, sub=4):
    """Area coverage of a non-overlapping outline: exact across, `sub` scanlines per cell down."""
    e = np.asarray(lines, float)
    ax, ay, bx, by = (e[:, 0] - x0) / h, (e[:, 1] - y0) / h * sub, (e[:, 2] - x0) / h, (e[:, 3] - y0) / h * sub
    lo = np.ceil(np.minimum(ay, by) - 0.5).astype(int)
    hi = np.ceil(np.maximum(ay, by) - 0.5).astype(int)
    lo, hi = np.clip(lo, 0, ny * sub), np.clip(hi, 0, ny * sub)
    n = hi - lo
    idx = np.repeat(np.arange(len(n)), n)
    row = np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n) + lo[idx]
    x = ax[idx] + (row + 0.5 - ay[idx]) * (bx[idx] - ax[idx]) / (by[idx] - ay[idx])
    x = np.clip(x, 0, nx - 1e-6)
    s = np.where(by[idx] > ay[idx], 1.0, -1.0)
    cell = x.astype(int)
    acc = np.zeros((ny * sub, nx + 1))
    np.add.at(acc, (row, cell), s * (1 - (x - cell)))
    np.add.at(acc, (row, cell + 1), s * (x - cell))
    full = np.clip(np.abs(np.cumsum(acc, 1)[:, :nx]), 0, 1)
    return full.reshape(ny, sub, nx).mean(1)


def _gauss(a, s):
    n = math.ceil(3.2 * s)
    k = np.exp(-0.5 * (np.arange(-n, n + 1) / s) ** 2)
    k /= k.sum()
    for axis in (0, 1):
        a = np.moveaxis(a, axis, 0)
        out = np.zeros_like(a)
        for i, w in zip(range(-n, n + 1), k):
            if abs(i) >= len(a):
                continue
            if i >= 0:
                out[i:] += w * a[:len(a) - i]
            else:
                out[:i] += w * a[-i:]
        a = np.moveaxis(out, 0, axis)
    return a


def _field(lines, sigma, region, cuts=()):
    pts = np.asarray(lines, float).reshape(-1, 2)
    pad = 3.3 * sigma
    (x0, y0), (x1, y1) = pts.min(0) - pad, pts.max(0) + pad
    h = max(sigma / 4, max(x1 - x0, y1 - y0) / MAX_GRID)
    nx, ny = math.ceil((x1 - x0) / h) + 1, math.ceil((y1 - y0) / h) + 1
    a = _coverage(lines, x0, y0, h, nx, ny)
    if region:  # an SVG filter only sees what lies inside its region
        cx, cy = x0 + (np.arange(nx) + 0.5) * h, y0 + (np.arange(ny) + 0.5) * h
        a[:, (cx < region[0]) | (cx > region[2])] = 0
        a[(cy < region[1]) | (cy > region[3])] = 0
    f = _gauss(a, max(sigma / h, 0.3))
    for cut, s in cuts:
        f *= 1 - _gauss(_coverage(cut, x0, y0, h, nx, ny), max(s / h, 0.3))
    f[0] = f[-1] = 0
    f[:, 0] = f[:, -1] = 0
    return f, x0 + h / 2, y0 + h / 2, h


# directed (entry side, exit side) pairs per corner pattern, with the inside kept on one hand; sides: 0 top, 1 right, 2 bottom, 3 left
_CASES = {1: ((3, 0),), 2: ((0, 1),), 3: ((3, 1),), 4: ((1, 2),), 5: ((3, 0), (1, 2)), 6: ((0, 2),), 7: ((3, 2),), 8: ((2, 3),),
          9: ((2, 0),), 10: ((0, 1), (2, 3)), 11: ((2, 1),), 12: ((1, 3),), 13: ((1, 0),), 14: ((0, 3),)}


def _contours(f, t):
    b = f > t
    case = b[:-1, :-1] + 2 * b[:-1, 1:] + 4 * b[1:, 1:] + 8 * b[1:, :-1]
    follow = {}
    for i, j in np.argwhere((case > 0) & (case < 15)).tolist():
        side = ((i, j, 0), (i, j + 1, 1), (i + 1, j, 0), (i, j, 1))
        for a, z in _CASES[int(case[i, j])]:
            follow[side[a]] = side[z]
    while follow:
        first, at = follow.popitem()
        loop = [first]
        while at != first:
            loop.append(at)
            at = follow.pop(at)
        i, j, down = np.array(loop).T
        i2, j2 = i + down, j + 1 - down
        u = (t - f[i, j]) / (f[i2, j2] - f[i, j])
        yield np.stack([j + u * (j2 - j), i + u * (i2 - i)], 1), (i, j, i2, j2, u)


def _seg_dist(p, a, b):
    d = b - a
    q = p[:, None] - a[None]
    n = (d * d).sum(1)
    u = np.clip((q * d).sum(2) / np.where(n > 0, n, 1), 0, 1)
    return np.sqrt(((q - u[..., None] * d) ** 2).sum(2)).min(1)


_T = np.linspace(0, 1, 11)[1:-1, None]


def _fit(p, t, i, j, tol, out):
    """Smooth quadratics through the contour: the control point is where the tangents of both ends meet."""
    a, b = p[i], p[j]
    chord = b - a
    run = p[i:j + 1]
    size = math.hypot(*chord)
    if size > 0:
        off = np.abs((run[:, 0] - a[0]) * chord[1] - (run[:, 1] - a[1]) * chord[0]).max() / size
        if off < tol * 0.35:
            out.append((b,))
            return
    if j - i < 2:
        out.append((b,))
        return
    det = t[i][0] * t[j][1] - t[i][1] * t[j][0]
    if abs(det) > 1e-3 and t[i] @ t[j] > -0.2:
        u = (chord[0] * t[j][1] - chord[1] * t[j][0]) / det
        v = (t[i][0] * chord[1] - t[i][1] * chord[0]) / det
        if u > 0 and v > 0 and max(u, v) < 3 * size:
            c = a + u * t[i]
            q = (1 - _T) ** 2 * a + 2 * (1 - _T) * _T * c + _T ** 2 * b
            if _seg_dist(q, run[:-1], run[1:]).max() < tol:
                out.append((c, b))
                return
    m = (i + j) // 2
    _fit(p, t, i, m, tol, out)
    _fit(p, t, m, j, tol, out)


def _outline(f, level, x0, y0, h, tol):
    gy, gx = np.gradient(f)
    fmt = lambda q: "%.2f %.2f" % (x0 + q[0] * h, y0 + q[1] * h)
    d = []
    for p, (i, j, i2, j2, u) in _contours(f, level):
        x, y = p.T
        if len(p) < 6 or abs((x * np.roll(y, -1) - np.roll(x, -1) * y).sum()) / 2 * h * h < MIN_AREA:
            continue
        nx, ny = (g[i, j] * (1 - u) + g[i2, j2] * u for g in (gx, gy))
        t = np.stack([ny, -nx], 1)
        t /= np.maximum(np.hypot(*t.T), 1e-12)[:, None]
        start = int(np.argmin(y))
        p, t = np.roll(p, -start, 0), np.roll(t, -start, 0)
        if ((np.roll(p, -1, 0) - p) * t).sum() < 0:
            t = -t
        knots = sorted({0, int(np.argmax(p[:, 0])), int(np.argmax(p[:, 1])), int(np.argmin(p[:, 0])), len(p)})
        p, t = np.vstack([p, p[:1]]), np.vstack([t, t[:1]])
        out = []
        for a, b in zip(knots, knots[1:]):
            _fit(p, t, a, b, tol / h, out)
        d.append("M " + fmt(p[0]) + "".join((" L " if len(s) == 1 else " Q ") + " ".join(map(fmt, s)) for s in out) + " Z")
    return " ".join(d)


def _lines(path):
    pen = _Edges()
    path.draw(pen)
    return pen.lines


def nested_in(inner, outer):
    """Whether most points of one outline lie inside another (single contours)."""
    p, e = np.asarray(_lines(inner), float)[:, :2], np.asarray(_lines(outer), float)
    ax, ay, bx, by = e.T
    x, y = p[:, :1], p[:, 1:]
    cross = (ay > y) != (by > y)
    with np.errstate(divide="ignore", invalid="ignore"):
        hit = cross & (x < ax + (y - ay) * (bx - ax) / (by - ay))
    return bool((hit.sum(1) % 2).mean() > 0.5)


def ellipse_of(path):
    """(cx, cy, rx, ry, angle) if the outline is an ellipse, from its area moments."""
    e = np.asarray(_lines(path), float)
    if len(e) < 8:
        return None
    ox, oy = e[0, :2]
    x0, y0, x1, y1 = e[:, 0] - ox, e[:, 1] - oy, e[:, 2] - ox, e[:, 3] - oy
    k = x0 * y1 - x1 * y0
    area = k.sum() / 2
    if abs(area) < 1e-3:
        return None
    cx, cy = ((x0 + x1) * k).sum() / 6 / area, ((y0 + y1) * k).sum() / 6 / area
    xx = ((x0 * x0 + x0 * x1 + x1 * x1) * k).sum() / 12 / area - cx * cx
    yy = ((y0 * y0 + y0 * y1 + y1 * y1) * k).sum() / 12 / area - cy * cy
    xy = ((x0 * y1 + 2 * x0 * y0 + 2 * x1 * y1 + x1 * y0) * k).sum() / 24 / area - cx * cy
    angle = 0.5 * math.atan2(2 * xy, xx - yy) if abs(xy) + abs(xx - yy) > 1e-3 * (xx + yy) else 0.0
    ca, sa = math.cos(angle), math.sin(angle)
    mid, half = (xx + yy) / 2, math.hypot((xx - yy) / 2, xy)
    if mid <= half:
        return None
    rx, ry = 2 * math.sqrt(mid + half), 2 * math.sqrt(mid - half)
    u, v = x0 - cx, y0 - cy
    if np.abs(np.hypot((u * ca + v * sa) / rx, (v * ca - u * sa) / ry) - 1).max() > 0.02:
        return None
    return cx + ox, cy + oy, rx, ry, angle


def _levels(f, steps, x0, y0, h, sigma):
    peak = float(f.max())
    if peak < 0.02:
        return []
    n = steps(peak)
    tol = min(0.12, 0.02 + 0.06 * sigma)
    out = [(_outline(f, peak * (i + 0.5) / n, x0, y0, h, tol), peak * (i + 1) / n) for i in range(n)]
    return [(d, share) for d, share in out if d]


def fade(box, cuts, steps):
    """The same levels for a full surface over `box` that blurred shapes are cut out of."""
    x0, y0, x1, y1 = box
    sigma = min(s for _, s in cuts)
    h = max(sigma / 4, max(x1 - x0, y1 - y0) / MAX_GRID)
    x0, y0 = x0 - 3 * h, y0 - 3 * h
    nx, ny = math.ceil((x1 - x0) / h) + 4, math.ceil((y1 - y0) / h) + 4
    f = np.ones((ny, nx))
    for p, s in cuts:
        pad = math.ceil(3.3 * s / h)  # the cut goes on outside the box, so blur it with a margin
        lines = [e for e in _lines(p) if e[1] != e[3]]
        a = _gauss(_coverage(lines, x0 - pad * h, y0 - pad * h, h, nx + 2 * pad, ny + 2 * pad), max(s / h, 0.3))
        f *= 1 - a[pad:-pad, pad:-pad]
    f[0] = f[-1] = 0
    f[:, 0] = f[:, -1] = 0
    return _levels(f, steps, x0 + h / 2, y0 + h / 2, h, sigma)


def bands(path, sigma, steps, region=None, cuts=()):
    """[(outline, share of the full opacity reached inside it)] from the outermost level to the innermost. `steps(peak)` gives their number,
    `cuts` are (path, sigma) of blurred shapes that a mask takes away."""
    lines = [e for e in _lines(path) if e[1] != e[3]]
    if not lines:
        return []
    f, x0, y0, h = _field(lines, sigma, region, [(c, s) for p, s in cuts if (c := [e for e in _lines(p) if e[1] != e[3]])])
    return _levels(f, steps, x0, y0, h, sigma)


@lru_cache(maxsize=256)
def radial(rx, ry, sigma, tolerance):
    """A blurred ellipse as (outer rx, outer ry, [(offset, share)]), or None when no single gradient comes within `tolerance` of it."""
    n = 96
    ring = [(rx * math.cos(a), ry * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n + 1)]
    f, x0, y0, h = _field([(*a, *b) for a, b in zip(ring, ring[1:])], sigma, None)

    def at(x, y):
        x, y = (np.asarray(x) - x0) / h, (np.asarray(y) - y0) / h
        i, j = np.clip(y.astype(int), 0, f.shape[0] - 2), np.clip(x.astype(int), 0, f.shape[1] - 2)
        u, v = x - j, y - i
        return (f[i, j] * (1 - u) + f[i, j + 1] * u) * (1 - v) + (f[i + 1, j] * (1 - u) + f[i + 1, j + 1] * u) * v

    def reach(level, r, dx, dy):
        far = np.linspace(0, r + 3 * sigma, 600)
        ray = at(far * dx, far * dy)
        i = int(np.argmax(ray < level))
        return float(far[i]) if ray[0] > level else 0.0

    s = np.linspace(0, 1, 101)
    peak = float(at(0, 0))
    best = None
    # the contours of a blurred ellipse are rounder than it is; take the axis ratio that suits all of them best
    for t in (0.02, 0.15, 0.3, 0.45, 0.6, 0.75):
        x, y = reach(t * peak, rx, 1, 0), reach(t * peak, ry, 0, 1)
        if not x or not y:
            continue
        k = y / x
        a = max(reach(0.012, rx, 1, 0), reach(0.012, ry, 0, 1) / k)
        rays = np.array([at(s * a * math.cos(q), s * a * k * math.sin(q)) for q in np.linspace(0, math.pi / 2, 13)])
        mid = (rays.max(0) + rays.min(0)) / 2
        err = float((rays.max(0) - mid).max())
        if best is None or err < best[0]:
            best = err, a, a * k, mid
    if best is None or best[0] > tolerance:
        return None
    _, a, b, share = best
    share[-1] = 0
    keep = {0, 100}
    while len(keep) < 14:
        ks = sorted(keep)
        err = np.abs(np.interp(s, s[ks], share[ks]) - share)
        if err.max() < STOP_ERROR:
            break
        keep.add(int(err.argmax()))
    return a, b, [(float(s[k]), float(share[k])) for k in sorted(keep)]
