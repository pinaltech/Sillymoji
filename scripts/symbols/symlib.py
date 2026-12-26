"""Sillymoji Symbols (group 09) construction kit.

Everything a symbol needs, built from a handful of primitives:

* `Shape`   - a list of white-masked primitives (strokes / fills / glyph outlines) that can be
              re-rendered in any colour, optionally "grown" (used for periwinkle hems).
* `lit()`   - Shader 1/9 satin volume (base radial + bottom bounce; crown bloom on glass and metal) poured through a
              <mask> built from a Shape, plus a soft chromatic contact shadow on the layers beneath it (Spec 03, 12.1, 12.8).
* `tile()`  - the shared 98x98 / rx 22 satin badge with a deepened lower lip (Spec 06.9).
* `pict()`  - bold rounded white pictograms standing on a tile (shadowed in the tile's deep hue).
* `sphere()`- r=56 three-pass sphere for circles / emissives.

Only absolute M L C Q Z (and H V from glyph data) commands are authored, so bounding boxes
are exact enough to anchor gradients.
"""
import json, math, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT_DIR = os.path.join(ROOT, "src", "regular", "09-symbols")

from glyph_data import GLYPHS  # noqa: E402
sys.path.insert(0, os.path.join(ROOT, "scripts", "lib"))
from shine import shines  # noqa: E402


def f(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ------------------------------------------------------------------------------ colour
def _hex(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def mix(a, b, t):
    A, B = _hex(a), _hex(b)
    return "#%02X%02X%02X" % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))


with open(os.path.join(ROOT, "tokens", "palette.json")) as _fh:
    _PAL = json.load(_fh)
RAMPS = {k: dict(v) for k, v in _PAL["wardrobe"].items()}
RAMPS["yellow"] = dict(highlight="#FFF587", core="#FFE03D", falloff="#FFB326", deep="#E8782A", bounce="#FF8C6B")
RAMPS["plum"] = dict(highlight="#6B5066", core="#43283D", falloff="#3B1A2E", deep="#26111F", bounce="#7A4E94")
RAMPS["pearl"] = dict(highlight="#FFFFFF", core="#FBFAFF", falloff="#E6EAF8", deep="#CDD4EE", bounce="#DDE3F3")
RAMPS["lime"] = dict(highlight="#F0FF9C", core="#B6EB3F", falloff="#5CC24A", deep="#1F8A5A", bounce="#5CEAD4")
INK = "#3B1A2E"
HEM = "#A7B2DB"


# ------------------------------------------------------------------------------ matrices
IDENT = (1, 0, 0, 1, 0, 0)


def mtx(tf):
    # font outlines are scaled by about 0.02 to 0.5: two decimals would resize letters by up to 20% and move traced signs by up to 1.5px
    g = (lambda v: f"{v:.4g}" if v else "0") if abs(tf[0] * tf[3] - tf[1] * tf[2]) < 0.25 else f
    return " ".join([g(v) for v in tf[:4]] + [f(v) for v in tf[4:]])


def mm(m, n):
    """m applied after n."""
    a, b, c, d, e, f_ = m
    A, B, C, D, E, F = n
    return (a * A + c * B, b * A + d * B, a * C + c * D, b * C + d * D, a * E + c * F + e, b * E + d * F + f_)


def T(dx, dy):
    return (1, 0, 0, 1, dx, dy)


def S(sx, sy=None, cx=0, cy=0):
    sy = sx if sy is None else sy
    return (sx, 0, 0, sy, cx - sx * cx, cy - sy * cy)


def R(deg, cx=64, cy=64):
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    return (ca, sa, -sa, ca, cx - ca * cx + sa * cy, cy - sa * cx - ca * cy)


def apply(m, x, y):
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


# ------------------------------------------------------------------------------ path tools
def _num(v):
    return f(v)


