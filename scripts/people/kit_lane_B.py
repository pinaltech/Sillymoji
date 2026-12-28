"""Lane B drawing kit: tokens, SVG document, world-space geometry and Shader-1 skin rendering.

Everything is built in world coordinates (128x128) so every gradient is userSpaceOnUse and the
315 deg key light never rotates with a posed hand/figure.  Overlapping shapes that must be unioned
for clipping are expressed through <mask> (resvg XORs overlapping children of one <clipPath>).
"""
import math, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
import tokens as _tok  # noqa: E402
from shine import matte, shines  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT_BASE = os.path.join(ROOT, "src", "regular", "02-people-body")
OUT_SEQ = os.path.join(OUT_BASE, "sequences")

TONE_CP = {"": "", "fb": "1f3fb", "fc": "1f3fc", "fd": "1f3fd", "fe": "1f3fe", "ff": "1f3ff"}
CP_TONE = {v: k for k, v in TONE_CP.items() if v}
TONE_NAME = {"": "", "fb": "light skin tone", "fc": "medium-light skin tone", "fd": "medium skin tone",
             "fe": "medium-dark skin tone", "ff": "dark skin tone"}
TONES = ["", "fb", "fc", "fd", "fe", "ff"]


# mask "hide" value: spec bans pure black even inside masks; plum-black has ~0.8% luminance, visually identical
MASK_OUT = "#0A0006"

def f(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pt(p):
    return f"{f(p[0])} {f(p[1])}"


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb2hex(c):
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in c)


def mix(a, b, t):
    A, B = hex2rgb(a), hex2rgb(b)
    return rgb2hex([A[i] + (B[i] - A[i]) * t for i in range(3)])


# ------------------------------------------------------------------ tokens (spec 4.1 / 4.5)
SKIN = {
    "":   dict(zip(("hl", "core", "mid", "fall", "rim", "edge"), (c for _, c in _tok.FACE["base"])), bounce=_tok.FACE["bounce"][0][1]),
    "fb": dict(hl="#FFF1E6", core="#FFD6BA", fall="#F0A38B", edge="#D97E7B", bounce="#FFA3BA"),
    "fc": dict(hl="#FFE3C7", core="#EDB58E", fall="#CC8264", edge="#B0615B", bounce="#EB8F9B"),
    "fd": dict(hl="#F2C499", core="#CF8F60", fall="#A65E44", edge="#874142", bounce="#D67682"),
    "fe": dict(hl="#CC8E66", core="#A1623F", fall="#753B31", edge="#592330", bounce="#B3586E"),
    "ff": dict(hl="#96624D", core="#6B3E33", fall="#47212B", edge="#301221", bounce="#8A405C"),
}
for _k, _s in SKIN.items():
    if _k:
        _s["mid"] = mix(_s["core"], _s["fall"], 0.5)
        _s["rim"] = mix(_s["fall"], _s["edge"], 0.55)
    _s["crown"] = mix(_s["hl"], "#FFFCE0", 0.55 if _k in ("", "fb", "fc") else 0.42)
    _s["shadow"] = _tok.SHADOW_MOUTH if _k == "" else mix(_s["edge"], "#7A2E3A", 0.22)
    _s["shadow2"] = "#A64E29" if _k == "" else mix(_s["edge"], "#4A1A2E", 0.3)
    _s["seam"] = "#B0581C" if _k == "" else mix(_s["edge"], _s["fall"], 0.25)
    _s["lip"] = "#FFF0B0" if _k == "" else mix(_s["hl"], "#FFFCE0", 0.35)
    _s["palm"] = mix(_s["fall"], _s["edge"], 0.3)  # warm palm/crease tint

# the honey ramp keeps its amber in the last quarter, which the stock 0.92 radius pushes outside a hand
SKIN[""].update(reach=0.74, bounce_k=0.5)
# without a lit stroke, the darkest skin needs deeper shade to keep neighbouring fingers apart; the wider blur keeps
# that shade from reading as a hard slot
SKIN["fe"].update(shade_op=0.4, shade_blur=2.0)
SKIN["ff"].update(shade_op=0.46, shade_blur=2.0)


def palette(stops, bounce, shadow, shadow2, seam, lip, crown):
    """Non-skin material palette usable by render_skin (metal, bone, ...)."""
    return dict(stops=stops, bounce=bounce, edge=stops[-1][1], rim=stops[-2][1], core=stops[1][1], hl=stops[0][1], mid=stops[2][1],
                fall=stops[-2][1], shadow=shadow, shadow2=shadow2, seam=seam, lip=lip, crown=crown, palm=seam)


