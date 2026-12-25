"""Components (9): five Fitzpatrick skin-tone swatches and four hair-style swatches on the 98x98 tile."""
import json, math, os
from objlib import *
from reg import sym

PAL = json.load(open(os.path.join(ROOT, "tokens", "palette.json")))


TILE_D = rr(15, 15, 98, 98, 22)


def inner_rim(g, op=0.5):
    """Dark tile separation (spec 15.2, applied to a dark swatch): a periwinkle rim stroke clipped INSIDE the tile and
    shifted up-left, so only the lower-right edge (away from the 315 deg key) lights up; no halo on white UI."""
    g.k += 1
    cid = g.i(f"rim{g.k}")
    g.defs.append(f'<clipPath id="{cid}"><path d="{TILE_D}" /></clipPath>')
    b = g.blur(1.2)
    g.layer(f"rim{g.k}", f'<g clip-path="url(#{cid})"><path d="{TILE_D}" transform="translate(-1.6 -1.8)" fill="none" '
                         f'stroke="#B3BCFF" stroke-opacity="{op}" stroke-width="5" stroke-linejoin="round" filter="url(#{b})" /></g>')


def skin_ramp(key):
    s = PAL["skin"][key]
    return dict(highlight=s["highlight"], core=s["core"], falloff=s["falloff"], deep=s["edge"], bounce=s["rimBounce"])


def hair_ramp(key):
    h = PAL["hair"][key]
    return dict(highlight=h["highlight"], core=h["mid"], falloff=h["shadow"], deep=h["core"], bounce=h["sheen"])


for _stem, _key, _nm in (("1f3fb", "1f3fb", "light"), ("1f3fc", "1f3fc", "medium-light"), ("1f3fd", "1f3fd", "medium"),
                         ("1f3fe", "1f3fe", "medium-dark"), ("1f3ff", "1f3ff", "dark")):
    def _mk(k):
        def fn(g):
            r_ = skin_ramp(k)
            tile(g, r_, gloss=False)
            if k in ("1f3fe", "1f3ff"):
                inner_rim(g, 0.5 if k == "1f3ff" else 0.38)
        return fn
    sym(_stem, f"satin rounded-square swatch of the Fitzpatrick {_nm} skin tone, with a richer lower rim and one uninterrupted surface")(_mk(_key))


# The four hair swatches share one bust seen from behind: the hair fills the tile and no blank face shows.
BODY = ("M 10 126 C 10 108 26 102 42 99 C 50 97 52 94 52 86 H 76 C 76 94 78 97 86 99 "
        "C 102 102 118 108 118 126 Z")
NAPE_SHADOW = "#A8322F"


# the tile stops 1.5px inside its own outline where the shoulders cover it, so no hairline shows under them (spec 12.10)
TILE_UNDER = ("M 0 0 H 128 V 107.2 H 107.6 L 104.6 106.3 " + arc(91, 91, 20.5, 48, 90, move=False) + " H 37 "
              + arc(37, 91, 20.5, 90, 132, move=False) + " L 20.4 107.2 H 0 Z")


def _clip_layers(g, start, name, d):
    """Clip every layer drawn since `start` to one path."""
    cid = g.i(name)
    g.defs.append(f'<clipPath id="{cid}"><path d="{d}" /></clipPath>')
    g.layers[start:] = [f'  <g clip-path="url(#{cid})">\n' + "\n".join(g.layers[start:]) + "\n  </g>"]


def _hair_tile(g, ramp):
    if ramp == "slate":
        tile(g, ramp, gloss=False)
        inner_rim(g, 0.5)
    else:
        tile(g, ramp, hem=True)
    _clip_layers(g, 0, "tile-under", TILE_UNDER)


def _shoulders(g):
    P(g, BODY, skin_ramp("yellow"), sh=False, gloss=False, bbox=(20, 88, 108, 124), crown=0.2, clip=TILE_D)


def _hair_mass(g, shape, ramp, bbox):
    soft(g, shape, NAPE_SHADOW, op=0.4, blur=2.2, clip=BODY, r=2)
    P(g, shape, ramp, sh=False, gloss=False, bbox=bbox, crown=0.45, clip=TILE_D)


def _strands(g, hair, grooves, groove_color, groove_op):
    """Grooves fan out from the crown and run through the notches of the hem, where the hair's own outline cuts them."""
    start = len(g.layers)
    for q in grooves:
        HL(g, Shape().fill(taper_d(*q, 0.5, 2.6)), op=groove_op, color=groove_color, blur=0.7)
    _clip_layers(g, start, "strands", hair)


@sym("1f9b0", "red hair swatch: a pearl tile with long wavy copper-red hair seen from behind, falling over the shoulders in uneven soft locks")
def _(g):
    _hair_tile(g, "pearl")
    _shoulders(g)
    hair = ("M 63 21 C 83 20 94 34 95 52 C 96 64 91.5 73 94 82 C 95.5 87.5 99 92 97 97 C 95 101 90 101 87 99 "
            "C 86 104 80 107 76 104 C 74 110 66 112 62 107 C 57 111 50 109 48 103 C 43 106 37 103 37 98 "
            "C 33 100 28 97 29 92 C 30 86 35 81 34 73 C 33 65 32 60 33 52 C 34 33 44 22 63 21 Z")
    # the pale sheen colour as a bounce makes the hem look see-through over the shoulders
    _hair_mass(g, hair, dict(hair_ramp("red"), bounce=PAL["hair"]["red"]["mid"]), (29, 20, 99, 110))
    _strands(g, hair, [((59, 26), (39, 34), (53, 68), (36, 100)), ((62, 26), (48, 44), (62, 74), (47, 106)),
                    ((64, 26), (63, 50), (74, 80), (61, 110)), ((66, 26), (80, 42), (75, 74), (76, 107)),
                    ((69, 26), (94, 36), (82, 72), (87.5, 102))],
             PAL["hair"]["red"]["core"], 0.45)