def path_bbox(d):
    """Control-point bounding box. Supports M L H V Q C A Z and their relative (lower-case) forms;
    of an arc only the end point counts, so a bulging one still needs an explicit bbox."""
    xs, ys = [], []
    toks = re.findall(r"[MLHVQCAZmlhvqcaz]|-?\d*\.?\d+(?:e-?\d+)?", d)
    cur = (0.0, 0.0)
    start = (0.0, 0.0)
    i = 0
    cmd = None
    n = len(toks)

    def num():
        nonlocal i
        v = float(toks[i]); i += 1
        return v
    while i < n:
        if toks[i].isalpha():
            cmd = toks[i]; i += 1
            if cmd in "Zz":
                cur = start
            continue
        rel = cmd.islower()
        c = cmd.upper()
        ox, oy = cur if rel else (0.0, 0.0)
        if c == "H":
            x = num() + ox; cur = (x, cur[1]); xs.append(x); ys.append(cur[1])
        elif c == "V":
            y = num() + oy; cur = (cur[0], y); xs.append(cur[0]); ys.append(y)
        elif c == "A":
            i += 5
            cur = (num() + ox, num() + oy); xs.append(cur[0]); ys.append(cur[1])
        else:
            k = {"M": 1, "L": 1, "Q": 2, "C": 3}[c]
            pts = []
            for _ in range(k):
                pts.append((num() + ox, num() + oy))
            for p in pts:
                xs.append(p[0]); ys.append(p[1])
            cur = pts[-1]
            if c == "M":
                start = cur
                cmd = "l" if rel else "L"
    return (min(xs), min(ys), max(xs), max(ys))


def arc(cx, cy, r, a0, a1, move=True, ry=None):
    """Circular/elliptic arc as cubic Beziers. Angles in degrees, clockwise from +x on screen."""
    ry = r if ry is None else ry
    n = max(1, math.ceil(abs(a1 - a0) / 90 - 1e-9))
    da = math.radians(a1 - a0) / n
    k = 4 / 3 * math.tan(da / 4)
    out = []
    a = math.radians(a0)
    for i in range(n):
        b = a + da
        p0 = (cx + r * math.cos(a), cy + ry * math.sin(a))
        p3 = (cx + r * math.cos(b), cy + ry * math.sin(b))
        c1 = (p0[0] - k * r * math.sin(a), p0[1] + k * ry * math.cos(a))
        c2 = (p3[0] + k * r * math.sin(b), p3[1] - k * ry * math.cos(b))
        if i == 0 and move:
            out.append(f"M {f(p0[0])} {f(p0[1])}")
        out.append(f"C {f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p3[0])} {f(p3[1])}")
        a = b
    return " ".join(out)


def arc_pt(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))


def rpoly(pts, r, closed=True):
    """Closed polygon with rounded corners (radius r or per-vertex list)."""
    n = len(pts)
    rs = r if isinstance(r, (list, tuple)) else [r] * n
    segs = []
    for i in range(n):
        P, V, N = pts[i - 1], pts[i], pts[(i + 1) % n]
        u = (P[0] - V[0], P[1] - V[1]); lu = math.hypot(*u); u = (u[0] / lu, u[1] / lu)
        v = (N[0] - V[0], N[1] - V[1]); lv = math.hypot(*v); v = (v[0] / lv, v[1] / lv)
        th = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
        t = min(rs[i] / math.tan(th / 2), lu * 0.5, lv * 0.5)
        A = (V[0] + u[0] * t, V[1] + u[1] * t)
        B = (V[0] + v[0] * t, V[1] + v[1] * t)
        k = 0.56
        c1 = (A[0] + (V[0] - A[0]) * k, A[1] + (V[1] - A[1]) * k)
        c2 = (B[0] + (V[0] - B[0]) * k, B[1] + (V[1] - B[1]) * k)
        segs.append((A, c1, c2, B))
    d = f"M {f(segs[0][0][0])} {f(segs[0][0][1])}"
    for i, (A, c1, c2, B) in enumerate(segs):
        if i > 0:
            d += f" L {f(A[0])} {f(A[1])}"
        d += f" C {f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(B[0])} {f(B[1])}"
    return d + " Z"


def rrect_d(x, y, w, h, r):
    return rpoly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], r)


def circle_d(cx, cy, r):
    return arc(cx, cy, r, -90, 270) + " Z"


def poly_d(pts, close=True):
    return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + (" Z" if close else "")


