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
    sym(_stem, f"satin rounded-square swatch of the Fitzpatrick {_nm} skin tone, with a lit upper-left highlight, a richer lower rim and one uninterrupted surface")(_mk(_key))


# The four hair swatches share one bust seen from behind: the hair fills the tile and no blank face shows.
BODY = ("M 10 126 C 10 108 26 102 42 99 C 50 97 52 94 52 86 H 76 C 76 94 78 97 86 99 "
        "C 102 102 118 108 118 126 Z")
NAPE_SHADOW = "#A8322F"


def _shoulders(g):
    P(g, BODY, skin_ramp("yellow"), sh=False, gloss=False, bbox=(20, 88, 108, 124), crown=0.2, clip=TILE_D)


def _hair_mass(g, shape, ramp, bbox):
    soft(g, shape, NAPE_SHADOW, op=0.4, blur=2.2, clip=BODY, r=2)
    P(g, shape, ramp, sh=False, gloss=False, bbox=bbox, crown=0.45, clip=TILE_D)


def _strands(g, key, grooves, sheens, groove_color, groove_op, sheen_op):
    """Grooves fan out from the crown and end in the notches of the hem."""
    for q in grooves:
        HL(g, Shape().fill(taper_d(*q, 0.5, 2.6)), op=groove_op, color=groove_color, blur=0.7)
    for d, w, k in sheens:
        HL(g, d, w, sheen_op * k, color=PAL["hair"][key]["sheen"])


@sym("1f9b0", "red hair swatch: a pearl tile with long wavy copper-red hair seen from behind, falling over the shoulders in uneven soft locks")
def _(g):
    tile(g, "pearl", hem=True)
    _shoulders(g)
    hair = ("M 63 21 C 83 20 94 34 95 52 C 96 64 91 72 94 82 C 95 88 99 92 97 97 C 95 101 90 101 87 99 "
            "C 86 104 80 107 76 104 C 74 110 66 112 62 107 C 57 111 50 109 48 103 C 43 106 37 103 37 98 "
            "C 33 100 28 97 29 92 C 30 86 35 81 34 73 C 33 65 32 60 33 52 C 34 33 44 22 63 21 Z")
    # the pale sheen colour as a bounce makes the hem look see-through over the shoulders
    _hair_mass(g, hair, dict(hair_ramp("red"), bounce=PAL["hair"]["red"]["mid"]), (29, 20, 99, 110))
    _strands(g, "red",
             [((58, 27), (40, 36), (52, 66), (37, 97)), ((61, 27), (50, 46), (63, 72), (48, 102)),
              ((65, 27), (66, 50), (74, 78), (62, 106)), ((68, 28), (82, 46), (74, 74), (76, 103)),
              ((71, 30), (96, 42), (80, 72), (87, 98))],
             [("M 39 51 C 40 44 43 39 47.5 35.5", 4, 1), ("M 60.5 44 C 60.5 54 62.5 63 62 73", 3, 0.6),
              ("M 39.5 62 C 40 69 39.5 75 37 81", 2.8, 0.6), ("M 80 50 C 83 60 80 70 81 78", 2.4, 0.4)],
             PAL["hair"]["red"]["core"], 0.5, 0.6)


