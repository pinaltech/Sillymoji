"""Components (9): five Fitzpatrick skin-tone swatches and four hair-style swatches on the 98x98 tile."""
import json, os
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
            tile(g, r_)
            P(g, rr(27, 27, 74, 74, 16), r_, sh=False, bbox=(27, 27, 101, 101), crown=0.6)
            if k in ("1f3fe", "1f3ff"):
                inner_rim(g, 0.5 if k == "1f3ff" else 0.38)
            HL(g, "M 36 38 H 62", 4, 0.55)
        return fn
    sym(_stem, f"satin rounded-square swatch of the Fitzpatrick {_nm} skin tone, with a lit upper-left highlight, a richer lower rim and a small inset tile")(_mk(_key))


def _flowing_tuft(g, ramp, back_ramp, sheen_color, sheen_op, shadow_color):
    """Cohesive, sculptural Shader 9 S-flowing hair lock/tuft centered nicely inside y=23..105."""
    # Unified lush under-silhouette (guarantees zero internal sliver gaps and rich shadowed edge volume)
    lock_back = ("M 46 24 C 72 22 92 38 92 60 C 92 77 95 88 101 96 C 85 101 70 97 59 87 "
                 "C 47 93 34 86 28 70 C 23 51 29 28 46 24 Z")
    # Sweeping lower-left-to-center wave strand
    lock_left = ("M 45 25 C 29 34 25 56 34 77 C 41 92 57 103 77 104 C 66 95 62 82 65 67 "
                 "C 68 52 63 36 52 26 Z")
    # Hero central S-flowing sculptural lock sweeping smoothly to a curled lower-right tip
    lock_hero = ("M 49 24 C 67 25 82 40 82 59 C 82 74 86 85 98 95 C 79 97 65 87 61 71 "
                 "C 57 56 59 41 46 29 C 45 26 46 24 49 24 Z")
    # Sunlit upper-left overlapping crown lock
    lock_top = ("M 46 25 C 35 33 32 49 38 65 C 42 75 49 81 58 84 C 52 74 51 62 55 49 "
                "C 58 38 58 30 51 25 Z")

    # Soft grounding contact shadow onto the tile
    sh_union = Shape().fill(lock_back).fill(lock_left).fill(lock_hero)
    soft(g, sh_union, shadow_color, op=0.18, blur=2.0, clip=TILE_D)

    P(g, lock_back, back_ramp, sh=True, bbox=(25, 22, 102, 101), crown=0.35, clip=TILE_D)
    P(g, lock_left, ramp, sh=True, bbox=(26, 24, 78, 105), crown=0.58, clip=TILE_D)
    P(g, lock_hero, ramp, sh=True, bbox=(45, 23, 99, 98), crown=0.72, clip=TILE_D)
    P(g, lock_top, ramp, sh=True, bbox=(33, 24, 59, 85), crown=0.76, clip=TILE_D)

    # Silky Shader 9 curved sheen ribbons catching 315-deg upper-left key light
    HL(g, "M 53 30 C 66 36 74 49 72 64", 3.2, sheen_op, color=sheen_color, blur=0.95)
    HL(g, "M 43 32 C 37 42 38 55 44 67", 2.6, sheen_op * 0.85, color=sheen_color, blur=0.9)
    HL(g, "M 69 78 C 74 85 81 90 88 92", 2.2, sheen_op * 0.58, color=sheen_color, blur=0.95)


@sym("1f9b0", "red hair swatch: a pearl tile with a zoomed sculptural flowing copper-red hair lock made of overlapping tapered strands and soft sheen ribbons")
def _(g):
    tile(g, "pearl", hem=True)
    r_ = hair_ramp("red")
    r_back = dict(highlight="#E88D4E", core="#C44524", falloff="#94262E", deep="#691628", bounce="#E69B78")
    _flowing_tuft(g, r_, r_back, "#FFD4A3", 0.56, "#94262E")


