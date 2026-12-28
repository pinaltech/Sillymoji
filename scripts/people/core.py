"""Sillymoji people CORE library (spec section 07 parametric People & ZWJ assembly engine).

Owned by lane A. Lane B imports it read-only: only ever ADD to this file, never rename/remove/
change defaults of existing public names.

Concepts
--------
Doc      one output SVG: owns the stem namespace (ids are `s<stem>-<name>`), shared <defs>, layers.
Actor    one parametric person (head-oval, Tier-4 eyes, thin smile, ears/neck, hair back/front, torso).
         Actors live in *baked* absolute coordinates (no transforms), so gradients stay
         userSpaceOnUse and the file stays font-compiler friendly.
Local geometry is authored once for an adult group-scene head (rx 17, ry 21, head centre = 0,0)
and scaled by `s` (group adult s=1.0, solo bust ~1.4) and a per-kind head ratio.

Typical use
-----------
    doc = Doc("1f9d1", "Person (U+1F9D1)", "desc ...")
    a = Actor(doc, skin="yellow", hair="chestnut", style="bob", shirt="blue").solo()
    doc.add(a.render())
    write_svg(doc)                    # -> src/02-people-body/1f9d1.svg (or sequences/ if ZWJ/tone)
"""
import math
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
import light as _light  # noqa: E402
import tokens as _tok  # noqa: E402
from shine import matte, shines  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT_BASE = os.path.join(ROOT, "src", "regular", "02-people-body")
OUT_SEQ = os.path.join(OUT_BASE, "sequences")

TONE_CODES = ("1f3fb", "1f3fc", "1f3fd", "1f3fe", "1f3ff")
TONE_NAMES = {
    "1f3fb": "light skin tone", "1f3fc": "medium-light skin tone", "1f3fd": "medium skin tone",
    "1f3fe": "medium-dark skin tone", "1f3ff": "dark skin tone",
}


# ------------------------------------------------------------------------------ number utils
def f(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def mix(a, b, t):
    """Linear blend of two #RRGGBB colours (t=0 -> a, t=1 -> b)."""
    a, b = a.lstrip("#"), b.lstrip("#")
    out = "#"
    for i in (0, 2, 4):
        x, y = int(a[i:i + 2], 16), int(b[i:i + 2], 16)
        out += f"{round(x + (y - x) * t):02X}"
    return out


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------------------------ palette
PALETTE = {}  # filled from tokens/palette.json below


def _load_palette():
    import json
    with open(os.path.join(ROOT, "tokens", "palette.json")) as fh:
        PALETTE.update(json.load(fh))


_load_palette()
SKIN = PALETTE["skin"]
# fantasy complexions (additive; not Fitzpatrick tones): same 5-key ramp shape as SKIN entries
SKIN.setdefault("zombie", {"highlight": "#D6F58A", "core": "#8FD66B", "falloff": "#3FAE7C", "edge": "#1F7C74", "rimBounce": "#5CEAD4"})
SKIN.setdefault("genie", {"highlight": "#C4F2FF", "core": "#6FC6FF", "falloff": "#4C86F0", "edge": "#3C46C9", "rimBounce": "#9CA8FF"})
SKIN.setdefault("fur", {"highlight": "#F7D3A3", "core": "#E2A672", "falloff": "#B97455", "edge": "#8A4A48", "rimBounce": "#D67682"})
HAIR = PALETTE["hair"]
WARDROBE = PALETTE["wardrobe"]
INK = PALETTE["ink"]
PLUM = INK["plumBase"]


def skin_stops(skin):
    """Six-stop ramp (spec 4.1 for yellow, 4.5 tone ramps otherwise)."""
    k = SKIN[skin]
    if skin == "yellow":
        return _tok.FACE["base"]
    o = {"1f3fe": (0, 36, 62, 86, 96, 100), "1f3ff": (0, 44, 68, 90, 97, 100)}.get(skin, (0, 30, 58, 82, 94, 100))
    return [(o[0], k["highlight"]), (o[1], k["core"]), (o[2], mix(k["core"], k["falloff"], 0.5)), (o[3], k["falloff"]),
            (o[4], mix(k["falloff"], k["edge"], 0.5)), (o[5], k["edge"])]


def tone_of(token):
    """'1f3fb' -> '1f3fb'; anything else -> 'yellow'."""
    return token if token in TONE_CODES else "yellow"


# ------------------------------------------------------------------------------ path helpers
_TOK = re.compile(r"[MLCQAZ]|-?\d*\.?\d+(?:e-?\d+)?")


def map_path(d, fn, sx=1.0, sy=1.0):
    """Map an absolute M/L/C/Q/A/Z path: fn(x, y)->(X, Y); arc radii scale by sx/sy."""
    toks = _TOK.findall(d)
    out, i = [], 0
    while i < len(toks):
        c = toks[i]
        i += 1
        if c == "Z":
            out.append("Z")
            continue
        n = {"M": 2, "L": 2, "C": 6, "Q": 4}.get(c)
        if c == "A":
            rx, ry, rot, laf, sf, x, y = [float(t) for t in toks[i:i + 7]]
            i += 7
            X, Y = fn(x, y)
            out.append(f"A {f(rx * sx)} {f(ry * sy)} {f(rot)} {int(laf)} {int(sf)} {f(X)} {f(Y)}")
            continue
        nums = [float(t) for t in toks[i:i + n]]
        i += n
        pairs = [fn(nums[j], nums[j + 1]) for j in range(0, n, 2)]
        out.append(c + " " + " ".join(f"{f(p[0])} {f(p[1])}" for p in pairs))
    return " ".join(out)


def capsule_stroke_path(d):
    """Return (d, d) – placeholder hook kept for API symmetry (strokes are used for thin smiles)."""
    return d, d


# ------------------------------------------------------------------------------ Doc
class Doc:
    """One SVG file. `stem` is the file stem, e.g. '1f469-1f3fb-200d-2764-200d-1f468'."""

    def __init__(self, stem, title, desc, filter_pad=0):
        self.stem = stem
        self.title = title
        self.desc = desc
        self.pre = f"s{stem}-"
        self.defs = {}   # name -> xml (ordered by insertion)
        self.body = []
        self._uid = 0
        self.filter_pad = filter_pad

    # -- ids / defs
    def id(self, name):
        return self.pre + name

    def ref(self, name):
        return f"url(#{self.pre}{name})"

    def uid(self, kind="a"):
        self._uid += 1
        return f"{kind}{self._uid}"

    def add_def(self, name, xml):
        if name not in self.defs:
            self.defs[name] = xml
        return self.ref(name)

    def radial(self, name, cx, cy, r, stops, fx=None, fy=None, user=True, shine=False):
        """fx/fy put a lit focal point at the upper left; only glass and metal (`shine`) show a hotspot there."""
        if name in self.defs:
            return self.ref(name)
        a = (f'gradientUnits="userSpaceOnUse" cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"' if user
             else f'cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"')
        if fx is not None:
            a += f' fx="{f(fx)}" fy="{f(fy)}"'
            stops = stops if shine else matte(stops)
        return self.add_def(name, self._grad("radialGradient", name, a, stops))

    def linear(self, name, x1, y1, x2, y2, stops, user=True):
        if name in self.defs:
            return self.ref(name)
        if user:
            a = f'gradientUnits="userSpaceOnUse" x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"'
        else:
            a = f'x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"'
        return self.add_def(name, self._grad("linearGradient", name, a, stops))

    def _grad(self, tag, name, attrs, stops):
        rows = []
        for st in stops:
            off, col = st[0], st[1]
            op = st[2] if len(st) > 2 else None
            o = f' stop-opacity="{f(op)}"' if op is not None else ""
            rows.append(f'      <stop offset="{f(off)}%" stop-color="{col}"{o} />')
        return f'    <{tag} id="{self.id(name)}" {attrs}>\n' + "\n".join(rows) + f"\n    </{tag}>"

    def clip(self, name, shape_xml):
        if name in self.defs:
            return self.ref(name)
        return self.add_def(name, f'    <clipPath id="{self.id(name)}">\n      {shape_xml}\n    </clipPath>')

    def mask(self, name, inner_xml):
        if name in self.defs:
            return self.ref(name)
        return self.add_def(name, f'    <mask id="{self.id(name)}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n      {inner_xml}\n    </mask>')

    def blur(self, std):
        """Named Gaussian blur filter (userSpaceOnUse; region padded for transformed content)."""
        name = "blur-" + f(std).replace(".", "p")
        if name in self.defs:
            return self.ref(name)
        p = self.filter_pad
        xml = (f'    <filter id="{self.id(name)}" filterUnits="userSpaceOnUse" x="{-p}" y="{-p}" '
               f'width="{128 + 2 * p}" height="{128 + 2 * p}">\n      <feGaussianBlur stdDeviation="{f(std)}" />\n    </filter>')
        return self.add_def(name, xml)

    # -- body
    def add(self, xml):
        self.body.append(xml)

    def layer(self, name, xml):
        self.body.append(f'  <g id="layer-{name}">\n{xml}\n  </g>')

    def svg(self):
        tid, did = f"title-{self.stem}", f"desc-{self.stem}"
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" '
                f'aria-labelledby="{tid} {did}">\n  <title id="{tid}">{esc(self.title)}</title>\n'
                f'  <desc id="{did}">{esc(self.desc)}</desc>\n\n  <defs>\n')
        defs = "\n".join(self.defs.values())
        return head + defs + "\n  </defs>\n\n" + "\n\n".join(self.body) + "\n</svg>\n"