def star_pts(cx, cy, Ro, Ri, n, rot=-90):
    out = []
    for i in range(2 * n):
        r = Ro if i % 2 == 0 else Ri
        a = math.radians(rot + 180 / n * i)
        out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


# ------------------------------------------------------------------------------ shapes
class Shape:
    """Colour-agnostic drawing: renders as white mask content, hem, shadow, ink, ..."""

    def __init__(self, prims=None):
        self.prims = list(prims or [])

    # prim: (kind, geom, bbox, width, tf)   kind: 'stroke' | 'fill'
    def _add(self, kind, geom, bb, w, tf=IDENT):
        self.prims.append((kind, geom, bb, w, tf))
        return self

    def stroke(self, d, w=8.0):
        return self._add("stroke", f'd="{d}"', path_bbox(d), w)

    def fill(self, d, r=0.0, eo=False):
        return self._add("fill", f'd="{d}"' + (' fill-rule="evenodd"' if eo else ""), path_bbox(d), r)

    def disc(self, cx, cy, rad, r=0.0):
        return self._circle("fill", cx, cy, rad, r)

    def _circle(self, kind, cx, cy, rad, w):
        self.prims.append((kind, f'cx="{f(cx)}" cy="{f(cy)}" r="{f(rad)}"', (cx - rad, cy - rad, cx + rad, cy + rad), w, IDENT, "circle"))
        return self

    def ring(self, cx, cy, rad, w=8.0):
        return self._circle("stroke", cx, cy, rad, w)

    def line(self, x1, y1, x2, y2, w=8.0):
        return self.stroke(f"M {f(x1)} {f(y1)} L {f(x2)} {f(y2)}", w)

    def dot(self, x, y, w=8.0):
        return self.stroke(f"M {f(x)} {f(y)} L {f(x + 0.01)} {f(y)}", w)

    def poly(self, pts, r=0.0, close=True, w=None):
        d = poly_d(pts, close)
        return self.stroke(d, w) if w else self.fill(d, r)

    def rrect(self, x, y, w, h, rx, r=0.0):
        return self.fill(rrect_d(x, y, w, h, rx), r)

    def glyphs(self, text, cx, cy, size, mode="cap", track=0.0, grow=2.0):
        """Outline text (all lettering is geometry).  mode 'cap': size = cap height; 'box': ink max-dimension."""
        pen, items, xs, ys = 0.0, [], [], []
        for ch in text:
            if ch == " ":
                pen += 330 + track * 1000
                continue
            adv, d = GLYPHS[ch]
            bb = path_bbox(d)
            items.append((pen, d, bb))
            xs += [pen + bb[0], pen + bb[2]]
            ys += [bb[1], bb[3]]
            pen += adv + track * 1000
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        if mode == "cap":
            sc = size / 712.0
        else:
            sc = size / max(x1 - x0, y1 - y0)
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        for ox, d, bb in items:
            tf = mm(T(cx, cy), mm(S(sc), T(ox - mx, -my)))
            self._add("fill", f'd="{d}"', bb, grow / sc, tf)
        return self

    def tf(self, m):
        return Shape([p[:4] + (mm(m, p[4]),) + p[5:] for p in self.prims])

    def __add__(self, o):
        return Shape(self.prims + o.prims)

    def bbox(self):
        xs, ys = [], []
        for p in self.prims:
            kind, geom, bb, w, tf = p[:5]
            pad = (w / 2.0) if kind == "stroke" else (w / 2.0)
            for X, Y in ((bb[0], bb[1]), (bb[2], bb[1]), (bb[0], bb[3]), (bb[2], bb[3])):
                x, y = apply(tf, X, Y)
                s = math.sqrt(abs(tf[0] * tf[3] - tf[1] * tf[2]))
                xs.append(x - pad * s); xs.append(x + pad * s)
                ys.append(y - pad * s); ys.append(y + pad * s)
        return (min(xs), min(ys), max(xs), max(ys))

    def render(self, color, grow=0.0, extra=""):
        out = []
        for p in self.prims:
            kind, geom, bb, w, tf = p[:5]
            tag = p[5] if len(p) == 6 else "path"
            t = "" if tf == IDENT else f' transform="matrix({mtx(tf)})"'
            s = math.sqrt(abs(tf[0] * tf[3] - tf[1] * tf[2])) or 1.0
            gw = grow / s
            if kind == "stroke":
                out.append(f'<{tag} {geom} fill="none" stroke="{color}" stroke-width="{f(w + gw)}" stroke-linecap="round" stroke-linejoin="round"{t}{extra} />')
            else:
                ww = w + gw
                st = f' stroke="{color}" stroke-width="{f(ww)}" stroke-linejoin="round"' if ww > 0 else ""
                out.append(f'<{tag} {geom} fill="{color}"{st}{t}{extra} />')
        return "".join(out)


