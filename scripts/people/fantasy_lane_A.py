"""Lane A: fantasy people (person-fantasy subgroup): each has one clear signature cue."""
import math
from lib_lane_A import *
from core import CLOUD


# -------------------------------------------------------------------- shared fantasy pieces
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
    a.add("hat", sheen_line(a, "M -13.6 -25.4 C -10 -31 -4 -33.4 2 -33.2", "#FFD4A3", 2.2, 0.55))
    a.add("hat", fluff(a, "sfur", fluff_row([(-20, -13), (-10.5, -11.9), (0, -11.5), (10.5, -11.9), (20, -13)], 4.2)))
    a.add("hat", fluff(a, "spom", fluff_ball(27.8, 0.6, 5.4)))


def santa_suit(a, ramp="red", belt=True, collar_w=13.0):
    a.add("outfit", torso_overlay(a, "M -3.4 26 L 3.4 26 L 3.4 52 L -3.4 52 Z", rg(a, "stripe", "white", -4, 26, 4, 52)))
    if belt:
        a.add("outfit", torso_overlay(a, "M -36 41.5 L 36 41.5 L 36 46.4 L -36 46.4 Z", rg(a, "sbelt", "slate", -36, 41, 36, 47)))
        a.add("outfit", P(a, "M -4.6 40 L 4.6 40 L 4.6 47.8 L -4.6 47.8 Z", rg(a, "sbuckle", "gold", -5, 40, 5, 48)))
        a.add("outfit", P(a, "M -2.6 42.4 L 2.6 42.4 L 2.6 45.4 L -2.6 45.4 Z", ramp_of("slate")["deep"]))
    a.add("outfit", fluff(a, "scol", fluff_row([(-13, 18.6), (-8, 22), (0, 23.8), (8, 22), (13, 18.6)], 3.9)))


def wing_pair(a, ramp="white", y=24.0, span=50.0, h=34.0, alpha=1.0):
    wing_ramp = {"highlight": "#FAF9FF", "core": "#DCE2F6", "falloff": "#B0BCE2", "deep": "#8796CA"} if ramp == "white" else ramp
    for sg in (-1, 1):
        d = (f"M {sg * 10} {y + 12} C {sg * 28} {y + 14} {sg * (span - 6)} {y + 6} {sg * span} {y - 14} C {sg * (span + 1)} {y - 20} {sg * (span - 5)} {y - 22} {sg * (span - 8)} {y - 17} "
             f"C {sg * (span - 9)} {y - 24} {sg * (span - 16)} {y - 25} {sg * (span - 19)} {y - 18} C {sg * (span - 21)} {y - 22} {sg * 22} {y - 18} {sg * 19} {y - 10} C {sg * 15} {y - 8} {sg * 12} {y - 2} {sg * 10} {y + 12} Z")
        wclip = a.doc.clip(f"clip-wing{sg}-{a.u}", f'<path d="{a.p(d)}" />')
        a.add("back", P(a, d, rg(a, f"wing{sg}", wing_ramp, -span, y - 25, span, y + 14), f' fill-opacity="{alpha}"'))
        if ramp == "white":
            # Subtle inset periwinkle hem + soft feather scallop lines for crisp light-mode separation (§12.7)
            inner = (P(a, d, "none", f' stroke="#8695C9" stroke-opacity="0.45" stroke-width="{f(2.0 * a.s)}"') +
                     S(a, f"M {sg * 18} {y + 4} Q {sg * (span - 13)} {y + 1} {sg * (span - 8)} {y - 11}", "#8F9DCF", 1.3, 0.45) +
                     S(a, f"M {sg * 16} {y - 2} Q {sg * (span - 18)} {y - 6} {sg * (span - 16)} {y - 14}", "#8F9DCF", 1.2, 0.4))
            a.add("back", clip_group(a, wclip, inner))