METAL = dict(palette([(0, "#FFFFFF"), (30, "#D4DDF2"), (62, "#AEBBDD"), (86, "#92A0C4"), (100, "#5C678F")], "#B8C8F5", "#5C678F", "#2E1E3D", "#6E7AA3", "#FFFFFF", "#FFFFFF"), metal=True)

INK = "#3B1A2E"
RIDGE = "#8C5978"

HAIR = {
    "dark": [(0, "#6B5066"), (38, "#43283D"), (78, "#2B1627"), (100, "#1E0E1C")],
    "chestnut": [(0, "#CF8E61"), (38, "#94523A"), (78, "#612D2B"), (100, "#451C24")],
    "blonde": [(0, "#FFF5A3"), (38, "#F5C445"), (78, "#CC812E"), (100, "#964E29")],
    "ginger": [(0, "#FFAF66"), (38, "#E05A2B"), (78, "#B03235"), (100, "#7D1E2E")],
    "silver": [(0, "#FFFFFF"), (38, "#E9EBF6"), (78, "#B8C2E0"), (100, "#8B96BD")],
}

RAMPS = {
    "red": [(0, "#FFB58A"), (35, "#FF5454"), (75, "#C9164B"), (100, "#9C1143")],
    "orange": [(0, "#FFE082"), (35, "#FF8C24"), (75, "#E8502A"), (100, "#B82E42")],
    "green": [(0, "#C8FA75"), (35, "#3BD466"), (75, "#12A67C"), (100, "#0D696B")],
    "teal": [(0, "#C4FFFF"), (35, "#29D4E8"), (75, "#178CE0"), (100, "#1D4BB8")],
    "blue": [(0, "#8CE6FF"), (35, "#2EA6FF"), (75, "#2B62F0"), (100, "#2D32A6")],
    "purple": [(0, "#E6BAFF"), (35, "#9E5CFF"), (75, "#6A32D9"), (100, "#401C8C")],
    "pink": [(0, "#FFD4E6"), (35, "#FF6EA6"), (75, "#DE3885"), (100, "#9C1E63")],
    "brown": [(0, "#F2BE8A"), (35, "#BA7342"), (75, "#854434"), (100, "#54222D")],
    "slate": [(0, "#82759E"), (35, "#4A3B61"), (75, "#2E1E3D"), (100, "#1E1129")],
    "gold": [(0, "#FFFAD1"), (35, "#FFCF38"), (75, "#E38D1E"), (100, "#A64E29")],
    "silver": [(0, "#FFFFFF"), (35, "#D4DDF2"), (75, "#92A0C4"), (100, "#5C678F")],
    "white": [(0, "#FFFFFF"), (30, "#FAF9FF"), (52, "#E9EBF6"), (86, "#C5CCE6"), (100, "#A7B2DB")],
}
RAMP_BOUNCE = {"red": "#FF78A8", "orange": "#FF7388", "green": "#5CEAD4", "teal": "#70B8FF", "blue": "#858FFF",
               "purple": "#DE6BFF", "pink": "#E87DFF", "brown": "#B85E6B", "slate": "#7A4E94", "gold": "#FF8C6B",
               "silver": "#B8C8F5", "white": "#9CA8FF"}
RAMP_SHADOW = {"red": "#9C1143", "orange": "#B82E42", "green": "#0D696B", "teal": "#1D4BB8", "blue": "#2D32A6",
               "purple": "#401C8C", "pink": "#9C1E63", "brown": "#54222D", "slate": "#2E1E3D", "gold": "#A64E29",
               "silver": "#5C678F", "white": "#7E88B5"}


def _tone_stops(tone):
    s = SKIN[tone]
    if tone == "":
        return _tok.FACE["base"]
    return [(0, s["hl"]), (35, s["core"]), (58, s["mid"]), (80, s["fall"]), (92, s["rim"]), (100, s["edge"])]


for _k, _s in SKIN.items():
    _s["stops"] = _tone_stops(_k)


def skin_stops(tone):
    return (tone if isinstance(tone, dict) else SKIN[tone])["stops"]