def _outline(self, color, width, extra=""):
    """Fill primitives rendered as an outline-only stroke (used for the inset hem, spec 12.7)."""
    out = []
    for p in self.prims:
        kind, geom, bb, w, tf = p[:5]
        if kind != "fill":
            continue
        tag = p[5] if len(p) == 6 else "path"
        t = "" if tf == IDENT else f' transform="matrix({mtx(tf)})"'
        sc = math.sqrt(abs(tf[0] * tf[3] - tf[1] * tf[2])) or 1.0
        out.append(f'<{tag} {geom.replace(" fill-rule=\"evenodd\"", "")} fill="none" stroke="{color}" stroke-width="{f(width / sc)}" stroke-linejoin="round"{t}{extra} />')
    return "".join(out)


Shape.render_outline = _outline


def _single_fill(shape):
    """True when the silhouette is one plain filled primitive (clipPath is then enough, spec 12.9)."""
    if len(shape.prims) != 1:
        return False
    p = shape.prims[0]
    return p[0] == "fill" and p[3] == 0 and "evenodd" not in p[1]


def shape_rrect(x, y, w, h, rx):
    return Shape().rrect(x, y, w, h, rx)


# ------------------------------------------------------------------------------ glyph canvas
class G:
    def __init__(self, stem, title, desc):
        # many descriptions insert a colour name after "a"
        self.stem, self.title, self.desc = stem, title, re.sub(r"\ba (?=orange\b)", "an ", desc)
        self.defs, self.layers, self._ids = [], [], set()
        self.surf = []  # (shape, mask id, clip attribute, safe box) of every surface drawn so far; contact shadows land only on these

    def i(self, name):
        return f"s{self.stem}-{name}"

    def once(self, name, xml):
        if name not in self._ids:
            self._ids.add(name)
            self.defs.append(xml)
        return self.i(name)

    def blur(self, sd):
        # 11 and 1.1 must not share an id
        key = "blur-" + (f"{sd}0" if isinstance(sd, int) and sd >= 10 else str(sd).replace(".", ""))
        return self.once(key, f'<filter id="{self.i(key)}" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><feGaussianBlur stdDeviation="{sd}" /></filter>')

    def guard(self):
        return self.once("clip-guard", f'<clipPath id="{self.i("clip-guard")}"><rect x="5" y="5" width="118" height="118" /></clipPath>')

    def layer(self, name, xml):
        self.layers.append(f'  <g id="layer-{name}">\n    {xml}\n  </g>')

    def svg(self):
        defs = "\n".join("    " + d for d in self.defs)
        body = "\n".join(self.layers)
        stem = self.stem
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-{stem} desc-{stem}">\n'
                f'  <title id="title-{stem}">{self.title}</title>\n  <desc id="desc-{stem}">{self.desc}</desc>\n\n'
                f'  <defs>\n{defs}\n  </defs>\n\n{body}\n</svg>\n')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------------------------ shading
SHADOW_REACH = 5.1  # 3 sigma of the 1.6 blur plus the 0.3 grow


def _shadow_box(bb, off):
    return (bb[0] + off[0] - SHADOW_REACH, bb[1] + off[1] - SHADOW_REACH, bb[2] + off[0] + SHADOW_REACH, bb[3] + off[1] + SHADOW_REACH)


def _receivers(g, bb, off):
    """Surfaces already drawn that a shadow of `bb` can reach (spec 12.8: with none, there is no shadow)."""
    a = _shadow_box(bb, off)
    return [u for u in g.surf if a[0] < u[0].bbox()[2] and a[2] > u[0].bbox()[0] and a[1] < u[0].bbox()[3] and a[3] > u[0].bbox()[1]]