# -------------------------------------------------------------------- specs
def spec_angel():
    def pre(a):
        a.shirt = {"highlight": "#FAF9FF", "core": "#E0E6F7", "falloff": "#B5C1E4", "deep": "#8A99CC"}
        a.collar = "crew"
        a.rb, a.hem_curve = 9.0, 1.2

    def post(a):
        # Subtle inset periwinkle hem on the white baby angel robe for crisp light-mode separation
        a.add("outfit", torso_overlay(a, a.torso_d(), "none", f' stroke="#8695C9" stroke-opacity="0.42" stroke-width="{f(2.0 * a.s)}"'))
        wing_pair(a, "white", 22, 37)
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
            a.style = "bob"
        if kind == "mx":
            a.hair = "chestnut"

    def post(a):
        santa_suit(a, belt=(kind != "mrs"))
        if kind == "mrs":
            a.add("face", glasses(a))
            a.add("outfit", torso_overlay(a, "M -36 52 L -36 44 C -14 41 14 41 36 44 L 36 52 Z", rg(a, "mskirt", "white", -36, 40, 36, 52), ' fill-opacity="0.9"'))
        santa_hat(a)
    return dict(top=34, pre=pre, post=post)


def mask_eyes(a, ramp, with_holes=True, hem=None):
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
    a.add("hat", sheen_line(a, "M -13 -6.0 C -8.5 -7.6 -3.5 -7.8 1.5 -7.0", "#FFFFFF", 1.2, 0.44))


def spec_hero(villain):
    def pre(a):
        a.shirt, a.collar = ("slate" if villain else "blue"), "none"
        a.rb, a.hem_curve = 9.5, 1.4
        if villain:
            a.mouth = "smirk"

    def post(a):
        cape = "purple" if villain else "red"
        yb = a.yb()
        cape_d = (f"M -37.5 {yb - 8.5} L -33 28 C -24 14 24 14 33 28 L 37.5 {yb - 8.5} "
                  f"Q 38 {yb} 29.5 {yb} Q 0 {yb + 2.0} -29.5 {yb} Q -38 {yb} -37.5 {yb - 8.5} Z")
        a.add("back", P(a, cape_d, rg(a, "cape", cape, -38, 14, 38, yb)))
        skin_vneck(a, 7)
        collar_shirt(a, "slate" if villain else "blue", 20.4)
        # chest emblem
        a.add("outfit", E(a, 0, 37.6, 7.8, 7.8, rg(a, "emb", "purple" if villain else "gold", -8, 30, 8, 46)))
        a.add("outfit", star(a, 0, 37.6, 5.0, "#FFFFFF" if villain else "#FF5454"))
        a.add("outfit", torso_overlay(a, "M -36 44.4 L 36 44.4 L 36 48.4 L -36 48.4 Z", rg(a, "hbelt", "gold", -36, 44, 36, 49)))
        villain_mask = {"highlight": "#9A7FD4", "core": "#5A3D8A", "falloff": "#3B2466", "deep": "#251447"}
        mask_eyes(a, villain_mask if villain else "red", hem="#C9B8F0" if villain else None)
        if villain:
            a.add("face", brows(a, 1.4, PLUM, 2.0, -7.8))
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
        a.add("outfit", torso_overlay(a, "M -36 42 L 36 42 L 36 45.4 L -36 45.4 Z", rg(a, "trim2", "gold", -36, 42, 36, 46)))
        a.add("front", bar(a, 16, 48, 30, 24, 2.6, rg(a, "wand", "brown", 14, 22, 32, 49)))
        a.add("front", hand(a, 17.2, 45.0, 4.2))
        a.add("front", star(a, 31, 20.4, 5.4, "#FFF587"))
        a.add("front", sparkle(a, 24, 14, 2.2, "#FFFFFF", 0.9))
        hat_pointed(a, "purple", 27)
    return dict(top=44, pre=pre, post=post)