@sym("1f9b1", "curly hair swatch: a pearl tile with a lush zoomed cluster of overlapping plump chestnut curl puffs and ringlets with soft warm sheen highlights")
def _(g):
    tile(g, "pearl", hem=True)
    r_ = hair_ramp("chestnut")
    r_back = dict(highlight="#B5754B", core="#7D4130", falloff="#522426", deep="#3B1620", bounce="#C98A64")
    # Cohesive back-layer scalloped curl silhouette (solid filled union, zero donut holes)
    back_puffs = [(44, 41, 15.5), (66, 35, 16.5), (86, 46, 15.0), (35, 62, 14.5),
                  (91, 68, 14.5), (41, 84, 14.0), (63, 92, 14.5), (82, 85, 14.0), (63, 63, 24)]
    cloud_sh = Shape()
    for x, y, rad in back_puffs:
        cloud_sh.disc(x, y, rad)
    soft(g, cloud_sh, "#522426", op=0.18, blur=2.0, clip=TILE_D)
    P(g, cloud_sh, r_back, sh=True, bbox=(21, 19, 106, 106), crown=0.32, clip=TILE_D)

    # Organic varied-size overlapping filled curl puffs/ringlets (drawn bottom-right -> top-left)
    front_puffs = [
        (82, 79, 12.8, 0.52),
        (61, 87, 13.4, 0.55),
        (43, 80, 12.6, 0.58),
        (84, 55, 13.2, 0.60),
        (38, 59, 13.0, 0.64),
        (69, 41, 14.2, 0.68),
        (72, 66, 14.4, 0.66),
        (53, 66, 14.8, 0.72),
        (48, 43, 14.2, 0.76),
    ]
    for x, y, rad, cr in front_puffs:
        # matte crown (a strong bloom turns each puff into a glossy ball / grape)
        P(g, circ(x, y, rad), r_, sh=True, bbox=(x - rad, y - rad, x + rad, y + rad), crown=cr * 0.55, clip=TILE_D)
        # two nested grooves = a ringlet coil, open at the lit upper-left (v1.3.11): curls, not grapes
        HL(g, arc(x + rad * 0.1, y + rad * 0.1, rad * 0.55, -40, 230), 2.8, 0.6, color=r_back["falloff"], blur=0.8)
        HL(g, arc(x + rad * 0.05, y + rad * 0.05, rad * 0.26, 60, 300), 2.0, 0.5, color=r_back["falloff"], blur=0.7)

    # Soft curved Shader 9 sheen ribbons along upper-left curl crests (zero U-smile artifacts)
    for x, y, rad, a0, a1, op in ((48, 43, 8.8, 196, 268, 0.58), (69, 41, 8.8, 200, 268, 0.52),
                                  (53, 66, 9.4, 192, 262, 0.54), (72, 66, 8.8, 198, 264, 0.46),
                                  (38, 59, 7.8, 190, 255, 0.42), (61, 87, 8.2, 195, 258, 0.40),
                                  (84, 55, 8.0, 200, 262, 0.40)):
        HL(g, arc(x, y, rad, a0, a1), 2.5, op, color="#E8AA7C", blur=0.9)


@sym("1f9b3", "white hair swatch: a slate tile with a zoomed sculptural flowing silver-white hair lock made of overlapping tapered strands and soft periwinkle shading")
def _(g):
    tile(g, "slate")
    inner_rim(g, 0.5)
    r_ = hair_ramp("silver")
    r_back = dict(highlight="#EEF0FA", core="#CFD6EE", falloff="#9BA6CC", deep="#727DA6", bounce="#FFFFFF")
    _flowing_tuft(g, r_, r_back, "#FFFFFF", 0.72, "#1E1129")


@sym("1f9b2", "bald swatch: a pearl tile with a smooth glossy bare head dome in the sunset-yellow skin ramp and a bright upper-left highlight")
def _(g):
    tile(g, "pearl", hem=True)
    # a whole bald head (crown, temples and ears, cut off at the tile's lower edge) rather than a bare half-dome, which
    # read as a rising sun (v1.3.7)
    sk = skin_ramp("yellow")
    for x in (29, 99):
        P(g, ell(x, 80, 7, 10), sk, sh=False, bbox=(x - 7, 70, x + 7, 90))
    # the head runs off the tile's bottom edge and is cropped by it (no flat cut floating above the edge)
    head = "M 31 118 C 27 100 27 78 30 62 C 34 42 48 30 64 30 C 80 30 94 42 98 62 C 101 78 101 100 97 118 Z"
    P(g, head, sk, bbox=(28, 30, 100, 118), sh=True, gloss=True, crown=0.8, clip=TILE_D)
    HL(g, "M 40 56 C 44 44 52 38 60 36", 4.4, 0.7)
