"""Shared construction kit for the lane-B Sillymoji smileys / emotion glyphs.

Every primitive is a copy-parametrisation of the approved specimens
(1f97a, 1f600, 1f62d, 1f979, 1faeb, 1f923, 2764, 1f480, penguin 1f427).
Ids written as "@name" are namespaced to "s<stem>-name" when the document renders.
"""
import math
import os

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "regular", "01-smileys-emotion")


def f(v):
    s = f"{v:.2f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pt(p, dx=0.0, dy=0.0):
    return f"{f(p[0] + dx)} {f(p[1] + dy)}"


def mix(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(ca, cb))


# --------------------------------------------------------------------------- document
class Doc:
    def __init__(self, stem, title, desc):
        self.stem = stem
        self.P = "s" + stem
        self.title = title
        self.desc = desc
        self.defs = {}
        self.layers = []

    def u(self, name):
        return f"url(#@{name})"

    def d(self, name, xml):
        if name not in self.defs:
            self.defs[name] = xml

    def add(self, xml):
        self.layers.append(xml)

    def render(self):
        defs = "\n".join("    " + x.strip() for x in self.defs.values())
        body = "\n\n".join("  " + x.strip() for x in self.layers)
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-{self.stem} desc-{self.stem}">
  <title id="title-{self.stem}">{self.title}</title>
  <desc id="desc-{self.stem}">{self.desc}</desc>

  <defs>
{defs}
  </defs>

