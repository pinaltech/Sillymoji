"""Lane A: fantasy people (person-fantasy subgroup): each has one clear signature cue."""
import math
from lib_lane_A import *
from core import CLOUD


# -------------------------------------------------------------------- shared fantasy pieces
def torso_seam(a, d, ramp, w=1.0, op=0.4):
    return clip_group(a, a.torso_clip(), S(a, d, ramp_of(ramp)["deep"], w, op))


def cut_shirt(a, below):
    """End the shirt just under a trim that covers its lower corners, or its colour fringes the trim's edge (spec 12.10)."""
    a.build()
    clip = a.doc.clip(f"clip-shirt-{a.u}", f'<path d="{a.p(f"M -60 0 L 60 0 {below} Z")}" />')
    a.parts["torso"][0] = clip_group(a, clip, a.parts["torso"][0])


def santa_hat(a):
    """A full stocking cap: the dome fills everything above the fur band, then the top folds over and hangs beside the
    head.  Hair is cut at the band, so none shows between the band and the fold."""
    a.hair_top = -12.5
    a.add("hat", hat_shadow(a, "M -21 -10.6 Q 0 -7.4 21 -10.6 L 21 -20 L -21 -20 Z"))
    body = ("M -20 -12 C -21.4 -26 -12 -36.6 2 -36.4 C 14 -36.2 22.6 -29.6 27 -20.4 C 29.6 -15 31 -9 30.6 -3 L 25 -3 "
            "C 24.6 -7.4 23.4 -11.4 20 -13 L 20 -12 Z")
    a.add("hat", P(a, body, rg(a, "shat", "red", -21, -37, 31, -3)))
    clip = a.doc.clip(f"clip-shat-{a.u}", f'<path d="{a.p(body)}" />')
    deep = ramp_of("red")["deep"]
    fold = "M 6 -31 C 14 -28.4 19.4 -22 22.4 -12"
    a.add("hat", clip_group(a, clip,
                            S(a, fold, deep, 4.2, 0.34, extra=f' transform="translate({f(-1.6 * a.s)} {f(1.6 * a.s)})" filter="{a.doc.blur(1.6)}"')
                            + S(a, "M -20 -16.6 Q 0 -13 20 -16.6", deep, 3.4, 0.4, extra=f' filter="{a.doc.blur(1.3)}"')))
    a.add("hat", fluff(a, "sfur", fluff_row([(-20, -13), (-10.5, -11.9), (0, -11.5), (10.5, -11.9), (20, -13)], 4.2)))
    a.add("hat", fluff(a, "spom", fluff_ball(27.8, 0.6, 5.4)))


def santa_suit(a, ramp="red", belt=True, fur=True):
    end = 47 if belt else 52   # under the buckle, or a white sliver shows below it
    a.add("outfit", torso_overlay(a, f"M -3.4 26 L 3.4 26 L 3.4 {end} L -3.4 {end} Z", rg(a, "stripe", "white", -4, 26, 4, 52)))
    if belt:
        a.add("outfit", torso_overlay(a, "M -36 41.5 L 36 41.5 L 36 46.4 L -36 46.4 Z", rg(a, "sbelt", "slate", -36, 41, 36, 47)))
        a.add("outfit", P(a, "M -4.6 40 L 4.6 40 L 4.6 47.8 L -4.6 47.8 Z", rg(a, "sbuckle", "gold", -5, 40, 5, 48)))
        a.add("outfit", P(a, "M -2.6 42.4 L 2.6 42.4 L 2.6 45.4 L -2.6 45.4 Z", ramp_of("slate")["deep"]))
        for sg in (-1, 1):
            a.add("outfit", P(a, f"M {sg * 16.4} 40.4 L {sg * 20} 40.4 L {sg * 20} 47.4 L {sg * 16.4} 47.4 Z", ramp_of("red")["falloff"]))
    if fur:
        a.add("outfit", fluff(a, "scol", fluff_row([(-13, 18.6), (-8, 22), (0, 23.8), (8, 22), (13, 18.6)], 3.9)))


# deeper than the silver of the fur trim, so hair and fur stay apart
HAIR.setdefault("ash", {"highlight": "#D5CDEE", "mid": "#ADA1D2", "shadow": "#8579B2", "core": "#6A5E96"})


def side_curls(a):
    """Short curls that stand out beside the cheeks, below a cap."""
    for sg in (-1, 1):
        for x, y, r in ((15.5, -8, 6.0), (20.4, -1.4, 6.0), (22.0, 7.0, 6.4), (18.4, 14.6, 6.2), (12.6, 18.4, 5.4), (13.0, 9.0, 7.0)):
            a.add("back", a.circ(sg * x, y, r, a.hair_fill(), head=True))


def flat_collar(a):
    """Round flat collar that lies on the shoulders and leaves the neck bare."""
    for sg in (-1, 1):
        d = f"M 0 25.6 C {sg * 4} 25.6 {sg * 6} 23.6 {sg * 6.6} 20.4 L {sg * 14.6} 20.8 C {sg * 17.6} 26.8 {sg * 12} 33.6 {sg * 5.4} 32.8 C {sg * 1.8} 32.2 0 29 0 25.6 Z"
        a.add("outfit", torso_overlay(a, d, rg(a, f"pcol{sg}", "white", -16, 20, 16, 33)))
        a.add("outfit", torso_overlay(a, d, "none", f' stroke="{ramp_of("white")["deep"]}" stroke-width="{f(0.9 * a.s)}"'))

