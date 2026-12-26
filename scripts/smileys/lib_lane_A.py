"""Shared Sillymoji hero-face construction kit for lane A (smileys).

Every primitive is a parametrised copy of the constructs in the approved specimens
(1f97a, 1f600, 1f60a, 1f62d, 1f979, 1faeb, 1f923): same sphere gradients, Shader 2 eyes,
Shader 4 tubular ink, Shader 3 liquids and mouth cavity/teeth/tongue stacks.
"""
import math, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
import tokens as T  # noqa: E402
from shine import matte  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT_DIR = os.path.join(ROOT, "src", "regular", "01-smileys-emotion")


def f(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pt(p):
    return f"{f(p[0])} {f(p[1])}"


# ---------------------------------------------------------------- path tooling
def parse_path(d):
    toks = re.findall(r"[MLCQAZ]|-?\d*\.?\d+", d)
    out, cmd, nums = [], None, []
    for t in toks:
        if t.isalpha():
            if cmd:
                out.append((cmd, nums))
            cmd, nums = t, []
        else:
            nums.append(float(t))
    if cmd:
        out.append((cmd, nums))
    return out


def map_path(d, fn):
    """Apply fn(x, y)->(x, y) to every coordinate pair of an absolute M/L/C/Q/Z path."""
    parts = []
    for cmd, nums in parse_path(d):
        if cmd == "Z":
            parts.append("Z")
            continue
        assert cmd in "MLCQ", cmd
        pairs = [fn(nums[i], nums[i + 1]) for i in range(0, len(nums), 2)]
        parts.append(cmd + " " + " ".join(pt(p) for p in pairs))
    return " ".join(parts)


def affine(sx=1.0, sy=1.0, tx=0.0, ty=0.0, px=64.0, py=72.0):
    return lambda x, y: (px + (x - px) * sx + tx, py + (y - py) * sy + ty)


def rot(p, deg, c=(64, 64)):
    a = math.radians(deg)
    dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * math.cos(a) - dy * math.sin(a), c[1] + dx * math.sin(a) + dy * math.cos(a))


def poly_d(pts, dx=0.0, dy=0.0, close=False):
    s = "M " + " L ".join(pt((x + dx, y + dy)) for x, y in pts)
    return s + (" Z" if close else "")


def unit(v):
    l = math.hypot(*v)
    return (v[0] / l, v[1] / l)


def _offset_quad(p0, c, p1, d):
    """Offset a quadratic Bezier by d along n=(ty,-tx); control by tangent-line intersection."""
    t0, t1 = unit((c[0] - p0[0], c[1] - p0[1])), unit((p1[0] - c[0], p1[1] - c[1]))
    n0, n1 = (t0[1], -t0[0]), (t1[1], -t1[0])
    a0 = (p0[0] + n0[0] * d, p0[1] + n0[1] * d)
    a1 = (p1[0] + n1[0] * d, p1[1] + n1[1] * d)
    det = t0[0] * (-t1[1]) - t0[1] * (-t1[0])
    if abs(det) < 1e-4:
        m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        nm = unit((p1[1] - p0[1], -(p1[0] - p0[0])))
        return a0, (m[0] + nm[0] * d, m[1] + nm[1] * d), a1
    bx, by = a1[0] - a0[0], a1[1] - a0[1]
    s = (bx * (-t1[1]) - by * (-t1[0])) / det
    return a0, (a0[0] + t0[0] * s, a0[1] + t0[1] * s), a1


def capsule_d(p0, c, p1, r):
    """Closed round-capped capsule around a quadratic centreline."""
    o0, oc, o1 = _offset_quad(p0, c, p1, r)
    i0, ic, i1 = _offset_quad(p0, c, p1, -r)
    return (f"M {pt(o0)} Q {pt(oc)} {pt(o1)} A {f(r)} {f(r)} 0 0 1 {pt(i1)} "
            f"Q {pt(ic)} {pt(i0)} A {f(r)} {f(r)} 0 0 1 {pt(o0)} Z")


def orient_to_light(p0, c, p1):
    tx, ty = p1[0] - p0[0], p1[1] - p0[1]
    return (p1, c, p0) if ty > tx else (p0, c, p1)


# ---------------------------------------------------------------- palettes
RAMPS = {
    "yellow": dict(
        **T.FACE, brow_shadow=T.SHADOW_BROW, mouth_shadow=T.SHADOW_MOUTH, halo_shadow=T.SHADOW_EYE, blush=T.BLUSH),
    "hot": dict(
        base=[(0, "#FFE9A8"), (26, "#FFB84A"), (56, "#FF6A3D"), (82, "#EE3F3A"), (94, "#D42A4A"), (100, "#B81F4C")],
        bounce=[(0, "#FF78A8", .72), (46, "#FF5C8D", .34), (100, "#E8402F", 0)],
        brow_shadow="#9C1143", mouth_shadow="#9C1143", halo_shadow="#B82E42", blush="#FF3F6B"),
    "cold": dict(
        base=[(0, "#E6FCFF"), (28, "#9BE8FF"), (58, "#4DB5FF"), (82, "#2F7DF2"), (94, "#4358D8"), (100, "#4C46BE")],
        bounce=[(0, "#858FFF", .72), (46, "#7B86F5", .34), (100, "#5C7AFF", 0)],
        brow_shadow="#2D32A6", mouth_shadow="#2D32A6", halo_shadow="#2B62F0", blush="#FF7BC0"),
    "green": dict(
        base=[(0, "#F3FF9A"), (28, "#CDEE52"), (58, "#7FD25C"), (82, "#2FB574"), (94, "#1B9C7E"), (100, "#12807A")],
        bounce=[(0, "#5CEAD4", .66), (46, "#4DDCC4", .3), (100, "#3BD4A8", 0)],
        brow_shadow="#0D696B", mouth_shadow="#0D696B", halo_shadow="#12A67C", blush="#FF8FA0"),
}

INK = "#3B1A2E"
RIDGE = "#8C5978"

TOK = {}  # standard def factories: name -> fn(P)->xml


def _std(name):
    def deco(fn):
        TOK[name] = fn
        return fn
    return deco


def _stops(stops, opacity=False):
    out = []
    for st in stops:
        if opacity:
            out.append(f'      <stop offset="{st[0]}%" stop-color="{st[1]}" stop-opacity="{st[2]}" />')
        else:
            out.append(f'      <stop offset="{st[0]}%" stop-color="{st[1]}" />')
    return "\n".join(out)


def grad_xml(kind, id_, attrs, stops, opacity=False):
    return f'    <{kind}Gradient id="{id_}" {attrs}>\n{_stops(stops, opacity)}\n    </{kind}Gradient>'


STOPS = {
    "eye-base": T.lens(),
    "teeth": T.TEETH,
    "cavity": T.CAVITY,
}