def spec_fairy():
    def pre(a):
        a.shirt, a.collar = "pink", "crew"
        a.rb, a.hem_curve = 10.5, 1.8

    def post(a):
        wl = a.doc.linear(f"fw-{a.u}", a.X(-50), a.Y(-6), a.X(50), a.Y(40), [(0, "#86ECFF", 0.92), (50, "#C094FF", 0.88), (100, "#FF94CC", 0.86)])
        for sg in (-1, 1):
            d_up = ellipse_path(sg * 22.5, 12, 9.2, 23, sg * 28)
            d_lo = ellipse_path(sg * 21, 34, 7, 13, -sg * 38)
            c_up = a.doc.clip(f"clip-fwu{sg}-{a.u}", f'<path d="{a.p(d_up)}" />')
            c_lo = a.doc.clip(f"clip-fwl{sg}-{a.u}", f'<path d="{a.p(d_lo)}" />')
            a.add("back", P(a, d_up, wl))
            a.add("back", clip_group(a, c_up, P(a, d_up, "none", f' stroke="#8370C7" stroke-opacity="0.45" stroke-width="{f(2.0 * a.s)}"')))
            a.add("back", P(a, d_lo, wl, ' fill-opacity="0.94"'))
            a.add("back", clip_group(a, c_lo, P(a, d_lo, "none", f' stroke="#8370C7" stroke-opacity="0.42" stroke-width="{f(1.8 * a.s)}"')))
            a.add("back", sheen_line(a, f"M {sg * 24} 2 C {sg * 30} 8 {sg * 32} 16 {sg * 31} 24", "#FFFFFF", 1.5, 0.78))
        a.add("outfit", torso_overlay(a, "M -36 54 L -36 43 C -14 40 14 40 36 43 L 36 54 Z", rg(a, "frill", "white", -36, 40, 36, 54), ' fill-opacity="0.82"'))
        a.add("outfit", sparkle(a, -15, 36, 2.8, "#FFFFFF", 0.9))
        a.add("front", bar(a, 18, 47, 28, 30, 2.0, rg(a, "fwand", "gold", 14, 28, 30, 48)))
        a.add("front", hand(a, 18.6, 44.8, 4.0))
        a.add("front", star(a, 29.6, 25.6, 5.4, "#FFF587"))
        a.add("front", sparkle(a, 36, 33, 2.0, "#FFFFFF", 0.9))
        # hair flower: only on the woman / neutral fairy, so the man fairy differs by more than hair length
        if a.gender != "man":
            a.add("hat", E(a, 10.6, -19.4, 3.8, 3.8, rg(a, "fflw", "pink", 7, -23, 14, -16)))
            a.add("hat", E(a, 10.6, -19.4, 1.4, 1.4, "#FFFAD1"))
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
                    f"Q {sg * 38} {yb} {sg * 29.5} {yb} L {sg * 6} {yb + 0.8} Z")
            a.add("back", P(a, vc_d, rg(a, f"vcape{sg}", "slate", -38, -8, 38, yb)))
            a.add("back", P(a, f"M {sg * 8} 24 L {sg * 24} 3 L {sg * 31.4} 28 L {sg * 14} 36 Z", rg(a, f"vlin{sg}", "red", -32, -2, 32, 36)))
        skin_vneck(a, 8)
        collar_shirt(a, "white", 21)
        a.add("outfit", torso_overlay(a, f"M -36 {yb + 2} L -36 30 L -10 22 L -3 28 L -3 {yb + 2} Z M 36 {yb + 2} L 36 30 L 10 22 L 3 28 L 3 {yb + 2} Z", rg(a, "vcoat", "slate", -36, 22, 36, yb)))
        a.add("outfit", E(a, 0, 26, 3.0, 3.0, rg(a, "vbrooch", "red", -3, 23, 3, 29)))
        a.add("face", brows(a, 1.6, PLUM, 2.0, -7.2))
    return dict(top=29, pre=pre, post=post)


def spec_elf(gender):
    def pre(a):
        a.shirt, a.collar = "green", "none"
        a.hair = "blonde"
        a.style = "long" if gender == "woman" else ("short" if gender == "man" else "bob")

    def post(a):
        ear = a._ear_fill()
        for sg in (-1, 1):
            a.add("ears", f'<path d="{a.h(f"M {sg * 15.6} -3 C {sg * 21} -5 {sg * 25} -9 {sg * 28} -13 C {sg * 28} -5 {sg * 25} 4 {sg * 17} 8 Z")}" fill="{ear}" />')
        skin_vneck(a, 8)
        collar_shirt(a, "gold", 21)
        a.add("outfit", torso_overlay(a, "M -36 52 L -36 40 C -14 44 14 44 36 40 L 36 52 Z", rg(a, "etrim", "gold", -36, 40, 36, 52)))
        buttons(a, "gold", (30, 36), 0.0, 1.5)
        # leaf circlet
        for sg in (-1, 1):
            a.add("hat", P(a, rot_path("M 0 0 C 2.4 -3 6.4 -3.4 9 -1.6 C 6.6 1.8 2.6 2.6 0 0 Z", sg * -24 + (0 if sg > 0 else 180) * 0, 0, 0, sg * 9, -15.6), rg(a, f"leaf{sg}", "green", sg * 9 - 3, -19, sg * 9 + 9, -13)))
        a.add("hat", E(a, 0, -16.4, 2.4, 2.4, rg(a, "egem", "teal", -2.4, -19, 2.4, -14)))
    return dict(top=29, pre=pre, post=post)