def wing_pair(a, y=24.0):
    """Feathered wings spreading from behind the shoulders: an arched leading edge with two layers of tapering feathers."""
    ramp = {"highlight": "#FFFFFF", "core": "#E9EDFA", "falloff": "#BFC9EA", "deep": "#8796CA"}
    hem = "#8290C6"
    scale, a.s = a.s, a.s * 0.91   # keeps the outer primaries inside the 4px bleed guard

    def feather(sg, x, fy, ang, ln, w, name):
        t = math.radians(ang)
        ux, uy = sg * math.cos(t), math.sin(t)
        nx, ny = -uy, ux
        tip = (sg * x + ux * ln, fy + uy * ln)
        pts = [(sg * x + nx * w * 0.6, fy + ny * w * 0.6), (sg * x + ux * ln * 0.7 + nx * w, fy + uy * ln * 0.7 + ny * w),
               (sg * x + ux * ln * 0.7 - nx * w, fy + uy * ln * 0.7 - ny * w), (sg * x - nx * w * 0.6, fy - ny * w * 0.6)]
        d = (f"M {f(pts[0][0])} {f(pts[0][1])} L {f(pts[1][0])} {f(pts[1][1])} Q {f(tip[0] + ux * w)} {f(tip[1] + uy * w)} "
             f"{f(pts[2][0])} {f(pts[2][1])} L {f(pts[3][0])} {f(pts[3][1])} Z")
        a.add("back", P(a, d, rg(a, name, ramp, sg * x - ln, fy - ln * 0.4, sg * x + ln, fy + ln)))
        a.add("back", S(a, d, hem, 0.9, 0.85))

    for sg in (-1, 1):
        for i, (x, fy, ang, ln, w) in enumerate(((32, y - 25, -34, 13, 4.4), (30, y - 20, -8, 16, 4.8), (27, y - 15, 17, 17, 5.0),
                                                (23, y - 9, 40, 17, 5.0), (18, y - 4, 60, 17, 4.8), (13, y, 77, 15, 4.6))):
            feather(sg, x, fy, ang, ln, w, f"prim{sg}{i}")
        cov = (f"M {sg * 8} {y - 4} C {sg * 15} {y - 22} {sg * 26} {y - 34} {sg * 37} {y - 35} C {sg * 42} {y - 35} {sg * 41} {y - 29} {sg * 36} {y - 27} "
               f"C {sg * 36} {y - 22} {sg * 32} {y - 20} {sg * 30} {y - 21} C {sg * 31} {y - 15} {sg * 27} {y - 13} {sg * 24} {y - 14} "
               f"C {sg * 25} {y - 8} {sg * 19} {y - 6} {sg * 16} {y - 7} C {sg * 17} {y - 1} {sg * 12} {y + 3} {sg * 8} {y + 2} Z")
        a.add("back", P(a, cov, rg(a, f"cov{sg}", ramp, sg * 8 - 20, y - 36, sg * 8 + 36, y + 4)))
        a.add("back", S(a, cov, hem, 1.0, 0.85))
    a.s = scale


# -------------------------------------------------------------------- specs
def spec_angel():
    def pre(a):
        a.shirt = {"highlight": "#FAF9FF", "core": "#E0E6F7", "falloff": "#B5C1E4", "deep": "#8A99CC"}
        a.collar = "crew"
        a.rb, a.hem_curve = 9.0, 1.2

    def post(a):
        # Subtle inset periwinkle hem on the white baby angel robe for crisp light-mode separation
        # under the neck, so the line does not cross the skin
        a.add("torso", torso_overlay(a, a.torso_d(), "none", f' stroke="#8695C9" stroke-opacity="0.42" stroke-width="{f(2.0 * a.s)}"'))
        wing_pair(a, 29)
        ring = ("M 0 -40.2 C 9.2 -40.2 15.2 -38.4 15.2 -36.0 C 15.2 -33.6 9.2 -31.8 0 -31.8 C -9.2 -31.8 -15.2 -33.6 -15.2 -36.0 C -15.2 -38.4 -9.2 -40.2 0 -40.2 Z "
                "M 0 -37.8 C 5.2 -37.8 10.0 -37.0 10.0 -36.0 C 10.0 -35.0 5.2 -34.2 0 -34.2 C -5.2 -34.2 -10.0 -35.0 -10.0 -36.0 C -10.0 -37.0 -5.2 -37.8 0 -37.8 Z")
        a.add("hat", shadow(a, ring, op=0.2, std=1.2, on="hair"))
        a.add("hat", f'<path d="{a.p(ring)}" fill="{lg(a, "halo", "gold", -15.2, -40.4, 15.2, -31.6)}" fill-rule="evenodd" />')
    return dict(top=41, pre=pre, post=post)


def spec_santa(kind):
    def pre(a):
        a.shirt, a.collar = "red", "crew"
        a.hair = "silver"
        if kind == "mrs":
            a.hair, a.style = "ash", "short"
        if kind == "mx":
            a.hair = "chestnut"
        if kind == "santa":
            a.beard, a.smile, a.smile_dy = False, False, 0.0

    def post(a):
        santa_suit(a, belt=(kind != "mrs"), fur=(kind != "mrs"))
        if kind != "santa":   # the beard covers the placket
            buttons(a, "slate", (36.4,) if kind == "mrs" else (32.0, 37.2), 0.0, 1.5)
        if kind == "mrs":
            side_curls(a)
            flat_collar(a)
            a.add("face", glasses(a))
            a.add("outfit", torso_overlay(a, "M -36 52 L -36 44 C -14 41 14 41 36 44 L 36 52 Z", rg(a, "mskirt", "white", -36, 40, 36, 52)))
            a.add("outfit", torso_seam(a, "M -36 46.2 C -14 43.2 14 43.2 36 46.2", "white", 1.0, 0.9))
            cut_shirt(a, "L 60 45.4 L 36 45.4 C 14 42.4 -14 42.4 -36 45.4 L -60 45.4")
        if kind == "santa":
            santa_beard(a)
        santa_hat(a)
    return dict(top=34, pre=pre, post=post)