# ------------------------------------------------------------------ SVG document
class Doc:
    def __init__(self, stem, title, desc):
        self.stem = stem
        self.P = "s" + stem
        self.title = title
        self.desc = desc
        self.defs = []
        self.names = set()
        self.body = []
        self.n = 0

    def uid(self, base):
        self.n += 1
        return f"{base}{self.n}"

    def id(self, name):
        return f"{self.P}-{name}"

    def ref(self, name):
        return f"url(#{self.P}-{name})"

    def define(self, name, xml):
        if name not in self.names:
            self.names.add(name)
            self.defs.append(xml)
        return self.ref(name)

    def clip(self, name, inner):
        return self.define(name, f'    <clipPath id="{self.id(name)}">\n      {inner}\n    </clipPath>')

    def mask(self, name, inner):
        return self.define(name, f'    <mask id="{self.id(name)}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n      {inner}\n    </mask>')

    def filt(self, sd):
        name = "blur-" + f(sd).replace(".", "_")
        return self.define(name, f'    <filter id="{self.id(name)}" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n      <feGaussianBlur stdDeviation="{f(sd)}" />\n    </filter>')

    def _grad(self, kind, name, attrs, stops):
        out = []
        for st in stops:
            if len(st) == 3:
                out.append(f'      <stop offset="{f(st[0])}%" stop-color="{st[1]}" stop-opacity="{f(st[2])}" />')
            else:
                out.append(f'      <stop offset="{f(st[0])}%" stop-color="{st[1]}" />')
        return self.define(name, f'    <{kind}Gradient id="{self.id(name)}" {attrs}>\n' + "\n".join(out) + f'\n    </{kind}Gradient>')

    def lin(self, name, attrs, stops):
        return self._grad("linear", name, attrs, stops)

    def rad(self, name, attrs, stops):
        return self._grad("radial", name, attrs, stops)

    def add(self, s):
        self.body.append(s)

    def render(self):
        defs = "\n".join(self.defs)
        body = "\n".join(self.body)
        P = self.stem
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-{P} desc-{P}">\n'
                f'  <title id="title-{P}">{esc(self.title)}</title>\n'
                f'  <desc id="desc-{P}">{esc(self.desc)}</desc>\n\n'
                f'  <defs>\n{defs}\n  </defs>\n\n{body}\n</svg>\n')

    def write(self, outdir=None):
        sequences = "-" in self.stem or "200d" in self.stem
        d = outdir or (OUT_SEQ if sequences else OUT_BASE)
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, self.stem + ".svg")
        with open(path, "w") as fh:
            fh.write(self.render())
        return path


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def layer(id_, *parts):
    inner = "\n".join(f"    {p}" for p in parts if p)
    return f'  <g id="{id_}">\n{inner}\n  </g>'


# ------------------------------------------------------------------ placement & geometry
class Place:
    """local -> world: optional x-mirror, uniform scale, rotation (deg, clockwise), translation."""

    def __init__(self, cx=64.0, cy=64.0, rot=0.0, mirror=False, sc=1.0):
        self.cx, self.cy, self.rot, self.mirror, self.sc = cx, cy, rot, mirror, sc

    def __call__(self, x, y):
        if self.mirror:
            x = -x
        x, y = x * self.sc, y * self.sc
        a = math.radians(self.rot)
        return (self.cx + x * math.cos(a) - y * math.sin(a), self.cy + x * math.sin(a) + y * math.cos(a))

    def r(self, v):
        return v * self.sc

    def ang(self, deg):
        return (-deg if self.mirror else deg) + self.rot


def rot_pt(p, deg, c):
    a = math.radians(deg)
    dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * math.cos(a) - dy * math.sin(a), c[1] + dx * math.sin(a) + dy * math.cos(a))


def tcap_d(c0, r0, c1, r1):
    """Tapered round-capped capsule (hull of two circles) as a closed path (world coords)."""
    dx, dy = c1[0] - c0[0], c1[1] - c0[1]
    d = math.hypot(dx, dy)
    if d < 1e-6 or d <= abs(r0 - r1) + 1e-6:
        c, r = (c0, r0) if r0 >= r1 else (c1, r1)
        return (f"M {pt((c[0] - r, c[1]))} A {f(r)} {f(r)} 0 1 0 {pt((c[0] + r, c[1]))} "
                f"A {f(r)} {f(r)} 0 1 0 {pt((c[0] - r, c[1]))} Z")
    phi = math.atan2(dy, dx)
    a = math.acos(max(-1.0, min(1.0, (r0 - r1) / d)))
    P = lambda c, r, th: (c[0] + r * math.cos(th), c[1] + r * math.sin(th))
    p0a, p1a = P(c0, r0, phi + a), P(c1, r1, phi + a)
    p0b, p1b = P(c0, r0, phi - a), P(c1, r1, phi - a)
    big_end = 1 if a > math.pi / 2 else 0
    big_start = 1 - big_end
    return (f"M {pt(p0a)} L {pt(p1a)} A {f(r1)} {f(r1)} 0 {big_end} 0 {pt(p1b)} "
            f"L {pt(p0b)} A {f(r0)} {f(r0)} 0 {big_start} 0 {pt(p0a)} Z")