# ---------------------------------------------------------------- proportions
class Layout:
    """Feature proportions of one face, as changes to its drawn coordinates; Layout() changes nothing.
    brow_w: brow weight in px (None keeps the drawn weight). brow_len: brow length factor. brow, eye: (in, down) px,
    where "in" is towards x = 64. mouth: px up. blush: px in."""

    def __init__(self, brow_w=None, brow_len=1.0, brow=(0, 0), eye=(0, 0), mouth=0, blush=0):
        self.brow_w, self.brow_len, self.brow, self.eye, self.mouth, self.blush = brow_w, brow_len, brow, eye, mouth, blush

    @staticmethod
    def _inward(x):
        return 1 if x < 64 else -1

    def brow_curve(self, a, c, b, w):
        """The brow a-c-b, shortened about the middle of its arc and then moved. Returns a, c, b and the weight."""
        m = tuple((a[i] + 2 * c[i] + b[i]) / 4 * 0.5 + (a[i] + b[i]) / 4 for i in (0, 1))
        dx, dy = self.brow[0] * self._inward(m[0]), self.brow[1]
        a, c, b = ((m[0] + (p[0] - m[0]) * self.brow_len + dx, m[1] + (p[1] - m[1]) * self.brow_len + dy) for p in (a, c, b))
        return a, c, b, w if self.brow_w is None else self.brow_w

    def eye_at(self, x, y):
        return x + self.eye[0] * self._inward(x), y + self.eye[1]

    def blush_at(self, x):
        return x + self.blush * self._inward(x)

    def lift(self, xml):
        return f'<g transform="translate(0 {f(-self.mouth)})">{xml}</g>' if self.mouth else xml