def santa_beard(a):
    """One white mass: a full tufted beard flowing over the collar, a moustache on top and an open smile between them."""
    mouth = "M -5.4 11.6 Q 0 13 5.4 11.6 Q 4.6 17.4 0 17.6 Q -4.6 17.4 -5.4 11.6 Z"
    lobes = [(-15.4, 4.5, 3.4), (-14.6, 10, 5.0), (-12, 16, 6.4), (-7, 20.5, 6.6), (0, 24, 7.6), (7, 20.5, 6.6), (12, 16, 6.4),
             (14.6, 10, 5.0), (15.4, 4.5, 3.4), (-9, 26, 5.6), (9, 26, 5.6), (-3.6, 30, 6.0), (3.6, 30, 6.0), (0, 34, 4.4),
             (-9.6, 13.4, 4.4), (9.6, 13.4, 4.4), (0, 21, 5.6),
             (-7.2, 14.4, 3.4), (7.2, 14.4, 3.4)]   # the last pair closes the gaps beside the mouth
    # one shadow per cloth (spec 12.8): the red one lies under the white placket, which gets a cool one of its own
    cast = "M -15 14 C -15 30 -5 40 0 40 C 5 40 15 30 15 14 Z"
    a.parts["outfit"].insert(0, shadow(a, cast, "#5A1030", 0.3, 1.8, 2.0))
    placket = a.doc.clip(f"clip-placket-{a.u}", f'<path d="{a.p("M -3.4 26 L 3.4 26 L 3.4 40 L -3.4 40 Z")}" />')
    a.add("hat", clip_group(a, placket, shadow(a, cast, "#5C678F", 0.4, 1.8, 2.0)))
    a.add("hat", fluff(a, "beard", lobes))
    a.add("hat", f'<path d="{a.p(mouth)}" fill="{PLUM}" />')
    stache = ("M 0 8.4 C 3 5.6 8.6 6.6 10.6 9.4 C 12 11.4 13.6 11.6 15 10.6 C 14 15 9.6 15.4 6.4 13.4 C 4 12 1.6 12 0 12.6 "
              "C -1.6 12 -4 12 -6.4 13.4 C -9.6 15.4 -14 15 -15 10.6 C -13.6 11.6 -12 11.4 -10.6 9.4 C -8.6 6.6 -3 5.6 0 8.4 Z")
    a.add("hat", shadow(a, stache, "#5C678F", 0.55, 0.9, 1.9))
    a.add("hat", P(a, stache, rg(a, "stache", FLUFF, -15, 6, 15, 15)))
    a.add("hat", S(a, stache, "#8E9DCE", 1.0, 0.9))


def mask_eyes(a, ramp, with_holes=True, hem=None):
    a.brows = False
    ex, ey, rx, ry = a.g["eye"]
    # Intact domino mask contour whose lower cheek bridges sweep cleanly below both eye cutouts (y ~ 8.0 vs eye hole bottom ~ 5.1)
    outer = ("M -17.2 -4.8 C -10.5 -8.8 10.5 -8.8 17.2 -4.8 C 18.0 -0.2 17.4 5.2 14.0 7.4 "
             "C 10.6 9.3 6.2 9.0 3.0 6.8 C 1.3 5.5 -1.3 5.5 -3.0 6.8 "
             "C -6.2 9.0 -10.6 9.3 -14.0 7.4 C -17.4 5.2 -18.0 -0.2 -17.2 -4.8 Z")
    holes = ""
    if with_holes:
        for sg in (-1, 1):
            holes += " " + ellipse_path(sg * ex, ey - 0.15, rx + 1.35, ry + 0.85)
    g = rg(a, "mask", ramp, -18, -9, 18, 9.5)
    a.add("hat", f'<path d="{a.h(outer + holes)}" fill="{g}" fill-rule="evenodd" />')
    if hem:
        a.add("hat", f'<path d="{a.h(outer)}" fill="none" stroke="{hem}" stroke-opacity="0.58" stroke-width="{f(1.15 * a.s)}" stroke-linejoin="round" />')