# ------------------------------------------------------------------------------ output
def out_path(stem, out_dir=None):
    if out_dir:
        return os.path.join(out_dir, stem + ".svg")
    is_seq = "200d" in stem.split("-") or any(t in stem for t in TONE_CODES)
    return os.path.join(OUT_SEQ if is_seq else OUT_BASE, stem + ".svg")


def write_svg(doc, out_dir=None):
    p = out_path(doc.stem, out_dir)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as fh:
        fh.write(doc.svg())
    return p


def render_png(svg_path, png_path, size=512, bg=None):
    cmd = ["rsvg-convert", "-w", str(size), "-h", str(size)]
    if bg:
        cmd += ["-b", bg]
    subprocess.run(cmd + [svg_path, "-o", png_path], check=True)


def alpha_bbox(svg_path, size=512):
    """Alpha bounding box (x0, y0, x1, y1) in 128-canvas units (alpha > ~3%)."""
    png = subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), svg_path], capture_output=True, check=True).stdout
    r = subprocess.run(["magick", "png:-", "-alpha", "extract", "-threshold", "3%", "-format", "%@", "info:"],
                       input=png, capture_output=True, check=True).stdout.decode().strip()
    m = re.match(r"(\d+)x(\d+)\+(\d+)\+(\d+)", r)
    if not m:
        return None
    w, h, x, y = (int(v) for v in m.groups())
    k = 128.0 / size
    return (x * k, y * k, (x + w) * k, (y + h) * k)


def bleed_ok(svg_path):
    """True when alpha is exactly 0 inside the 4px guard at 128px (same test as lint-svg.ts)."""
    png = subprocess.run(["rsvg-convert", "-w", "128", "-h", "128", svg_path], capture_output=True, check=True).stdout
    pgm = subprocess.run(["magick", "png:-", "-channel", "A", "-separate", "-depth", "8", "pgm:-"],
                         input=png, capture_output=True, check=True).stdout
    px = pgm[-128 * 128:]
    for y in range(128):
        row = px[y * 128:(y + 1) * 128]
        if y < 4 or y >= 124:
            if any(row):
                return False
        elif any(row[:4]) or any(row[124:]):
            return False
    return True


def fit_report(svg_path, keyline=(11, 10, 117, 120)):
    """Return (bbox, dx, dy, scale) – offsets/scale that would centre the art in the keyline.
    Pure report: generators apply the correction themselves (no transforms are baked in)."""
    b = alpha_bbox(svg_path)
    if not b:
        return None
    w, h = b[2] - b[0], b[3] - b[1]
    kw, kh = keyline[2] - keyline[0], keyline[3] - keyline[1]
    sc = min(1.0, kw / w, kh / h)
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    return b, (keyline[0] + kw / 2) - cx, (keyline[1] + kh / 2) - cy, sc


# ------------------------------------------------------------------------------ kinds
# local geometry per person kind (head centre = origin; unit head is rx17 ry21 at s=1)
KINDS = {
    "adult": dict(rx=17.0, ry=21.0, eye=(6.4, 1.6, 2.75, 3.6), smile=(5.1, 10.3, 4.2, 2.2), ear=(17.3, 2.0, 3.5, 4.5),
                  hw=27.25, drop=19.0),
    "child": dict(rx=15.0, ry=18.0, eye=(5.6, 0.9, 2.55, 3.25), smile=(4.4, 8.2, 3.6, 2.0), ear=(15.2, 1.8, 3.0, 3.8),
                  hw=23.4, drop=14.5),
    "baby": dict(rx=16.0, ry=19.0, eye=(5.8, 3.3, 2.65, 3.3), smile=(4.0, 10.6, 3.2, 2.0), ear=(16.1, 3.4, 3.0, 3.8),
                 hw=20.0, drop=11.0),
}