def _inner_box(shape):
    """Box that is certainly inside a disc (its inscribed square); None when unknown. tile() sets its own."""
    if len(shape.prims) == 1 and len(shape.prims[0]) == 6 and shape.prims[0][0] == "fill" and shape.prims[0][4] == IDENT:
        x0, y0, x1, y1 = shape.prims[0][2]
        k = (x1 - x0) * 0.1465
        return (x0 + k, y0 + k, x1 - k, y1 - k)
    return None


def _holds(box, bb, off):
    if not box:
        return False
    a = _shadow_box(bb, off)
    return box[0] <= a[0] and box[1] <= a[1] and box[2] >= a[2] and box[3] >= a[3]


def lit(g, name, shape, ramp, bbox=None, shadow="auto", shadow_op=0.22, hem=False, bounce=None,
        gloss=True, shadow_off=(1.0, 1.6), crown=0.5, flat=False, shine=None):
    """Pour a satin volume through `shape` (see module doc). `crown` and `gloss` only apply where the surface shines:
    decided by the ramp and stem (scripts/lib/shine.py) unless `shine` is given."""
    if shine is None:
        shine = shines(ramp, g.stem)
    rp = RAMPS[ramp] if isinstance(ramp, str) else ramp
    sbb = shape.bbox()
    x0, y0, x1, y1 = bbox or sbb
    w, h = x1 - x0, y1 - y0
    m = max(w, h)
    # Expand mask/fill bounds if geometry extends outside 0..128 (before <g id="fit"> scales it back)
    rx0 = min(0, math.floor(min(sbb[0], x0)) - 4)
    ry0 = min(0, math.floor(min(sbb[1], y0)) - 4)
    rx1 = max(128, math.ceil(max(sbb[2], x1)) + 4)
    ry1 = max(128, math.ceil(max(sbb[3], y1)) + 4)
    rb = f'x="{rx0}" y="{ry0}" width="{rx1 - rx0}" height="{ry1 - ry0}"'
    mid = g.i(f"{name}-mask")
    single = _single_fill(shape)
    if single:  # one filled primitive: a single-child clipPath, no luminance mask
        g.defs.append(f'<clipPath id="{mid}">{shape.render("#FFFFFF").replace(' fill="#FFFFFF"', '')}</clipPath>')
    else:
        g.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" {rb}>{shape.render("#FFFFFF")}</mask>')
    base, bnc, crw = g.i(f"{name}-base"), g.i(f"{name}-bounce"), g.i(f"{name}-crown")
    if flat:
        g.defs.append(f'<linearGradient id="{base}" gradientUnits="userSpaceOnUse" x1="{f(x0)}" y1="{f(y0)}" x2="{f(x1)}" y2="{f(y1)}">'
                      f'<stop offset="0%" stop-color="{rp["highlight"]}" /><stop offset="45%" stop-color="{rp["core"]}" /><stop offset="100%" stop-color="{rp["falloff"]}" /></linearGradient>')
    else:
        g.defs.append(
            f'<radialGradient id="{base}" gradientUnits="userSpaceOnUse" cx="{f(x0 + .45 * w)}" cy="{f(y0 + .34 * h)}" r="{f(.74 * m)}" fx="{f(x0 + .30 * w)}" fy="{f(y0 + .12 * h)}">'
            f'<stop offset="0%" stop-color="{rp["highlight" if shine else "core"]}" /><stop offset="26%" stop-color="{rp["core"]}" />'
            f'<stop offset="58%" stop-color="{rp.get("mid") or mix(rp["core"], rp["falloff"], .55)}" /><stop offset="86%" stop-color="{rp["falloff"]}" />'
            f'<stop offset="100%" stop-color="{mix(rp["falloff"], rp["deep"], .8)}" /></radialGradient>')
    bc = bounce or rp["bounce"]
    g.defs.append(f'<radialGradient id="{bnc}" gradientUnits="userSpaceOnUse" cx="{f(x0 + .5 * w)}" cy="{f(y1 + .03 * h)}" r="{f(.46 * m)}">'
                  f'<stop offset="0%" stop-color="{bc}" stop-opacity="0.70" /><stop offset="50%" stop-color="{bc}" stop-opacity="0.30" /><stop offset="100%" stop-color="{bc}" stop-opacity="0" /></radialGradient>')
    if shine:
        g.defs.append(f'<radialGradient id="{crw}" gradientUnits="userSpaceOnUse" cx="{f(x0 + .34 * w)}" cy="{f(y0 + .17 * h)}" r="{f(.32 * m)}">'
                      f'<stop offset="0%" stop-color="{mix(rp["highlight"], "#FFFFFF", .55)}" stop-opacity="{crown}" /><stop offset="100%" stop-color="{rp["highlight"]}" stop-opacity="0" /></radialGradient>')
    xml = ""
    shc = rp["deep"] if shadow == "auto" else shadow
    under = _receivers(g, sbb, shadow_off) if shc else []
    if under:
        bl = g.blur(1.6)
        shx = f'<g transform="translate({f(shadow_off[0])} {f(shadow_off[1])})" filter="url(#{bl})" opacity="{shadow_op}">{shape.render(shc, grow=0.6)}</g>'
        if any(_holds(box, sbb, shadow_off) for *_, box in under):
            attr = f'clip-path="url(#{g.guard()})"'
        elif len(under) == 1:
            attr = f'{under[0][2]}="url(#{under[0][1]})"'
        else:
            sid = g.i(f"{name}-on")
            g.defs.append(f'<mask id="{sid}" maskUnits="userSpaceOnUse" {rb}>{"".join(u[0].render("#FFFFFF") for u in under)}</mask>')
            attr = f'mask="url(#{sid})"'
        xml += f'<g {attr}>{shx}</g>\n    '
    g.surf.append((shape, mid, "clip-path" if single else "mask", _inner_box(shape)))
    xml += f'<g {"clip-path" if single else "mask"}="url(#{mid})"><rect {rb} fill="url(#{base})" />'
    xml += f'<rect {rb} fill="url(#{bnc})" />'
    if shine:
        xml += f'<rect {rb} fill="url(#{crw})" />'
    if gloss and shine and not flat:
        sf = g.blur(1.1)
        xml += (f'<ellipse cx="{f(x0 + .30 * w)}" cy="{f(y0 + .20 * h)}" rx="{f(.17 * w)}" ry="{f(.055 * h + 1.2)}" transform="rotate(-24 {f(x0 + .30 * w)} {f(y0 + .20 * h)})" '
                f'fill="#FFFFFF" fill-opacity="0.26" filter="url(#{sf})" />')
    if hem:  # spec 12.7: an INSET periwinkle edge (3px stroke, only the inner 1.5px survives the clip), never an outer stroke
        hc = hem if isinstance(hem, str) else HEM
        n = len(shape.prims)
        if n == 1:
            pr = shape.prims[0]
            if pr[0] == "fill" and pr[3] == 0:
                xml += shape.render_outline(hc, 3.0, ' stroke-opacity="0.38"')
            elif pr[3] >= 3.5:
                hid = g.i(f"{name}-hem0")
                g.defs.append(f'<mask id="{hid}" maskUnits="userSpaceOnUse" {rb}><rect {rb} fill="#FFFFFF" />{Shape([pr]).render("#020005", grow=-3.0)}</mask>')
                xml += f'<g mask="url(#{hid})"><rect {rb} fill="{hc}" fill-opacity="0.38" /></g>'
        elif n <= 8:
            # outline of the UNION: each primitive's outline is hidden wherever it lies inside another primitive
            so_ex = ' stroke-opacity="0.38"'
            op_ex = ' opacity="0.38"'
            for i, pr in enumerate(shape.prims):
                others = Shape(shape.prims[:i] + shape.prims[i + 1:])
                if pr[0] == "fill" and pr[3] == 0:
                    hid = g.i(f"{name}-hem{i}")
                    g.defs.append(f'<mask id="{hid}" maskUnits="userSpaceOnUse" {rb}><rect {rb} fill="#FFFFFF" />{others.render("#020005")}</mask>')
                    xml += f'<g mask="url(#{hid})">{Shape([pr]).render_outline(hc, 3.0, so_ex)}</g>'
                elif pr[3] >= 3.5:
                    hid = g.i(f"{name}-hem{i}")
                    g.defs.append(f'<mask id="{hid}" maskUnits="userSpaceOnUse" {rb}><rect {rb} fill="#FFFFFF" />{Shape([pr]).render("#020005", grow=-3.0)}{others.render("#020005")}</mask>')
                    xml += f'<g mask="url(#{hid})">{Shape([pr]).render(hc, extra=op_ex)}</g>'
    xml += "</g>"
    g.layer(name, xml)