def cr_d(points, closed=True, tension=1.0):
    """Catmull-Rom spline through points -> cubic Bezier path."""
    n = len(points)
    P = points

    def g(i):
        return P[i % n] if closed else P[max(0, min(n - 1, i))]

    segs = n if closed else n - 1
    d = f"M {pt(P[0])}"
    for i in range(segs):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * tension, p1[1] + (p2[1] - p0[1]) / 6 * tension)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * tension, p2[1] - (p3[1] - p1[1]) / 6 * tension)
        d += f" C {pt(c1)} {pt(c2)} {pt(p2)}"
    return d + (" Z" if closed else "")


def poly_d(pts, close=False):
    return "M " + " L ".join(pt(p) for p in pts) + (" Z" if close else "")


def ell_el(c, rx, ry, rotd, fill):
    t = f' transform="rotate({f(rotd)} {f(c[0])} {f(c[1])})"' if abs(rotd) > 0.01 else ""
    return f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(rx)}" ry="{f(ry)}"{t} fill="{fill}" />'


# ------------------------------------------------------------------ skin parts
class Part:
    """One body of a hand/limb in LOCAL coords.

    kind 'chain'  : pts=[(x,y,r),...] union of tapered capsules (fingers, thumbs, limbs)
    kind 'blob'   : pts=[(x,y),...] closed Catmull-Rom blob (palms, fists)
    kind 'ell'    : pts=(cx,cy,rx,ry,rot)
    kind 'path'   : pts=local-path-fn(place)->d (custom outline in world coordinates)
    cast: cast a soft contact shadow on the parts drawn beneath.
    sheen: add a tubular highlight/shade ribbon along the chain.
    """

    def __init__(self, kind, pts, cast=False, sheen=False, tension=1.0, name=""):
        self.kind, self.pts, self.cast, self.sheen, self.tension, self.name = kind, pts, cast, sheen, tension, name


def chain(pts, cast=False, sheen=True, name=""):
    return Part("chain", pts, cast, sheen, name=name)


def blob(pts, cast=False, tension=1.0, name=""):
    return Part("blob", pts, cast, False, tension, name=name)


def ell(cx, cy, rx, ry, rot=0.0, cast=False, name=""):
    return Part("ell", (cx, cy, rx, ry, rot), cast, False, name=name)


class SkinShape:
    """World-space realisation of a Part list ready for shading."""

    def __init__(self, parts, pl, seams=()):
        self.pl = pl
        self.items = []  # (kind, data, part)
        xs, ys = [], []
        for p in parts:
            if p.kind == "chain":
                W = [(pl(x, y), pl.r(r)) for x, y, r in p.pts]
                self.items.append(("chain", W, p))
                for c, r in W:
                    xs += [c[0] - r, c[0] + r]
                    ys += [c[1] - r, c[1] + r]
            elif p.kind == "blob":
                W = [pl(x, y) for x, y in p.pts]
                d = poly_d(W, close=True) if getattr(p, "joined", False) else cr_d(W, True, p.tension)
                self.items.append(("path", d, p))
                xs += [q[0] for q in W]
                ys += [q[1] for q in W]
            elif p.kind == "ell":
                cx, cy, rx, ry, rr = p.pts
                c = pl(cx, cy)
                el = (c, pl.r(rx), pl.r(ry), pl.ang(rr))
                self.items.append(("ell", el, p))
                a = math.radians(el[3])
                ex = math.hypot(el[1] * math.cos(a), el[2] * math.sin(a))
                ey = math.hypot(el[1] * math.sin(a), el[2] * math.cos(a))
                xs += [c[0] - ex, c[0] + ex]
                ys += [c[1] - ey, c[1] + ey]
        self.bbox = (min(xs), min(ys), max(xs), max(ys))
        self.seams = [[pl(*q) for q in sm] for sm in seams]

    def shape_els(self, item, fill, extra=""):
        kind, data, p = item
        if kind == "chain":
            out = []
            if len(data) == 1:
                c, r = data[0]
                return f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}" fill="{fill}"{extra} />'
            caps = [tcap_d(c0, r0, c1, r1) for (c0, r0), (c1, r1) in zip(data, data[1:])]
            if getattr(p, "joined", False):   # all wound the same way, so one path fills their union
                return f'<path d="{" ".join(caps)}" fill="{fill}"{extra} />'
            for d in caps:
                out.append(f'<path d="{d}" fill="{fill}"{extra} />')
            return "".join(out)
        if kind == "path":
            return f'<path d="{data}" fill="{fill}"{extra} />'
        c, rx, ry, rr = data
        t = f' transform="rotate({f(rr)} {f(c[0])} {f(c[1])})"' if abs(rr) > 0.01 else ""
        return f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(rx)}" ry="{f(ry)}"{t} fill="{fill}"{extra} />'

    def all_els(self, fill, extra=""):
        return "".join(self.shape_els(it, fill, extra) for it in self.items)