GENDER_FACE = {"man": "level", "woman": "arched", "person": "soft"}
# Neutral faces, unit-head offsets from the eye line and the mouth line: brow as (outer dy, bend dy, inner dy), smile as (left x, left dy, bend dx,
# depth, right x, right dy).  Two people in one picture never share one.
FACES = {
    "level": dict(brow=(-6.0, -7.5, -6.6), smile=(-5.4, 0, 0, 5.4, 5.4, 0)),
    "arched": dict(brow=(-6.2, -9.0, -7.4), smile=(-4.2, 0.5, 0.5, 3.8, 4.8, -0.1)),
    "soft": dict(brow=(-6.0, -8.2, -7.0), smile=(-4.9, 0.2, 0, 4.4, 4.9, 0.2)),
}


def two_faces(g1, g2):
    """Names of the faces of two people side by side: the usual one for each gender, another for the second if they would match."""
    a, b = (GENDER_FACE[g] for g in (g1, g2))
    return a, b if b != a else {"level": "arched", "arched": "soft", "soft": "level"}[a]


def face_ink(skin):
    """Brows and mouths are a warm plum; on the two darkest skins it would sink in, so they get a darker one."""
    return INK[{"1f3fe": "personFaceMediumDark", "1f3ff": "personFaceDark"}.get(skin, "personFace")] if skin in ("yellow", *TONE_CODES) else PLUM


def lit_stops(ramp):
    """Diagonal cloth gradient: lit core to falloff, never as far as the deep end, which is kept for the edge."""
    return [(0, mix(ramp["core"], ramp["highlight"], 0.3)), (38, ramp["core"]), (100, ramp["falloff"])]


def shirt_stops(ward):
    k = WARDROBE[ward] if isinstance(ward, str) else ward
    return [(0, k["highlight"]), (34, k["core"]), (74, k["falloff"]), (100, k["deep"])]


def hair_stops(hair):
    k = HAIR[hair]
    return [(0, k["highlight"]), (38, k["mid"]), (78, k["shadow"]), (100, k["core"])]


# --------------------------------------------------------------------------- hair (unit head coords)
HAIR_PATHS = {
    # front caps (hairline over forehead)
    "cap_short": ("M -17.5 -0.3 C -18.7 -12.3 -14.1 -24.5 -3.7 -27.1 C 4.9 -29.3 15.3 -24.7 17.9 -12.7 "
                  "C 18.7 -8.5 18.5 -3.9 17.5 -0.3 C 16.4 -5.7 14.9 -9.9 11.3 -11.3 C 6.7 -13.3 1.9 -16.9 -4.3 -15.7 "
                  "C -10.5 -14.5 -15.5 -9.3 -17.5 -0.3 Z"),
    "cap_part": ("M -17.7 0.1 C -18.7 -13.9 -11.7 -27.3 0 -27.3 C 11.7 -27.3 18.7 -13.9 17.7 0.1 "
                 "C 15.3 -7.1 10.3 -13.5 3.1 -16.1 C 0.9 -16.9 -1.7 -17.1 -3.7 -15.9 C -9.5 -12.7 -14.5 -6.9 -17.7 0.1 Z"),
    "cap_flat": ("M -17.6 -1.0 C -18.4 -13.0 -12.0 -25.4 0 -25.6 C 12.0 -25.4 18.4 -13.0 17.6 -1.0 "
                 "C 15.0 -8.2 10.0 -12.6 0 -13.4 C -10.0 -12.6 -15.0 -8.2 -17.6 -1.0 Z"),
    "cap_fringe": ("M -17.8 1.0 C -19.0 -13.0 -12.0 -26.6 0 -26.6 C 12.0 -26.6 19.0 -13.0 17.8 1.0 "
                   "C 15.0 -4.6 11.0 -8.6 5.0 -11.0 C -3.0 -10.0 -11.0 -7.6 -17.8 1.0 Z"),
    # back masses
    "back_long": ("M -21 -5 C -20.3 -20.7 -11.7 -27.9 0 -27.9 C 11.7 -27.9 20.5 -20.7 21.1 -5 C 21.9 10.5 23.9 23 20.1 33 "
                  "C 17.3 40.1 10.1 42.1 0 42.1 C -10.1 42.1 -17.3 40.1 -20.1 33 C -23.9 23 -21.9 10.5 -21 -5 Z"),
    "back_bob": ("M -20 -4 C -19.5 -20.5 -11.5 -27.9 0 -27.9 C 11.5 -27.9 19.5 -20.5 20 -4 C 20.6 6 21.4 14 19.4 19.5 "
                 "C 17 24 10 25.5 0 25.5 C -10 25.5 -17 24 -19.4 19.5 C -21.4 14 -20.6 6 -20 -4 Z"),
    "back_cap": ("M -19.4 -2 C -19.6 -19.6 -11.0 -27.4 0 -27.4 C 11.0 -27.4 19.6 -19.6 19.4 -2 "
                 "C 18.8 8 16.6 12 14 14 L -14 14 C -16.6 12 -18.8 8 -19.4 -2 Z"),
}
# fluffy circles (x, y, r) for curly/afro cloud, unit head coords
CLOUD = [(-17.6, 3.0, 6.0), (-19.2, -6.5, 8.2), (-16.0, -17.0, 8.8), (-8.2, -24.6, 9.0), (0.4, -27.4, 9.2), (8.6, -24.6, 9.0),
         (16.2, -17.0, 8.8), (19.2, -6.5, 8.2), (17.6, 3.0, 6.0), (0, -13, 13.5)]


NECK_W = 5.5