def spec_hero(villain):
    def pre(a):
        a.shirt, a.collar = ("slate" if villain else "blue"), "none"
        a.rb, a.hem_curve = 9.5, 1.4
        if villain:
            a.mouth, a.smile_dy = "smirk", 1.6   # clear of the mask rim

    def post(a):
        cape = "purple" if villain else "red"
        yb = a.yb()
        cape_d = (f"M -37.5 {yb - 8.5} L -33 28 C -24 14 24 14 33 28 L 37.5 {yb - 8.5} "
                  f"Q 38 {yb} 29.5 {yb} Q 0 {yb - 1.0} -29.5 {yb} Q -38 {yb} -37.5 {yb - 8.5} Z")
        a.add("back", P(a, cape_d, rg(a, "cape", cape, -38, 14, 38, yb)))
        cape_clip = a.doc.clip(f"clip-cape-{a.u}", f'<path d="{a.p(cape_d)}" />')
        xm = (a.hw + 37.0) / 2
        a.add("back", clip_group(a, cape_clip, "".join(
            S(a, f"M {sg * 27} 21 C {sg * 32} 27 {sg * xm} 34 {sg * xm} {yb - 3}", ramp_of(cape)["deep"], 1.1, 0.4) for sg in (-1, 1))))
        skin_vneck(a, 7)
        collar_shirt(a, a.shirt, 20.4, edge=ramp_of(a.shirt)["deep"])
        suit = "slate" if villain else "blue"
        for sg in (-1, 1):   # raglan seams from the collar to the belt
            a.add("outfit", torso_seam(a, f"M {sg * 10} 20 C {sg * 13} 27 {sg * 20} 33 {sg * 22} 45", suit, 1.1, 0.55 if villain else 0.4))
        # chest emblem
        a.add("outfit", E(a, 0, 37.6, 7.8, 7.8, rg(a, "emb", "purple" if villain else "gold", -8, 30, 8, 46)))
        a.add("outfit", E(a, 0, 37.6, 6.5, 6.5, "none", f' stroke="{ramp_of("purple" if villain else "gold")["deep"]}" stroke-opacity="0.45" stroke-width="{f(0.8 * a.s)}"'))
        a.add("outfit", star(a, 0, 37.6, 5.0, "#FFFFFF" if villain else "#FF5454"))
        a.add("outfit", torso_overlay(a, "M -36 44.4 L 36 44.4 L 36 54 L -36 54 Z", rg(a, "hbelt", "gold", -36, 44, 36, 49)))
        for sg in (-1, 1):   # belt pouches
            a.add("outfit", torso_overlay(a, f"M {sg * 13} 44.4 L {sg * 20} 44.4 L {sg * 20} 54 L {sg * 13} 54 Z", ramp_of("gold")["falloff"]))
            a.add("outfit", clip_group(a, a.torso_clip(), S(a, f"M {sg * 13} 46 L {sg * 20} 46", ramp_of("gold")["deep"], 0.8, 0.6, cap="butt")))
        villain_mask = {"highlight": "#9A7FD4", "core": "#5A3D8A", "falloff": "#3B2466", "deep": "#251447"}
        mask_eyes(a, villain_mask if villain else "red", hem="#C9B8F0" if villain else None)
        cut_shirt(a, "L 60 45.8 L -60 45.8")
    return dict(top=27.5, pre=pre, post=post)


def spec_mage(beard):
    def pre(a):
        a.shirt, a.collar = "purple", "none"
        a.rb, a.hem_curve = 11.0, 2.0
        if beard:
            a.hair = "silver"
            a.beard = True

    def post(a):
        skin_vneck(a, 8)
        a.add("outfit", torso_overlay(a, "M -10 20 L -2.4 20.4 L -2 54 L -7 54 Z M 10 20 L 2.4 20.4 L 2 54 L 7 54 Z", rg(a, "trim", "gold", -10, 20, 10, 54)))
        for y in (31.0, 37.0):   # embroidered lozenges down both robe borders
            for sg in (-1, 1):
                x = sg * (6.2 - (y - 20) * 0.05)
                a.add("outfit", P(a, f"M {x} {y - 1.9} L {x + 1.4} {y} L {x} {y + 1.9} L {x - 1.4} {y} Z", ramp_of("purple")["falloff"]))
        band = torso_overlay(a, "M -36 42 L 36 42 L 36 45.4 L -36 45.4 Z", rg(a, "trim2", "gold", -36, 42, 36, 46))
        a.add("outfit", band)
        wand_arm(a, 21.0, 39.2, band)
        a.add("front", bar(a, 17.4, 45.4, 30, 24, 2.6, rg(a, "wand", "brown", 14, 22, 32, 49)))
        wand_fist(a, 21.0, 39.2, -1.6)
        a.add("front", star(a, 31, 20.4, 5.4, "#FFF587"))
        a.add("front", sparkle(a, 24, 14, 2.2, "#FFFFFF", 0.9))
        hat_pointed(a, "purple", 27)
        a.add("hat", S(a, "M -27.6 -10.4 C -25 -8.4 -11 -7 0 -7 C 11 -7 25 -8.4 27.6 -10.4", ramp_of("purple")["deep"], 0.9, 0.45))
    return dict(top=44, pre=pre, post=post)