def _seam_d(pts, dx, dy):
    q = [(x + dx, y + dy) for x, y in pts]
    return poly_d(q) if len(q) == 2 else cr_d(q, closed=False)


def _norm(v):
    l = math.hypot(*v)
    return (v[0] / l, v[1] / l) if l > 1e-9 else (0.0, 0.0)


def tubular(p):
    """Spec 15.5 D.14: every limb and digit chain gets tubular shading, whatever its legacy sheen flag says.
    Exempt: melted roots (drawn only to dissolve into the body they grow from) and parts marked tube=False / built with
    as_body() (torsos, pelvises, shoes, necks, hair and manes), which are not tubes."""
    if p.kind != "chain" or len(p.pts) < 2:
        return False
    return not (getattr(p, "melted_root", False) or getattr(p, "tube", True) is False)


def as_body(part):
    """Mark a chain as a body (torso, pelvis, neck, shoe, hair): it gets no tubular shading."""
    part.tube = False
    return part


def render_skin(doc, shape, tone, tag, shadow=True, light=(-0.7071, -0.7071), shadow_k=1.0, seams_on=True,
                bounce_k=1.0, extra_over="", rim=False, shadow_mask=None, bbox=None, shadow_shape=None, seam_op=0.44):
    """Shader 1: base volume + warm contact shadow + bottom bounce + tubular shade + seam grooves.
    Metal palettes also get the crown bloom and the lit tubular stroke (scripts/lib/shine.py).
    bbox: optional gradient box shared by several groups that form one continuous body (palm + thumb pad), so their
    gradients line up and the join between them shows no colour seam.
    shadow_shape: optional SkinShape that casts the run's contact shadow instead of the whole shape (a limb whose melted
    root dissolves into the torso must not cast a shadow arc from that root).
    A palette may carry "cast", two contact shadow colours for a garment that lies on a pale one (spec 12.8), and "cast_k", their strength."""
    S = tone if isinstance(tone, dict) else SKIN[tone]
    metal = S.get("metal", False)
    x0, y0, x1, y1 = bbox or shape.bbox
    w, h = x1 - x0, y1 - y0
    m = max(w, h)
    bounce_k *= S.get("bounce_k", 1.0)
    shadow_k *= S.get("cast_k", 1.0)
    base = doc.rad(f"skin-{tag}", f'gradientUnits="userSpaceOnUse" cx="{f(x0 + w * 0.52)}" cy="{f(y0 + h * 0.46)}" r="{f(m * S.get("reach", 0.92))}" fx="{f(x0 + w * 0.28)}" fy="{f(y0 + h * 0.08)}"',
                   skin_stops(tone) if metal else matte(skin_stops(tone)))
    bcx, bcy, brx, bry = x0 + w * 0.5, y1 + h * 0.02, w * 0.66, h * 0.3
    bnc = doc.rad(f"bounce-{tag}", f'gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({f(bcx)} {f(bcy)}) scale({f(brx)} {f(bry)})"',
                  [(0, S["bounce"], 0.72 * bounce_k), (46, mix(S["bounce"], S["edge"], 0.4), 0.34 * bounce_k), (100, S["rim"], 0)])
    sh1 = doc.filt(1.6)
    sh2 = doc.filt(0.9)
    fine = doc.filt(0.5)
    sheenf = doc.filt(0.9)
    soft = doc.filt(1.3)
    msk = doc.mask(f"union-{tag}", shape.all_els("#FFFFFF"))
    o = []
    if shadow:  # shadow_mask (spec 12.8): the shadow may only land on layers already drawn beneath this one
        ss = shadow_shape or shape
        cast1, cast2 = S.get("cast") or (S["shadow"], S["shadow2"])
        sw = (f'<g filter="{sh1}" opacity="{f(0.38 * shadow_k)}" transform="translate(1.4 2.4)">{ss.all_els(cast1)}</g>'
              f'<g filter="{sh2}" opacity="{f(0.3 * shadow_k)}" transform="translate(0.7 1.2)">{ss.all_els(cast2)}</g>')
        o.append(f'<g mask="{shadow_mask}">{sw}</g>' if shadow_mask else sw)
    for it in shape.items:
        if getattr(it[2], "halo", False):
            # shade on every side: a finger in front of another has to show on its lit edge too
            o.append(f'<g mask="{msk}"><g filter="{doc.filt(1.1)}" opacity="0.34">{shape.shape_els(it, S["shadow"])}</g></g>')
        if it[2].cast:
            o.append(f'<g mask="{msk}"><g filter="{soft}" opacity="0.42" transform="translate(1.0 2.0)">{shape.shape_els(it, S["shadow"])}</g></g>')
        if getattr(it[2], "soft", False):
            # laid over the roots of the digits: same skin, so its blurred edge is unseen and only their shade fades out.
            # The stroke keeps it solid up to the outline of the hand
            o.append(f'<g mask="{msk}"><g filter="{doc.filt(2)}">{shape.shape_els(it, base, f' stroke="{base}" stroke-width="4" stroke-linejoin="round"')}</g></g>')
            continue
        o.append(shape.shape_els(it, base))
    # overlays confined to the union silhouette
    ov = []
    ov.append(f'<rect x="{f(bcx - brx)}" y="{f(bcy - bry)}" width="{f(2 * brx)}" height="{f(2 * bry)}" fill="{bnc}" />')
    if metal:
        ccx, ccy, crx, cry = x0 + w * 0.36, y0 + h * 0.16, w * 0.42, h * 0.22
        crown = doc.rad(f"crown-{tag}", f'gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({f(ccx)} {f(ccy)}) rotate(-10) scale({f(crx)} {f(cry)})"',
                        [(0, S["crown"], 0.55), (55, S["crown"], 0.2), (100, S["core"], 0)])
        ov.append(f'<rect x="{f(ccx - crx * 1.3)}" y="{f(ccy - crx * 1.3)}" width="{f(crx * 2.6)}" height="{f(crx * 2.6)}" fill="{crown}" />')
    # Tubular sheen/shade strokes belong to ONE digit and may only show where that digit is visible.  A digit drawn
    # before the palm (ext) or under a later digit is covered by them; without this clip its highlight would paint
    # straight through the palm and the digit would read as lying on top of the hand.
    lights, shades = [], []
    groups_ls = []
    for idx, (kind, data, p) in enumerate(shape.items):
        if kind != "chain" or len(data) < 2 or not tubular(p):
            continue
        lights, shades = [], []
        later = shape.items[idx + 1:]
        if later:
            # feathered occluder: the stripes fade out over ~2px as the digit slides under the palm instead of stopping
            # in a hard cut (a hard cut outlines the palm edge and makes it read as a disc laid over the fingers)
            vis = doc.mask(f"vis-{tag}-{idx}", shape.shape_els(shape.items[idx], "#FFFFFF")
                           + f'<g filter="{doc.filt(1.8)}">' + "".join(shape.shape_els(it, MASK_OUT) for it in later) + "</g>")
        else:
            vis = None
        groups_ls.append((vis, lights, shades))
        # Tubular shading (spec 15.5 D.14): ONE continuous highlight and ONE continuous shade stroke per chain,
        # offset along the chain's local normal toward / away from the 315 deg light.  A single path never stacks at the
        # joints of a subdivided (curved) chain, so every limb and digit gets the same tube shading.
        cs = [c for c, r in data]
        rs = [r for c, r in data]
        n = len(cs)
        L0 = math.hypot(cs[1][0] - cs[0][0], cs[1][1] - cs[0][1])
        L1 = math.hypot(cs[-1][0] - cs[-2][0], cs[-1][1] - cs[-2][1])
        if L0 + L1 < 1e-6:
            continue
        t0 = _norm((cs[1][0] - cs[0][0], cs[1][1] - cs[0][1]))
        t1 = _norm((cs[-1][0] - cs[-2][0], cs[-1][1] - cs[-2][1]))
        P = list(cs)
        P[0] = (cs[0][0] + t0[0] * L0 * (0.18 if n == 2 else 0.4), cs[0][1] + t0[1] * L0 * (0.18 if n == 2 else 0.4))
        P[-1] = (cs[-1][0] - t1[0] * L1 * (0.08 if n == 2 else 0.2), cs[-1][1] - t1[1] * L1 * (0.08 if n == 2 else 0.2))
        lp, sp, prev = [], [], None
        # an arched finger turns past the light direction, where the projected normal flips side and the stroke cuts
        # across the digit as a blotch: keep the side that is lit at the top of the arch lit all the way along
        arch_side = getattr(p, "lit_side", 0)   # fixes the lit side outright: 1 or -1
        if getattr(p, "arch", False):
            top = min(range(n), key=lambda i: cs[i][1])
            a_, b_ = cs[max(0, top - 1)], cs[min(n - 1, top + 1)]
            arch_side = 1 if light[0] * (a_[1] - b_[1]) + light[1] * (b_[0] - a_[0]) > 0 else -1
        for k in range(n):
            a_, b_ = cs[max(0, k - 1)], cs[min(n - 1, k + 1)]
            t = _norm((b_[0] - a_[0], b_[1] - a_[1]))
            dot = light[0] * t[0] + light[1] * t[1]
            nrm = _norm((light[0] - dot * t[0], light[1] - dot * t[1])) if abs(dot) < 0.985 else (0.0, 0.0)
            if nrm == (0.0, 0.0):
                if prev is None:
                    continue
                nrm = prev
            if arch_side:
                nrm = (-t[1] * arch_side, t[0] * arch_side)
            prev = nrm
            lp.append((P[k][0] + nrm[0] * rs[k] * 0.4, P[k][1] + nrm[1] * rs[k] * 0.4))
            sp.append((P[k][0] - nrm[0] * rs[k] * 0.62, P[k][1] - nrm[1] * rs[k] * 0.62))
        if len(lp) < 2:
            continue
        rm = sum(rs) / n
        dl = poly_d(lp) if len(lp) == 2 else cr_d(lp, closed=False)
        dsh = poly_d(sp) if len(sp) == 2 else cr_d(sp, closed=False)
        if metal:
            lights.append(f'<path d="{dl}" stroke-width="{f(rm * 0.42)}" stroke-linejoin="round" />')
        shades.append(f'<path d="{dsh}" stroke-width="{f(rm * 0.7)}" stroke-linejoin="round" />')
    for vis, lights, shades in groups_ls:
        g = []
        # Use group opacity (not per-path stroke-opacity) so multi-segment curved chains never stack blotches at joints
        if shades:
            g.append(f'<g filter="{doc.filt(S.get("shade_blur", 1.3))}" fill="none" stroke="{S["rim"]}" opacity="{S.get("shade_op", 0.3)}" stroke-linecap="round">{"".join(shades)}</g>')
        if lights:
            g.append(f'<g filter="{sheenf}" fill="none" stroke="{S["crown"]}" opacity="0.34" stroke-linecap="round">{"".join(lights)}</g>')
        if g:
            ov.append(f'<g mask="{vis}">' + "".join(g) + "</g>" if vis else "".join(g))
    if seams_on and shape.seams:
        g1 = "".join(f'<path d="{_seam_d(sm, 0, 0)}" />' for sm in shape.seams)
        ov.append(f'<g filter="{doc.filt(0.65)}" fill="none" stroke="{S["seam"]}" stroke-opacity="{f(seam_op)}" stroke-width="1.2" stroke-linecap="round">{g1}</g>')
    if rim:
        # rim light on the lower-right silhouette (stroke shifted up-left so only the inner lower-right band survives the mask)
        ov.append(f'<g transform="translate(-1.1 -1.1)" filter="{fine}" opacity="0.62">{shape.all_els("none", f" stroke=\"{S["bounce"]}\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"")}</g>')
    if extra_over:
        ov.append(extra_over)
    o.append(f'<g mask="{msk}">' + "".join(ov) + "</g>")
    return o