# ---------------------------------------------------------------- eyes with whites
def white_eye(name, cx, cy, rx, ry, pr, look, shadow, ref_id, outline=None):
    """Clean white oval with a hero lens (Shader 2) as its iris; both lanes draw their white eyes with it.
    outline replaces the oval with a path of the same extent (the lens-warped eyes of 1faea).
    ref_id maps a def name to its id. Returns ([(def name, xml)], markup)."""
    ix, iy, ir = cx + look[0], cy + look[1], pr * 1.16
    url = lambda n: f"url(#{ref_id(n)})"
    oval = f'<path d="{outline}"' if outline else f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}"'
    lens = f'<ellipse cx="{f(ix)}" cy="{f(iy)}" rx="{f(pr)}" ry="{f(ir)}"'

    def clip(n, inner):
        return n, f'    <clipPath id="{ref_id(n)}">{inner}</clipPath>'

    defs = [
        ("blur-shadow", f'    <filter id="{ref_id("blur-shadow")}" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n      <feGaussianBlur stdDeviation="1.6" />\n    </filter>'),
        ("eye-white", grad_xml("linear", ref_id("eye-white"), 'x1="50%" y1="0%" x2="50%" y2="100%"', [(0, "#FFFFFF"), (62, "#FFFFFF"), (100, "#E9EBF6")])),
        ("eye-base", grad_xml("linear", ref_id("eye-base"), 'x1="46%" y1="0%" x2="54%" y2="100%"', T.lens())),
        ("eye-berry", grad_xml("radial", ref_id("eye-berry"), 'cx="50%" cy="56%" r="50%"', T.glow(.54, 58, .22), True)),
        ("eye-rim", grad_xml("radial", ref_id("eye-rim"), 'cx="50%" cy="48%" r="54%"', T.eye_rim(), True)),
        ("catchlight", grad_xml("linear", ref_id("catchlight"), 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFFFFF", .96), (100, "#FFF4EA", .86)], True)),
        clip(f"clip-white-{name}", oval + " />"),
        clip(f"clip-iris-{name}", lens + " />"),
    ]
    hx, hy, ha, hb = ix - 0.34 * pr, iy - 0.42 * ir, 0.32 * pr, 0.31 * ir
    # on an iris rolled under the upper edge the catchlight moves down, so the edge never cuts it
    hy = max(hy, cy - ry * math.sqrt(max(0.0, 1 - ((hx - cx) / rx) ** 2)) + hb + 0.17 * pr)
    # a cut iris is too shallow for the bounce dot: it would sit level with the catchlight
    cut = iy - ir < cy - ry
    dot = "" if cut else f'<circle cx="{f(ix + 0.41 * pr)}" cy="{f(iy + 0.45 * ir)}" r="{f(0.15 * ir)}" fill="#FFFDF8" fill-opacity="0.88" />'
    body = [
        # narrower than the eye and pushed down, so it needs no clip and shows only below (a clip left a cut at the sides)
        f'<ellipse cx="{f(cx)}" cy="{f(cy + 0.24 * ry)}" rx="{f(0.86 * rx)}" ry="{f(0.84 * ry)}" fill="{shadow}" fill-opacity="0.34" filter="{url("blur-shadow")}" />',
        f'{oval} fill="{url("eye-white")}" />',
        f'<g clip-path="{url(f"clip-white-{name}")}">{lens} fill="{url("eye-base")}" />'
        f'<g clip-path="{url(f"clip-iris-{name}")}"><ellipse cx="{f(ix)}" cy="{f(iy + 0.62 * ir)}" rx="{f(0.79 * pr)}" ry="{f(0.48 * ir)}" fill="{url("eye-berry")}" />'
        f'{lens} fill="{url("eye-rim")}" /></g>'
        f'<ellipse cx="{f(hx)}" cy="{f(hy)}" rx="{f(ha)}" ry="{f(hb)}" transform="rotate(-20 {f(hx)} {f(hy)})" fill="{url("catchlight")}" />'
        f'{dot}</g>',
    ]
    return defs, "\n      ".join(body)


# ---------------------------------------------------------------- document
class Doc:
    def __init__(self, stem, title, desc, ramp="yellow", layout=None):
        self.layout = layout or Layout()
        self.stem = stem
        self.P = "s" + stem
        self.title = title
        self.desc = desc
        self.ramp = RAMPS[ramp]
        self.rampname = ramp
        self.defs = []
        self.names = set()
        self.body = []
        self.n = 0
        self.T = lambda p: p

    # -- ids & defs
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

    def clip(self, name, inner, kind="clipPath"):
        attrs = ' maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128"' if kind == "mask" else ""
        return self.define(name, f'    <{kind} id="{self.id(name)}"{attrs}>\n      {inner}\n    </{kind}>')

    def filt(self, name):
        sd = {"blur-shadow": 1.6, "blur-ridge": 1.15, "blur-soft": 1.1, "blur-fine": 0.9}[name]
        return self.define(name, f'    <filter id="{self.id(name)}" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n      <feGaussianBlur stdDeviation="{sd}" />\n    </filter>')

    def lin(self, name, attrs, stops, opacity=False):
        return self.define(name, grad_xml("linear", self.id(name), attrs, stops, opacity))

    def rad(self, name, attrs, stops, opacity=False):
        return self.define(name, grad_xml("radial", self.id(name), attrs, stops, opacity))

    def eye_base(self):
        return self.lin("eye-base", 'x1="46%" y1="0%" x2="54%" y2="100%"', STOPS["eye-base"])

    def catchlight(self):
        return self.lin("catchlight", 'x1="20%" y1="0%" x2="80%" y2="100%"', [(0, "#FFFFFF", .96), (100, "#FFF4EA", .86)], True)

    def add(self, s):
        self.body.append(s)

    # -- sphere
    def sphere(self, clip_d=None, extra_clip=None):
        r = self.ramp
        base = self.rad("face-base", T.SPHERE, matte(r["base"]))
        bounce = self.rad("face-bounce", T.GLOW_BOX, r["bounce"], True)
        if clip_d:
            clip = self.clip("clip-face", f'<path d="{clip_d}" />')
            shape = f'<path d="{clip_d}" fill="{base}" />'
        else:
            clip = self.clip("clip-face", '<circle cx="64" cy="64" r="56" />')
            shape = f'<circle cx="64" cy="64" r="56" fill="{base}" />'
        return (f'  <g id="layer-face-sphere">\n    {shape}\n    <g clip-path="{clip}">\n'
                f'      <ellipse {T.BOUNCE_ELL} fill="{bounce}" />\n'
                f'    </g>\n  </g>')

    # -- eyes
    def eye(self, cx, cy, rx=8.6, ry=11.6, side=0, halo=True, lens_d=None, catch=True, cdy=0.0, berry=True, top=None, tilt=0.0):
        """Shader 2 glossy lens (+ Shader 5 halo). side=-1 left / +1 right (halo outward nudge)."""
        cx, cy = self.T(self.layout.eye_at(cx, cy))
        big = rx >= 12
        sh = self.filt("blur-shadow")
        o = []
        if halo:
            # Shader 5 halo: thin lower crescent only. Same width as the lens (zero outward X offset),
            # clipped to the region below the lens midline so it never shows at the lens sides.
            hcl = self.clip(self.uid("clip-halo-"), f'<rect x="{f(cx - rx)}" y="{f(cy)}" width="{f(2 * rx)}" height="{f(ry + 6)}" />')
            if big:
                hid = self.lin("socket-halo", 'x1="50%" y1="36%" x2="50%" y2="100%"',
                               T.halo(42, .34, .76), True)
                dy = 1.9
            else:
                hid = self.lin("eye-halo", 'x1="50%" y1="45%" x2="50%" y2="100%"',
                               T.halo(), True)
                dy = 1.6
            o.append(f'<g clip-path="{hcl}"><ellipse cx="{f(cx)}" cy="{f(cy + dy + 1.2)}" rx="{f(rx)}" ry="{f(ry)}" fill="{self.ramp["halo_shadow"]}" fill-opacity="{0.16 if big else 0.14}" filter="{sh}" />'
                     f'<ellipse cx="{f(cx)}" cy="{f(cy + dy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{hid}" /></g>')
        base = self.eye_base()
        cid = self.uid("clip-eye-")
        shape = lens_d if lens_d else None
        if lens_d:
            cl = self.clip(cid, f'<path d="{lens_d}" />')
            o.append(f'<path d="{lens_d}" fill="{base}" />')
        else:
            cl = self.clip(cid, f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" />')
            o.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{base}" />')
        if berry:
            if big:
                br = self.rad("eye-berry-xl", 'cx="50%" cy="56%" r="50%" fx="50%" fy="58%"',
                              T.glow(.54, 58, .22), True)
                rim = self.rad("eye-rim", 'cx="50%" cy="48%" r="54%" fx="50%" fy="48%"',
                               T.eye_rim(), True)
                o.append(f'<g clip-path="{cl}"><ellipse cx="{f(cx)}" cy="{f(cy + ry * 0.62)}" rx="{f(rx * 0.787)}" ry="{f(ry * 0.485)}" fill="{br}" />'
                         f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{rim}" /></g>')
            else:
                br = self.rad("eye-berry", 'cx="50%" cy="58%" r="50%"',
                              T.glow(), True)
                o.append(f'<g clip-path="{cl}"><ellipse cx="{f(cx)}" cy="{f(cy + ry * 0.6)}" rx="{f(rx * 0.79)}" ry="{f(ry * 0.474)}" fill="{br}" /></g>')
        if catch:
            ch = self.catchlight()
            ccx, ccy = cx - 0.337 * rx, cy - 0.44 * ry + cdy
            if top is not None:
                ccy = max(ccy, top + 0.319 * ry + 1.6)
            if tilt:  # the features group is rotated by tilt; turn the catchlights back so the key light stays at 315 deg
                o.append(f'<g transform="rotate({f(-tilt)} {f(cx)} {f(cy)})">')
            o.append(f'<ellipse cx="{f(ccx)}" cy="{f(ccy)}" rx="{f(0.337 * rx)}" ry="{f(0.319 * ry)}" transform="rotate(-20 {f(ccx)} {f(ccy)})" fill="{ch}" />')
            o.append(f'<circle cx="{f(cx + 0.407 * rx)}" cy="{f(cy + 0.448 * ry)}" r="{f(max(1.5, 0.138 * ry))}" fill="#FFFDF8" fill-opacity="0.88" />')
            if tilt:
                o.append("</g>")
        return "<g>\n      " + "\n      ".join(o) + "\n    </g>"

    def lid_lens(self, cx, cy, rx, ry, yl, yr):
        """Lens ellipse cropped by a straight lid chord from (left, yl) to (right, yr)."""
        def xon(y, sgn):
            k = max(0.0, 1 - ((y - cy) / ry) ** 2)
            return cx + sgn * rx * math.sqrt(k)
        xl, xr = xon(yl, -1), xon(yr, 1)
        large = 1 if (yl + yr) / 2 < cy else 0
        return f"M {pt((xl, yl))} L {pt((xr, yr))} A {f(rx)} {f(ry)} 0 {large} 1 {pt((xl, yl))} Z", (xl, xr)

    def eye_lidded(self, cx, cy, rx, ry, yl, yr, side=0, lid=True, halo=True, lid_r=2.8):
        cx2, cy2 = self.T((cx, cy))
        dy = cy2 - cy
        dx = cx2 - cx
        d, (xl, xr) = self.lid_lens(cx + dx, cy + dy, rx, ry, yl + dy, yr + dy)
        keep = self.T
        self.T = lambda p: p
        s = self.eye(cx + dx, cy + dy, rx, ry, side=side, halo=halo, lens_d=d, top=max(yl, yr) + dy)
        self.T = keep
        if lid:
            ins = lid_r * 0.8
            # class marks the lid capsule for lint rule lid-with-brows (spec 5.2: one dark bar per eye)
            s += ('\n    <g class="sm-lid">' + self.ink((xl + ins, yl + dy), ((xl + xr) / 2, (yl + yr) / 2 + dy), (xr - ins, yr + dy), r=lid_r, kind="brow", T=False)
                  + "</g>")
        return s

    def eye_white(self, side, cx, cy, rx, ry, pr, look=(0, 0)):
        cx, cy = self.layout.eye_at(cx, cy)
        defs, body = white_eye(side, cx, cy, rx, ry, pr, look, self.ramp["halo_shadow"], self.id)
        for name, xml in defs:
            self.define(name, xml)
        return f'<g id="eye-{side}">\n      {body}\n    </g>'

    def eye_sclera(self, cx, cy, rx, ry, px, py, pr, side=0):
        """Old white eye, kept for the brand icon only (scripts/fun/gen_icon.py). Faces use eye_white()."""
        cx, cy = self.T((cx, cy))
        sh = self.filt("blur-shadow")
        sc = self.rad("sclera", 'cx="40%" cy="32%" r="78%"', [(0, "#FFFFFF"), (52, "#F6F7FC"), (80, "#E9EBF6"), (100, "#C5CCE6")])
        top = self.lin("sclera-lid", 'x1="50%" y1="0%" x2="50%" y2="100%"', [(0, "#8C5978", .34), (34, "#8C5978", 0), (100, "#8C5978", 0)], True)
        cid = self.uid("clip-sclera-")
        cl = self.clip(cid, f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" />')
        base = self.eye_base()
        ch = self.catchlight()
        pxx, pyy = cx + px, cy + py
        scl = self.clip(self.uid("clip-sclera-shadow-"), f'<rect x="{f(cx - rx)}" y="{f(cy)}" width="{f(2 * rx)}" height="{f(ry + 6)}" />')
        o = [f'<g clip-path="{scl}"><ellipse cx="{f(cx)}" cy="{f(cy + 1.8)}" rx="{f(rx)}" ry="{f(ry)}" fill="{self.ramp["halo_shadow"]}" fill-opacity="0.16" filter="{sh}" /></g>',
             f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{sc}" />',
             f'<g clip-path="{cl}"><ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{top}" />'
             f'<circle cx="{f(pxx)}" cy="{f(pyy)}" r="{f(pr)}" fill="{base}" /></g>',
             f'<ellipse cx="{f(pxx - pr * 0.36)}" cy="{f(pyy - pr * 0.42)}" rx="{f(pr * 0.34)}" ry="{f(pr * 0.4)}" transform="rotate(-20 {f(pxx - pr * 0.36)} {f(pyy - pr * 0.42)})" fill="{ch}" />',
             f'<circle cx="{f(pxx + pr * 0.4)}" cy="{f(pyy + pr * 0.42)}" r="{f(max(1.2, pr * 0.2))}" fill="#FFFDF8" fill-opacity="0.88" />']
        return "<g>\n      " + "\n      ".join(o) + "\n    </g>"

    # -- ink (Shader 4)
    def ink(self, p0, c, p1, r=3.5, kind="brow", T=True, shadow=True, ridge=True, dy=1.7, fill=None, ridge_col=None):
        if T:
            p0, c, p1 = self.T(p0), self.T(c), self.T(p1)
        p0, c, p1 = orient_to_light(p0, c, p1)
        cap = capsule_d(p0, c, p1, r)
        cid = self.uid("clip-ink-")
        cl = self.clip(cid, f'<path d="{cap}" />')
        sh = self.filt("blur-shadow")
        rg = self.filt("blur-ridge")
        col = self.ramp["brow_shadow"] if kind == "brow" else self.ramp["mouth_shadow"]
        o = []
        if shadow:
            o.append(f'<path d="M {pt((p0[0], p0[1] + dy))} Q {pt((c[0], c[1] + dy))} {pt((p1[0], p1[1] + dy))}" fill="none" stroke="{col}" stroke-opacity="0.22" stroke-width="{f(2 * r + 0.2)}" stroke-linecap="round" filter="{sh}" />')
        r0, rc, r1 = _offset_quad(p0, c, p1, r * 0.5)
        ridge_xml = ""
        if ridge:
            ridge_xml = f'<path d="M {pt(r0)} Q {pt(rc)} {pt(r1)}" fill="none" stroke="{ridge_col or RIDGE}" stroke-opacity="0.58" stroke-width="{f(max(2.4, 0.84 * r))}" stroke-linecap="round" filter="{rg}" />'
        o.append(f'<g clip-path="{cl}"><path d="{cap}" fill="{fill or INK}" />{ridge_xml}</g>')
        xml = "\n    ".join(o)
        return self.layout.lift(xml) if kind == "mouth" else xml

    def brow(self, a, c, b, r=3.5):
        """An eyebrow. ink(kind="brow") also draws closed eyes, so only this one takes the brow proportions of the layout."""
        a, c, b, w = self.layout.brow_curve(a, c, b, 2 * r)
        return self.ink(a, c, b, r=w / 2)

    def line(self, a, b, r=3.5, kind="brow", T=True):
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        return self.ink(a, m, b, r=r, kind=kind, T=T)

    def ink_poly(self, pts, r=3.5, kind="brow", T=True, shadow=True):
        """Polyline ink (chevrons, zigzags, S-curves approximated by polylines) via mask."""
        if T:
            pts = [self.T(p) for p in pts]
        mid = self.uid("mask-ink-")
        d = poly_d(pts)
        mk = self.clip(mid, f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="{f(2 * r)}" stroke-linecap="round" stroke-linejoin="round" />', kind="mask")
        sh = self.filt("blur-shadow")
        rg = self.filt("blur-ridge")
        col = self.ramp["brow_shadow"] if kind == "brow" else self.ramp["mouth_shadow"]
        o = []
        if shadow:
            o.append(f'<path d="{poly_d(pts, 0, 1.7)}" fill="none" stroke="{col}" stroke-opacity="0.22" stroke-width="{f(2 * r + 0.2)}" stroke-linecap="round" stroke-linejoin="round" filter="{sh}" />')
        o.append(f'<g mask="{mk}"><path d="{d}" fill="none" stroke="{INK}" stroke-width="{f(2 * r)}" stroke-linecap="round" stroke-linejoin="round" />'
                 f'<path d="{poly_d(pts, -1.4, -0.9)}" fill="none" stroke="{RIDGE}" stroke-opacity="0.58" stroke-width="{f(max(2.4, 0.78 * r))}" stroke-linecap="round" stroke-linejoin="round" filter="{rg}" /></g>')
        return "\n    ".join(o)

    def ink_path(self, d, r=3.5, kind="mouth"):
        """Curved ink that a single quadratic cannot describe (kiss mouths); d is in final coordinates."""
        mk = self.clip(self.uid("mask-ink-"), f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="{f(2 * r)}" stroke-linecap="round" stroke-linejoin="round" />', kind="mask")
        sh, rg = self.filt("blur-shadow"), self.filt("blur-ridge")
        col = self.ramp["brow_shadow"] if kind == "brow" else self.ramp["mouth_shadow"]
        stroke = 'stroke-linecap="round" stroke-linejoin="round"'
        return (f'<path d="{d}" transform="translate(0 1.7)" fill="none" stroke="{col}" stroke-opacity="0.22" stroke-width="{f(2 * r + 0.2)}" {stroke} filter="{sh}" />\n    '
                f'<g mask="{mk}"><path d="{d}" fill="none" stroke="{INK}" stroke-width="{f(2 * r)}" {stroke} />'
                f'<path d="{d}" transform="translate(-0.9 -1.4)" fill="none" stroke="{RIDGE}" stroke-opacity="0.58" stroke-width="{f(max(2.0, 0.78 * r))}" {stroke} filter="{rg}" /></g>')

    def smooth_ink(self, pts, r=3.5, kind="mouth", T=True, samples=40):
        """Catmull-Rom through pts, sampled to a polyline, then polyline ink (wavy mouths)."""
        if T:
            pts = [self.T(p) for p in pts]
        out = []
        P = [pts[0]] + pts + [pts[-1]]
        for i in range(1, len(P) - 2):
            p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
            for k in range(samples // max(1, len(pts) - 1)):
                t = k / (samples // max(1, len(pts) - 1))
                t2, t3 = t * t, t * t * t
                x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
                y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
                out.append((x, y))
        out.append(pts[-1])
        return self.ink_poly(out, r=r, kind=kind, T=False)

    def blush(self, cx, cy, rx=16.5, ry=12.5):
        g = self.rad("blush", 'cx="50%" cy="50%" r="50%"', [(0, self.ramp["blush"], .46), (54, T.BLUSH_MID, .22), (100, T.BLUSH_END, 0)], True)
        cx, cy = self.T((self.layout.blush_at(cx), cy))
        return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{g}" />'

    # -- open mouths
    def tongue_grad(self, cx, cy, ry, rx):
        k = ry / 10.4
        name = f"tongue-{f(cx)}-{f(cy)}-{f(rx)}-{f(ry)}".replace(".", "_")
        return self.rad(name, f'gradientUnits="userSpaceOnUse" cx="{f(cx)}" cy="{f(cy - 6.3 * k)}" r="{f(max(rx, ry) * 1.03)}" fx="{f(cx - 4)}" fy="{f(cy - 9.8 * k)}"',
                        T.tongue())

    def open_mouth(self, d, teeth=None, shadow=None, tongue=None, seam=True, extra=""):
        """Framed open mouth: cavity + under-teeth shadow + teeth + seam + tongue (clipped)."""
        sh = self.filt("blur-shadow")
        cav = self.lin("mouth-cavity", 'x1="50%" y1="0%" x2="50%" y2="100%"', STOPS["cavity"])
        mcl = self.clip(self.uid("clip-mouth-"), f'<path d="{d}" />')
        o = [f'<path d="{d}" transform="translate(0 1.4)" fill="{self.ramp["mouth_shadow"]}" fill-opacity="0.16" filter="{sh}" />',
             f'<path d="{d}" fill="{cav}" />']
        inner = []
        if shadow:
            soft = self.filt("blur-soft")
            inner.append(f'<path d="{shadow}" fill="#2A0E18" fill-opacity="0.32" filter="{soft}" />')
        if teeth:
            tg = self.lin("teeth", 'x1="50%" y1="0%" x2="50%" y2="100%"', STOPS["teeth"])
            for td in ([teeth] if isinstance(teeth, str) else teeth):
                inner.append(f'<path d="{td}" fill="{tg}" />')
        inner.append(extra)
        if tongue:
            cx, cy, rx, ry = tongue
            tg = self.tongue_grad(cx, cy, ry, rx)
            inner.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{tg}" />')
        if seam:
            inner.append(f'<path d="{d}" fill="none" stroke="#3F1824" stroke-width="2.6" />')
        o.append(f'<g clip-path="{mcl}">\n        ' + "\n        ".join(x for x in inner if x) + "\n      </g>")
        return self.layout.lift("\n      ".join(o))

    # -- misc composition
    def render(self):
        defs = "\n\n".join(self.defs)
        body = "\n\n".join(self.body)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-{self.stem} desc-{self.stem}">\n'
                f'  <title id="title-{self.stem}">{self.title}</title>\n'
                f'  <desc id="desc-{self.stem}">{self.desc}</desc>\n\n'
                f'  <defs>\n{defs}\n  </defs>\n\n{body}\n</svg>\n')

    def write(self, outdir=OUT_DIR):
        with open(os.path.join(outdir, f"{self.stem}.svg"), "w") as fh:
            fh.write(self.render())


# ---------------------------------------------------------------- canonical open-grin geometry (1f600)
MOUTH_D = "M 35.5 75.5 C 35.3 73.1 37.2 71.5 39.8 71.9 Q 64.0 75.2 88.2 71.9 C 90.8 71.5 92.7 73.1 92.5 75.5 C 91.2 92.8 79.8 103.8 64.0 103.8 C 48.2 103.8 36.8 92.8 35.5 75.5 Z"
TEETH_D = "M 36.8 72.2 Q 64.0 75.5 91.2 72.2 L 91.0 77.0 C 90.8 78.6 89.4 79.6 87.4 79.9 Q 64.0 82.6 40.6 79.9 C 38.6 79.6 37.2 78.6 37.0 77.0 Z"
TSHADOW_D = "M 35.0 78.8 Q 64.0 82.0 93.0 78.8 L 93.0 81.8 Q 64.0 85.0 35.0 81.8 Z"


def grin(doc, sx=1.0, sy=1.0, ty=0.0, teeth=True, tongue=True, tongue_ry=10.4, extra=""):
    fn = affine(sx, sy, 0, ty, 64, 71.9)
    d = map_path(MOUTH_D, fn)
    td = map_path(TEETH_D, fn) if teeth else None
    ts = map_path(TSHADOW_D, fn) if teeth else None
    tg = None
    if tongue:
        cy = 102.8
        y = 71.9 + (cy - 71.9) * sy + ty
        tg = (64, y, 19.5 * sx, tongue_ry * sy)
    return doc.open_mouth(d, teeth=td, shadow=ts, tongue=tg, extra=extra)


# ---------------------------------------------------------------- liquids (Shader 3)
def drop_path(T, d, L, r):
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


def liquid(doc, paths, glints=(), tint="water", temple=0):
    """Shader 3 liquid: warm cast shadow + one top-lit volume gradient per drop + glints.
    paths: list of d strings, glints: list of (cx, cy, rx, ry, rot).
    temple: the first n paths are sweat that starts outside the face. The liquid is cut at the outline too, not only its
    shadow, and those streams start in solid blue: a pale root on white looks like a bite out of the face."""
    sh = doc.filt("blur-shadow")
    if tint == "water":
        stops = [(0, "#B0F3FF", .96), (34, "#3DBBFF", .95), (78, "#2B6AF0", .94), (100, "#3C46C9", .96)]
    else:  # lime
        stops = [(0, "#E4FFA0", .96), (30, "#9BE04C", .96), (72, "#3BD466", .95), (100, "#12A67C", .96)]
    out = []
    body = "".join(f'<path d="{d}" />' for d in paths)
    cast = f'<g fill="#C94563" fill-opacity="0.22" filter="{sh}" transform="translate(1.2 1.8)">{body}</g>'
    out.append(f'<g clip-path="{doc.ref("clip-face")}">{cast}</g>' if "clip-face" in doc.names and not temple else cast)
    for i, d in enumerate(paths):
        xs, ys = [], []
        for cmd, nums in parse_path(d):
            if cmd in "MLCQ":
                xs += nums[0::2]
                ys += nums[1::2]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        gid = doc.lin(doc.uid("liq-"), f'gradientUnits="userSpaceOnUse" x1="{f(x0 + (x1 - x0) * 0.2)}" y1="{f(y0)}" x2="{f(x0 + (x1 - x0) * 0.8)}" y2="{f(y1 + (y1 - y0) * 0.2)}"', [(0, *stops[1][1:])] + stops[1:] if i < temple else stops, True)
        out.append(f'<path d="{d}" fill="{gid}" />')
    for cx, cy, rx, ry, a in glints:
        out.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" transform="rotate({f(a)} {f(cx)} {f(cy)})" fill="#FFFFFF" fill-opacity="0.88" />')
    xml = "\n    ".join(out)
    return f'<g clip-path="{doc.ref("clip-face")}">{xml}</g>' if temple else xml


def heart_group(doc, cx, cy, size, rotate=0.0, tag="", shadow_clip=None):
    """Plump red heart (2764 silhouette) scaled to `size` px wide, centred on (cx, cy).
    shadow_clip: clip ref of the surface the heart's shadow may fall on, for a heart that hangs over its edge."""
    H = "M 64.0 113.5 C 60.8 113.5 57.6 111.8 54.2 109.1 C 33.4 92.6 10.5 74.4 10.5 47.5 C 10.5 29.0 24.6 16.5 41.2 16.5 C 51.6 16.5 59.5 21.8 64.0 29.4 C 68.5 21.8 76.4 16.5 86.8 16.5 C 103.4 16.5 117.5 29.0 117.5 47.5 C 117.5 74.4 94.6 92.6 73.8 109.1 C 70.4 111.8 67.2 113.5 64.0 113.5 Z"
    base = doc.rad("heart-base", 'gradientUnits="userSpaceOnUse" cx="56" cy="46" r="76" fx="42" fy="28"',
                   [(0, "#FF5454"), (26, "#FF5454"), (56, "#EE2B47"), (84, "#C9164B"), (100, "#9C1143")])
    bounce = doc.rad("heart-bounce", T.GLOW_BOX,
                     [(0, "#FF78A8", .72), (48, "#FF5C8D", .34), (100, "#D91E4D", 0)], True)
    cl = doc.clip(doc.uid("clip-heart-"), f'<path d="{H}" />')
    sh = doc.filt("blur-shadow")
    s = size / 107.0
    tf = f'translate({f(cx)} {f(cy)}) rotate({f(rotate)}) scale({f(s)}) translate(-64 -65)'
    cast = f'<path d="{H}" transform="translate(1.6 2.4)" fill="#C94563" fill-opacity="0.22" filter="{sh}" />'
    if shadow_clip:
        cast = f'<g clip-path="{shadow_clip}"><g transform="{tf}">{cast}</g></g><g transform="{tf}">'
    else:
        cast = f'<g transform="{tf}">{cast}'
    return (cast + f'<path d="{H}" fill="{base}" />'
            f'<g clip-path="{cl}"><ellipse cx="64" cy="116" rx="48" ry="40" fill="{bounce}" /></g></g>')


# ---------------------------------------------------------------- hands (Shader 1 skin-family ramp)
def skin_solid(doc, shapes, bbox, creases=(), shadow=True, uid=None):
    """Lineless plump hand/prop made from union of shapes sharing ONE userSpaceOnUse gradient.
    Amber-shifted edge ramp, strong two-layer contact shadow onto the face, and 1.2px seam grooves.
    shapes: list of svg element strings with a {F} fill placeholder."""
    x0, y0, x1, y1 = bbox
    w, h = x1 - x0, y1 - y0
    gid = doc.rad(uid or doc.uid("hand-"),
                  f'gradientUnits="userSpaceOnUse" cx="{f(x0 + w * 0.5)}" cy="{f(y0 + h * 0.42)}" r="{f(max(w, h) * 0.74)}" fx="{f(x0 + w * 0.3)}" fy="{f(y0 + h * 0.12)}"',
                  [(0, "#FFE24F"), (24, "#FFE24F"), (54, "#FFC433"), (80, "#FF9F2E"), (100, "#F0802E")])
    sh = doc.filt("blur-shadow")
    fine = doc.filt("blur-fine")
    o = []
    if shadow:
        o.append(f'<g fill="#C2661F" fill-opacity="0.38" filter="{sh}" transform="translate(1.6 2.6)">' + "".join(s.replace("{F}", "#C2661F") for s in shapes) + "</g>")
        o.append(f'<g fill="#A64E29" fill-opacity="0.3" filter="{fine}" transform="translate(0.8 1.3)">' + "".join(s.replace("{F}", "#A64E29") for s in shapes) + "</g>")
    o.append("<g>" + "".join(s.replace("{F}", gid) for s in shapes) + "</g>")
    for a, b in creases:
        o.append(f'<path d="M {pt(a)} L {pt(b)}" stroke="#B0581C" stroke-opacity="0.5" stroke-width="1.2" stroke-linecap="round" filter="{fine}" />')
        o.append(f'<path d="M {pt((a[0] + 1, a[1] + 0.8))} L {pt((b[0] + 1, b[1] + 0.8))}" stroke="#FFF0B0" stroke-opacity="0.5" stroke-width="0.9" stroke-linecap="round" />')
    return "\n    ".join(o)


def cap_el(a, b, w):
    return f'<path d="M {pt(a)} L {pt(b)}" stroke="{{F}}" stroke-width="{f(w)}" stroke-linecap="round" fill="none" />'


def ell_el(cx, cy, rx, ry, rotd=0):
    t = f' transform="rotate({f(rotd)} {f(cx)} {f(cy)})"' if rotd else ""
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}"{t} fill="{{F}}" />'


def cr_path(points, closed=True, tension=1.0):
    """Catmull-Rom spline through points -> cubic Bezier path d."""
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


def layer(id_, *parts):
    inner = "\n".join(f"    {p}" for p in parts if p)
    return f'  <g id="{id_}">\n{inner}\n  </g>'


def star_path(cx, cy, ro, ri, rot_deg=-90):
    pts = []
    for i in range(10):
        a = math.radians(rot_deg + i * 36)
        r = ro if i % 2 == 0 else ri
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return poly_d(pts, close=True)


def gold_star(doc, cx, cy, ro=16.5, ri=8.4, rotate=0.0):
    sh = doc.filt("blur-shadow")
    g = doc.rad(doc.uid("star-"), f'gradientUnits="userSpaceOnUse" cx="{f(cx - 2)}" cy="{f(cy - 2)}" r="{f(ro * 1.05)}" fx="{f(cx - 5)}" fy="{f(cy - 6)}"',
                [(0, "#FFD23A"), (34, "#FFD23A"), (72, "#FF9A1F"), (100, "#E8502A")])
    d = star_path(cx, cy, ro - 2.0, ri - 0.2)
    tf = f' transform="rotate({f(rotate)} {f(cx)} {f(cy)})"' if rotate else ""
    return (f'<g{tf}><path d="{d}" transform="translate(0.8 1.8)" fill="#B84434" fill-opacity="0.3" stroke="#B84434" stroke-opacity="0.3" stroke-width="4" stroke-linejoin="round" filter="{sh}" />'
            f'<path d="{d}" fill="{g}" stroke="{g}" stroke-width="4" stroke-linejoin="round" /></g>')


def dollar_sign(doc, cx, cy, s=1.0):
    g = doc.lin(doc.uid("dollar-"), f'gradientUnits="userSpaceOnUse" x1="{f(cx - 9 * s)}" y1="{f(cy - 16 * s)}" x2="{f(cx + 9 * s)}" y2="{f(cy + 16 * s)}"',
                [(0, "#C8FA75"), (38, "#3BD466"), (100, "#0D696B")])
    sh = doc.filt("blur-shadow")
    S = (f"M {pt((cx + 7.5 * s, cy - 7.2 * s))} C {pt((cx + 6.4 * s, cy - 14 * s))} {pt((cx - 8.2 * s, cy - 13.4 * s))} {pt((cx - 8 * s, cy - 6 * s))} "
         f"C {pt((cx - 7.8 * s, cy + 0.5 * s))} {pt((cx + 8.2 * s, cy - 0.5 * s))} {pt((cx + 8 * s, cy + 6.6 * s))} "
         f"C {pt((cx + 7.8 * s, cy + 14 * s))} {pt((cx - 6.2 * s, cy + 14.2 * s))} {pt((cx - 7.6 * s, cy + 7.6 * s))}")
    bar = f"M {pt((cx, cy - 17 * s))} L {pt((cx, cy + 17 * s))}"
    w = 5.4 * s
    return (f'<g><g transform="translate(0.8 1.8)" filter="{sh}" fill="none" stroke="#0D696B" stroke-opacity="0.3" stroke-linecap="round" stroke-width="{f(w)}"><path d="{S}" /><path d="{bar}" /></g>'
            f'<g fill="none" stroke="{g}" stroke-linecap="round" stroke-width="{f(w)}"><path d="{S}" /><path d="{bar}" stroke-width="{f(w * 0.74)}" /></g></g>')


class Place:
    """Local->world placement for hand/prop geometry (scale, optional x-mirror, rotation, translation)."""
    def __init__(self, cx, cy, rot=0.0, mirror=False, sc=1.0):
        self.cx, self.cy, self.rot, self.mirror, self.sc = cx, cy, rot, mirror, sc

    def __call__(self, x, y):
        if self.mirror:
            x = -x
        x, y = x * self.sc, y * self.sc
        a = math.radians(self.rot)
        return (self.cx + x * math.cos(a) - y * math.sin(a), self.cy + x * math.sin(a) + y * math.cos(a))

    def r(self, v):
        return v * self.sc


def build_solid(doc, pl, caps=(), ells=(), creases=(), shadow=True, uid=None, extra_shapes=()):
    """caps: (a, b, width) local; ells: (cx, cy, rx, ry, rot_local); creases: (a, b) local."""
    shapes, xs, ys = [], [], []
    for a, b, w in caps:
        A, B = pl(*a), pl(*b)
        shapes.append(cap_el(A, B, pl.r(w)))
        for P in (A, B):
            xs.append((P[0] - pl.r(w) / 2, P[0] + pl.r(w) / 2))
            ys.append((P[1] - pl.r(w) / 2, P[1] + pl.r(w) / 2))
    for cx, cy, rx, ry, rr in ells:
        C = pl(cx, cy)
        rot_w = (-rr if pl.mirror else rr) + pl.rot
        shapes.append(ell_el(C[0], C[1], pl.r(rx), pl.r(ry), rot_w))
        m = max(rx, ry) * pl.sc
        xs.append((C[0] - m, C[0] + m))
        ys.append((C[1] - m, C[1] + m))
    shapes += list(extra_shapes)
    bbox = (min(a for a, b in xs), min(a for a, b in ys), max(b for a, b in xs), max(b for a, b in ys))
    cr = [(pl(*a), pl(*b)) for a, b in creases]
    return skin_solid(doc, shapes, bbox, cr, shadow=shadow, uid=uid)


def open_hand(doc, pl, thumb=True, tips=(22, 27, 26, 21), fw=9.4, fan=1.0):
    """Plump open palm: ellipse palm + four finger capsules (+thumb on local +x side)."""
    xs = [-10.8, -3.6, 3.6, 10.8]
    caps = [((x, -3), (x * fan, -t), fw) for x, t in zip(xs, tips)]
    if thumb:
        caps.append(((11, 6), (21.5, -5.5), fw + 0.4))
    ells = [(0, 3, 15.5, 14, 0)]
    creases = [(((x + 3.6), -8), ((x + 3.6) * fan, -t * 0.62)) for x, t in zip(xs[:-1], tips[:-1])]
    return build_solid(doc, pl, caps, ells, creases)


def cloud_puffs(doc, puffs, shadow_clip=None):
    """White-object-ramp cloud: one gradient across the scalloped union, inside a periwinkle hem."""
    x0, x1 = min(x - r for x, y, r in puffs), max(x + r for x, y, r in puffs)
    y0, y1 = min(y - r for x, y, r in puffs), max(y + r for x, y, r in puffs)
    gid = doc.rad("cloud-puff", f'gradientUnits="userSpaceOnUse" cx="{f(x0 + (x1 - x0) * 0.45)}" cy="{f(y0 + (y1 - y0) * 0.3)}" r="{f(max(x1 - x0, y1 - y0) * 0.72)}"',
                  [(0, "#FFFFFF"), (46, "#FAF9FF"), (76, "#E9EBF6"), (100, "#C5CCE6")])
    sh = doc.filt("blur-shadow")
    body = "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" />' for x, y, r in puffs)
    hem = "".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r + 1.2)}" />' for x, y, r in puffs)
    cast = f'<g fill="#7E88B5" fill-opacity="0.26" filter="{sh}" transform="translate(0.8 2)">{body}</g>'
    if shadow_clip:
        cast = f'<g clip-path="{shadow_clip}">{cast}</g>'
    return "\n    ".join([cast,
                          f'<g fill="#C5CCE6">{hem}</g>', f'<g fill="{gid}">{body}</g>'])


# ---------------------------------------------------------------- anatomical smiley hands (§14.2, §15.3)
def _mix_hex(a, b, t):
    t = max(0.0, min(1.0, t))
    ra, ga, ba = int(a[1:3], 16), int(a[3:5], 16), int(a[5:7], 16)
    rb, gb, bb = int(b[1:3], 16), int(b[3:5], 16), int(b[5:7], 16)
    return f"#{round(ra + (rb - ra) * t):02X}{round(ga + (gb - ga) * t):02X}{round(ba + (bb - ba) * t):02X}"


def finger_d(p0, p1, r0, r1=None, bend=0.0):
    """Smooth closed tapered/curved finger contour from p0 (radius r0) to p1 (radius r1)."""
    r1 = r0 if r1 is None else r1
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    if L < 1e-4:
        return f"M {pt((p0[0] - r0, p0[1]))} A {f(r0)} {f(r0)} 0 1 0 {pt((p0[0] + r0, p0[1]))} A {f(r0)} {f(r0)} 0 1 0 {pt((p0[0] - r0, p0[1]))} Z"
    u = (dx / L, dy / L)
    n = (-u[1], u[0])
    if abs(bend) < 1e-3:
        sa = max(-0.88, min(0.88, (r0 - r1) / L))
        ca = math.sqrt(1.0 - sa * sa)
        np_ = (u[0] * sa + n[0] * ca, u[1] * sa + n[1] * ca)
        nm_ = (u[0] * sa - n[0] * ca, u[1] * sa - n[1] * ca)
        a0 = (p0[0] + np_[0] * r0, p0[1] + np_[1] * r0)
        a1 = (p1[0] + np_[0] * r1, p1[1] + np_[1] * r1)
        b1 = (p1[0] + nm_[0] * r1, p1[1] + nm_[1] * r1)
        b0 = (p0[0] + nm_[0] * r0, p0[1] + nm_[1] * r0)
        lg1 = 1 if r1 > r0 + 1e-3 else 0
        lg0 = 1 if r0 > r1 + 1e-3 else 0
        return (f"M {pt(a0)} L {pt(a1)} A {f(r1)} {f(r1)} 0 {lg1} 0 {pt(b1)} "
                f"L {pt(b0)} A {f(r0)} {f(r0)} 0 {lg0} 0 {pt(a0)} Z")
    mc = ((p0[0] + p1[0]) / 2 + n[0] * bend * 2.0, (p0[1] + p1[1]) / 2 + n[1] * bend * 2.0)
    t0 = unit((mc[0] - p0[0], mc[1] - p0[1]))
    t1 = unit((p1[0] - mc[0], p1[1] - mc[1]))
    n0, n1 = (-t0[1], t0[0]), (-t1[1], t1[0])
    a0 = (p0[0] + n0[0] * r0, p0[1] + n0[1] * r0)
    a1 = (p1[0] + n1[0] * r1, p1[1] + n1[1] * r1)
    b1 = (p1[0] - n1[0] * r1, p1[1] - n1[1] * r1)
    b0 = (p0[0] - n0[0] * r0, p0[1] - n0[1] * r0)
    rm = (r0 + r1) * 0.5
    ca = (mc[0] + n[0] * rm, mc[1] + n[1] * rm)
    cb = (mc[0] - n[0] * rm, mc[1] - n[1] * rm)
    return (f"M {pt(a0)} Q {pt(ca)} {pt(a1)} A {f(r1)} {f(r1)} 0 0 0 {pt(b1)} "
            f"Q {pt(cb)} {pt(b0)} A {f(r0)} {f(r0)} 0 0 0 {pt(a0)} Z")


def finger_part(p0, p1, r0, r1=None, bend=0.0, warm=0.3, cast=True, sdir=(0.7, 1.8), sop=0.28):
    """Build a hand_v2 part dict for a smooth tapered/curved finger."""
    r1 = r0 if r1 is None else r1
    d = finger_d(p0, p1, r0, r1, bend=bend)
    rm = max(r0, r1) + abs(bend)
    bb = (min(p0[0], p1[0]) - rm, min(p0[1], p1[1]) - rm, max(p0[0], p1[0]) + rm, max(p0[1], p1[1]) + rm)
    return dict(d=d, bbox=bb, warm=warm, cast=cast, sdir=sdir, sop=sop)


def blob_part(pts, warm=0.35, cast=True, sdir=(0.8, 1.8), sop=0.26, tension=1.0):
    """Build a hand_v2 part dict for a smooth closed Catmull-Rom palm/thumb silhouette."""
    d = cr_path(pts, closed=True, tension=tension)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    bb = (min(xs), min(ys), max(xs), max(ys))
    return dict(d=d, bbox=bb, warm=warm, cast=cast, sdir=sdir, sop=sop)


HAND_EDGE = "#9A4312"
TONGUE_EDGE = T.TONGUE_EDGE


def hand_v2(doc, parts, face_clip=True, shadow_dx=1.2, shadow_dy=2.2, shadow_op=0.30, shared=True):
    """Render a §14.2/§15.3 anatomical hand on a yellow smiley.
    - Warm amber edge shading for crisp separation against the yellow sphere.
    - Progressive per-digit warmth so stacked/staggered fingers read as distinct 3D cylinders.
    - Soft chromatic contact shadows clipped strictly to underlying hand parts (zero straight seam lines).
    - Face contact shadow clipped to clip-face (zero floating exterior drop halo)."""
    sh_blur = doc.filt("blur-shadow")
    ridge = doc.filt("blur-ridge")
    ramp_cool = [(0, "#FFE24F"), (24, "#FFE24F"), (54, "#FFC433"), (80, "#FB9A2C"), (100, "#EE7C2C")]
    ramp_warm = [(0, "#FFC93A"), (26, "#FFC93A"), (56, "#FBA02C"), (82, "#EC7A2C"), (100, "#D8602C")]

    out = []
    # one gradient box for the whole hand (shared=True). Per-part boxes put a lit top on the palm right next to the
    # shaded roots of the fingers, so wherever one part covers another the colour jumped and the palm read as a paddle laid
    # over the fingers.  With a shared box only the small per-digit "warm" shift separates digits.
    ubox = None
    if shared and parts:
        ubox = (min(p["bbox"][0] for p in parts), min(p["bbox"][1] for p in parts),
                max(p["bbox"][2] for p in parts), max(p["bbox"][3] for p in parts))
    # 1. Contact shadow cast onto the face sphere (clipped strictly to clip-face per §12.2 / §12.8)
    all_paths = "".join(f'<path d="{p["d"]}" />' for p in parts)
    sh_inner = f'<g transform="translate({f(shadow_dx)} {f(shadow_dy)})" fill="#B8561C" fill-opacity="{f(shadow_op)}" filter="{sh_blur}">{all_paths}</g>'
    if face_clip and "clip-face" in doc.names:
        out.append(f'<g clip-path="{doc.ref("clip-face")}">{sh_inner}</g>')
    else:
        out.append(sh_inner)

    # yellow on yellow: a translucent burnt-orange edge behind the whole hand and beside every digit that lies on another part
    edge = f'fill="none" stroke="{HAND_EDGE}" stroke-width="2" stroke-linejoin="round"'
    out.append(f'<g {edge} stroke-opacity="0.8">{all_paths}</g>')

    # 2. Per-part cylindrical shading + clipped internal overlap shadows
    drawn = []
    for i, p in enumerate(parts):
        d_path = p["d"]
        x0, y0, x1, y1 = ubox or p["bbox"]
        w, h = max(1.0, x1 - x0), max(1.0, y1 - y0)
        warm = p.get("warm", 0.3)
        stops = [(st0, _mix_hex(c0, c1, warm)) for (st0, c0), (_, c1) in zip(ramp_cool, ramp_warm)]
        gid = doc.rad(doc.uid("hand-v2-"),
                      f'gradientUnits="userSpaceOnUse" cx="{f(x0 + w * 0.48)}" cy="{f(y0 + h * 0.42)}" r="{f(max(w, h) * (1.0 if ubox else 0.78))}" fx="{f(x0 + w * 0.26)}" fy="{f(y0 + h * 0.14)}"',
                      stops)
        # Internal overlap shadow onto previously drawn hand parts
        if drawn and p.get("cast", True):
            sdx, sdy = p.get("sdir", (0.7, 1.8))
            sop = p.get("sop", 0.28)
            s_el = f'<path d="{d_path}" transform="translate({f(sdx)} {f(sdy)})" fill="#A04A18" fill-opacity="{f(sop)}" filter="{ridge}" />'
            if len(drawn) == 1:
                cl = doc.clip(doc.uid("clip-hu-"), f'<path d="{drawn[0]}" />')
                out.append(f'<g clip-path="{cl}">{s_el}</g>')
            else:
                mk_body = "".join(f'<path d="{dp}" fill="#FFFFFF" />' for dp in drawn)
                mk = doc.clip(doc.uid("mask-hu-"), mk_body, kind="mask")
                out.append(f'<g mask="{mk}">{s_el}</g>')
            ref = f'clip-path="{cl}"' if len(drawn) == 1 else f'mask="{mk}"'
            out.append(f'<g {ref}><path d="{d_path}" {edge} stroke-opacity="0.6" /></g>')
        # Main part fill
        out.append(f'<path d="{d_path}" fill="{gid}" />')
        drawn.append(d_path)
    return "\n    ".join(out)