def genie_smoke(a):
    g = a.doc.radial(f"smoke-{a.u}", a.X(-10), a.Y(40), 44 * a.s, [(0, "#FFFFFF"), (40, "#E6BAFF"), (80, "#9E5CFF"), (100, "#6A32D9")], fx=a.X(-16), fy=a.Y(36))
    d = ("M -24 44 C -24 55 -10 60 -8 66 C -6 72 -18 74 -22 79 C -26 84 -15 88 -4 86 C 10 84 20 80 18 73 "
         "C 16 67 28 62 26 54 C 25 50 24 47 24 44 Z")
    d = map_path(d, lambda x, y: (x, 44 + (y - 44) * 0.56))
    a.add("back", P(a, d, g))
    sclip = a.doc.clip(f"clip-gsmoke-{a.u}", f'<path d="{a.h(d)}" />')
    a.add("back", f'<g clip-path="{sclip}">' + sheen_line(a, "M -18 52 C -10 56 -6 60 -4 64", "#FFFFFF", 2.0, 0.55) + "</g>")


def spec_genie(gender):
    def pre(a):
        a.shirt, a.collar = "purple", "none"
        a.skin = "genie"
        a.hide_hair = True
        a.style = "none"
        a.hair = "dark"
        if gender == "man":
            a.beard = False
        a.bottom_override = 70

    def post(a):
        k = a._neck_fill()
        a.add("neck", E(a, 0, 21, 6.6, 4.4, k))
        # bare chest + fuller vest (no flat red pancake!)
        a.add("torso", torso_overlay(a, "M -36 60 L -36 28 L 0 20 L 36 28 L 36 60 Z", rg(a, "gchest", {"highlight": SKIN["genie"]["highlight"], "core": SKIN["genie"]["core"], "falloff": SKIN["genie"]["falloff"], "deep": SKIN["genie"]["edge"]}, -36, 20, 36, 60)))
        a.add("outfit", torso_overlay(a, "M -36 60 L -36 28 L -12 21 L -3 21 L -9 44 L -6 60 Z M 36 60 L 36 28 L 12 21 L 3 21 L 9 44 L 6 60 Z", rg(a, "gvest", "red", -36, 20, 36, 60)))
        a.add("outfit", torso_overlay(a, "M -36 42 L 36 42 L 36 46 L -36 46 Z", rg(a, "gsash", "gold", -36, 42, 36, 46)))
        wrapped_turban(a, "purple")
        a.add("hat", P(a, "M -1.6 -14 C -1 -25 3 -35 8.6 -40.5 C 9 -33 6.6 -23 2.6 -13 Z", rg(a, "gfeather", "pink", -2, -41, 10, -13)))
        a.add("hat", E(a, 0, -12.6, 3.4, 3.6, rg(a, "gjew", "gold", -3.4, -16, 3.4, -9)))
        mh = a.hair_fill()
        if gender == "man":
            a.add("hair", f'<path d="{a.h("M -8.4 7.0 C -5 5.2 -1.6 5.6 0 7 C 1.6 5.6 5 5.2 8.4 7 C 5 8.8 1.8 8.2 0 7.6 C -1.8 8.2 -5 8.8 -8.4 7 Z")}" fill="{mh}" />')
        if gender == "woman":
            a.add("back", P(a, "M 10 -20 C 34 -26 42 -4 36 16 C 33 26 24 30 20 24 C 28 16 28 0 10 -8 Z", rg(a, "gpony", "slate", 8, -26, 40, 30)))
        genie_smoke(a)
    return dict(top=42, pre=pre, post=post, solo=dict(bottom=97.0, body_local=29.0, max_s=1.3))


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
        a.add("outfit", S(a, "M -20 34 L -22 38 M -17 35 L -19 39 M 11 38 L 8.4 41.4 M 14 37 L 11.6 40.6", PLUM, 0.9))
    return dict(top=27.5, pre=pre, post=post)