def spec_fairy():
    def pre(a):
        a.shirt, a.collar = "pink", "crew"
        a.rb, a.hem_curve = 10.5, 1.8

    def post(a):
        wl = a.doc.linear(f"fw-{a.u}", a.X(-50), a.Y(-6), a.X(50), a.Y(40), [(0, "#86ECFF", 0.92), (50, "#C094FF", 0.88), (100, "#FF94CC", 0.86)])
        wings = []
        lower = a.hw - 12.0   # stays behind the shoulder of the narrower bodies
        for sg in (-1, 1):
            d_up = ellipse_path(sg * 22.5, 12, 9.2, 23, sg * 28)
            d_lo = ellipse_path(sg * min(21, lower), 34, 7, 13, -sg * 38)
            c_up = a.doc.clip(f"clip-fwu{sg}-{a.u}", f'<path d="{a.p(d_up)}" />')
            c_lo = a.doc.clip(f"clip-fwl{sg}-{a.u}", f'<path d="{a.p(d_lo)}" />')
            wings.append(P(a, d_up, wl))
            wings.append(clip_group(a, c_up, P(a, d_up, "none", f' stroke="#8370C7" stroke-opacity="0.45" stroke-width="{f(2.0 * a.s)}"')))
            # veins fan out from the wing root; x across the wing, y along it
            for v in ("M 0 23 L 0 -16", "M 0 8 C 1 1 3 -4 5.4 -8", "M 0 8 C -1 1 -3 -4 -5.4 -8", "M 0 18 C 2 12 4.4 8 6.4 5", "M 0 18 C -2 12 -4.4 8 -6.4 5"):
                wings.append(clip_group(a, c_up, S(a, rot_path(v, sg * 28, 0, 0, sg * 22.5, 12), "#8370C7", 0.9, 0.5)))
            wings.append(P(a, d_lo, wl, ' fill-opacity="0.94"'))
            wings.append(clip_group(a, c_lo, P(a, d_lo, "none", f' stroke="#8370C7" stroke-opacity="0.42" stroke-width="{f(1.8 * a.s)}"')))
        # the pink that shows through is mixed in, and the shirt ends under the hem: a see-through hem let it out at the edge
        sheer = {k: mix(c, ramp_of("pink")[k], 0.18) for k, c in ramp_of("white").items()}
        band = torso_overlay(a, "M -36 54 L -36 43 C -14 40 14 40 36 43 L 36 54 Z", rg(a, "frill", sheer, -36, 40, 36, 54))
        a.add("outfit", sparkle(a, -15, 36, 2.8, "#FFFFFF", 0.9))
        wand_arm(a, 22.2, 39.6, band)
        above = "L 60 44.4 L 36 44.4 C 14 41.4 -14 41.4 -36 44.4 L -60 44.4"
        clip = a.doc.clip(f"clip-sleeve-{a.u}", f'<path d="{a.p(f"M -60 0 L 60 0 {above} Z")}" />')
        a.parts["front"][-1] = clip_group(a, clip, a.parts["front"][-1])
        a.add("front", band)
        a.add("front", bar(a, 19.4, 44.6, 28, 30, 2.0, rg(a, "fwand", "gold", 14, 28, 30, 48)))
        wand_fist(a, 22.2, 39.6, -1.6)
        a.add("front", star(a, 29.6, 25.6, 5.4, "#FFF587"))
        a.add("front", sparkle(a, 36, 33, 2.0, "#FFFFFF", 0.9))
        # hair flower: only on the woman / neutral fairy, so the man fairy differs by more than hair length
        if a.gender != "man":
            a.add("hat", E(a, 10.6, -19.4, 3.8, 3.8, rg(a, "fflw", "pink", 7, -23, 14, -16)))
            for i in range(5):   # gaps between the petals
                t = math.radians(-90 + 72 * i)
                a.add("hat", S(a, f"M {f(10.6 + 1.4 * math.cos(t))} {f(-19.4 + 1.4 * math.sin(t))} L {f(10.6 + 3.5 * math.cos(t))} {f(-19.4 + 3.5 * math.sin(t))}",
                               ramp_of("pink")["deep"], 0.6, 0.6))
            a.add("hat", E(a, 10.6, -19.4, 1.4, 1.4, "#FFFAD1"))
        a.build()
        a.parts["back"][:0] = wings   # behind the long hair, which showed through them
        cut_shirt(a, above)
    return dict(top=28, pre=pre, post=post)


def spec_vampire():
    def pre(a):
        a.shirt, a.collar = "slate", "none"
        a.mouth = "fangs"
        a.hair = "dark"
        a.rb, a.hem_curve = 9.5, 1.4

    def post(a):
        yb = a.yb()
        for sg in (-1, 1):
            vc_d = (f"M {sg * 4} 24 L {sg * 25} 0 L {sg * 35.5} 28 L {sg * 37.5} {yb - 8.5} "
                    f"Q {sg * 38} {yb} {sg * 29.5} {yb} L {sg * 6} {yb - 1.0} Z")
            a.add("back", P(a, vc_d, rg(a, f"vcape{sg}", "slate", -38, -8, 38, yb)))
            lining = f"M {sg * 8} 24 L {sg * 24} 3 L {sg * 31.4} 28 L {sg * 14} 36 Z"
            a.add("back", P(a, lining, rg(a, f"vlin{sg}", "red", -32, -2, 32, 36)))
            lc = a.doc.clip(f"clip-vlin{sg}-{a.u}", f'<path d="{a.p(lining)}" />')
            a.add("back", clip_group(a, lc, "".join(S(a, f"M {sg * 13} 32 L {sg * x} {y}", ramp_of("red")["deep"], 1.0, 0.4) for x, y in ((24.4, 7.5), (28, 18)))))
        skin_vneck(a, 8)
        collar_shirt(a, "white", 21)
        a.add("outfit", torso_overlay(a, f"M -36 {yb + 2} L -36 30 L -10 22 L -3 28 L -3 {yb + 2} Z M 36 {yb + 2} L 36 30 L 10 22 L 3 28 L 3 {yb + 2} Z", rg(a, "vcoat", "slate", -36, 22, 36, yb)))
        lapel = {"highlight": "#82759E", "core": "#66567F", "falloff": "#4A3B61", "deep": "#2E1E3D"}
        for sg in (-1, 1):
            a.add("outfit", torso_overlay(a, f"M {sg * 10} 22 L {sg * 17} 24.6 L {sg * 15} 29 L {sg * 17.4} 30.6 L {sg * 3} 43 L {sg * 3} 28 Z", rg(a, f"vlap{sg}", lapel, -18, 22, 18, 43)))
        a.add("outfit", E(a, 0, 26, 3.0, 3.0, rg(a, "vbrooch", "red", -3, 23, 3, 29)))
        a.add("face", brows(a, 1.6, PLUM, 2.0, -7.2))
    return dict(top=29, pre=pre, post=post)