def _curl_d(x, y, rad, a0, turn):
    pts = []
    for k in range(21):
        t = k / 20
        a, q = a0 + turn * math.radians(400) * t, rad * (0.28 + 0.72 * (1 - t) ** 1.7)
        pts.append((x + q * math.cos(a), y + q * math.sin(a)))
    return catmull(pts)


@sym("1f9b1", "curly hair swatch: a pearl tile with a full round cloud of chestnut hair seen from behind above the shoulders, with soft coils curling in from its scalloped edge")
def _(g):
    _hair_tile(g, "pearl")
    _shoulders(g)
    lobes = [(63, 29, 11), (78, 32, 10), (90, 41, 10.5), (97, 54, 10), (95, 69, 10.5), (85, 80, 10), (71, 86, 9.5),
             (56, 87, 10), (42, 80, 10.5), (32, 68, 10), (30.5, 54, 10.5), (37, 41, 10), (49, 32, 10.5)]
    cloud_sh = Shape().fill(ell(64, 58, 31, 29))
    for lobe in lobes:
        cloud_sh.disc(*lobe)
    _hair_mass(g, cloud_sh, dict(hair_ramp("chestnut"), bounce=PAL["hair"]["chestnut"]["mid"]), (20, 18, 108, 98))
    grooves = Shape()
    # shading each curl on its own turns them into balls, so a curl is one groove on the shared volume: it leaves the
    # notch beside its lobe, follows the lobe inward and coils up before it can close the circle
    for n, (x, y, rad) in enumerate(lobes[1:], 1):
        side = 1 if n <= 5 else -1  # both sides fall away from the crown
        nx, ny, nrad = lobes[(n - side) % len(lobes)]
        d = math.hypot(nx - x, ny - y)
        a = math.acos((rad ** 2 - nrad ** 2 + d * d) / (2 * d * rad))
        grooves.stroke(_curl_d(x, y, rad, math.atan2(ny - y, nx - x) + side * (a - 0.16), -side), 2.0)
    for x, y, rad, a0, turn in ((64.5, 31, 6.5, 200, 1), (54, 46, 8, 200, 1), (71.5, 47, 9, 215, 1), (82, 59, 7.5, 320, -1),
                                (64, 61, 8.5, 160, 1), (47.5, 61, 8.5, 260, -1), (73, 72, 7.5, 300, -1), (56, 74, 7.5, 170, 1)):
        grooves.stroke(_curl_d(x, y, rad, math.radians(a0), turn), 2.0)
    HL(g, grooves, op=0.48, color=PAL["hair"]["chestnut"]["core"], blur=0.5)


@sym("1f9b3", "white hair swatch: a slate tile with a rounded silver-white bob seen from behind, the nape and shoulders showing below it")
def _(g):
    _hair_tile(g, "slate")
    _shoulders(g)
    hair = ("M 64 21 C 86 21 97 36 98 55 C 100 75 96 90 80 90 C 76 93 70 94 65 92 "
            "C 59 94 52 93 48 90 C 32 90 28 75 30 55 C 31 36 42 21 64 21 Z")
    _hair_mass(g, hair, hair_ramp("silver"), (29, 20, 99, 96))
    _strands(g, hair, [((61, 26), (38, 34), (36, 68), (49, 93)), ((63, 26), (55, 44), (57, 72), (65.5, 95)),
                    ((67, 26), (87, 36), (92, 68), (79, 93))],
             PAL["hair"]["silver"]["core"], 0.6)


# full, rounded base = the back of a skull; a tapered one reads as the chin of a blank face
HEAD = ("M 64 23 C 84 23 94.5 36 94.5 54 C 94.5 68 91 78 84 84 C 79 88 72 89.5 64 89.5 "
        "C 56 89.5 49 88 44 84 C 37 78 33.5 68 33.5 54 C 33.5 36 44 23 64 23 Z")


@sym("1f9b2", "bald swatch: a pearl tile with a smooth bald head seen from behind, with ears, neck and shoulders in the sunset-yellow skin ramp")
def _(g):
    _hair_tile(g, "pearl")
    sk = skin_ramp("yellow")
    _shoulders(g)
    soft(g, ell(65, 89, 15, 5), NAPE_SHADOW, op=0.3, blur=2.2, clip=BODY)
    for x in (34.5, 93.5):
        ear = ell(x, 59, 7, 9)
        P(g, ear, sk, sh=False, gloss=False, bbox=(x - 7, 50, x + 7, 71))
        soft(g, HEAD, sk["deep"], op=0.4, blur=1.6, clip=ear, r=1)
    P(g, HEAD, dict(sk, bounce=sk["falloff"]), sh=False, gloss=False, bbox=(33, 23, 95, 95), crown=0.8)