def dark_rim(g, shape, op=0.55, k=(3.0, 3.4), color="#B3BCFF", name="drim"):
    """Lower-right inner rim for near-black symbols (same construction as objlib.dark_rim, spec 21.1): the part
    of the silhouette not covered by a copy of itself shifted up-left, feathered and filled periwinkle.  It sits inside
    the shape on the edge facing away from the 315 deg key, so it separates from #1E1F22 without a halo on white."""
    mid, b = g.i(f"{name}-m"), g.blur(1.1)
    g.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">{shape.render("#FFFFFF")}'
                  f'<g transform="translate({f(-k[0])} {f(-k[1])})" filter="url(#{b})">{shape.render("#0A0006")}</g></mask>')
    g.layer(name, f'<g mask="url(#{mid})" opacity="{op}">{shape.render(color)}</g>')


def tile(g, ramp, x=15, y=15, w=98, h=98, rx=22, name="tile", hem=False, gloss=True):
    """The shared satin badge with a deepened lower lip."""
    rp = RAMPS[ramp] if isinstance(ramp, str) else ramp
    sh = shape_rrect(x, y, w, h, rx)
    lit(g, name, sh, ramp, bbox=(x, y, x + w, y + h), hem=hem, gloss=gloss)
    k = rx * 0.293  # inset at which the corners of the box still lie inside the rounded corners
    g.surf[-1] = g.surf[-1][:3] + ((x + k, y + k, x + w - k, y + h - k),)
    cid = g.i(f"{name}-clip")
    g.defs.append(f'<clipPath id="{cid}"><path d="{rrect_d(x, y, w, h, rx)}" /></clipPath>')
    low = g.i(f"{name}-lip")
    g.defs.append(f'<linearGradient id="{low}" gradientUnits="userSpaceOnUse" x1="0" y1="{f(y + .78 * h)}" x2="0" y2="{f(y + h)}"><stop offset="0%" stop-color="{rp["deep"]}" stop-opacity="0" /><stop offset="100%" stop-color="{rp["deep"]}" stop-opacity="0.42" /></linearGradient>')
    outer = "M 0 0 H 128 V 128 H 0 Z "
    lowcut = rrect_d(x + 2, y - 3.5, w - 4, h, rx - 1.5)
    g.layer(name + "-lip",
            f'<g clip-path="url(#{cid})"><path d="{outer}{lowcut}" fill-rule="evenodd" fill="url(#{low})" /></g>')


def pict(g, name, shape, ramp, bbox=None, op=0.4, white="pearl"):
    """Bold rounded white pictogram on a tile of `ramp`."""
    rp = RAMPS[ramp] if isinstance(ramp, str) else ramp
    lit(g, name, shape, white, bbox=bbox, shadow=rp["deep"], shadow_op=op, shadow_off=(0.9, 1.7), bounce=mix(rp["bounce"], "#FFFFFF", .35), gloss=False, crown=0.0)


def ink(g, name, shape, bbox=None, ramp="plum", shadow=None):
    lit(g, name, shape, ramp, bbox=bbox, shadow=shadow, gloss=False, crown=0.15, flat=True)


def sphere(g, ramp, cx=64, cy=64, r=56, name="orb", hem=False):
    lit(g, name, Shape().disc(cx, cy, r), ramp, bbox=(cx - r, cy - r, cx + r, cy + r), hem=hem)


def write(g):
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, g.stem + ".svg"), "w") as fh:
        fh.write(g.svg())