def spec_elf(gender):
    def pre(a):
        a.shirt, a.collar = "green", "none"
        a.hair = "blonde"
        a.hide_ears = True
        a.style = "long" if gender == "woman" else ("short" if gender == "man" else "bob")

    def post(a):
        ear = a._ear_fill()
        face = a.h("M -17 0 A 17 21 0 1 0 17 0 A 17 21 0 1 0 -17 0 Z")
        behind = a.doc.mask(f"behind-face-{a.u}", f'<path d="M 0 0 L 128 0 L 128 128 L 0 128 Z {face}" fill="#FFFFFF" fill-rule="evenodd" />')
        for sg in (-1, 1):
            # over the side hair but masked by the face oval, so the head contour covers the root
            d = a.h(f"M {sg * 11} -1 C {sg * 15} -6 {sg * 21} -8 {sg * 24} -9.6 C {sg * 25.8} -10.4 {sg * 26.4} -9.2 {sg * 25.8} -7.2 "
                    f"C {sg * 24.6} 1.6 {sg * 20} 10 {sg * 11} 9.6 Z")
            a.add("hair", f'<path d="{d}" fill="{ear}" mask="{behind}" />')
            fold = a.h(f"M {sg * 18.2} 4.2 Q {sg * 22} 0.8 {sg * 23} -4.6")
            a.add("hair", f'<path d="{fold}" fill="none" stroke="{SKIN[a.skin]["edge"]}" stroke-width="{f(1.5 * a.s)}" stroke-linecap="round" stroke-opacity="0.45" />')
        skin_vneck(a, 8)
        collar_shirt(a, "gold", 21)
        a.add("outfit", torso_overlay(a, "M -36 52 L -36 40 C -14 44 14 44 36 40 L 36 52 Z", rg(a, "etrim", "gold", -36, 40, 36, 52)))
        buttons(a, "gold", (30, 36), 0.0, 1.5)
        a.add("outfit", torso_seam(a, "M 3 28 L 3 43", "green", 1.0, 0.4))
        a.add("outfit", torso_seam(a, "M -36 42.4 C -14 46.4 14 46.4 36 42.4", "gold", 1.0, 0.5))
        # leaf circlet: one leaf each side of the gem, lying on a vine that follows the hairline
        a.add("hat", S(a, "M -13.2 -14.4 Q 0 -18.6 13.2 -14.4", ramp_of("green")["falloff"], 1.2))
        for sg in (-1, 1):
            place = lambda d: map_path(rot_path(d, 15), lambda x, y: (sg * (x + 2), y - 17.0))
            a.add("hat", P(a, place("M 0 0 C 2.4 -3 6.4 -3.4 9 -1.6 C 6.6 1.8 2.6 2.6 0 0 Z"), rg(a, f"leaf{sg}", "green", min(sg * 2, sg * 11), -20, max(sg * 2, sg * 11), -14)))
            a.add("hat", S(a, place("M 0.6 -0.2 Q 4 -1 7 -1.4"), ramp_of("green")["deep"], 0.6, 0.6))
        a.add("hat", E(a, 0, -16.4, 2.4, 2.4, rg(a, "egem", "teal", -2.4, -19, 2.4, -14)))
        cut_shirt(a, "L 60 41.4 L 36 41.4 C 14 45.4 -14 45.4 -36 41.4 L -60 41.4")
    return dict(top=29, pre=pre, post=post)


def genie_body(a, y0):
    """Bare blue torso from the shoulders to a narrow waist, in actor-local coordinates; y0 = top of the shoulders."""
    return (f"M 0 {y0} C 12 {y0} 27 {y0 + 3} 27.6 {y0 + 13} C 28 {y0 + 20} 17 {y0 + 23} 14.4 {y0 + 33} L -14.4 {y0 + 33} "
            f"C -17 {y0 + 23} -28 {y0 + 20} -27.6 {y0 + 13} C -27 {y0 + 3} -12 {y0} 0 {y0} Z")


def genie_smoke(a, y):
    """The body below the sash is smoke: it widens a little, swings to one side and curls to a point."""
    g = a.doc.linear(f"smoke-{a.u}", a.X(-20), a.Y(y), a.X(16), a.Y(y + 34), [(0, "#C79BFF"), (50, "#9E5CFF"), (100, "#6A32D9")])
    d = (f"M -14.6 {y} L 14.6 {y} C 23 {y + 7} 21 {y + 17} 10 {y + 20.4} C 1 {y + 23} -3 {y + 27} 3 {y + 29} C 9 {y + 31} 16 {y + 27.4} 23 {y + 28.6} "
         f"C 26 {y + 29.2} 26 {y + 31.8} 23.4 {y + 33} C 12 {y + 38.4} -11 {y + 38.4} -15 {y + 29.4} C -18.4 {y + 21} -3 {y + 17.6} -8 {y + 13.4} C -14 {y + 11} -20 {y + 7} -14.6 {y} Z")
    a.add("front", P(a, d, g))
    clip = a.doc.clip(f"clip-smoke-{a.u}", f'<path d="{a.p(d)}" />')
    flows = (f"M 6 {y - 2} C 14 {y + 6} 12 {y + 13} 3 {y + 16.4} C -6 {y + 19.6} -11 {y + 25} -6 {y + 30} C -1 {y + 34} 10 {y + 32.6} 20 {y + 30.8}",)
    a.add("front", clip_group(a, clip, "".join(S(a, q, "#401C8C", 1.5, 0.35) for q in flows)))