def neck_d(y0, dip=4.6, flare=NECK_W, vee=False):
    """Neck of a bust in body-local coords, y0 = top of the shoulders: straight sides from under the jaw into the neckline,
    `dip` below the shoulders.  Only a wide open neckline flares: on a crew neck the flare leaves a skin-coloured tip beside the collar.  A closed oval here pinches in under the chin and reads as a ball."""
    w, e = NECK_W, y0 + 1.0 + max(0.0, flare - 7.6) * 0.1
    bow = "L 0 {b} L {r} {e}" if vee else "C {l8} {m} {l5} {b} 0 {b} C {r5} {b} {r8} {m} {r} {e}"
    bow = bow.format(b=y0 + dip, m=y0 + dip * 0.72, e=e, r=flare, l8=-flare * 0.84, r8=flare * 0.84, l5=-flare * 0.5, r5=flare * 0.5)
    k, s = w + (flare - w) * 0.35, 2.4 if flare > 8 else 0.8
    return f"M {-w} {y0 - 7} L {-w} {y0 - s} C {-w} {y0 - s * 0.3} {-k} {y0 + 0.2} {-flare} {e} {bow} C {k} {y0 + 0.2} {w} {y0 - s * 0.3} {w} {y0 - s} L {w} {y0 - 7} Z"


def neck_stops(skin):
    """The jaw shades the neck: deepest under the chin, back to lit skin at the neckline."""
    k = SKIN[skin]
    return [(0, mix(k["falloff"], k["edge"], 0.75)), (45, mix(k["core"], k["falloff"], 0.9)), (100, mix(k["core"], k["falloff"], 0.4))]