@sym("1f9b1", "curly hair swatch: a pearl tile with a full round cloud of chestnut curls seen from behind above the shoulders")
def _(g):
    tile(g, "pearl", hem=True)
    _shoulders(g)
    cloud_sh = Shape().fill(ell(64, 58, 31, 29))
    for x, y, rad in ((63, 29, 11), (78, 32, 10), (90, 41, 10.5), (97, 54, 10), (95, 69, 10.5), (85, 80, 10), (71, 86, 9.5),
                      (56, 87, 10), (42, 80, 10.5), (32, 68, 10), (30.5, 54, 10.5), (37, 41, 10), (49, 32, 10.5)):
        cloud_sh.disc(x, y, rad)
    _hair_mass(g, cloud_sh, hair_ramp("chestnut"), (20, 18, 108, 98))
    # curls are drawn as spirals on ONE shaded volume; shading each curl on its own turns them into balls
    h = PAL["hair"]["chestnut"]
    for x, y, rad, turn in (
            (63, 31, 7, 1), (79, 36, 6.5, -1), (48, 37, 7, -1), (91, 48, 6.5, 1), (36, 51, 7, 1), (70, 49, 8, 1), (54, 53, 8, -1),
            (82, 59, 7.5, -1), (39, 68, 7.5, -1), (66, 67, 8, -1), (52, 74, 7, 1), (80, 75, 7, 1), (93, 66, 6, -1), (66, 83, 6.2, 1)):
        # either way round, the outer turn leaves 180..290 deg (the lit side) open, and the sheen fills that gap
        a0 = 290 if turn > 0 else 180
        pts = []
        for k in range(17):
            sweep = 450 * k / 16
            a, q = math.radians(a0 + turn * sweep), rad * (1 - 0.6 * max(0, sweep - 190) / 260)
            pts.append((x + q * math.cos(a), y + q * math.sin(a)))
        HL(g, catmull(pts), 2.0, 0.55, color=h["core"], blur=0.5)
        HL(g, arc(x, y, rad, 195, 275), 2.0, 0.6, color=h["sheen"], blur=0.6)


@sym("1f9b3", "white hair swatch: a slate tile with a rounded silver-white bob seen from behind, the nape and shoulders showing below it")
def _(g):
    tile(g, "slate", gloss=False)
    inner_rim(g, 0.5)
    _shoulders(g)
    hair = ("M 64 21 C 86 21 97 36 98 55 C 99 67 99 74 95 81 C 92 87 86 90 80 90 C 76 93 70 94 65 92 "
            "C 59 94 52 93 48 90 C 42 90 36 87 33 81 C 29 74 29 67 30 55 C 31 36 42 21 64 21 Z")
    _hair_mass(g, hair, hair_ramp("silver"), (29, 20, 99, 96))
    _strands(g, "silver",
             [((59, 27), (38, 36), (36, 66), (48, 90)), ((63, 27), (56, 44), (58, 72), (65, 92)),
              ((68, 27), (86, 38), (92, 66), (80, 90))],
             [("M 36 51 C 37 44 39.5 39 43.5 35", 4.2, 1), ("M 50 52 C 49 60 50 68 52 76", 3, 0.75),
              ("M 73 44 C 77 54 78 64 76 74", 2.8, 0.6)],
             PAL["hair"]["silver"]["core"], 0.6, 0.9)


@sym("1f9b2", "bald swatch: a pearl tile with a smooth glossy bald head seen from behind, with ears, neck and shoulders in the sunset-yellow skin ramp")
def _(g):
    tile(g, "pearl", hem=True)
    sk = skin_ramp("yellow")
    _shoulders(g)
    soft(g, ell(65, 89, 15, 5), NAPE_SHADOW, op=0.3, blur=2.2, clip=BODY)
    for x in (34.5, 93.5):
        P(g, ell(x, 59, 7, 9), sk, sh=False, gloss=False, bbox=(x - 7, 50, x + 7, 71))
    # full, rounded base = the back of a skull; a tapered one reads as the chin of a blank face
    head = "M 64 23 C 84 23 94.5 36 94.5 54 C 94.5 68 91 78 84 84 C 79 88 72 89.5 64 89.5 C 56 89.5 49 88 44 84 C 37 78 33.5 68 33.5 54 C 33.5 36 44 23 64 23 Z"
    P(g, head, dict(sk, bounce=sk["falloff"]), sh=False, gloss=False, bbox=(33, 23, 95, 95), crown=0.8)
    HL(g, "M 43.5 49 C 45 41 50 35 58 32", 4.4, 0.75)