def spec_genie(gender):
    def pre(a):
        a.shirt, a.collar = "purple", "none"
        a.skin = "genie"
        a.hide_hair = True
        a.style = "none"
        a.hair = "dark"
        if gender == "man":
            a.beard = False

    def post(a):
        k = SKIN["genie"]
        y0, wy = 19.6, 47.0   # top of the shoulders, top of the sash
        body = genie_body(a, y0)
        on = a.doc.clip(f"clip-gbody-{a.u}", f'<path d="{a.p(body)}" />')
        skin = a.doc.radial(f"gchest-{a.u}", a.X(-4), a.Y(28), 46 * a.s, skin_stops("genie"), fx=a.X(-14), fy=a.Y(18))
        a.add("neck", a.neck())
        a.add("torso", P(a, body, skin))
        vest = rg(a, "gvest", "red", -30, 18, 30, 54)
        gold = ramp_of("gold")
        for sg in (-1, 1):   # open waistcoat with a gold edge
            a.add("outfit", clip_group(a, on, P(a, f"M {sg * 5} {y0 - 2} L {sg * 19.4} {y0 - 2} C {sg * 16.6} 27 {sg * 17.6} 36 {sg * 22} 42 L {sg * 22} 60 L {sg * 10.6} 60 Z", vest)
                                       + S(a, f"M {sg * 5} {y0 - 2} L {sg * 10.6} 60", gold["core"], 1.9, cap="butt")))
        genie_smoke(a, wy + 3.6)
        sash = f"M -15.4 {wy} C -6 {wy + 1.6} 6 {wy + 1.6} 15.4 {wy} C 17.6 {wy + 1.6} 17.6 {wy + 5} 15.8 {wy + 6.6} C 6 {wy + 8.4} -6 {wy + 8.4} -15.8 {wy + 6.6} C -17.6 {wy + 5} -17.6 {wy + 1.6} -15.4 {wy} Z"
        a.add("front", P(a, sash, rg(a, "gsash", "gold", -17, wy, 17, wy + 8, shine=False)))
        a.add("front", clip_group(a, a.doc.clip(f"clip-gsash-{a.u}", f'<path d="{a.p(sash)}" />'), S(a, f"M -20 {wy + 2.8} C -6 {wy + 5} 6 {wy + 5} 20 {wy + 2.8}", gold["deep"], 0.9, 0.55)))
        # folded arms: each forearm crosses the chest, the near one over the far one, a gold cuff at every wrist
        for sg in (1, -1):
            arm = f"M {sg * 22.6} 29.6 C {sg * 28.6} 36 {sg * 27.4} 43.8 {sg * 20} 43 L {-sg * 9.4} {36.4 if sg > 0 else 37.6}"
            deep = S(a, arm, mix(k["edge"], "#2E1E3D", 0.3), 9.4, 0.5, extra=f' transform="translate({f(0.6 * a.s)} {f(1.7 * a.s)})" filter="{a.doc.blur(1.3)}"')
            under = a.doc.clip(f"clip-garm{sg}-{a.u}", f'<path d="{a.p(body)}" />')
            a.add("front", clip_group(a, under, deep))
            a.add("front", S(a, arm, skin, 9.0))
            a.add("front", E(a, -sg * 11.2, 36.2 if sg > 0 else 37.4, 5.4, 4.7, skin))
            x0, y_ = -sg * 3.6, (37.8 if sg > 0 else 39.0)
            a.add("front", S(a, f"M {x0} {y_ - 4.7} L {x0 + sg * 1.0} {y_ + 4.7}", gold["falloff"], 4.6, cap="butt"))
            a.add("front", S(a, f"M {x0 - sg * 0.5} {y_ - 4.7} L {x0 + sg * 0.5} {y_ + 4.7}", gold["core"], 2.6, cap="butt"))
        wrapped_turban(a, "purple")
        a.add("hat", P(a, "M -1.6 -14 C -1 -25 3 -35 8.6 -40.5 C 9 -33 6.6 -23 2.6 -13 Z", rg(a, "gfeather", "pink", -2, -41, 10, -13)))
        a.add("hat", S(a, "M 0.6 -15 C 1.8 -23 4.4 -31 7 -35.6", ramp_of("pink")["deep"], 0.8, 0.5))
        a.add("hat", E(a, 0, -12.6, 3.4, 3.6, rg(a, "gjew", "gold", -3.4, -16, 3.4, -9)))
        mh = a.hair_fill()
        if gender == "man":
            a.add("hair", f'<path d="{a.h("M -8.4 7.0 C -5 5.2 -1.6 5.6 0 7 C 1.6 5.6 5 5.2 8.4 7 C 5 8.8 1.8 8.2 0 7.6 C -1.8 8.2 -5 8.8 -8.4 7 Z")}" fill="{mh}" />')
        if gender == "woman":
            a.add("back", P(a, "M 10 -20 C 34 -26 42 -4 36 16 C 33 26 24 30 20 24 C 28 16 28 0 10 -8 Z", rg(a, "gpony", "slate", 8, -26, 40, 30)))
        a.build()
        a.parts["torso"].pop(0)   # the bare torso replaces the shirt
    return dict(top=40, pre=pre, post=post, solo=dict(y_top=7.0, bottom=120.0, body_local=66.0, max_s=1.4, hw=30.0))


def ragged_torso(a):
    """Tattered shirt silhouette: same shoulders as Actor.torso_d, jagged hem."""
    y0, hw = a.g["ry"], a.hw
    yb = a.yb()
    drop = max(4.0, min(a.g["drop"], 0.85 * (yb - 7.0 - y0)))
    pts = []
    n = 9
    for i in range(n + 1):
        x = hw - (2 * hw) * i / n
        pts.append((x, yb + (1.2 if i % 2 == 0 else -4.6) + (0.9 if i % 3 == 0 else 0.0)))
    zig = " ".join(f"L {f(x)} {f(y)}" for x, y in pts)
    return (f"M {-hw} {yb - 4} L {-hw} {y0 + drop} C {-hw} {y0 + drop * 0.70} {-hw * 0.6} {y0} 0 {y0} "
            f"C {hw * 0.6} {y0} {hw} {y0 + drop * 0.70} {hw} {y0 + drop} L {hw} {yb - 4} {zig} Z")