class Actor:
    """A parametric person.  See module docstring.

    cx, cy   head centre (absolute 128-canvas coords)         s   scale (1.0 group adult)
    kind     'adult' | 'child' | 'baby'
    skin     'yellow' or '1f3fb'..'1f3ff'                      hair  key of HAIR
    style    hair style: 'short' 'bob' 'long' 'curly' 'bun' 'bald' 'pigtails' 'fringe' 'tuft' 'none'
    beard    False | True  (jaw beard + moustache, uses hair colour)
    shirt    wardrobe ramp key (or ramp dict)                   collar 'crew' | 'vneck' | 'none'
    hw       torso half width (local), default per kind        bottom absolute y of the torso base (None = kind default)
    gender   'man' | 'woman' | 'person' – shoulder width / default hair only (presentation, never alters skin)
    """

    def __init__(self, doc, cx=64.0, cy=44.0, s=1.0, kind="adult", skin="yellow", hair="dark", style=None, beard=False,
                 shirt="blue", collar="crew", hw=None, bottom=None, gender="person", blush=True, eyes="open",
                 smile=True, uid=None, hair_alt=None, tilt=0.0, mouth=None, rb=7.0, hem_curve=0.0, face=None, part=1):
        self.doc = doc
        self.cx, self.cy, self.s = cx, cy, s
        self.kind = kind
        self.g = KINDS[kind]
        self.kx, self.ky = self.g["rx"] / 17.0, self.g["ry"] / 21.0
        self.skin, self.hair = skin, hair
        self.gender = gender
        if style is None:
            style = {"man": "short", "woman": "long", "person": "bob"}[gender] if kind == "adult" else \
                {"baby": "tuft", "child": "short"}[kind]
        self.style, self.beard = style, beard
        self.shirt, self.collar = shirt, collar
        self.hw = hw if hw is not None else self.g["hw"] * {"man": 1.0, "woman": 0.9, "person": 0.95}[gender]
        self.bottom = bottom
        self.blush, self.eyes, self.smile = blush, eyes, smile
        self.tilt = tilt                # head tilt in degrees (clockwise), pivot at the neck base
        self.mouth = mouth              # None/'smile' | 'grin' | 'open' | 'smirk' | 'flat' | 'fangs'
        self.rb = rb
        self.hem_curve = hem_curve
        self.u = uid or doc.uid("a")
        self.parts = {k: [] for k in ("back", "torso", "neck", "outfit", "ears", "head", "face", "hair", "hat", "front")}
        self.hide_hair = False          # outfits/hats set True to drop the front hair cap
        self.hide_ears = False
        self.face = FACES[face or GENDER_FACE[gender]]
        self.part = part                # -1 parts the hair on the other side
        self.ink = face_ink(skin)
        self.glossy = True              # the undead have dull eyes
        self.brows = True               # glasses, masks and faces with brows of their own set it False
        self.beard_dx = 0.0             # shifts the mouth opening of the beard when the features are turned to one side
        self.hair_top = None            # unit-head y: hair above it is hidden (inside a hat narrower than the hair)
        self.smile_dy = 1.5 if beard else 0.0
        self._built = False

    # ---- coordinate mappers
    def X(self, x):
        return self.cx + x * self.s

    def Y(self, y):
        return self.cy + y * self.s

    def hp(self, x, y):
        """Absolute position of a unit-head coordinate (includes head tilt)."""
        X = self.cx + x * self.s * self.kx
        Y = self.cy + y * self.s * self.ky
        if self.tilt:
            px, py = self.cx, self.cy + 18.0 * self.s * self.ky
            a = math.radians(self.tilt)
            dx, dy = X - px, Y - py
            X, Y = px + dx * math.cos(a) - dy * math.sin(a), py + dx * math.sin(a) + dy * math.cos(a)
        return X, Y

    def p(self, d):
        """Path in body-local coords (scaled by s only)."""
        return map_path(d, lambda x, y: (self.cx + x * self.s, self.cy + y * self.s), self.s, self.s)

    def h(self, d, dx=0.0, dy=0.0):
        """Path in unit-head coords (scaled by s and the kind head ratio); dx/dy shift in unit coords."""
        return map_path(d, lambda x, y: self.hp(x + dx, y + dy), self.s * self.kx, self.s * self.ky)

    def ell(self, x, y, rx, ry, fill, extra="", head=False):
        kx, ky = (self.kx, self.ky) if head else (1, 1)
        fa = f' fill="{fill}"' if fill else ""
        if head:
            X, Y = self.hp(x, y)
            if self.tilt:
                extra += f' transform="rotate({f(self.tilt)} {f(X)} {f(Y)})"'
        else:
            X, Y = self.cx + x * self.s, self.cy + y * self.s
        return (f'<ellipse cx="{f(X)}" cy="{f(Y)}" '
                f'rx="{f(rx * self.s * kx)}" ry="{f(ry * self.s * ky)}"{fa}{extra} />')

    def circ(self, x, y, r, fill, extra="", head=False):
        return self.ell(x, y, r, r, fill, extra, head)

    def path(self, d, fill, extra="", head=False):
        return f'<path d="{self.h(d) if head else self.p(d)}" fill="{fill}"{extra} />'

    def add(self, part, xml):
        self.parts[part].append(xml)

    # ---- layout helpers
    def solo(self, top=27.5, bottom=118.0, y_top=10.0, hw=None, max_s=1.5, width=104.0, body_local=None):
        """Fit this actor as a solo bust: head+hair top at y_top, torso base at `bottom`.
        `top` = local extent above head centre (hair/hat) in unit-head*ky coords."""
        top_local = top * self.ky
        chin = self.g["ry"]
        body_local = body_local or (27.0 if self.kind == "adult" else 22.0)
        s = (bottom - y_top) / (top_local + chin + body_local)
        self.s = min(s, max_s)
        self.cx = 64.0
        self.cy = y_top + top_local * self.s
        self.bottom = bottom
        base = {"adult": 33.0, "child": 29.0, "baby": 25.5}[self.kind]
        self.hw = hw if hw is not None else base * {"man": 1.0, "woman": 0.9, "person": 0.95}[self.gender] * (1.0 if self.kind != "adult" else 1.0)
        self.hw = min(self.hw, (width / 2) / self.s)
        return self

    def top_extent(self):
        return {"bun": 36.5, "pigtails": 28.0, "tuft": 32.0, "curly": 44.0}.get(self.style, 27.5)

    # ---- skin / hair gradient defs
    def skin_fill(self):
        d, u = self.doc, self.u
        r = 27 * {"1f3fe": 1.12, "1f3ff": 1.22}.get(self.skin, 1.0)
        c, fc = self.hp(-2, -6), self.hp(-6.5, -15.5)
        return d.radial(f"skin-{u}", c[0], c[1], r * self.s * self.kx, skin_stops(self.skin), fx=fc[0], fy=fc[1])

    def _ear_fill(self):
        k = SKIN[self.skin]
        if self.skin == "yellow":
            stops = [(0, "#FFCF3C"), (65, "#FFA42F"), (100, "#F5803A")]
        else:
            stops = [(0, mix(k["core"], k["falloff"], 0.25)), (65, k["falloff"]), (100, k["edge"])]
        return self.doc.radial(f"ear-{self.skin}", 0.42, 0.35, 0.65, stops, user=False)

    def turned_ear(self, side, x=14.4, y=2.6):
        """The near ear of a head in half profile, back of the head at side (-1 or 1): it lies on the edge of the face, so it has the
        colour of the face, a full upper rim, a small lobe and one fold.  A plain oval there looks like an egg stuck on."""
        k = SKIN[self.skin]
        P = lambda d: self.h(map_path(d, lambda u, v: (side * (x + u), y + v)))
        rim = "M -2.2 -2.2 C -2.2 -5.4 0.2 -6.4 2.2 -5.8 C 4.9 -5 5.2 -1.6 4 0.6 C 3.2 2.1 3.1 3.1 2.4 4.3 C 1.5 5.9 -0.9 5.8 -1.7 4 C -2.3 2.6 -2.2 0 -2.2 -2.2 Z"
        a, b = self.hp(side * (x - 2), y - 6), self.hp(side * (x + 4), y + 6)
        lit, deep = ("#FFD640", "#FFAE2E") if self.skin == "yellow" else (mix(k["core"], k["falloff"], 0.12), mix(k["core"], k["falloff"], 0.75))
        fill = self.doc.linear(f"turned-ear-{self.u}", *a, *b, [(0, lit), (100, deep)])
        fold = "#C8661E" if self.skin == "yellow" else k["edge"]
        return (f'<path d="{P(rim)}" fill="{fill}" />'
                f'<path d="{P("M -0.4 -3 C 0.8 -4.6 3.2 -3.8 2.9 -1.4 C 2.7 0.2 1.2 0.6 1 2.2")}" fill="none" stroke="{fold}" stroke-opacity="0.6" '
                f'stroke-width="{f(1.25 * self.s)}" stroke-linecap="round" />')

    def _neck_fill(self):
        return self.doc.linear(f"neck-{self.u}", self.cx, self.Y(self.g["ry"] - 1.5), self.cx, self.Y(self.g["ry"] + 6), neck_stops(self.skin))

    def neck(self, **kw):
        return f'<path d="{self.p(neck_d(self.g["ry"], **kw))}" fill="{self._neck_fill()}" />'

    def hair_fill(self, reach=34):
        k = HAIR[self.hair]
        low = (17, 28) if self.style in ("long", "bob", "curly") else (16, -4)
        a, b = self.hp(-15, -24), self.hp(*low)
        return self.doc.linear(f"hair-{self.hair}-{self.u}", *a, *b,
                               [(0, mix(k["mid"], k["highlight"], 0.16)), (45, k["mid"]), (100, mix(k["mid"], k["shadow"], 0.7))])

    def lit_edges(self, name, d, light, deep, k=1.0, lit=0.7, shade=0.45, skip=None):
        """Light and shade along the edge of a path in canvas coordinates."""
        inner = _light.edges(_light.sample(d), light, deep, self.doc.blur, k * self.s, lit, shade, skip)
        return f'<g clip-path="{self.doc.clip(f"clip-{name}-{self.u}", f'<path d="{d}" />')}">{inner}</g>' if inner else ""

    def hair_edges(self, name, d):
        """The hairline over the face is left out: light there reads as a band, and shade is the job of the shadow on the forehead."""
        k = HAIR[self.hair]
        face = [self.hp(17.4 * math.cos(math.radians(t)), 21.4 * math.sin(math.radians(t))) for t in range(0, 360, 12)]

        def on_face(p):
            inside = False
            for (x0, y0), (x1, y1) in zip(face, face[1:] + face[:1]):
                if (y0 > p[1]) != (y1 > p[1]) and p[0] < (x1 - x0) * (p[1] - y0) / (y1 - y0) + x0:
                    inside = not inside
            return inside
        return self.lit_edges(name, self.h(d), k["highlight"], k["core"], 1.0, 0.34, 0.4, on_face)

    def shirt_ramp(self):
        return WARDROBE[self.shirt] if isinstance(self.shirt, str) else self.shirt

    def shirt_fill(self):
        y0, hw = self.g["ry"], self.hw
        return self.doc.linear(f"shirt-{self.u}", self.X(-hw * 0.7), self.Y(y0 - 2), self.X(hw * 0.75), self.Y(y0 + 36), lit_stops(self.shirt_ramp()))

    # ---- torso
    def torso_d(self, hw=None, bottom_local=None, rb=None, drop=None):
        g = self.g
        hw = hw or self.hw
        y0 = g["ry"]
        drop = drop if drop is not None else g["drop"]
        yb = bottom_local if bottom_local is not None else ((self.bottom - self.cy) / self.s if self.bottom else
                                                           y0 + (71.5 if self.kind == "adult" else 36.0))
        rb = self.rb if rb is None else rb
        rb = min(rb, hw * 0.5)
        cap = 0.85 * (yb - rb - y0)
        k, m = (0.42, 0.66) if drop < cap and self.kind == "adult" else (0.70, 0.60)   # on a tall bust the shoulder needs a rounder corner
        drop = max(4.0, min(drop, cap))
        bot = f"Q 0 {yb + self.hem_curve} {-hw + rb} {yb}" if self.hem_curve else f"L {-hw + rb} {yb}"
        return (f"M {-hw} {yb - rb} L {-hw} {y0 + drop} C {-hw} {y0 + drop * k} {-hw * m} {y0} 0 {y0} "
                f"C {hw * m} {y0} {hw} {y0 + drop * k} {hw} {y0 + drop} L {hw} {yb - rb} Q {hw} {yb} {hw - rb} {yb} "
                f"{bot} Q {-hw} {yb} {-hw} {yb - rb} Z")

    def yb(self):
        """Local y of the torso base (body-local coords)."""
        if self.bottom:
            return (self.bottom - self.cy) / self.s
        return self.g["ry"] + (71.5 if self.kind == "adult" else 36.0)

    def torso_clip(self):
        """clipPath ref of this actor's torso silhouette (for clothing overlays)."""
        return self.doc.clip(f"clip-torso-{self.u}", f'<path d="{self.p(self.torso_d())}" />')

    # ---- build
    def build(self):
        """Build the base person; clothing/props added earlier via add() are kept ABOVE the base of each part."""
        if self._built:
            return
        self._built = True
        extra = self.parts
        self.parts = {k: [] for k in extra}
        self._build_base()
        for k, v in extra.items():
            self.parts[k] += v
        if self.hair_top is not None:
            x, y = self.hp(0, self.hair_top)
            cl = self.doc.clip(f"clip-underhat-{self.u}", f'<rect x="0" y="{f(y)}" width="128" height="{f(128 - y)}" />')
            for k in ("back", "hair"):
                if self.parts[k]:
                    self.parts[k] = [f'<g clip-path="{cl}">' + "".join(self.parts[k]) + "</g>"]

    def _build_base(self):
        d, g, s = self.doc, self.g, self.s
        y0 = g["ry"]
        sh = self.shirt_fill()
        shirt_deep = (WARDROBE[self.shirt]["deep"] if isinstance(self.shirt, str) else self.shirt["deep"])
        tor = self.torso_d()
        # torso + neck/collar
        w, base = self.shirt_ramp(), self.Y(self.yb() - 0.4)
        self.parts["torso"].append(f'<path d="{self.p(tor)}" fill="{sh}" />'
                                   + self.lit_edges("shirt-edge", self.p(tor), w["highlight"], w["deep"], 1.1, 0.34, 0.42, lambda p: p[1] > base))
        if self.collar == "crew":
            collar = self.ell(0, y0 + 1.5, 8.6, 5.4, shirt_deep, ' fill-opacity="0.34"')
            # clipped to the shirt: the ring is taller than the shoulder line and would show as a grey arc above it
            self.parts["neck"] += [f'<g clip-path="{self.torso_clip()}">{collar}</g>',
                                   self.neck()]
        elif self.collar == "vneck":
            self.parts["neck"].append(self.neck(dip=12.5, vee=True))
        # ears + head + face
        hs = self._ear_fill()
        ex, ey, erx, ery = g["ear"]
        if not self.hide_ears:
            self.parts["ears"] += [self.ell(-ex, ey, erx, ery, hs, head=True), self.ell(ex, ey, erx, ery, hs, head=True)]
        sk = self.skin_fill()
        self.parts["head"].append(self.ell(0, 0, 17, 21, sk, head=True))
        clip = d.clip(f"clip-head-{self.u}", self.ell(0, 0, 17, 21, None, head=True))
        k = SKIN[self.skin]
        bounce = d.radial(f"bounce-{self.skin}", 0.5, 1.0, 0.6,
                          [(0, k["rimBounce"], 0.60), (52, mix(k["rimBounce"], k["falloff"], 0.4), 0.24), (100, k["falloff"], 0)], user=False)
        blush = d.radial(f"blush-{self.skin}", 0.5, 0.5, 0.5,
                         [(0, _tok.BLUSH if self.skin == "yellow" else mix(k["rimBounce"], k["edge"], 0.3), 0.38 if self.skin == "yellow" else 0.30),
                          (56, _tok.BLUSH_MID if self.skin == "yellow" else k["rimBounce"], 0.16), (100, k["falloff"], 0)], user=False)
        inner = [self.ell(0, 19.5, 16, 8, bounce, head=True)]
        if self.blush:
            inner += [self.ell(-11, 7.3, 5.2, 3.6, blush, head=True), self.ell(11, 7.3, 5.2, 3.6, blush, head=True)]
        rim = lambda t0, t1, rx, ry, col, wd, op, std: (
            f'<path d="{self.h("M " + " L ".join(f"{f(rx * math.cos(math.radians(t - self.tilt)))} {f(ry * math.sin(math.radians(t - self.tilt)))}" for t in range(t0, t1 + 1, 6)))}" '
            f'fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="{f(wd * s)}" stroke-linecap="round" filter="{d.blur(std)}" />')
        inner += [rim(-34, 84, 17, 21, mix(k["falloff"], k["edge"], 0.55), 6.4, 0.4, 1.5), rim(178, 200, 16.6, 20.6, mix(k["core"], k["highlight"], 0.7), 3, 0.8, 0.8)]
        # forehead shadow (hair cap shifted down), clipped to head
        cap = self._cap_for_shadow()
        if cap:
            sc = _tok.SHADOW_BROW if self.skin == "yellow" else k["edge"]
            inner.append(f'<path d="{self.h(cap, dy=2.2)}" fill="{sc}" fill-opacity="0.3" filter="{d.blur(0.9)}" />')
        self.parts["head"].append(f'<g clip-path="{clip}">\n      ' + "\n      ".join(inner) + "\n    </g>")
        # features
        if self.eyes:
            self.parts["face"].append(self._eyes())
        if self.smile:
            self.parts["face"].append(self._smile())
        # hair
        self._hair()

    def eye(self, x, y=None):
        """One glossy eye.  The two highlights keep to the upper left and lower right of the canvas however far the head is turned over."""
        _, ey, rx, ry = self.g["eye"]
        y = ey if y is None else y
        fill = self.doc.linear("eye-person", 0.5, 0, 0.5, 1, [(0, INK["eyeSimpleTop"]), (100, INK["eyePersonBottom"])], user=False)
        (X, Y), k = self.hp(x, y), self.s * rx / 2.75
        dot = lambda dx, dy, w, h, col, op="": f'<ellipse cx="{f(X + dx * k)}" cy="{f(Y + dy * k)}" rx="{f(w * k)}" ry="{f(h * k)}" fill="{col}"{op} />'
        if not self.glossy:
            return self.ell(x, y, rx, ry, fill, head=True)
        return (self.ell(x, y, rx, ry, fill, head=True) + dot(-0.85, -1.35, 0.95, 1.15, INK["eyeGlint"])
                + dot(0.95, 1.5, 0.5, 0.55, INK["eyeGlintLow"], ' fill-opacity="0.9"'))

    def neutral_brows(self, sh=0.0):
        ex, ey, _, _ = self.g["eye"]
        o, m, i = self.face["brow"]
        out = lambda sg: 3.0 - max(0.0, sg * sh - 2) * 0.5   # the far brow of a turned head stops before the edge of the face
        d = " ".join(f"M {sh + sg * (ex + out(sg))} {ey + o} Q {sh + sg * ex} {ey + m} {sh + sg * (ex - 2.8)} {ey + i}" for sg in (-1, 1))
        return f'<path d="{self.h(d)}" fill="none" stroke="{self.ink}" stroke-width="{f(1.5 * self.s)}" stroke-linecap="round" />'

    def smile_d(self, sh=0.0):
        """The neutral smile; a mouth narrower than the usual one (a turned head) narrows it too."""
        hw, y, _, _ = self.g["smile"]
        x0, y0, bx, dep, x1, y1 = self.face["smile"]
        k, y = hw / KINDS["adult"]["smile"][0], y - 0.5
        return f"M {sh + x0 * k} {y + y0} Q {sh + bx * k} {y + dep} {sh + x1 * k} {y + y1}"

    def _eyes(self):
        ex, ey, rx, ry = self.g["eye"]
        if self.eyes == "closed":
            sw = 1.9 * self.s
            arcs = "".join(
                f'<path d="{self.h(f"M {sgn * ex - 2.8} {ey + 0.6} Q {sgn * ex} {ey - 2.8} {sgn * ex + 2.8} {ey + 0.6}")}" fill="none" '
                f'stroke="{self.ink}" stroke-width="{f(sw)}" stroke-linecap="round" />' for sgn in (-1, 1))
            return f'<g id="eyes-{self.u}">{arcs}</g>'
        return f'<g id="eyes-{self.u}">{self.eye(-ex)}{self.eye(ex)}</g>' + (self.neutral_brows() if self.brows else "")

    def _smile(self):
        hw, y, dep, w = self.g["smile"]
        y += self.smile_dy
        m = self.mouth or "smile"
        sw = f(w * self.s)
        if m == "flat":
            d = f"M {-hw * 0.8} {y + 1.4} Q 0 {y + 2.0} {hw * 0.8} {y + 1.4}"
        elif m == "smirk":
            d = f"M {-hw * 0.9} {y + 1.2} Q {hw * 0.1} {y + dep * 0.9} {hw * 1.05} {y - 1.2}"
        elif m in ("open", "grin", "fangs"):
            wd = hw * (1.0 if m != "open" else 0.62)
            dn = dep * (1.3 if m != "open" else 1.9)
            dd = (f"M {-wd} {y - 0.4} Q 0 {y + dep * 0.5} {wd} {y - 0.4} Q {wd * 0.7} {y + dn + 1.5} 0 {y + dn + 1.6} "
                  f"Q {-wd * 0.7} {y + dn + 1.5} {-wd} {y - 0.4} Z")
            out = f'<path id="smile-{self.u}" d="{self.h(dd)}" fill="{INK["plumTop"]}" />'
            if m == "fangs":
                for sg in (-1, 1):
                    fx = sg * wd * 0.52
                    fd = f"M {fx - 1.5} {y + 0.6} L {fx + 1.5} {y + 0.6} L {fx} {y + 4.3} Z"
                    out += f'<path d="{self.h(fd)}" fill="#FFFFFF" />'
            elif m == "grin":
                tg = self.doc.radial(f"tongue-{self.u}", 0.5, 0.9, 0.7, _tok.tongue(60), user=False)
                out += self.ell(0, y + dn + 0.6, wd * 0.52, dn * 0.35, tg, head=True)
            return out
        else:
            d = map_path(self.smile_d(), lambda x, v: (x, v + self.smile_dy))
        return (f'<path id="smile-{self.u}" d="{self.h(d)}" fill="none" stroke="{self.ink}" '
                f'stroke-width="{sw}" stroke-linecap="round" />')

    def _cap(self, name):
        return map_path(HAIR_PATHS[name], lambda x, y: (self.part * x, y))

    def _cap_for_shadow(self):
        if self.hide_hair:
            return None
        if self.part < 0 and self.style == "short":
            return self._cap("cap_short")
        return {"short": "cap_short", "bob": "cap_part", "long": "cap_part", "bun": "cap_part", "pigtails": "cap_part",
                "curly": "cap_flat", "fringe": "cap_fringe", "tuft": "cap_flat"}.get(self.style) and \
            HAIR_PATHS[{"short": "cap_short", "bob": "cap_part", "long": "cap_part", "bun": "cap_part", "pigtails": "cap_part",
                        "curly": "cap_flat", "fringe": "cap_fringe", "tuft": "cap_flat"}[self.style]]

    def _hair(self):
        st = self.style
        if st in ("bald", "none"):
            return
        hf = self.hair_fill(reach=36 if st in ("long", "curly") else 32)
        P = HAIR_PATHS
        back, front = self.parts["back"], self.parts["hair"]
        if st == "long":
            back.append(self.path(P["back_long"], hf, head=True) + self.hair_edges("hairback", P["back_long"]))
        elif st == "bob":
            back.append(self.path(P["back_bob"], hf, head=True) + self.hair_edges("hairback", P["back_bob"]))
        elif st == "curly":
            for (x, y, r) in CLOUD:
                back.append(self.circ(x * 1.06, (y - 4) * 1.04 - 0.5, r * 1.08 + 0.4, hf, head=True))
        elif st == "bun":
            bun = "M 0 -36.5 C 4.42 -36.5 8 -32.92 8 -28.5 C 8 -24.08 4.42 -20.5 0 -20.5 C -4.42 -20.5 -8 -24.08 -8 -28.5 C -8 -32.92 -4.42 -36.5 0 -36.5 Z"
            back.append(self.path(bun, hf, head=True) + self.hair_edges("hairbun", bun))
            back.append(self.ell(0, -21.6, 5.4, 1.5, self.doc.radial(f"hairtie-{self.u}", 0.35, 0.3, 0.7,
                                                                      [(0, "#FFC299"), (50, "#FF5E7A"), (100, "#C42556")], user=False), head=True))
        elif st == "pigtails":
            tie = self.doc.radial(f"hairtie-{self.u}", 0.35, 0.3, 0.7, [(0, "#FFC299"), (50, "#FF5E7A"), (100, "#C42556")], user=False)
            for sgn in (-1, 1):
                # a bunch that leaves the side of the hair, tied at its root, and hangs behind the ear
                back.append(self.path(f"M {sgn * 10} -15 C {sgn * 17} -14 {sgn * 20} -10 {sgn * 20} -6 C {sgn * 27} -2 {sgn * 28.5} 9 {sgn * 24.5} 14.5 "
                                      f"C {sgn * 21} 18 {sgn * 17} 14 {sgn * 17.5} 8 C {sgn * 17.6} 2 {sgn * 15} -2 {sgn * 11} -5 Z", hf, head=True))
                back.append(self.path(f"M {sgn * 17} -10.5 C {sgn * 19} -12 {sgn * 23} -7 {sgn * 22} -4.6 C {sgn * 20} -3 {sgn * 16} -8 {sgn * 17} -10.5 Z", tie, head=True))
        if self.hide_hair:
            return
        cap = {"short": "cap_short", "bob": "cap_part", "long": "cap_part", "bun": "cap_part", "pigtails": "cap_part",
               "curly": "cap_flat", "fringe": "cap_fringe", "tuft": "cap_flat"}[st]
        if st == "tuft":
            front.append(self.path(P[cap], hf, head=True))
            front.append(self.path("M -2.4 -24.5 C -5.5 -31 3.5 -33 4.8 -27.6 C 2.6 -29.2 0.8 -26.8 1.8 -24.4 Z", hf, head=True))
            return
        # long hair is lit along its outer edge, which lies behind the head; its cap only carries the colour on
        front.append(self.path(self._cap(cap), hf, head=True) + (self.hair_edges("haircap", self._cap(cap)) if st in ("short", "bun", "pigtails") else ""))
        if self.beard:
            self._beard(hf)

    def _beard(self, hf):
        outer = ("M -17.3 0 C -17.6 10 -14.5 23.2 0 24.4 C 14.5 23.2 17.6 10 17.3 0 C 15.6 4.6 13.2 6.4 10.5 7.2 "
                 "C 6.4 6.2 3 7 0 8.2 C -3 7 -6.4 6.2 -10.5 7.2 C -13.2 6.4 -15.6 4.6 -17.3 0 Z")
        hole = ("M -9.2 11.4 C -8.4 17.2 -4.2 19.4 0 19.4 C 4.2 19.4 8.4 17.2 9.2 11.4 C 6 9.8 3 10.2 0 10.8 "
                "C -3 10.2 -6 9.8 -9.2 11.4 Z")
        if self.beard_dx:   # foreshortened, or it would run past the jaw on the far side
            hole = map_path(hole, lambda x, y: (x * 0.8, 9.6 + (y - 9.6) * 0.84), 0.8, 0.84)
        if self.skin in ("1f3fe", "1f3ff"):
            # hair-coloured beards sink into dark skin: start from the ramp's highlight at the moustache instead
            k = HAIR[self.hair]
            (x0, y0), (x1, y1) = self.hp(-12, 4), self.hp(8, 24)
            lift = 0.6 if self.hair == "dark" else 0.0   # the dark ramp's highlight alone reads as a grey beard
            hf = self.doc.linear(f"beard-{self.u}", x0, y0, x1, y1,
                                 [(0, mix(k["highlight"], k["mid"], lift)), (60, mix(k["highlight"], k["mid"], (1 + lift) / 2)), (100, k["mid"])])
        self.parts["hair"].append(f'<path d="{self.h(outer) + " " + self.h(hole, dx=self.beard_dx)}" fill="{hf}" fill-rule="evenodd" />')

    # ---- output
    def render(self):
        self.build()
        order = ("back", "torso", "neck", "outfit", "ears", "head", "face", "hair", "hat", "front")
        pid = f"actor-{self.u}"
        rows = []
        for k in order:
            if self.parts[k]:
                rows.append("    " + "\n    ".join(self.parts[k]))
        return f'  <g id="{pid}">\n' + "\n".join(rows) + "\n  </g>"