def fur_tufts(a, circles, hf, cy0, mapper):
    """Pointed fur tufts radiating outward from circle lumps (mapper(d) bakes local path -> absolute)."""
    out = []
    for (x, y, r) in circles:
        dx, dy = x, y - cy0
        n = math.hypot(dx, dy) or 1.0
        ux, uy = dx / n, dy / n
        px, py = -uy, ux
        bx, by = x + ux * r * 0.55, y + uy * r * 0.55
        tx, ty = x + ux * (r + 3.0), y + uy * (r + 3.0)
        w = r * 0.5
        d = (f"M {f(bx + px * w)} {f(by + py * w)} Q {f(bx + ux * r * 0.7 + px * w * 0.5)} {f(by + uy * r * 0.7 + py * w * 0.5)} {f(tx)} {f(ty)} "
             f"Q {f(bx + ux * r * 0.7 - px * w * 0.5)} {f(by + uy * r * 0.7 - py * w * 0.5)} {f(bx - px * w)} {f(by - py * w)} Z")
        out.append(f'<path d="{mapper(d)}" fill="{hf}" />')
    return "".join(out)


def spec_hairy():
    def pre(a):
        a.skin = "fur"
        a.hair = "chestnut"
        a.style = "curly"
        a.shirt, a.collar = "brown", "none"
        a.mouth = "grin"

    def post(a):
        hf = a.hair_fill(40)
        fk = HAIR["chestnut"]
        # the head gradient is already at its darkest stop by the shoulders, so the body needs its own
        bf = rg(a, "furbody", {"highlight": fk["highlight"], "core": fk["mid"], "falloff": fk["shadow"], "deep": fk["core"]}, -38, 17, 38, 54, 0.8)
        body = [(-26, 36, 8.5), (-18, 29, 8.0), (-9, 25, 7.6), (0, 24, 7.6), (9, 25, 7.6), (18, 29, 8.0), (26, 36, 8.5), (-31, 44, 7.6), (31, 44, 7.6),
                (-20, 40, 8.6), (-8, 36, 8.8), (6, 36, 8.8), (19, 40, 8.6), (0, 43, 9.0)]
        # shaggy arms hanging at the sides, behind the chest
        for sg in (-1, 1):
            a.add("back", bar(a, sg * 30, 30, sg * 35, 45, 11.5, bf))
            a.add("back", fur_tufts(a, [(sg * 30.5, 33, 6.0), (sg * 33.5, 41, 6.0)], bf, 30, a.p))
        a.add("outfit", fur_tufts(a, body[:9], bf, 36, a.p))
        for (x, y, r) in body:
            a.add("outfit", E(a, x, y, r, r, bf))
        # lighter belly fur lumps for contrast, then the head cloud tufts
        cream = rg(a, "furcream", {"highlight": "#FFE3C7", "core": "#E7B186", "falloff": "#B97455", "deep": "#8A4A48"}, -14, 30, 14, 52)
        a.add("outfit", E(a, 0, 44.5, 16.0, 8.5, cream))
        a.add("outfit", E(a, 0, 21.6, 7.4, 5, a._neck_fill()))
        head_c = [(x * 1.06, (y - 4) * 1.04 - 0.5, r * 1.08 + 0.4) for (x, y, r) in CLOUD[:-1]]
        a.add("back", fur_tufts(a, [c for c in head_c if c[1] < -2], hf, -8, a.h))
        a.add("face", a.ell(0, 5.2, 3.6, 2.6, PLUM, ' fill-opacity="0.9"', head=True))
        a.add("face", a.ell(-1.2, 4.4, 1.2, 0.7, "#8C5978", ' fill-opacity="0.8"', head=True))
        a.add("face", brows(a, 1.6, HAIR["chestnut"]["core"], 2.4, -6.4))
    return dict(top=47, pre=pre, post=post)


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
    REG["1f936"] = mk(lambda: spec_santa("mrs"), "woman", style="bob", hair="silver")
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
    REG["1fac8"] = mk(spec_hairy, "person")