# ------------------------------------------------------------------ composition helpers
def xf_part(p, pl):
    """Re-express a local Part through another Place (used to compose multi-hand scenes)."""
    if p.kind == "chain":
        q = Part("chain", [(*pl(x, y), pl.r(r)) for x, y, r in p.pts], p.cast, p.sheen, p.tension, p.name)
    elif p.kind == "blob":
        q = Part("blob", [pl(x, y) for x, y in p.pts], p.cast, p.sheen, p.tension, p.name)
    else:
        cx, cy, rx, ry, rr = p.pts
        q = Part("ell", (*pl(cx, cy), pl.r(rx), pl.r(ry), pl.ang(rr)), p.cast, p.sheen, p.tension, p.name)
    q.ext = getattr(p, "ext", False)  # keep "root hidden under the palm" through re-placement
    for k in ("melted", "melted_root", "tube", "over_ok", "arch", "lit_side", "halo", "soft", "joined", "lit_at", "cuff", "hem", "shoe"):   # construction flags survive re-placement too
        if hasattr(p, k):
            setattr(q, k, getattr(p, k))
    return q


def xf_seams(seams, pl):
    return [[pl(*q) for q in sm] for sm in seams]


def fit_place(parts, rot=0.0, mirror=False, box=(10, 10, 118, 118), maxsc=1.3, center=(64, 64), sc=None):
    x0, y0, x1, y1 = SkinShape(parts, Place(0, 0, rot, mirror, 1.0)).bbox
    w, h = x1 - x0, y1 - y0
    if sc is None:
        sc = min((box[2] - box[0]) / w, (box[3] - box[1]) / h, maxsc)
    cx, cy = (x0 + x1) / 2 * sc, (y0 + y1) / 2 * sc
    return Place(center[0] - cx, center[1] - cy, rot, mirror, sc)