def spec_zombie(gender):
    def pre(a):
        a.skin = "zombie"
        a.shirt, a.collar = "slate", "crew"
        a.style = "long" if gender == "woman" else ("short" if gender == "man" else "bob")
        a.hair = "dark"
        a.mouth = "flat"
        a.glossy, a.brows = False, False

    def post(a):
        a.torso_d = lambda *args, **kw: ragged_torso(a)
        ex, ey, rx, ry = a.g["eye"]
        for sg in (-1, 1):
            a.add("face", a.ell(sg * ex, ey + 4.6, 3.6, 2.0, PLUM, ' fill-opacity="0.22"', head=True))
        a.add("face", a.ell(ex, ey, 3.3, 4.0, a.doc.linear("eye-simple", 0.5, 0, 0.5, 1, [(0, INK["eyeSimpleTop"]), (100, INK["eyeSimpleBottom"])], user=False), head=True))
        a.add("face", S(a, "M -3.2 -22.6 L 3.4 -17.4 M 3.4 -22.4 L -3.2 -17.4", PLUM, 1.1))
        a.add("face", S(a, "M 6.4 12.6 L 6.4 15.4 M 9.2 12 L 9.2 15", PLUM, 0.9))
        a.add("face", S(a, "M -9.4 10.4 C -4 13.2 4 13.2 9.4 10.4", PLUM, 1.4))
        a.add("face", S(a, "M -3.6 12.6 L -3.6 14.8 M 0 13.2 L 0 15.4 M 3.4 12.6 L 3.4 14.8", "#FFF2EE", 1.2, 0.9))
        zk = SKIN["zombie"]
        zr = dict(highlight=zk["highlight"], core=zk["core"], falloff=zk["falloff"], deep=zk["edge"])
        shirt_deep = ramp_of("slate")["deep"]
        # torn-open patches showing green skin, each with a dark ragged rim and stitches
        patches = ["M -34 29 L -25 26 L -21 32 L -26 35 L -22 41 L -30 38 L -35 44 Z",
                   "M 5 31 L 15 28 L 13.4 34 L 19 38 L 11 40 L 9 47 L 3 40 L 6 35 Z"]
        for k_, d in enumerate(patches):
            a.add("outfit", torso_overlay(a, d, shirt_deep, f' stroke="{shirt_deep}" stroke-width="{f(2.6 * a.s)}" stroke-linejoin="round" fill-opacity="0.95"'))
            a.add("outfit", torso_overlay(a, d, rg(a, f"zp{k_}", zr, -36, 26, 20, 47)))
        # the left tear runs on from the tip of the patch and is stitched shut there
        a.add("outfit", S(a, "M -20 32.4 L -11.6 36.6", shirt_deep, 1.4))
        a.add("outfit", S(a, "M -16 31.8 L -18 36 M -12.6 33.4 L -14.6 37.8", "#82759E", 0.9))
        a.add("outfit", S(a, "M 11 38 L 8.4 41.4 M 14 37 L 11.6 40.6", PLUM, 0.9))
    return dict(top=27.5, pre=pre, post=post)


def tail_merperson(a, ramp="teal"):
    pass


def register(REG, bust):
    def mk(specfn, gender="person", **extra):
        def fn(doc, T):
            defs = {"man": dict(hair="dark", style="short"), "woman": dict(hair="chestnut", style="long"), "person": dict(hair="dark", style="bob")}[gender]
            defs.update(extra)
            return [bust(doc, T[0], gender=gender, outfit=specfn(), **defs)]
        return fn

    REG["1f47c"] = lambda doc, T: [bust(doc, T[0], kind="baby", gender="person", outfit=spec_angel())]
    REG["1f385"] = mk(lambda: spec_santa("santa"), "man", beard=True, hair="silver")
    REG["1f936"] = mk(lambda: spec_santa("mrs"), "woman", style="short", hair="ash")
    REG["1f9d1-200d-1f384"] = mk(lambda: spec_santa("mx"), "person")
    for base, v in (("1f9b8", False), ("1f9b9", True)):
        REG[base] = mk(lambda v=v: spec_hero(v), "person")
        REG[base + "-200d-2642"] = mk(lambda v=v: spec_hero(v), "man")
        REG[base + "-200d-2640"] = mk(lambda v=v: spec_hero(v), "woman")
    REG["1f9d9"] = mk(lambda: spec_mage(False), "person")
    REG["1f9d9-200d-2642"] = mk(lambda: spec_mage(True), "man", beard=True, hair="silver")
    REG["1f9d9-200d-2640"] = mk(lambda: spec_mage(False), "woman")
    REG["1f9da"] = mk(spec_fairy, "person", style="bun")
    REG["1f9da-200d-2642"] = mk(spec_fairy, "man")
    REG["1f9da-200d-2640"] = mk(spec_fairy, "woman")
    REG["1f9db"] = mk(spec_vampire, "person")
    REG["1f9db-200d-2642"] = mk(spec_vampire, "man")
    REG["1f9db-200d-2640"] = mk(spec_vampire, "woman")
    for g, suffix in (("person", ""), ("man", "-200d-2642"), ("woman", "-200d-2640")):
        REG["1f9dd" + suffix] = mk(lambda g=g: spec_elf(g), g)
        REG["1f9de" + suffix] = mk(lambda g=g: spec_genie(g), g)
        REG["1f9df" + suffix] = mk(lambda g=g: spec_zombie(g), g)