def assemble(stem, title, desc, build, out_dir=None, write=True):
    """Build one output file.  `build(doc)` returns a list of Actor / xml-string items drawn in order.
    Handles the s<stem>- id namespace, output path (base vs sequences/) and writing.  Returns (doc, path)."""
    doc = Doc(stem, title, desc)
    for item in build(doc):
        if item is None:
            continue
        doc.add(item.render() if isinstance(item, Actor) else item)
    path = write_svg(doc, out_dir) if write else None
    return doc, path


def person(doc, **kw):
    """Convenience: build + return an Actor (call .render() yourself)."""
    return Actor(doc, **kw)


# ------------------------------------------------------------------------------ scene helpers
def row_separation(doc, clip_d, ellipses, std=2.2):
    """Clipped chromatic row-separation shadow (#2D1236 @26%, blur 2.2) confined to back-row torsos.
    clip_d: path data (absolute coords) of back torsos; ellipses: list of (cx, cy, rx, ry)."""
    cid = doc.clip(f"clip-sep-{doc.uid('c')}", f'<path d="{clip_d}" />')
    ee = "\n      ".join(f'<ellipse cx="{f(a)}" cy="{f(b)}" rx="{f(c)}" ry="{f(e)}" />' for a, b, c, e in ellipses)
    return (f'  <g id="layer-row-separation-{doc.uid("r")}" clip-path="{cid}">\n'
            f'    <g fill="{INK["rowSeparation"]}" fill-opacity="0.26" filter="{doc.blur(std)}">\n'
            f'      {ee}\n    </g>\n  </g>')