# ------------------------------------------------------------------ generic solid-colour props (Shader 7/8 style)
def rrect_pts(pl, x0, y0, x1, y1, r, n=6):
    """Rounded rectangle in LOCAL coords sampled to a world polygon."""
    pts = []
    corners = [(x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)]
    for cx, cy, a in corners:
        for i in range(n + 1):
            th = math.radians(a + 90 * i / n)
            pts.append(pl(cx + r * math.cos(th), cy + r * math.sin(th)))
    return pts


def solid(doc, tag, d, bbox, ramp, shadow=True, bounce=True, crown=True, opacity=1.0, shadow_k=1.0, stops=None, bounce_c=None, shadow_c=None, rk=0.85, shine=None):
    """Lit solid fill for any closed path d (world coords) using one of RAMPS. Only glass and metal show the hotspot and crown."""
    shine = shines(ramp) if shine is None else shine
    x0, y0, x1, y1 = bbox
    w, h = x1 - x0, y1 - y0
    m = max(w, h)
    st = stops or RAMPS[ramp]
    st = st if shine else matte(st)
    base = doc.rad(f"fill-{tag}", f'gradientUnits="userSpaceOnUse" cx="{f(x0 + w * 0.55)}" cy="{f(y0 + h * 0.5)}" r="{f(m * rk)}" fx="{f(x0 + w * 0.28)}" fy="{f(y0 + h * 0.1)}"', st)
    bc = bounce_c or RAMP_BOUNCE.get(ramp, "#FF6BA6")
    sc = shadow_c or RAMP_SHADOW.get(ramp, "#9C1143")
    clip = doc.clip(f"clip-{tag}", f'<path d="{d}" />')
    o = []
    if shadow:
        o.append(f'<path d="{d}" transform="translate(1.2 2.0)" fill="{sc}" fill-opacity="{f(0.3 * shadow_k)}" filter="{doc.filt(1.6)}" />')
    o.append(f'<path d="{d}" fill="{base}" fill-opacity="{f(opacity)}" />')
    inner = []
    if bounce:
        bnc = doc.rad(f"bnc-{tag}", f'gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({f(x0 + w * 0.5)} {f(y1 + h * 0.02)}) scale({f(w * 0.66)} {f(h * 0.3)})"',
                      [(0, bc, 0.6), (50, bc, 0.26), (100, bc, 0)])
        inner.append(f'<rect x="{f(x0 - 2)}" y="{f(y1 - h * 0.3)}" width="{f(w + 4)}" height="{f(h * 0.34 + 2)}" fill="{bnc}" />')
    if crown and shine:
        cr = doc.rad(f"crn-{tag}", f'gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({f(x0 + w * 0.34)} {f(y0 + h * 0.18)}) scale({f(w * 0.42)} {f(h * 0.22)})"',
                     [(0, "#FFFCE0", 0.5), (55, "#FFF49E", 0.16), (100, "#FFE03D", 0)])
        inner.append(f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(w)}" height="{f(h * 0.6)}" fill="{cr}" />')
    if inner:
        o.append(f'<g clip-path="{clip}">' + "".join(inner) + "</g>")
    return o