{body}
</svg>
'''
        return svg.replace("@", self.P + "-")

    def write(self):
        path = os.path.join(OUT_DIR, f"{self.stem}.svg")
        with open(path, "w") as fh:
            fh.write(self.render())
        return path


def stops(lst):
    out = []
    for s in lst:
        off, col = s[0], s[1]
        op = f' stop-opacity="{f(s[2])}"' if len(s) > 2 else ""
        out.append(f'      <stop offset="{f(off)}%" stop-color="{col}"{op} />')
    return "\n".join(out)


def blur_filters(doc):
    doc.d("blur-shadow", '<filter id="@blur-shadow" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><feGaussianBlur stdDeviation="1.6" /></filter>')
    doc.d("blur-ridge", '<filter id="@blur-ridge" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><feGaussianBlur stdDeviation="1.15" /></filter>')
    doc.d("blur-soft", '<filter id="@blur-soft" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><feGaussianBlur stdDeviation="1.1" /></filter>')
    doc.d("blur-wide", '<filter id="@blur-wide" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><feGaussianBlur stdDeviation="3.2" /></filter>')


# --------------------------------------------------------------------------- ramps
YELLOW = dict(
    base=[(0, "#FFF587"), (28, "#FFE03D"), (58, "#FFB326"), (82, "#FF832B"), (94, "#F7645C"), (100, "#F25782")],
    bounce=[(0, "#FF6BA6", 0.72), (46, "#FF668E", 0.34), (100, "#FF7D54", 0)],
    crown=[(0, "#FFFCE0", 0.52), (55, "#FFF49E", 0.18), (100, "#FFE03D", 0)],
)
# warm "angry" sunset: same family, pushed toward tangerine-vermilion
ANGRY = dict(
    base=[(0, "#FFE56B"), (24, "#FFB32E"), (54, "#FF7A2B"), (80, "#F2483F"), (94, "#E0345A"), (100, "#C92A63")],
    bounce=[(0, "#FF6BA6", 0.72), (46, "#FF5C8D", 0.34), (100, "#FF5C5C", 0)],
    crown=[(0, "#FFF2C4", 0.52), (55, "#FFD98A", 0.18), (100, "#FFB32E", 0)],
    bry=40,
)
RED_FACE = dict(
    base=[(0, "#FFB58A"), (26, "#FF6258"), (56, "#EE3148"), (84, "#C9164B"), (100, "#9C1143")],
    bounce=[(0, "#FF78A8", 0.72), (48, "#FF5C8D", 0.34), (100, "#D91E4D", 0)],
    crown=[(0, "#FFD8BC", 0.55), (55, "#FF9C86", 0.2), (100, "#FF5454", 0)],
    bry=40,
)
PURPLE_FACE = dict(
    base=[(0, "#F2D6FF"), (26, "#CB96FF"), (56, "#A062FF"), (84, "#7438E6"), (100, "#52279F")],
    bounce=[(0, "#DE6BFF", 0.72), (46, "#C85AF0", 0.34), (100, "#9E5CFF", 0)],
    crown=[(0, "#F9ECFF", 0.55), (55, "#E6BAFF", 0.2), (100, "#CB96FF", 0)],
    bry=40,
)
WINE_FACE = dict(  # angry devil: deeper berry-violet
    base=[(0, "#EBC9FF"), (26, "#B678FF"), (56, "#8E4BEA"), (84, "#6428C4"), (100, "#431C86")],
    bounce=[(0, "#E070F5", 0.72), (46, "#C85AF0", 0.34), (100, "#8E4BEA", 0)],
    crown=[(0, "#F4DDFF", 0.5), (55, "#D9A8FF", 0.2), (100, "#B678FF", 0)],
    bry=40,
)
GREEN_FACE = dict(
    base=[(0, "#C8FA75"), (28, "#6FE06A"), (58, "#3BD466"), (84, "#12A67C"), (100, "#0D696B")],
    bounce=[(0, "#5CEAD4", 0.7), (46, "#5CEAD4", 0.3), (100, "#12A67C", 0)],
    crown=[(0, "#F0FFB8", 0.55), (55, "#C8FA75", 0.2), (100, "#3BD466", 0)],
    bry=40,
)
WHITE = dict(
    base=[(0, "#FFFFFF"), (24, "#FAF9FF"), (52, "#E9EBF6"), (86, "#C5CCE6"), (100, "#A7B2DB")],
    bounce=[(0, "#9CA8FF", 0.62), (50, "#B9B4F5", 0.26), (100, "#9CA8FF", 0)],
    crown=[(0, "#FFFFFF", 0.8), (55, "#FFFFFF", 0.28), (100, "#FFFFFF", 0)],
)
BROWN = dict(
    base=[(0, "#F2BE8A"), (30, "#BA7342"), (62, "#854434"), (86, "#6A3030"), (100, "#54222D")],
    bounce=[(0, "#B85E6B", 0.7), (46, "#B85E6B", 0.3), (100, "#B85E6B", 0)],
    crown=[(0, "#FFE0BA", 0.5), (55, "#F2BE8A", 0.18), (100, "#BA7342", 0)],
    bry=40,
)
HONEY = dict(  # tan muzzle / face patch
    base=[(0, "#FFF1D6"), (30, "#FFD9A6"), (62, "#F2BE8A"), (88, "#DDA074"), (100, "#C98B63")],
    bounce=[(0, "#FF9DB0", 0.5), (50, "#FF9DB0", 0.2), (100, "#FF9DB0", 0)],
    crown=[(0, "#FFFCE8", 0.55), (55, "#FFF1D6", 0.2), (100, "#FFD9A6", 0)],
)
SILVER = dict(
    base=[(0, "#FFFFFF"), (30, "#D4DDF2"), (62, "#B3BFDD"), (86, "#92A0C4"), (100, "#5C678F")],
    bounce=[(0, "#B8C8F5", 0.7), (46, "#B8C8F5", 0.3), (100, "#B8C8F5", 0)],
    crown=[(0, "#FFFFFF", 0.7), (55, "#FFFFFF", 0.25), (100, "#FFFFFF", 0)],
)
SLATE = dict(
    base=[(0, "#82759E"), (30, "#5E4E7C"), (58, "#4A3B61"), (84, "#2E1E3D"), (100, "#1E1129")],
    bounce=[(0, "#7A4E94", 0.72), (46, "#7A4E94", 0.32), (100, "#7A4E94", 0)],
    crown=[(0, "#E6D7FF", 0.5), (55, "#B7A4D9", 0.18), (100, "#82759E", 0)],
    bry=40,
)
BLUE = dict(
    base=[(0, "#8CE6FF"), (30, "#2EA6FF"), (62, "#2B62F0"), (86, "#2D32A6"), (100, "#2D32A6")],
    bounce=[(0, "#858FFF", 0.7), (46, "#858FFF", 0.3), (100, "#858FFF", 0)],
    crown=[(0, "#E0FBFF", 0.6), (55, "#B8F0FF", 0.2), (100, "#2EA6FF", 0)],
    bry=40,
)
GOLD = dict(
    base=[(0, "#FFFAD1"), (30, "#FFCF38"), (62, "#E38D1E"), (88, "#C46A22"), (100, "#A64E29")],
    bounce=[(0, "#FF8C6B", 0.7), (46, "#FF8C6B", 0.3), (100, "#FF8C6B", 0)],
    crown=[(0, "#FFFFF0", 0.6), (55, "#FFFAD1", 0.2), (100, "#FFCF38", 0)],
    bry=40,
)
PINK = dict(
    base=[(0, "#FFD4E6"), (28, "#FF6EA6"), (60, "#DE3885"), (86, "#B72870"), (100, "#9C1E63")],
    bounce=[(0, "#E87DFF", 0.66), (46, "#E87DFF", 0.28), (100, "#E87DFF", 0)],
    crown=[(0, "#FFF0F6", 0.55), (55, "#FFD4E6", 0.2), (100, "#FF6EA6", 0)],
    bry=40,
)
ORANGE = dict(
    base=[(0, "#FFE082"), (30, "#FF8C24"), (62, "#E8502A"), (86, "#C93C36"), (100, "#B82E42")],
    bounce=[(0, "#FF7388", 0.7), (46, "#FF7388", 0.3), (100, "#FF7388", 0)],
    crown=[(0, "#FFF4C4", 0.55), (55, "#FFE082", 0.2), (100, "#FF8C24", 0)],
    bry=40,
)


# --------------------------------------------------------------------------- generic organic volume (Shader 1)
def _map(box, x, y):
    bx, by, bw, bh = box
    return bx + (x - 8) / 112 * bw, by + (y - 8) / 112 * bh


def volume(doc, name, shapes, ramp, box, blur_ok=True):
    """3-pass base/bounce/crown volume. shapes: list of svg shape elements (no fill)."""
    bx, by, bw, bh = box
    S = (bw + bh) / 2 / 112
    cx, cy = _map(box, 58, 46)
    fx, fy = _map(box, 46, 24)
    base = f'''<radialGradient id="@{name}-base" gradientUnits="userSpaceOnUse" cx="{f(cx)}" cy="{f(cy)}" r="{f(76 * S)}" fx="{f(fx)}" fy="{f(fy)}">
{stops(ramp["base"])}
    </radialGradient>'''
    bcx, bcy = _map(box, 64, 122)
    bounce = f'''<radialGradient id="@{name}-bounce" gradientUnits="userSpaceOnUse" cx="{f(bcx)}" cy="{f(bcy)}" r="{f(44 * S)}">
{stops(ramp["bounce"])}
    </radialGradient>'''
    ccx, ccy = _map(box, 56, 24)
    crown = f'''<radialGradient id="@{name}-crown" gradientUnits="userSpaceOnUse" cx="{f(ccx)}" cy="{f(ccy)}" r="{f(34 * S)}">
{stops(ramp["crown"])}
    </radialGradient>'''
    doc.d(f"{name}-base", base)
    doc.d(f"{name}-bounce", bounce)
    doc.d(f"{name}-crown", crown)
    inner = "".join(shapes)
    if len(shapes) == 1:
        doc.d(f"clip-{name}", f'<clipPath id="@clip-{name}">{inner}</clipPath>')
        clip = f'clip-path="url(#@clip-{name})"'
    else:
        doc.d(f"clip-{name}", f'<mask id="@clip-{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><g fill="#FFFFFF">{inner}</g></mask>')
        clip = f'mask="url(#@clip-{name})"'
    bex, bey = _map(box, 64, 121)
    cex, cey = _map(box, 56, 24)
    return f'''<g fill="url(#@{name}-base)">{inner}</g>
    <g {clip}>
      <ellipse cx="{f(bex)}" cy="{f(bey)}" rx="{f(50 * bw / 112)}" ry="{f(ramp.get("bry", 22) * bh / 112)}" fill="url(#@{name}-bounce)" />
      <ellipse cx="{f(cex)}" cy="{f(cey)}" rx="{f(34 * bw / 112)}" ry="{f(18 * bh / 112)}" transform="rotate(-10 {f(cex)} {f(cey)})" fill="url(#@{name}-crown)" />
    </g>'''


def face_sphere(doc, ramp=YELLOW, extra_clipped="", name="face"):
    """The anchor sphere, verbatim geometry of 1f97a (id 'face' => @face-base etc.)."""
    doc.d(f"clip-{name}", f'<clipPath id="@clip-{name}"><circle cx="64" cy="64" r="56" /></clipPath>')
    doc.d(f"{name}-base", f'''<radialGradient id="@{name}-base" gradientUnits="userSpaceOnUse" cx="58" cy="46" r="76" fx="46" fy="24">
{stops(ramp["base"])}
    </radialGradient>''')
    doc.d(f"{name}-bounce", f'''<radialGradient id="@{name}-bounce" gradientUnits="userSpaceOnUse" cx="64" cy="122" r="44">
{stops(ramp["bounce"])}
    </radialGradient>''')
    doc.d(f"{name}-crown", f'''<radialGradient id="@{name}-crown" gradientUnits="userSpaceOnUse" cx="56" cy="24" r="34">
{stops(ramp["crown"])}
    </radialGradient>''')
    return f'''<g id="layer-face-sphere">
    <circle cx="64" cy="64" r="56" fill="url(#@{name}-base)" />
    <g clip-path="url(#@clip-{name})">
      <ellipse cx="64" cy="{ramp.get("bcy", 121)}" rx="50" ry="{ramp.get("bry", 22)}" fill="url(#@{name}-bounce)" />
      <ellipse cx="56" cy="24" rx="34" ry="18" transform="rotate(-10 56 24)" fill="url(#@{name}-crown)" />
{extra_clipped}
    </g>
  </g>'''


def blush(doc, cx, cy, rx=14, ry=10.5, strength=0.32):
    doc.d("blush", f'''<radialGradient id="@blush" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FF5E8A" stop-opacity="{f(strength)}" />
      <stop offset="56%" stop-color="#FF6B8A" stop-opacity="{f(strength * 0.44)}" />
      <stop offset="100%" stop-color="#FF832B" stop-opacity="0" />
    </radialGradient>''')
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="url(#@blush)" />'


# --------------------------------------------------------------------------- geometry helpers
def round_poly(pts, r, closed=True):
    """Polygon with quadratic rounded corners. r may be a number or a list per vertex."""
    n = len(pts)
    rs = r if isinstance(r, (list, tuple)) else [r] * n
    segs = []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        v1 = (p0[0] - p1[0], p0[1] - p1[1])
        v2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1, l2 = math.hypot(*v1), math.hypot(*v2)
        rr = min(rs[i], l1 / 2, l2 / 2)
        a = (p1[0] + v1[0] / l1 * rr, p1[1] + v1[1] / l1 * rr)
        b = (p1[0] + v2[0] / l2 * rr, p1[1] + v2[1] / l2 * rr)
        segs.append((a, p1, b))
    d = f"M {pt(segs[0][0])} "
    for i, (a, p1, b) in enumerate(segs):
        if i > 0:
            d += f"L {pt(a)} "
        d += f"Q {pt(p1)} {pt(b)} "
    return d + "Z"


def star_pts(cx, cy, R, r, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        rr = R if i % 2 == 0 else r
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def sparkle_path(cx, cy, R, waist=0.2):
    """Four-point sparkle with concave sides."""
    k = R * waist
    return (f"M {f(cx)} {f(cy - R)} Q {f(cx + k)} {f(cy - k)} {f(cx + R)} {f(cy)} Q {f(cx + k)} {f(cy + k)} {f(cx)} {f(cy + R)} "
            f"Q {f(cx - k)} {f(cy + k)} {f(cx - R)} {f(cy)} Q {f(cx - k)} {f(cy - k)} {f(cx)} {f(cy - R)} Z")


def drop_path(T, d, L, r):
    """Liquid drop: tip T, unit-ish direction d (tip -> bulb), length L, bulb radius r. Returns (path, bulb centre)."""
    l = math.hypot(*d)
    d = (d[0] / l, d[1] / l)
    n = (-d[1], d[0])
    C = (T[0] + d[0] * (L - r), T[1] + d[1] * (L - r))
    pl_ = (C[0] + n[0] * r, C[1] + n[1] * r)
    pr = (C[0] - n[0] * r, C[1] - n[1] * r)
    # the handles at the bulb run parallel to d, so the sides meet the arc tangentially (a free quadratic leaves a shoulder)
    k, h = (L - r) * 0.42, (L - r) * 0.5
    c1 = (T[0] + d[0] * k + n[0] * r * 0.16, T[1] + d[1] * k + n[1] * r * 0.16)
    c2 = (T[0] + d[0] * k - n[0] * r * 0.16, T[1] + d[1] * k - n[1] * r * 0.16)
    hl = (pl_[0] - d[0] * h, pl_[1] - d[1] * h)
    hr = (pr[0] - d[0] * h, pr[1] - d[1] * h)
    return (f"M {pt(T)} C {pt(c1)} {pt(hl)} {pt(pl_)} A {f(r)} {f(r)} 0 0 0 {pt(pr)} C {pt(hr)} {pt(c2)} {pt(T)} Z"), C


def liquid_defs(doc):
    doc.d("liquid", '''<linearGradient id="@liquid" x1="22%" y1="0%" x2="72%" y2="100%">
      <stop offset="0%" stop-color="#B0F3FF" stop-opacity="0.96" />
      <stop offset="32%" stop-color="#3DBBFF" stop-opacity="0.95" />
      <stop offset="72%" stop-color="#2B6AF0" stop-opacity="0.94" />
      <stop offset="100%" stop-color="#3C46C9" stop-opacity="0.96" />
    </linearGradient>''')


def liquid_drop(doc, T, d, L, r, shadow_color="#C94563", glint=True):
    """Shader 3 drop: warm cast shadow, unified liquid volume, upper-left glint."""
    liquid_defs(doc)
    blur_filters(doc)
    p, C = drop_path(T, d, L, r)
    out = f'<path d="{p}" transform="translate(1.2 1.8)" fill="{shadow_color}" fill-opacity="0.22" filter="url(#@blur-shadow)" />\n'
    out += f'    <path d="{p}" fill="url(#@liquid)" />\n'
    if glint:
        gx, gy = C[0] - r * 0.34, C[1] - r * 0.3
        out += f'    <ellipse cx="{f(gx)}" cy="{f(gy)}" rx="{f(r * 0.36)}" ry="{f(r * 0.24)}" transform="rotate(-32 {f(gx)} {f(gy)})" fill="#FFFFFF" fill-opacity="0.9" />\n'
        out += f'    <circle cx="{f(C[0] + r * 0.4)}" cy="{f(C[1] + r * 0.42)}" r="{f(max(r * 0.15, 0.9))}" fill="#E0FBFF" fill-opacity="0.8" />'
    return out, C


def cheek_stream_path(p0, p1, p2, w0, r, n=28):
    """Closed outline of a tear running along a quadratic centerline p0->p2, widening from w0 to a
    round bead of radius r at p2 (one continuous wet shape, spec 5.4b)."""
    def q(t):
        a, b, c = (1 - t) ** 2, 2 * t * (1 - t), t * t
        return (a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1])

    def tan(t):
        dx = 2 * (1 - t) * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0])
        dy = 2 * (1 - t) * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1])
        l = math.hypot(dx, dy)
        return dx / l, dy / l

    def w(t):
        u = min(1.0, max(0.0, (t - 0.45) / 0.5))
        return w0 + (r - w0) * (u * u * (3 - 2 * u))
    left, right = [], []
    for k in range(n + 1):
        t = k / n
        c = q(t)
        tx, ty = tan(t)
        nx, ny = -ty, tx
        left.append((c[0] + nx * w(t), c[1] + ny * w(t)))
        right.append((c[0] - nx * w(t), c[1] - ny * w(t)))
    tx, ty = tan(1.0)
    nx, ny = -ty, tx
    cap = [(p2[0] + nx * r * math.cos(math.pi * k / 12) + tx * r * math.sin(math.pi * k / 12),
            p2[1] + ny * r * math.cos(math.pi * k / 12) + ty * r * math.sin(math.pi * k / 12)) for k in range(1, 12)]
    pts = left + cap + right[::-1]
    return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"


def liquid_stream(doc, p0, p1, p2, w0=1.5, r=5.4, side=-1, shadow_color="#C94563"):
    """Shader 3 cheek tear: shadow + one liquid volume + bead glint. side=-1 glint leans toward the face centre-right."""
    liquid_defs(doc)
    blur_filters(doc)
    p = cheek_stream_path(p0, p1, p2, w0, r)
    gx, gy = p2[0] - side * r * 0.34, p2[1] - r * 0.34
    out = f'<path d="{p}" transform="translate(1.2 1.8)" fill="{shadow_color}" fill-opacity="0.22" filter="url(#@blur-shadow)" />\n'
    out += f'    <path d="{p}" fill="url(#@liquid)" />\n'
    out += f'    <ellipse cx="{f(gx)}" cy="{f(gy)}" rx="{f(r * 0.36)}" ry="{f(r * 0.22)}" transform="rotate({f(-side * 38)} {f(gx)} {f(gy)})" fill="#FFFFFF" fill-opacity="0.9" />\n'
    out += f'    <circle cx="{f(p2[0] + side * r * 0.4)}" cy="{f(p2[1] + r * 0.42)}" r="{f(max(r * 0.15, 0.9))}" fill="#E0FBFF" fill-opacity="0.8" />'
    return out


# --------------------------------------------------------------------------- Shader 4: tubular ink
def _unit(v):
    l = math.hypot(*v) or 1
    return (v[0] / l, v[1] / l)


def quad_capsule(p0, c, p1, w):
    h = w / 2
    t0, t1 = _unit((c[0] - p0[0], c[1] - p0[1])), _unit((p1[0] - c[0], p1[1] - c[1]))
    n0, n1 = (-t0[1], t0[0]), (-t1[1], t1[0])
    k = 1 + n0[0] * n1[0] + n0[1] * n1[1]
    m = ((n0[0] + n1[0]) / k, (n0[1] + n1[1]) / k)
    aL, bL = (p0[0] + n0[0] * h, p0[1] + n0[1] * h), (p1[0] + n1[0] * h, p1[1] + n1[1] * h)
    aR, bR = (p0[0] - n0[0] * h, p0[1] - n0[1] * h), (p1[0] - n1[0] * h, p1[1] - n1[1] * h)
    cL, cR = (c[0] + m[0] * h, c[1] + m[1] * h), (c[0] - m[0] * h, c[1] - m[1] * h)

    def sweep(A, ctr, tdir):
        a = (A[0] - ctr[0], A[1] - ctr[1])
        mm = (tdir[0] * h, tdir[1] * h)
        return 1 if a[0] * mm[1] - a[1] * mm[0] > 0 else 0

    s1 = sweep(bL, p1, t1)
    s0 = sweep(aR, p0, (-t0[0], -t0[1]))
    return (f"M {pt(aL)} Q {pt(cL)} {pt(bL)} A {f(h)} {f(h)} 0 0 {s1} {pt(bR)} Q {pt(cR)} {pt(aR)} A {f(h)} {f(h)} 0 0 {s0} {pt(aL)} Z")


def _up_normal(p0, c, p1):
    t = _unit((p1[0] - p0[0], p1[1] - p0[1]))
    n = (-t[1], t[0])
    if n[0] * -0.35 + n[1] * -1 < 0:
        n = (-n[0], -n[1])
    return n


def ink_quad(doc, name, p0, c, p1, w=7.0, shadow="#CC5229", ridge=True, shadow_op=0.22):
    """Closed rounded capsule along a single quadratic Bezier, clipped feathered ridge, soft contact shadow."""
    blur_filters(doc)
    cap = quad_capsule(p0, c, p1, w)
    doc.d(f"clip-{name}", f'<clipPath id="@clip-{name}"><path d="{cap}" /></clipPath>')
    sh = f"M {pt(p0, 0, 1.7)} Q {pt(c, 0, 1.7)} {pt(p1, 0, 1.7)}"
    out = f'<path d="{sh}" fill="none" stroke="{shadow}" stroke-opacity="{f(shadow_op)}" stroke-width="{f(w + 0.4)}" stroke-linecap="round" filter="url(#@blur-shadow)" />\n'
    out += f'    <g clip-path="url(#@clip-{name})">\n      <path d="{cap}" fill="#3B1A2E" />\n'
    if ridge:
        n = _up_normal(p0, c, p1)
        o = w * 0.27
        rp = f"M {pt(p0, n[0] * o, n[1] * o)} Q {pt(c, n[0] * o, n[1] * o)} {pt(p1, n[0] * o, n[1] * o)}"
        out += f'      <path d="{rp}" fill="none" stroke="#8C5978" stroke-opacity="0.58" stroke-width="{f(w * 0.4)}" stroke-linecap="round" filter="url(#@blur-ridge)" />\n'
    out += "    </g>"
    return out


def ink_path(doc, name, d, w=7.0, shadow="#CC5229", ridge_shift=(-0.5, -2.0), shadow_op=0.22):
    """Same shader for arbitrary stroked paths (polylines, cubics): the round-capped stroke is its own mask."""
    blur_filters(doc)
    doc.d(f"clip-{name}", f'<mask id="@clip-{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"><path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" /></mask>')
    out = f'<path d="{d}" transform="translate(0 1.7)" fill="none" stroke="{shadow}" stroke-opacity="{f(shadow_op)}" stroke-width="{f(w + 0.4)}" stroke-linecap="round" stroke-linejoin="round" filter="url(#@blur-shadow)" />\n'
    out += f'    <g mask="url(#@clip-{name})">\n      <path d="{d}" fill="none" stroke="#3B1A2E" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" />\n'
    out += f'      <path d="{d}" transform="translate({f(ridge_shift[0])} {f(ridge_shift[1])})" fill="none" stroke="#8C5978" stroke-opacity="0.58" stroke-width="{f(w * 0.38)}" stroke-linecap="round" stroke-linejoin="round" filter="url(#@blur-ridge)" />\n    </g>'
    return out


def brow(doc, name, p0, c, p1, w=7.0):
    return ink_quad(doc, name, p0, c, p1, w, "#CC5229")


def mouth_q(doc, name, p0, c, p1, w=7.0):
    return ink_quad(doc, name, p0, c, p1, w, "#C9483B")


# --------------------------------------------------------------------------- Shader 2: glossy eyes
def eye_defs(doc, big=False):
    doc.d("eye-halo", '''<linearGradient id="@eye-halo" x1="50%" y1="45%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#FFF2EE" stop-opacity="0" />
      <stop offset="52%" stop-color="#FFF2EE" stop-opacity="0.28" />
      <stop offset="100%" stop-color="#FFF9F7" stop-opacity="0.62" />
    </linearGradient>''')
    doc.d("eye-halo-big", '''<linearGradient id="@eye-halo-big" x1="50%" y1="36%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#FFF2EE" stop-opacity="0" />
      <stop offset="42%" stop-color="#FFF2EE" stop-opacity="0.34" />
      <stop offset="100%" stop-color="#FFF9F7" stop-opacity="0.76" />
    </linearGradient>''')
    doc.d("eye-base", '''<linearGradient id="@eye-base" x1="46%" y1="0%" x2="54%" y2="100%">
      <stop offset="0%" stop-color="#26111F" />
      <stop offset="52%" stop-color="#36182B" />
      <stop offset="82%" stop-color="#582344" />
      <stop offset="100%" stop-color="#873865" />
    </linearGradient>''')
    doc.d("eye-berry", '''<radialGradient id="@eye-berry" cx="50%" cy="58%" r="50%">
      <stop offset="0%" stop-color="#BD5B8D" stop-opacity="0.48" />
      <stop offset="60%" stop-color="#8F3A68" stop-opacity="0.2" />
      <stop offset="100%" stop-color="#36182B" stop-opacity="0" />
    </radialGradient>''')
    doc.d("eye-rim", '''<radialGradient id="@eye-rim" cx="50%" cy="48%" r="54%" fx="50%" fy="48%">
      <stop offset="0%" stop-color="#26111F" stop-opacity="0" />
      <stop offset="76%" stop-color="#26111F" stop-opacity="0" />
      <stop offset="100%" stop-color="#1D0B17" stop-opacity="0.36" />
    </radialGradient>''')
    doc.d("catchlight", '''<linearGradient id="@catchlight" x1="20%" y1="0%" x2="80%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.96" />
      <stop offset="100%" stop-color="#FFF4EA" stop-opacity="0.86" />
    </linearGradient>''')
    blur_filters(doc)


def catchlights(cx, cy, k, ky=None, rot=-20):
    ky = ky if ky is not None else k
    return (f'<ellipse cx="{f(cx - 2.9 * k)}" cy="{f(cy - 5.1 * ky)}" rx="{f(2.9 * k)}" ry="{f(3.7 * k)}" transform="rotate({rot} {f(cx - 2.9 * k)} {f(cy - 5.1 * ky)})" fill="url(#@catchlight)" />\n'
            f'      <circle cx="{f(cx + 3.5 * k)}" cy="{f(cy + 5.2 * ky)}" r="{f(max(1.5 * k, 1.35))}" fill="#FFFDF8" fill-opacity="0.88" />')


def eye(doc, name, cx, cy, rx=8.6, ry=11.6, side=-1, halo=True, shadow=True, cl=True, rot=0):
    """Tier-2 friendly eye (rx<11) or Tier-1 oversized eye, scaled from the anchors."""
    eye_defs(doc)
    big = rx >= 11
    k = rx / 8.6
    ky = ry / 11.6
    tr = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ""
    doc.d(f"clip-{name}", f'<clipPath id="@clip-{name}"><ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}"{tr} /></clipPath>')
    out = ""
    if halo:
        # Shader 5 socket halo: only a thin lower crescent, never wider than the lens and never above its midline
        s_ = rx / 15 if big else 1.0
        off_h = 1.7 * s_ if big else 1.3
        off_s = 3.1 * s_ if big else 1.8
        doc.d(f"clip-halo-{name}", f'<clipPath id="@clip-halo-{name}"><rect x="{f(cx - rx)}" y="{f(cy)}" width="{f(2 * rx)}" height="{f(ry + 6)}" /></clipPath>')
        hid = "eye-halo-big" if big else "eye-halo"
        out += (f'<g clip-path="url(#@clip-halo-{name})">\n        <ellipse cx="{f(cx)}" cy="{f(cy + off_s)}" rx="{f(rx)}" ry="{f(ry)}" fill="#D95E32" fill-opacity="{0.16 if big else 0.14}" filter="url(#@blur-shadow)" />\n'
                f'        <ellipse cx="{f(cx)}" cy="{f(cy + off_h)}" rx="{f(rx)}" ry="{f(ry)}" fill="url(#@{hid})" />\n      </g>\n      ')
    out += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}"{tr} fill="url(#@eye-base)" />\n      '
    out += f'<g clip-path="url(#@clip-{name})">\n        <ellipse cx="{f(cx)}" cy="{f(cy + ry * 0.62)}" rx="{f(rx * 0.79)}" ry="{f(ry * 0.47)}"{tr} fill="url(#@eye-berry)" />\n'
    if big:
        out += f'        <ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}"{tr} fill="url(#@eye-rim)" />\n'
    out += "      </g>\n      "
    if cl:
        if big:
            s = rx / 15
            out += (f'<ellipse cx="{f(cx - 5.4 * s)}" cy="{f(cy - 7.7 * s)}" rx="{f(5.1 * s)}" ry="{f(6.3 * s)}" transform="rotate(-22 {f(cx - 5.4 * s)} {f(cy - 7.7 * s)})" fill="url(#@catchlight)" />\n      '
                    f'<circle cx="{f(cx + 6.2 * s)}" cy="{f(cy + 7.5 * s)}" r="{f(2.6 * s)}" fill="#FFFDF8" fill-opacity="0.9" />')
        else:
            out += catchlights(cx, cy, k, ky)
    return f'<g id="eye-{name}">\n      {out}\n    </g>'


def eye_wide(doc, name, cx, cy, r=15, pr=8.5, look=(0, 0), side=-1):
    """Bulging sclera eye (white object ramp, periwinkle hem) with a glossy plum iris."""
    eye_defs(doc)
    doc.d(f"sclera-{name}", f'''<radialGradient id="@sclera-{name}" gradientUnits="userSpaceOnUse" cx="{f(cx + 2)}" cy="{f(cy + 1)}" r="{f(r * 1.25)}" fx="{f(cx - r * 0.35)}" fy="{f(cy - r * 0.45)}">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="42%" stop-color="#FAF9FF" />
      <stop offset="74%" stop-color="#E9EBF6" />
      <stop offset="92%" stop-color="#C5CCE6" />
      <stop offset="100%" stop-color="#A7B2DB" />
    </radialGradient>''')
    px, py = cx + look[0], cy + look[1]
    k = pr / 8.6
    doc.d(f"clip-{name}", f'<clipPath id="@clip-{name}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" /></clipPath>')
    doc.d(f"clip-iris-{name}", f'<clipPath id="@clip-iris-{name}"><ellipse cx="{f(px)}" cy="{f(py)}" rx="{f(pr)}" ry="{f(pr * 1.1)}" /></clipPath>')
    out = f'<circle cx="{f(cx)}" cy="{f(cy + 1.4)}" r="{f(r + 0.6)}" fill="#D95E32" fill-opacity="0.16" filter="url(#@blur-shadow)" />\n      '
    out += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#@sclera-{name})" />\n      '
    out += f'<ellipse cx="{f(px)}" cy="{f(py)}" rx="{f(pr)}" ry="{f(pr * 1.1)}" fill="url(#@eye-base)" />\n      '
    out += f'<g clip-path="url(#@clip-iris-{name})"><ellipse cx="{f(px)}" cy="{f(py + pr * 0.68)}" rx="{f(pr * 0.8)}" ry="{f(pr * 0.52)}" fill="url(#@eye-berry)" /></g>\n      '
    out += catchlights(px, py, k * 1.0, k * 1.1)
    return f'<g id="eye-{name}">\n      {out}\n    </g>'


# --------------------------------------------------------------------------- mouths
def mouth_defs(doc):
    doc.d("mouth-cavity", '''<linearGradient id="@mouth-cavity" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#26101E" />
      <stop offset="55%" stop-color="#451732" />
      <stop offset="100%" stop-color="#6B2046" />
    </linearGradient>''')
    doc.d("teeth", '''<linearGradient id="@teeth" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="70%" stop-color="#F6F7FC" />
      <stop offset="100%" stop-color="#DDE3F3" />
    </linearGradient>''')
    doc.d("tongue", '''<radialGradient id="@tongue" cx="42%" cy="18%" r="82%" fx="34%" fy="10%">
      <stop offset="0%" stop-color="#FF8DA8" />
      <stop offset="55%" stop-color="#FF5480" />
      <stop offset="100%" stop-color="#D1285C" />
    </radialGradient>''')
    blur_filters(doc)


def cavity(doc, name, d, inner="", seam=True, seam_w=2.6, shadow=True, dy=1.4):
    """Open mouth: warm shadow, plum->wine cavity, then clipped extras (teeth, tongue) and the lip seam."""
    mouth_defs(doc)
    doc.d(f"clip-{name}", f'<clipPath id="@clip-{name}"><path d="{d}" /></clipPath>')
    out = ""
    if shadow:
        out += f'<path d="{d}" transform="translate(0 {f(dy)})" fill="#C9483B" fill-opacity="0.16" filter="url(#@blur-shadow)" />\n    '
    out += f'<path d="{d}" fill="url(#@mouth-cavity)" />\n    '
    out += f'<g clip-path="url(#@clip-{name})">\n{inner}\n'
    if seam:
        out += f'      <path d="{d}" fill="none" stroke="#331528" stroke-width="{f(seam_w)}" />\n'
    out += "    </g>"
    return out


def tongue_ellipse(cx, cy, rx, ry, rot=0):
    tr = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ""
    return f'      <ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}"{tr} fill="url(#@tongue)" />'


def teeth_bar(d_top, d_shadow=None):
    out = ""
    if d_shadow:
        out += f'      <path d="{d_shadow}" fill="#1D0B17" fill-opacity="0.32" filter="url(#@blur-soft)" />\n'
    return out + f'      <path d="{d_top}" fill="url(#@teeth)" />'


# --------------------------------------------------------------------------- hearts (2764 template, parametrised)
HEART_D = [  # cubic template from 2764: start point + 8 cubic segments (cx1,cy1,cx2,cy2,x,y)
    (64.0, 113.5),
    (60.8, 113.5, 57.6, 111.8, 54.2, 109.1),
    (33.4, 92.6, 10.5, 74.4, 10.5, 47.5),
    (10.5, 29.0, 24.6, 16.5, 41.2, 16.5),
    (51.6, 16.5, 59.5, 21.8, 64.0, 29.4),
    (68.5, 21.8, 76.4, 16.5, 86.8, 16.5),
    (103.4, 16.5, 117.5, 29.0, 117.5, 47.5),
    (117.5, 74.4, 94.6, 92.6, 73.8, 109.1),
    (70.4, 111.8, 67.2, 113.5, 64.0, 113.5),
]
HEART_C = (64.0, 65.0)


class Place:
    """Affine placement (rotate about the heart centre, scale, translate). Light direction is never rotated."""

    def __init__(self, s=1.0, tx=0.0, ty=0.0, rot=0.0, c=HEART_C):
        self.s, self.tx, self.ty, self.rot, self.c = s, tx, ty, rot, c

    def p(self, x, y, rotate=True):
        dx, dy = x - self.c[0], y - self.c[1]
        if rotate and self.rot:
            a = math.radians(self.rot)
            dx, dy = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
        return self.c[0] + dx * self.s + self.tx, self.c[1] + dy * self.s + self.ty

    def d(self, cmds):
        out = []
        for i, seg in enumerate(cmds):
            if i == 0:
                out.append(f"M {pt(self.p(*seg))}")
            else:
                pts = [self.p(seg[j], seg[j + 1]) for j in (0, 2, 4)]
                out.append("C " + " ".join(pt(q) for q in pts))
        return " ".join(out) + " Z"


def heart_family(hl, core, fall, rim, bounce):
    return dict(hl=hl, core=core, fall=fall, rim=rim, bounce=bounce)


HEARTS = {
    "red": heart_family("#FFB58A", "#FF5454", "#C9164B", "#9C1143", "#FF78A8"),
    "orange": heart_family("#FFE082", "#FF8C24", "#E8502A", "#B82E42", "#FF7388"),
    "yellow": heart_family("#FFFAC0", "#FFE03D", "#FFA81E", "#E0711F", "#FFB070"),
    "green": heart_family("#C8FA75", "#3BD466", "#12A67C", "#0D696B", "#5CEAD4"),
    "teal": heart_family("#C4FFFF", "#29D4E8", "#178CE0", "#1D4BB8", "#70B8FF"),
    "blue": heart_family("#8CE6FF", "#2EA6FF", "#2B62F0", "#2D32A6", "#858FFF"),
    "purple": heart_family("#E6BAFF", "#9E5CFF", "#6A32D9", "#401C8C", "#DE6BFF"),
    "pink": heart_family("#FFD4E6", "#FF6EA6", "#DE3885", "#9C1E63", "#E87DFF"),
    "brown": heart_family("#F2BE8A", "#BA7342", "#854434", "#54222D", "#B85E6B"),
    "slate": heart_family("#82759E", "#4A3B61", "#2E1E3D", "#1E1129", "#7A4E94"),
    "grey": heart_family("#E3E8F7", "#A9B4D3", "#7683AA", "#4D5886", "#B8C8F5"),
    "white": heart_family("#FFFFFF", "#ECEEF9", "#C5CCE6", "#A7B2DB", "#9CA8FF"),
}


def heart(doc, name, fam, place=None, with_spec=True, glow=True, extra_clipped=""):
    """Plump lineless heart: base volume + bounce + lobe glows + spec pill (2764 construction)."""
    pl = place or Place()
    fm = HEARTS[fam] if isinstance(fam, str) else fam
    d = pl.d(HEART_D)
    s = pl.s

    def mp(x, y):
        return pl.p(x, y, rotate=False)

    cx, cy = mp(56, 46)
    fx, fy = mp(42, 28)
    doc.d(f"{name}-base", f'''<radialGradient id="@{name}-base" gradientUnits="userSpaceOnUse" cx="{f(cx)}" cy="{f(cy)}" r="{f(76 * s)}" fx="{f(fx)}" fy="{f(fy)}">
      <stop offset="0%" stop-color="{fm["hl"]}" />
      <stop offset="26%" stop-color="{fm["core"]}" />
      <stop offset="56%" stop-color="{mix(fm["core"], fm["fall"], 0.48)}" />
      <stop offset="84%" stop-color="{fm["fall"]}" />
      <stop offset="100%" stop-color="{fm["rim"]}" />
    </radialGradient>''')
    bx, by = mp(64, 116)
    doc.d(f"{name}-bounce", f'''<radialGradient id="@{name}-bounce" gradientUnits="userSpaceOnUse" cx="{f(bx)}" cy="{f(by)}" r="{f(46 * s)}">
      <stop offset="0%" stop-color="{fm["bounce"]}" stop-opacity="0.72" />
      <stop offset="48%" stop-color="{mix(fm["bounce"], fm["core"], 0.35)}" stop-opacity="0.34" />
      <stop offset="100%" stop-color="{fm["fall"]}" stop-opacity="0" />
    </radialGradient>''')
    lx, ly = mp(37, 36)
    rx_, ry_ = mp(89, 37)
    gl = mix(fm["hl"], "#FFFFFF", 0.3)
    doc.d(f"{name}-glow-l", f'''<radialGradient id="@{name}-glow-l" gradientUnits="userSpaceOnUse" cx="{f(lx)}" cy="{f(ly)}" r="{f(24 * s)}">
      <stop offset="0%" stop-color="{gl}" stop-opacity="0.62" />
      <stop offset="55%" stop-color="{mix(fm["hl"], fm["core"], 0.5)}" stop-opacity="0.22" />
      <stop offset="100%" stop-color="{fm["core"]}" stop-opacity="0" />
    </radialGradient>''')
    doc.d(f"{name}-glow-r", f'''<radialGradient id="@{name}-glow-r" gradientUnits="userSpaceOnUse" cx="{f(rx_)}" cy="{f(ry_)}" r="{f(20 * s)}">
      <stop offset="0%" stop-color="{mix(fm["hl"], "#FFFFFF", 0.1)}" stop-opacity="0.42" />
      <stop offset="55%" stop-color="{mix(fm["hl"], fm["core"], 0.6)}" stop-opacity="0.14" />
      <stop offset="100%" stop-color="{fm["core"]}" stop-opacity="0" />
    </radialGradient>''')
    doc.d(f"{name}-spec", f'''<linearGradient id="@{name}-spec" x1="20%" y1="0%" x2="80%" y2="100%">
      <stop offset="0%" stop-color="#FFFDF8" stop-opacity="0.58" />
      <stop offset="100%" stop-color="{mix(fm["hl"], "#FFFFFF", 0.5)}" stop-opacity="0.12" />
    </linearGradient>''')
    doc.d(f"clip-{name}", f'<clipPath id="@clip-{name}"><path d="{d}" /></clipPath>')
    ex, ey = mp(64, 112)
    l1 = mp(37, 36)
    l2 = mp(89, 37)
    sp = mp(32.5, 34.5)
    spec = f'<ellipse cx="{f(sp[0])}" cy="{f(sp[1])}" rx="{f(9.5 * s)}" ry="{f(5 * s)}" transform="rotate(-34 {f(sp[0])} {f(sp[1])})" fill="url(#@{name}-spec)" />' if with_spec else ""
    glows = (f'<ellipse cx="{f(l1[0])}" cy="{f(l1[1])}" rx="{f(22 * s)}" ry="{f(17 * s)}" transform="rotate(-18 {f(l1[0])} {f(l1[1])})" fill="url(#@{name}-glow-l)" />\n'
             f'      <ellipse cx="{f(l2[0])}" cy="{f(l2[1])}" rx="{f(18 * s)}" ry="{f(14 * s)}" transform="rotate(14 {f(l2[0])} {f(l2[1])})" fill="url(#@{name}-glow-r)" />') if glow else ""
    return d, f'''<path d="{d}" fill="url(#@{name}-base)" />
    <g clip-path="url(#@clip-{name})">
      <ellipse cx="{f(ex)}" cy="{f(ey)}" rx="{f(48 * s)}" ry="{f(26 * s)}" fill="url(#@{name}-bounce)" />
      {glows}
      {spec}
{extra_clipped}
    </g>'''


# --------------------------------------------------------------------------- generic glossy emissive / satin helpers
def emissive_defs(doc, name="fire"):
    doc.d(name, f'''<radialGradient id="@{name}" gradientUnits="userSpaceOnUse" cx="64" cy="68" r="58">
      <stop offset="0%" stop-color="#FFFCE0" />
      <stop offset="30%" stop-color="#FFE03D" />
      <stop offset="62%" stop-color="#FF832B" />
      <stop offset="100%" stop-color="#FF4545" stop-opacity="0.94" />
    </radialGradient>''')



# --------------------------------------------------------------------------- additional helpers (masked volumes, family ramps, path rotation)
import re as _re


def fam_ramp(fam):
    """Volume ramp (base/bounce/crown) from a heart family so any shape can reuse the family colours."""
    fm = HEARTS[fam] if isinstance(fam, str) else fam
    return dict(
        base=[(0, fm["hl"]), (26, fm["core"]), (56, mix(fm["core"], fm["fall"], 0.48)), (84, fm["fall"]), (100, fm["rim"])],
        bounce=[(0, fm["bounce"], 0.72), (48, mix(fm["bounce"], fm["core"], 0.35), 0.34), (100, fm["fall"], 0)],
        crown=[(0, mix(fm["hl"], "#FFFFFF", 0.35), 0.55), (55, mix(fm["hl"], fm["core"], 0.5), 0.2), (100, fm["core"], 0)],
        bry=40,
    )


def volume_masked(doc, name, mask_children, ramp, box, inside=""):
    """3-pass volume clipped by an arbitrary white-filled/stroked mask (unions, strokes with round caps...)."""
    bx, by, bw, bh = box
    S = (bw + bh) / 2 / 112
    cx, cy = _map(box, 58, 46)
    fx, fy = _map(box, 46, 24)
    bcx, bcy = _map(box, 64, 122)
    ccx, ccy = _map(box, 56, 24)
    doc.d(f"{name}-base", f'''<radialGradient id="@{name}-base" gradientUnits="userSpaceOnUse" cx="{f(cx)}" cy="{f(cy)}" r="{f(76 * S)}" fx="{f(fx)}" fy="{f(fy)}">
{stops(ramp["base"])}
    </radialGradient>''')
    doc.d(f"{name}-bounce", f'''<radialGradient id="@{name}-bounce" gradientUnits="userSpaceOnUse" cx="{f(bcx)}" cy="{f(bcy)}" r="{f(44 * S)}">
{stops(ramp["bounce"])}
    </radialGradient>''')
    doc.d(f"{name}-crown", f'''<radialGradient id="@{name}-crown" gradientUnits="userSpaceOnUse" cx="{f(ccx)}" cy="{f(ccy)}" r="{f(34 * S)}">
{stops(ramp["crown"])}
    </radialGradient>''')
    doc.d(f"clip-{name}", f'<mask id="@clip-{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">{mask_children}</mask>')
    bex, bey = _map(box, 64, 121)
    return f'''<g mask="url(#@clip-{name})">
      <rect x="0" y="0" width="128" height="128" fill="url(#@{name}-base)" />
      <ellipse cx="{f(bex)}" cy="{f(bey)}" rx="{f(50 * bw / 112)}" ry="{f(ramp.get("bry", 22) * bh / 112)}" fill="url(#@{name}-bounce)" />
      <ellipse cx="{f(ccx)}" cy="{f(ccy)}" rx="{f(34 * bw / 112)}" ry="{f(18 * bh / 112)}" transform="rotate(-10 {f(ccx)} {f(ccy)})" fill="url(#@{name}-crown)" />
{inside}
    </g>'''


def rot_pt(p, ang, c=(64, 64)):
    a = math.radians(ang)
    dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * math.cos(a) - dy * math.sin(a), c[1] + dx * math.sin(a) + dy * math.cos(a))


def rot_d(d, ang, c=(64, 64)):
    """Rotate every absolute coordinate pair of an M/L/C/Q path (no arcs) about c; lighting stays untouched."""
    toks = _re.findall(r"[MLCQZ]|-?\d+\.?\d*", d)
    out, nums = [], []
    for t in toks:
        if t in "MLCQZ":
            if nums:
                for i in range(0, len(nums), 2):
                    x, y = rot_pt((nums[i], nums[i + 1]), ang, c)
                    out.append(f"{f(x)} {f(y)}")
                nums = []
            out.append(t)
        else:
            nums.append(float(t))
    if nums:
        for i in range(0, len(nums), 2):
            x, y = rot_pt((nums[i], nums[i + 1]), ang, c)
            out.append(f"{f(x)} {f(y)}")
    return " ".join(out)


def sparkle(doc, name, cx, cy, R, waist=0.2):
    """Self-lit four-point sparkle (emissive: bright core out to hot warm edge)."""
    doc.d(f"{name}-g", f'''<radialGradient id="@{name}-g" gradientUnits="userSpaceOnUse" cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="30%" stop-color="#FFFCE0" />
      <stop offset="62%" stop-color="#FFE03D" />
      <stop offset="100%" stop-color="#FF9A3D" />
    </radialGradient>''')
    return f'<path d="{sparkle_path(cx, cy, R, waist)}" fill="url(#@{name}-g)" />'


def mirror_d(d):
    toks = _re.findall(r"[MLCQZ]|-?\d+\.?\d*", d)
    out, nums = [], []
    for t in toks:
        if t in "MLCQZ":
            for i in range(0, len(nums), 2):
                out.append(f"{f(128 - nums[i])} {f(nums[i + 1])}")
            nums = []
            out.append(t)
        else:
            nums.append(float(t))
    for i in range(0, len(nums), 2):
        out.append(f"{f(128 - nums[i])} {f(nums[i + 1])}")
    return " ".join(out)
