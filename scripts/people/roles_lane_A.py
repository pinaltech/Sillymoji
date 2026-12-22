"""Lane A: professions & role people (person-role subgroup).  Each role is a spec dict for gen_lane_A.bust():
   top   local extent above head centre (hat height)     pre(a) set shirt/collar/hair flags before layout
   post  draws garments/props after layout (Actor.p coordinates)   solo  kwargs for Actor.solo
"""
from lib_lane_A import *


# -------------------------------------------------------------------- props
def stethoscope(a):
    tube = HAIR["dark"]["mid"]
    a.add("outfit", S(a, "M -9.6 21.5 C -14 33 -7 42 3.4 42", tube, 1.7))
    a.add("outfit", S(a, "M 9.6 21.5 C 12.4 29 10.4 35 8.8 38.6", tube, 1.7))
    a.add("outfit", E(a, 8.8, 41.6, 3.6, 3.6, rg(a, "stetho", "silver", 5, 38, 12.6, 45.6)))
    a.add("outfit", E(a, 8.8, 41.6, 1.6, 1.6, "#92A0C4"))


def red_cross(a, x, y, r=4.0):
    a.add("outfit", E(a, x, y, r, r, "#FFFFFF"))
    a.add("outfit", P(a, f"M {x - 1.0} {y - 2.6} L {x + 1.0} {y - 2.6} L {x + 1.0} {y - 1} L {x + 2.6} {y - 1} L {x + 2.6} {y + 1} L {x + 1} {y + 1} L {x + 1} {y + 2.6} L {x - 1} {y + 2.6} L {x - 1} {y + 1} L {x - 2.6} {y + 1} L {x - 2.6} {y - 1} L {x - 1} {y - 1} Z",
                      rg(a, "cross", "red", x - 3, y - 3, x + 3, y + 3)))


def gavel(a):
    hnd = rg(a, "gavh", "brown", 12, 30, 32, 48)
    a.add("front", bar(a, 15.5, 47, 27, 37.5, 3.4, hnd))
    head = rot_path("M -7.4 -3.6 L 7.4 -3.6 L 7.4 3.6 L -7.4 3.6 Z", -38, 0, 0, 27.5, 35.5)
    a.add("front", f'<path d="{a.p(head)}" fill="{rg(a, "gavd", "brown", 20, 30, 35, 42)}" />')
    for sg in (-1, 1):
        bnd = rot_path(f"M {sg * 5.4 - 0.9} -3.7 L {sg * 5.4 + 0.9} -3.7 L {sg * 5.4 + 0.9} 3.7 L {sg * 5.4 - 0.9} 3.7 Z", -38, 0, 0, 27.5, 35.5)
        a.add("front", f'<path d="{a.p(bnd)}" fill="{rg(a, "gavb", "gold", 20, 30, 35, 42)}" />')


def wrench(a, x=24.0, y=36.0, ang=-48.0):
    handle = rot_path("M -1.7 -1 L 1.7 -1 L 1.9 13 C 1.9 15 -1.9 15 -1.9 13 Z", ang, 0, 0, x, y)
    a.add("front", shadow(a, handle, op=0.2))
    a.add("front", f'<path d="{a.p(handle)}" fill="{lg(a, "wrh", "silver", x - 12, y - 12, x + 12, y + 14)}" />')
    head = rot_path("M -1.9 -4.84 A 5.2 5.2 0 1 0 1.9 -4.84 L 1.9 -0.4 L -1.9 -0.4 Z", ang, 0, 0, x, y)
    a.add("front", f'<path d="{a.p(head)}" fill="{lg(a, "wrc", "silver", x - 8, y - 8, x + 8, y + 8)}" />')


def flask(a, x=24.5, y=42.0, liquid="green"):
    body = f"M {x - 2.8} {y - 17} L {x + 2.8} {y - 17} L {x + 2.8} {y - 9} L {x + 9.6} {y + 4.8} C {x + 10.8} {y + 7.2} {x + 9.4} {y + 8.4} {x + 7.6} {y + 8.4} L {x - 7.6} {y + 8.4} C {x - 9.4} {y + 8.4} {x - 10.8} {y + 7.2} {x - 9.6} {y + 4.8} L {x - 2.8} {y - 9} Z"
    glass = a.doc.linear(f"glass-{a.u}", a.X(x - 10), a.Y(y - 17), a.X(x + 10), a.Y(y + 8), [(0, "#FFFFFF", 0.92), (60, "#E9EBF6", 0.80), (100, "#C5CCE6", 0.86)])
    a.add("front", shadow(a, body, op=0.22))
    a.add("front", P(a, body, glass))
    clip = a.doc.clip(f"clip-flask-{a.u}", f'<path d="{a.p(body)}" />')
    liq = f"M {x - 8.6} {y + 1.2} C {x - 3} {y - 1} {x + 3} {y + 3} {x + 9} {y + 0.6} L {x + 12} {y + 9} L {x - 12} {y + 9} Z"
    a.add("front", clip_group(a, clip, P(a, liq, rg(a, "liq", liquid, x - 10, y - 1, x + 10, y + 8))))
    a.add("front", E(a, x - 2.4, y + 4, 1.1, 1.1, "#FFFFFF", ' fill-opacity="0.85"'))
    a.add("front", E(a, x + 2.6, y + 2.2, 0.8, 0.8, "#FFFFFF", ' fill-opacity="0.85"'))
    a.add("front", sheen_line(a, f"M {x - 1.6} {y - 14.5} L {x - 1.6} {y - 8}", "#FFFFFF", 1.2, 0.9))


def microphone(a):
    """Hand-held mic raised to the mouth: grille beside the chin, handle angled down to the hand at the chest."""
    gx, gy, gr = 13.6, 17.6, 5.8
    a.add("front", bar(a, gx + 2.6, gy + 5, 24, 40, 3.8, rg(a, "mich", "slate", 14, 20, 27, 42)))
    a.add("front", hand(a, 22.6, 36.6, 4.6))
    mic_ramp = {"highlight": "#F4F6FC", "core": "#B8C4E3", "falloff": "#7D8BB8", "deep": "#4D5882"}
    a.add("front", P(a, f"M {gx - 4.6} {gy + 3.6} L {gx + 5.6} {gy + 5.6} L {gx + 4.2} {gy + 9.2} L {gx - 3.6} {gy + 7.6} Z", rg(a, "micr", "pink", gx - 5, gy + 3, gx + 6, gy + 10)))
    a.add("front", E(a, gx, gy, gr, gr, rg(a, "micb", mic_ramp, gx - gr, gy - gr, gx + gr, gy + gr)))
    mclip = a.doc.clip(f"clip-mic-{a.u}", E(a, gx, gy, gr, gr, None))
    a.add("front", clip_group(a, mclip, E(a, gx, gy, gr, gr, "none", f' stroke="#5C678F" stroke-opacity="0.48" stroke-width="{f(1.7 * a.s)}"')))
    for dx, dy in ((-2.2, -1.4), (2.0, -2.0), (-0.9, 2.4), (2.7, 1.8), (0.0, 0.0)):
        a.add("front", E(a, gx + dx, gy + dy, 0.9, 0.9, "#4D5882", ' fill-opacity="0.85"'))
    a.add("front", E(a, gx - 2.1, gy - 2.4, 1.7, 1.2, "#FFFFFF", ' fill-opacity="0.72"'))
    a.add("front", sparkle(a, 27.5, 10.4, 3.0, "#FFF587"))
    a.add("front", sparkle(a, 29.6, 20.0, 1.7, "#FFFFFF", 0.9))


def palette_prop(a):
    d = "M -33 40 C -34 30 -22 25 -12 28 C -4 30 -1 36 -5 42 C -7.5 45.6 -11 44 -14 46 C -19 49.6 -32 48 -33 40 Z"
    a.add("front", shadow(a, d, op=0.2))
    a.add("front", P(a, d, rg(a, "pal", "white", -34, 25, -1, 50)))
    a.add("front", E(a, -14.6, 38.6, 2.6, 2.4, "#FFE3C7"))
    for (x, y, r_) in [(-27, 33.4, "red"), (-21, 31, "blue"), (-14.8, 31.8, "gold"), (-28.6, 41, "green"), (-24, 44.4, "purple")]:
        a.add("front", E(a, x, y, 2.5, 2.4, rg(a, f"pd{int(x)}", r_, x - 2.6, y - 2.6, x + 2.6, y + 2.6)))


def paintbrush(a):
    a.add("front", bar(a, 15, 47, 29, 29, 2.8, rg(a, "brh", "brown", 12, 28, 32, 50)))
    a.add("front", bar(a, 28.3, 30, 31.6, 25.6, 3.6, rg(a, "brf", "silver", 26, 22, 34, 32)))
    a.add("front", P(a, rot_path("M -2.4 0 C -2.8 -4.6 -0.6 -8.6 0 -9.4 C 0.6 -8.6 2.8 -4.6 2.4 0 Z", 37, 0, 0, 32, 25.6), rg(a, "brt", "red", 28, 16, 36, 27)))


def magnifier(a):
    a.add("front", bar(a, -28.5, 40.6, -33.6, 46.6, 3.6, rg(a, "mgh", "brown", -35, 38, -26, 48)))
    ring = a.doc.linear(f"mgring-{a.u}", a.X(-34), a.Y(26), a.X(-14), a.Y(46), shirt_stops("gold"))
    a.add("front", shadow(a, "M -31 33 A 8.6 8.6 0 1 0 -13.8 33 A 8.6 8.6 0 1 0 -31 33 Z", op=0.2))
    a.add("front", E(a, -22.4, 33, 9.2, 9.2, ring))
    a.add("front", E(a, -22.4, 33, 6.6, 6.6, rg(a, "mgl", "teal", -29, 26, -16, 40), ' fill-opacity="0.55"'))
    a.add("front", sheen_line(a, "M -26.6 29.4 C -25 27.6 -23.2 27 -21.4 27", "#FFFFFF", 1.4, 0.9))


def shuriken(a):
    d = ("M 24 28 L 26.4 33.6 L 32 36 L 26.4 38.4 L 24 44 L 21.6 38.4 L 16 36 L 21.6 33.6 Z")
    a.add("front", shadow(a, d, op=0.25))
    a.add("front", P(a, d, lg(a, "shu", "silver", 16, 28, 32, 44)))
    a.add("front", E(a, 24, 36, 1.5, 1.5, "#5C678F"))


def board(a):
    # Rounded chalkboard shifted right (x <= 40.5 -> canvas <= 122) so bob/long hair never overlaps "A+"
    a.add("back", P(a, "M 14.2 -21.5 L 37.5 -21.5 Q 40.5 -21.5 40.5 -18.5 L 40.5 3.5 Q 40.5 6.5 37.5 6.5 L 14.2 6.5 Q 11.2 6.5 11.2 3.5 L 11.2 -18.5 Q 11.2 -21.5 14.2 -21.5 Z", rg(a, "bdfr", "brown", 11, -22, 41, 7)))
    a.add("back", P(a, "M 15.6 -19.0 L 36.2 -19.0 Q 38.1 -19.0 38.1 -17.1 L 38.1 2.1 Q 38.1 4.0 36.2 4.0 L 15.6 4.0 Q 13.7 4.0 13.7 2.1 L 13.7 -17.1 Q 13.7 -19.0 15.6 -19.0 Z", rg(a, "bdin", "green", 13, -19, 39, 4)))
    a.add("back", S(a, "M 22.4 -6.8 L 25.8 -12.6 L 29.2 -6.8 M 23.6 -8.7 L 28.0 -8.7", "#FFFFFF", 1.35, 0.94))
    a.add("back", S(a, "M 31.8 -9.7 L 36.2 -9.7 M 34.0 -11.9 L 34.0 -7.5", "#FFFFFF", 1.35, 0.94))


def bib_overalls(a):
    clip = a.torso_clip()
    g = rg(a, "denim", "blue", -14, 20, 14, 50)
    parts = [P(a, "M -12.6 31 L 12.6 31 L 15 52 L -15 52 Z", g),
             P(a, "M -13.4 31.4 L -8.4 31.4 L -6.6 20 L -12 20 Z", g), P(a, "M 13.4 31.4 L 8.4 31.4 L 6.6 20 L 12 20 Z", g),
             E(a, -9.6, 31.4, 1.7, 1.7, rg(a, "obt", "gold", -12, 29, -7, 34)), E(a, 9.6, 31.4, 1.7, 1.7, rg(a, "obt2", "gold", 7, 29, 12, 34)),
             P(a, "M -6.6 38.6 L 6.6 38.6 L 6.6 46 L -6.6 46 Z", ramp_of("blue")["deep"], ' fill-opacity="0.35"')]
    a.add("outfit", clip_group(a, clip, "".join(parts)))


# -------------------------------------------------------------------- role specs
def spec_health():
    def pre(a):
        a.shirt, a.collar = "white", "none"

    def post(a):
        inner_v(a, "teal", 19, 10)
        lapels(a, "white", 19, 16)
        skin_vneck(a, 11)
        stethoscope(a)
        red_cross(a, -19.5, 39.5, 4.2)
    return dict(top=27.5, pre=pre, post=post)


def spec_student():
    def pre(a):
        a.shirt, a.collar = "purple", "none"

    def post(a):
        inner_v(a, "white", 16, 8.6)
        skin_vneck(a, 9)
        collar_shirt(a, "white", 21)
        hat_mortar(a)
    return dict(top=32, pre=pre, post=post)


def spec_teacher():
    def pre(a):
        a.shirt, a.collar = "green", "none"

    def post(a):
        board(a)
        inner_v(a, "white", 16, 8.6)
        skin_vneck(a, 9)
        collar_shirt(a, "white", 21)
        a.add("face", glasses(a))
    return dict(top=27.5, pre=pre, post=post)


def spec_judge():
    def pre(a):
        a.shirt, a.collar = "slate", "none"

    def post(a):
        skin_vneck(a, 9)
        for sg in (-1, 1):
            d = f"M {sg * 2.0} 20 L {sg * 8.6} 20.4 L {sg * 7.6} 38 L {sg * 1.6} 33.4 Z"
            a.add("outfit", P(a, d, rg(a, f"jab{sg}", "white", -9, 20, 9, 38)))
            a.add("outfit", P(a, f"M {sg * 2.4} 24.6 L {sg * 8.0} 24.8 M {sg * 2.4} 28.6 L {sg * 7.8} 29.2 M {sg * 2.4} 32.4 L {sg * 7.6} 33.2", "none",
                              f' stroke="#A7B2DB" stroke-width="{f(0.7 * a.s)}" stroke-opacity="0.8"'))
        gavel(a)
    return dict(top=27.5, pre=pre, post=post)


def spec_farmer():
    def pre(a):
        a.shirt, a.collar = "orange", "crew"

    def post(a):
        bib_overalls(a)
        hat_straw(a)
    return dict(top=33, pre=pre, post=post)


def spec_cook():
    def pre(a):
        a.shirt, a.collar = "white", "none"

    def post(a):
        skin_vneck(a, 8)
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, P(a, "M -9 20 L 9 20 L 0 34 Z", "#FF6EA6")))  # neckerchief
        a.add("outfit", clip_group(a, clip, "".join(S(a, f"M {sg * 8.6} 30 L {sg * 8.6} 52", "#A7B2DB", 1.0, 0.45) for sg in (-1, 1))))
        for sg in (-1, 1):
            for y in (36, 43):
                a.add("outfit", E(a, sg * 5.6, y, 1.5, 1.5, rg(a, f"cbt{sg}{y}", "blue", sg * 5.6 - 1.5, y - 1.5, sg * 5.6 + 1.5, y + 1.5)))
        hat_toque(a)
    return dict(top=44.5, pre=pre, post=post)


def spec_mechanic():
    def pre(a):
        a.shirt, a.collar = "blue", "none"

    def post(a):
        skin_vneck(a, 8)
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, P(a, "M -2.2 28 L 2.2 28 L 2.2 52 L -2.2 52 Z", lg(a, "zip", "gold", -3, 28, 3, 52), ' fill-opacity="0.8"')
                                   + P(a, "M -9 20 L -2.4 20.6 L -2.2 30 L -14 24 Z", rg(a, "mcl", "blue", -14, 20, -2, 30)) +
                                   P(a, "M 9 20 L 2.4 20.6 L 2.2 30 L 14 24 Z", rg(a, "mcr", "blue", 2, 20, 14, 30))))
        hat_cap(a, "orange")
        wrench(a, 25, 34, -42)
    return dict(top=31, pre=pre, post=post)


def spec_factory():
    def pre(a):
        a.shirt, a.collar = "blue", "crew"

    def post(a):
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, P(a, "M -34 41 L 34 41 L 34 45 L -34 45 Z", "#FF8C24", ' fill-opacity="0.9"')))
        a.add("outfit", gear(a, -17.5, 34.5, 6.4, "gold"))
        hat_hardhat(a, "orange")
    return dict(top=33, pre=pre, post=post)


def spec_office():
    def pre(a):
        a.shirt, a.collar = "slate", "none"

    def post(a):
        inner_v(a, "white", 17, 8.6)
        skin_vneck(a, 8)
        collar_shirt(a, "white", 20.8)
        tie(a, "red", 22.5, 16)
        for sg in (-1, 1):
            a.add("outfit", torso_overlay(a, f"M {sg * 8.6} 20.2 L {sg * 15.5} 21 L {sg * 6.6} 38.6 L {sg * 3.4} 34 Z", rg(a, f"sl{sg}", "slate", -16, 20, 16, 40), ' fill-opacity="0.9"'))
    return dict(top=27.5, pre=pre, post=post)


def spec_scientist():
    def pre(a):
        a.shirt, a.collar = "white", "none"

    def post(a):
        inner_v(a, "green", 19, 10)
        lapels(a, "white", 19, 16)
        skin_vneck(a, 11)
        a.add("face", glasses(a))
        flask(a, 23.5, 38.5, "green")
    return dict(top=27.5, pre=pre, post=post)


def spec_technologist():
    def pre(a):
        a.shirt, a.collar = "purple", "crew"

    def post(a):
        # headset band + cups
        sl = rg(a, "hset", "slate", -22, -26, 22, 8)
        a.add("hat", S(a, "M -18.6 -4 C -19.4 -27.6 19.4 -27.6 18.6 -4", HAIR["dark"]["mid"], 2.8))
        for sg in (-1, 1):
            a.add("hat", E(a, sg * 18.8, 0.6, 3.8, 6.0, rg(a, f"cup{sg}", "pink", sg * 18.8 - 4, -5, sg * 18.8 + 4, 6)))
        a.add("hat", S(a, "M 18.4 6.6 C 18.4 13 14 16.4 9.4 16.4", PLUM, 1.1))
        a.add("hat", E(a, 9.0, 16.4, 1.8, 1.8, "#FF6EA6"))
        # laptop (lid back toward viewer, softly rounded bottom corners)
        yb = a.yb()
        lap_d = (f"M -20 35.4 Q -20 32.6 -17.2 32.6 L 17.2 32.6 Q 20 32.6 20 35.4 "
                 f"L 20 {yb - 3.6} Q 20 {yb - 0.4} 16.8 {yb - 0.4} L -16.8 {yb - 0.4} Q -20 {yb - 0.4} -20 {yb - 3.6} Z")
        a.add("front", shadow(a, lap_d, op=0.2))
        a.add("front", P(a, lap_d, lg(a, "lap", "slate", -20, 32, 20, yb)))
        a.add("front", E(a, 0, 41, 3.6, 3.6, rg(a, "lapl", "gold", -3.6, 37.4, 3.6, 44.6)))
        a.add("front", sheen_line(a, "M -16 36.4 C -10 35 -4 34.6 2 34.8", "#FFFFFF", 1.2, 0.4))
    return dict(top=29, pre=pre, post=post)


def spec_singer():
    def pre(a):
        a.shirt, a.collar = "pink", "crew"

    def post(a):
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, star(a, -15, 38, 5.4, "#FFF587", 0.95) + sparkle(a, -6, 44, 2.4, "#FFFFFF", 0.9)))
        microphone(a)
    return dict(top=27.5, pre=pre, post=post)


def spec_artist():
    def pre(a):
        a.shirt, a.collar = "orange", "crew"

    def post(a):
        hat_beret(a, "red")
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, E(a, 14, 33, 2.4, 1.6, "#2EA6FF", ' fill-opacity="0.85"') + E(a, 8, 41.6, 1.8, 1.4, "#3BD466", ' fill-opacity="0.85"')))
        palette_prop(a)
        paintbrush(a)
    return dict(top=34, pre=pre, post=post)


def wings_badge(a, x, y):
    for sg in (-1, 1):
        a.add("outfit", P(a, f"M {x + sg * 1.6} {y} C {x + sg * 5} {y - 3.4} {x + sg * 9} {y - 3.4} {x + sg * 11} {y - 1.8} C {x + sg * 9} {y - 0.4} {x + sg * 7.6} {y + 0.6} {x + sg * 4} {y + 2} Z", lg(a, f"wing{sg}", "gold", x - 11, y - 4, x + 11, y + 3)))
    a.add("outfit", E(a, x, y, 2.0, 2.0, rg(a, "wingc", "gold", x - 2, y - 2, x + 2, y + 2)))


def spec_pilot():
    def pre(a):
        a.shirt, a.collar = "white", "none"

    def post(a):
        inner_v(a, "white", 14, 8.6)
        skin_vneck(a, 8)
        collar_shirt(a, "white", 21)
        tie(a, "slate", 22.5, 15, 3.4)
        for sg in (-1, 1):
            clip = a.torso_clip()
            a.add("outfit", clip_group(a, clip, bar(a, sg * 27.5, 27, sg * 18, 24, 4.2, rg(a, f"ep{sg}", "slate", -30, 22, 30, 30)) +
                                       P(a, f"M {sg * 22.6} 23.4 L {sg * 24.8} 27.2", "none", f' stroke="#FFCF38" stroke-width="{f(0.9 * a.s)}"')))
        wings_badge(a, -16, 38)
        hat_police(a)
    return dict(top=32.5, pre=pre, post=post)


def spec_astronaut():
    def pre(a):
        a.shirt, a.collar = "white", "none"
        a.smile_dy = 0.0

    def post(a):
        ring = rg(a, "ring", "silver", -22, 14, 22, 30)
        a.add("torso", torso_overlay(a, "M -26 26 C -14 20 14 20 26 26 L 26 36 C 14 31 -14 31 -26 36 Z", ring))
        a.add("neck", E(a, 0, 20.2, 12.6, 6.8, a._neck_fill()))
        a.add("outfit", torso_overlay(a, "M -26 26 C -14 20 14 20 26 26 L 26 29 C 14 24 -14 24 -26 29 Z", "#FFFFFF", ' fill-opacity="0.35"'))
        # patches
        # generic mission patches (no national flag): gold-rimmed star badge on the left, blue round patch on the right
        a.add("outfit", E(a, -19, 41, 4.4, 4.4, rg(a, "patchg", "gold", -23.4, 36.6, -14.6, 45.4)))
        a.add("outfit", E(a, -19, 41, 3.2, 3.2, rg(a, "patchb", "blue", -22.2, 37.8, -15.8, 44.2)))
        a.add("outfit", sparkle(a, -19, 41, 2.4, "#FFFFFF", 0.95))
        a.add("outfit", E(a, 18, 41, 3.4, 3.4, rg(a, "patch", "blue", 14, 37, 22, 45)))
        # glass bubble
        glass = a.doc.radial(f"glass-{a.u}", a.X(-6), a.Y(-12), 30 * a.s, [(0, "#FFFFFF", 0.46), (45, "#BFE9FF", 0.20), (100, "#9CA8FF", 0.14)],
                             fx=a.X(-10), fy=a.Y(-18))
        a.add("hat", E(a, 0, -1.0, 25.6, 29.0, glass))
        a.add("hat", P(a, "M -24.6 6 C -24.4 -22 -10 -30 0 -30 C 10 -30 24.4 -22 24.6 6 L 21.6 6 C 21.8 -19 10 -26.8 0 -26.8 C -10 -26.8 -21.8 -19 -21.6 6 Z",
                       lg(a, "rimb", "silver", -25, -30, 25, 6)))
        a.add("hat", P(a, "M -22 -13 C -19 -21 -12 -25 -4 -25.6 C -10 -23 -15 -18 -17 -10 Z", "#FFFFFF", ' fill-opacity="0.7"'))
        a.add("hat", E(a, 16, 12, 2.6, 4.6, "#FFFFFF", ' fill-opacity="0.35" transform="rotate(24 {} {})"'.format(f(a.X(16)), f(a.Y(12)))))
    return dict(top=32, pre=pre, post=post)


def spec_firefighter():
    def pre(a):
        a.shirt, a.collar = "orange", "crew"

    def post(a):
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, P(a, "M -36 37 L 36 37 L 36 40.4 L -36 40.4 Z", "#FFF4EA", ' fill-opacity="0.9"') +
                                   P(a, "M -36 44 L 36 44 L 36 47.4 L -36 47.4 Z", "#FFF4EA", ' fill-opacity="0.9"')))
        hat_helmet_fire(a)
    return dict(top=33.5, pre=pre, post=post)


def spec_police():
    def pre(a):
        a.shirt, a.collar = "blue", "none"

    def post(a):
        inner_v(a, "blue", 14, 8.6)
        skin_vneck(a, 8)
        collar_shirt(a, "blue", 21)
        tie(a, "slate", 22.5, 15, 3.4)
        a.add("outfit", P(a, "M -17 34 L -11 34 L -10 41.4 L -14 44 L -18 41.4 Z", rg(a, "pbg", "gold", -18, 34, -10, 44)))
        for sg in (-1, 1):
            clip = a.torso_clip()
            a.add("outfit", clip_group(a, clip, bar(a, sg * 27.5, 27, sg * 18, 24, 4.2, rg(a, f"ep{sg}", "gold", -30, 22, 30, 30))))
        hat_police(a)
    return dict(top=33, pre=pre, post=post)


def hat_fedora(a):
    a.add("hat", hat_shadow(a, "M -20 -12 L 20 -12 L 20 -20 L -20 -20 Z"))
    a.add("hat", P(a, "M -31 -9.4 C -31 -15 -14 -17 0 -17 C 14 -17 31 -15 31 -9.4 C 31 -5.6 15 -4.4 0 -4.4 C -15 -4.4 -31 -5.6 -31 -9.4 Z", rg(a, "fbr", "brown", -31, -17, 31, -4)))
    a.add("hat", P(a, "M -18.4 -11.6 C -19.4 -26 -11 -33 -3 -32 C -1 -29.6 1 -29.6 3 -32 C 11 -33 19.4 -26 18.4 -11.6 C 8 -14.4 -8 -14.4 -18.4 -11.6 Z", rg(a, "fcr", "brown", -19, -33, 19, -11)))
    a.add("hat", P(a, "M -18.6 -16.4 C -8 -19 8 -19 18.6 -16.4 L 18.4 -12.4 C 8 -15 -8 -15 -18.4 -12.4 Z", "#26111F", ' fill-opacity="0.78"'))
    a.add("hat", sheen_line(a, "M -13 -25 C -10 -29 -6 -30.4 -3 -30.4", "#F2BE8A", 1.7, 0.6))


def spec_detective():
    def pre(a):
        a.shirt, a.collar = "brown", "none"

    def post(a):
        inner_v(a, "white", 16, 8.6)
        skin_vneck(a, 8)
        collar_shirt(a, "white", 21)
        tie(a, "red", 22.5, 14, 3.4)
        for sg in (-1, 1):
            a.add("outfit", torso_overlay(a, f"M {sg * 9.6} 19.8 L {sg * 18} 21.4 L {sg * 7.8} 40 L {sg * 3} 34 Z", rg(a, f"tr{sg}", "brown", -18, 20, 18, 40)))
        hat_fedora(a)
        magnifier(a)
    return dict(top=34, pre=pre, post=post)


def spec_guard():
    def pre(a):
        a.shirt, a.collar = "red", "crew"

    def post(a):
        # bearskin hat with scarlet-crimson side plume tucked neatly along upper-right flank (clearly visible on #FFFFFF & #1E1F22)
        a.add("hat", hat_shadow(a, "M -18 -12 L 18 -12 L 18 -20 L -18 -20 Z"))
        a.add("hat", P(a, "M -17.6 -10.6 C -23 -26 -13 -38.4 0 -38.4 C 13 -38.4 23 -26 17.6 -10.6 C 10 -13.4 -10 -13.4 -17.6 -10.6 Z", rg(a, "bear", "slate", -22, -39, 22, -10)))
        a.add("hat", sheen_line(a, "M -13 -25 C -10 -32 -4 -35.6 2 -36", "#C9B8DD", 2.2, 0.35))
        plume_d = "M 15.8 -18.5 C 20.6 -23.0 22.8 -29.8 20.4 -35.6 C 17.0 -33.2 15.2 -26.8 14.0 -19.2 Z"
        a.add("hat", P(a, plume_d, rg(a, "plume", "red", 13, -36, 23, -18)))
        a.add("hat", sheen_line(a, "M 17.4 -24.0 C 18.8 -28.0 19.6 -31.0 19.4 -33.2", "#FFB58A", 1.1, 0.65))
        a.add("hat", E(a, 15.4, -18.6, 2.2, 1.8, rg(a, "plpin", "gold", 13, -21, 18, -16)))
        buttons(a, "gold", (30, 36, 42), -5.6, 1.5)
        buttons(a, "gold", (30, 36, 42), 5.6, 1.5)
        for sg in (-1, 1):
            a.add("outfit", torso_overlay(a, f"M {sg * 10} 20 L {sg * 15.4} 21.6 L {sg * 22} 52 L {sg * 16} 52 Z", rg(a, f"xb{sg}", "white", -22, 20, 22, 52), ' fill-opacity="0.9"'))
    return dict(top=39, pre=pre, post=post)


def spec_construction():
    def pre(a):
        a.shirt, a.collar = "blue", "crew"

    def post(a):
        clip = a.torso_clip()
        vest = rg(a, "vest", "orange", -34, 20, 34, 50)
        a.add("outfit", clip_group(a, clip, P(a, "M -34 52 L -34 28 L -10.6 20 L -5 26 L -5 52 Z M 34 52 L 34 28 L 10.6 20 L 5 26 L 5 52 Z", vest) +
                                   P(a, "M -34 37 L -5 37 L -5 40.4 L -34 40.4 Z M 34 37 L 5 37 L 5 40.4 L 34 40.4 Z", "#FFF4EA", ' fill-opacity="0.92"')))
        hat_hardhat(a, "gold")
    return dict(top=33, pre=pre, post=post)


def spec_ninja():
    def pre(a):
        a.shirt, a.collar, a.style = "slate", "none", "none"

    def post(a):
        hood = rg(a, "hood", "slate", -22, -25, 22, 24)
        a.add("outfit", E(a, 0, 21, 10.6, 6.6, hood))
        outer = "M -18.8 4 C -19.8 -18 -10 -25 0 -25 C 10 -25 19.8 -18 18.8 4 C 18.2 14.4 10 24.4 0 24.4 C -10 24.4 -18.2 14.4 -18.8 4 Z"
        slit = "M -9.6 -4.4 L 9.6 -4.4 C 12.8 -4.4 14.6 -2.4 14.6 0.4 C 14.6 3.2 12.8 5.4 9.6 5.4 L -9.6 5.4 C -12.8 5.4 -14.6 3.2 -14.6 0.4 C -14.6 -2.4 -12.8 -4.4 -9.6 -4.4 Z"
        a.add("hat", f'<path d="{a.h(outer + " " + slit)}" fill="{hood}" fill-rule="evenodd" />')
        a.add("hat", sheen_line(a, "M -11 -17.6 C -7 -21.8 -2 -23 3 -22.6", "#C9B8DD", 2, 0.4))
        for d in ("M 17 -9.4 C 24 -8.4 29 -4.4 31 2.2 L 27.6 3.2 C 26 -0.8 22 -3.8 17 -4.8 Z", "M 17 -7.4 C 23.4 -3 27.4 2.6 27.4 9.6 L 24 9 C 23.8 4.4 20.4 0.4 16 -2.2 Z"):
            a.add("hat", P(a, d, rg(a, "tail", "red", 16, -10, 31, 10)))
        a.add("hat", P(a, "M -18.6 -5.4 C -10 -8.6 10 -8.6 18.6 -5.4 L 18.8 -11.2 C 10 -14.4 -10 -14.4 -18.8 -11.2 Z", rg(a, "hband", "red", -19, -14, 19, -5)))
        a.add("hat", E(a, 17.4, -7.4, 2.4, 2.4, ramp_of("red")["deep"]))
        a.add("outfit", torso_overlay(a, "M -34 41 L 34 41 L 34 45.4 L -34 45.4 Z", rg(a, "belt", "red", -34, 40, 34, 46)))
        shuriken(a)
    return dict(top=27.5, pre=pre, post=post)


def spec_crown():
    def pre(a):
        a.shirt, a.collar = "purple", "crew"

    def post(a):
        hat_crown(a, "gold", 13.5, -21.5, True, 11.0)
        a.add("outfit", torso_overlay(a, "M -34 52 L 34 52 L 34 40 C 14 44 -14 44 -34 40 Z", rg(a, "ermine", "white", -34, 40, 34, 52)))
        a.add("front", sparkle(a, 27, 21, 3.4, "#FFF587"))
        a.add("front", sparkle(a, -29, 30, 2.4, "#FFFFFF", 0.9))
    return dict(top=34, pre=pre, post=post)


def spec_prince():
    def pre(a):
        a.shirt, a.collar = "red", "none"
        a.rb, a.hem_curve = 9.5, 1.4

    def post(a):
        yb = a.yb()
        cape_d = (f"M -36.5 {yb - 8.5} L -33 26 C -24 14 24 14 33 26 L 36.5 {yb - 8.5} "
                  f"Q 37 {yb} 28.5 {yb} Q 0 {yb + 2.0} -28.5 {yb} Q -37 {yb} -36.5 {yb - 8.5} Z")
        a.add("back", P(a, cape_d, rg(a, "cape", "purple", -37, 14, 37, yb)))
        skin_vneck(a, 8)
        collar_shirt(a, "white", 21)
        a.add("outfit", torso_overlay(a, "M -16 21.5 L -9 21 L 26 46 L 26 54 L 12 54 Z", lg(a, "sash", "gold", -16, 21, 26, 54)))
        buttons(a, "gold", (31, 37, 43), 0.0, 1.6)
        hat_crown(a, "gold", 11.6, -22, True, 9.4)
    return dict(top=33, pre=pre, post=post)


def spec_princess():
    def pre(a):
        a.shirt, a.collar = "pink", "none"
        a.hair, a.style = "blonde", "long"

    def post(a):
        k = a._neck_fill()
        a.add("neck", E(a, 0, 21.4, 12.4, 6.4, k))
        a.add("outfit", E(a, 0, 28.6, 12.8, 3.4, "#FFD4E6", ' fill-opacity="0.9"'))
        for i in range(9):
            x = -10.6 + i * 2.65
            y = 25.6 + 2.6 * (1 - ((x / 10.6) ** 2)) * 1.0
            a.add("outfit", E(a, x, y, 1.15, 1.15, "#FFFFFF"))
        a.add("outfit", E(a, 0, 29.3, 1.8, 1.8, rg(a, "pgem", "blue", -2, 27.5, 2, 31.5)))
        a.add("outfit", torso_overlay(a, "M -34 52 L -34 44 C -14 41 14 41 34 44 L 34 52 Z", rg(a, "skirt", "pink", -34, 40, 34, 52)))
        hat_crown(a, CROWN_TIP, 10.6, -21, True, 8.6)
    return dict(top=30, pre=pre, post=post)


def turban_shape(a, ramp):
    wrapped_turban(a, ramp, jewel=True)


def spec_turban(beard):
    def pre(a):
        a.shirt, a.collar = "teal", "crew"
        a.hide_hair = True
        a.beard = beard

    def post(a):
        wrapped_turban(a, "orange", jewel=True)
        if beard:
            # beard drawn by core only for non-hidden hair; add explicitly
            a._beard(a.hair_fill())
    return dict(top=40, pre=pre, post=post)


def spec_skullcap():
    def pre(a):
        a.shirt, a.collar = "red", "none"
        a.hide_hair = True

    def post(a):
        skin_vneck(a, 7)
        a.add("outfit", torso_overlay(a, "M -8.6 20 L -2 20.4 L -2 30 Z M 8.6 20 L 2 20.4 L 2 30 Z", rg(a, "mand", "gold", -9, 20, 9, 30)))
        buttons(a, "gold", (33, 39, 45), 0.0, 1.5)
        dome = "M -19 -5.6 C -20.4 -22 -10 -29.4 0 -29.4 C 10 -29.4 20.4 -22 19 -5.6 C 11 -8.6 -11 -8.6 -19 -5.6 Z"
        a.add("hat", hat_shadow(a, "M -19 -9 L 19 -9 L 19 -20 L -19 -20 Z"))
        a.add("hat", P(a, dome, rg(a, "scap", "slate", -20, -30, 20, -5)))
        clip = a.doc.clip(f"clip-scap-{a.u}", f'<path d="{a.h(dome)}" />')
        a.add("hat", clip_group(a, clip, S(a, "M 0 -29 C -6 -22 -9.4 -14 -10.4 -6 M 0 -29 C 6 -22 9.4 -14 10.4 -6", "#FFCF38", 1.3, 0.9)))
        a.add("hat", E(a, 0, -30.2, 2.6, 2.6, rg(a, "sbtn", "red", -3, -33, 3, -27)))
        a.add("hat", sheen_line(a, "M -12 -22 C -9 -26 -5 -27.6 -1 -27.6", "#FFFFFF", 1.6, 0.4))
    return dict(top=30, pre=pre, post=post)


def spec_headscarf():
    def pre(a):
        a.shirt, a.collar = "blue", "none"
        a.hide_hair = True
        a.style = "none"
        a.hide_ears = True

    def post(a):
        g = rg(a, "scarf", "teal", -26, -28, 26, 40)
        outer = ("M -19.6 -1 C -21 -20 -10.6 -28.6 0 -28.6 C 10.6 -28.6 21 -20 19.6 -1 C 19 6 22.6 14 27.4 24 "
                 "C 30 30 27 38.4 18 40 C 8 41.6 -8 41.6 -18 40 C -27 38.4 -30 30 -27.4 24 C -22.6 14 -19 6 -19.6 -1 Z")
        face = "M 0 -18.6 C 9.4 -18.6 14.8 -10 14.8 0 C 14.8 11.4 8.6 20.4 0 20.4 C -8.6 20.4 -14.8 11.4 -14.8 0 C -14.8 -10 -9.4 -18.6 0 -18.6 Z"
        a.add("outfit", E(a, 0, 21, 12, 6, a._neck_fill()))
        head = a.doc.clip(f"clip-head-{a.u}", a.ell(0, 0, 17, 21, None, head=True))
        sc = INK["contactShadowWarm"] if a.skin == "yellow" else SKIN[a.skin]["edge"]
        a.add("hat", clip_group(a, head, S(a, face, sc, 4.6, 0.32, extra=f' filter="{a.doc.blur(1.4)}"')))
        a.add("hat", f'<path d="{a.p(outer + " " + face)}" fill="{g}" fill-rule="evenodd" />')
        a.add("hat", sheen_line(a, "M -15 -17 C -11 -23.6 -5 -26 1 -26", "#FFFFFF", 2.2, 0.5))
        a.add("hat", sheen_line(a, "M -20 22 C -22 28 -18 34 -10 36", ramp_of("teal")["deep"], 2.0, 0.4))
    return dict(top=30, pre=pre, post=post)


def spec_tuxedo(bow="red"):
    def pre(a):
        a.shirt, a.collar = "slate", "none"

    def post(a):
        inner_v(a, "white", 19, 9.6)
        skin_vneck(a, 8)
        collar_shirt(a, "white", 21)
        for sg in (-1, 1):
            a.add("outfit", torso_overlay(a, f"M {sg * 9.6} 20.2 L {sg * 16.4} 21.2 L {sg * 5.6} 40 L {sg * 2.6} 38 Z", rg(a, f"tl{sg}", "slate", -17, 20, 17, 40)))
        bowtie(a, bow, 24.4)
        a.add("outfit", torso_overlay(a, "M 14 33 L 20 33 L 20.6 36.4 L 13.6 36.4 Z", rg(a, "poc", "pink", 13, 33, 21, 37)))
    return dict(top=27.5, pre=pre, post=post)


def veil_shape(a):
    veil_ramp = {"highlight": "#FAF9FF", "core": "#E0E6F7", "falloff": "#B5C0E4", "deep": "#8D9BCE"}
    g = rg(a, "veil", veil_ramp, -32, -31, 32, 46)
    vd = "M -21.4 -4 C -22 -26 -10 -31 0 -31 C 10 -31 22 -26 21.4 -4 C 22 8 25 24 30 41 C 14 46 -14 46 -30 41 C -25 24 -22 8 -21.4 -4 Z"
    vclip = a.doc.clip(f"clip-veil-{a.u}", f'<path d="{a.p(vd)}" />')
    a.add("back", P(a, vd, g, ' fill-opacity="0.92"'))
    a.add("back", clip_group(a, vclip, P(a, vd, "none", f' stroke="#8695C9" stroke-opacity="0.45" stroke-width="{f(2.2 * a.s)}"')))
    a.add("back", sheen_line(a, "M -16 -18 C -12 -25 -5 -28 2 -28", "#FFFFFF", 2.2, 0.85))
    a.add("back", sheen_line(a, "M -22 8 C -23 20 -25 30 -27 38", "#FFFFFF", 1.5, 0.55))
    a.add("back", sheen_line(a, "M 22 8 C 23 20 25 30 27 38", "#9CA8D8", 1.4, 0.45))


def spec_veil(kind):
    def pre(a):
        if kind == "tux":
            a.shirt, a.collar = "slate", "none"
        else:
            a.shirt, a.collar = "white", "none"

    def post(a):
        veil_shape(a)
        if kind == "tux":
            inner_v(a, "white", 19, 9.6)
            skin_vneck(a, 8)
            collar_shirt(a, "white", 21)
            bowtie(a, "pink", 24.4)
        else:
            k = a._neck_fill()
            a.add("neck", E(a, 0, 21.4, 12.4, 6.4, k))
            a.add("outfit", E(a, 0, 28.4, 12.6, 3.2, "#FFFFFF", ' fill-opacity="0.9"'))
            a.add("outfit", torso_overlay(a, "M -34 52 L -34 46 C -14 42 14 42 34 46 L 34 52 Z", "#FFFFFF", ' fill-opacity="0.5"'))
        # flower crown on the veil line
        for i, (x, y, col) in enumerate([(-12, -17, "pink"), (-6.4, -22, "gold"), (0.4, -24, "pink"), (7, -22, "gold"), (12.6, -17, "pink")]):
            a.add("hat", E(a, x, y, 3.0, 3.0, rg(a, f"fl{i}", col, x - 3, y - 3, x + 3, y + 3)))
            a.add("hat", E(a, x, y, 1.1, 1.1, "#FFFAD1"))
    return dict(top=31, pre=pre, post=post)


def plump_hand(a, x, y, deg, mirror=1):
    """Cradling hand (palm + four fingers held together + thumb) in body-local coords; fingers point along +x rotated
    by deg.  Fingers and thumb are ext (drawn before the palm, which hides their roots, spec 15.5 A.1); one wide
    gradient spans the whole hand so the fingertips don't run into the red edge stop; no gloss blob, no seams (D.14/15)."""
    g = a.doc.radial(f"phand-{a.u}-{mirror}", a.X(x - 2), a.Y(y - 5), 20 * a.s, skin_stops(a.skin), fx=a.X(x - 5), fy=a.Y(y - 8))
    t = math.radians(deg)
    ct, st = math.cos(t), math.sin(t)

    def pt(u, v):
        u, v = u * 1.3, v * 1.3
        return x + u * ct - v * mirror * st, y + u * st + v * mirror * ct
    parts = []
    for v, ln in ((-3.3, 6.4), (-1.1, 7.6), (1.1, 7.4), (3.3, 6.0)):
        x1, y1 = pt(1.0, v)
        x2, y2 = pt(1.0 + ln, v * 1.04)
        parts.append(bar(a, x1, y1, x2, y2, 3.9, g))
        parts.append(tube(a, x1, y1, x2, y2, 3.9, ("skin", a.skin)))
    tx1, ty1 = pt(-1.6, -4.4)
    tx2, ty2 = pt(3.2, -7.6)
    parts.append(bar(a, tx1, ty1, tx2, ty2, 4.1, g))
    parts.append(tube(a, tx1, ty1, tx2, ty2, 4.1, ("skin", a.skin)))
    px, py = pt(0, 0)
    parts.append(E(a, px, py, 7.2, 7.6, g))
    body = "".join(parts)
    hand_only = "".join(p for p in parts if not p.startswith("<g clip-path"))
    # one soft contact shadow of the whole hand on the belly, down-right (no exterior halo: it lands on the shirt)
    shadow = (f'<g transform="translate({f(1.0 * a.s)} {f(1.8 * a.s)})" opacity="0.26" filter="{a.doc.blur(1.4)}">'
              + hand_only.replace(g, "#5A1F3A") + "</g>")
    return shadow + body


def pregnant_side(doc, skin, gender, shirt, hair, style, beard=False):
    """Side profile facing left: the belly is the widest part of the outline, the back arches, and the near arm rests on the belly."""
    from rig_lane_B import Figure, face_xml
    a = Actor(doc, cx=69, cy=37.5, s=1.07, skin=skin, gender=gender, hair=hair, style=style, beard=beard, shirt=shirt, collar="none",
              eyes=False, smile=False, bottom=118.0)
    a.hide_ears = True
    # features turn with the head (they sit 5 units toward the front), and only the near ear shows
    a.beard_dx = -4.2
    if beard:   # the mouth is foreshortened with the opening of the beard, so skin shows all round it
        hw, *rest = a.g["smile"]
        a.g = {**a.g, "smile": (hw * 0.72, *rest)}
    a.add("face", face_xml(a, -0.92 if beard else -1.15))
    a.build()
    if style in ("long", "bob"):
        d = Figure._fullbody_back_hair(style, -1.0)
        if style == "long":
            d = ("M -17.8 -2 C -18.6 -19.5 -10.5 -27.8 0 -27.8 C 12.2 -27.8 21.4 -20.2 21.8 -3 C 22.6 10 26 24 23.5 36 C 21.5 43 12 43.5 7.5 38.5 "
                 "C 4 30 5 20 2 12 C -4.5 10.5 -12 9 -16 4 C -17.4 2 -17.8 0 -17.8 -2 Z")
        a.parts["back"] = [a.path(d, a.hair_fill(36), head=True)]
        if a._rim_on():
            a.parts["back"].insert(0, a._rim_glow())
    # the near ear sits at the back of the head; the nose breaks the outline at the front
    a.parts["hair"].append(a.ell(15.4, 3.2, 3.3, 4.4, a._ear_fill(), head=True))
    a.parts["head"].append(a.ell(-16.9, 5.0, 2.7, 2.3, a.skin_fill(), head=True))
    body = ("M 74 54.5 C 84 56 93 62 96 73 C 98.5 83 95 91 95.5 100 C 96 106 97.5 109 97.5 111 Q 97.5 118 90.5 118 L 47 118 "
            "C 38 118 32 114.5 28 107.5 C 22.5 97 26 84 38 79 C 43 77 46.5 75 48 70 C 50 62 57 56 64 54.5 Z")
    w = ramp_of(shirt)
    fill = doc.radial("side-shirt", 56, 78, 62, shirt_stops(shirt), fx=44, fy=66)
    clip = doc.clip("clip-side", f'<path d="{body}" />')
    belly = doc.radial("side-belly", 46, 94, 27, [(0, w["highlight"], 0.85), (55, w["core"], 0.4), (100, w["core"], 0)], fx=39, fy=86)
    a.parts["neck"] = []
    a.parts["torso"] = [
        f'<path d="{body}" fill="{fill}" />',
        f'<g clip-path="{clip}"><ellipse cx="50" cy="97" rx="26" ry="22" fill="{belly}" />'
        f'<path d="M 40 81 C 52 78 60 82 66 92" fill="none" stroke="{w["deep"]}" stroke-opacity="0.34" stroke-width="3.4" stroke-linecap="round" filter="{doc.blur(1.6)}" />'
        f'<path d="M 97 74 C 99 88 94 98 98 114" fill="none" stroke="{w["deep"]}" stroke-opacity="0.4" stroke-width="7" filter="{doc.blur(2.6)}" /></g>']
    a.parts["neck"] = [f'<ellipse cx="70" cy="57" rx="8.4" ry="5.8" fill="{a._neck_fill()}" />']
    arm = "M 82 75 Q 90 97 62 99.5"
    hx, hy = 57, 99
    X = lambda v: (v - a.cx) / a.s
    Y = lambda v: (v - a.cy) / a.s
    a.add("front", f'<g clip-path="{clip}"><path d="{arm}" transform="translate(1 3)" fill="none" stroke="{w["deep"]}" stroke-opacity="0.5" stroke-width="15" stroke-linecap="round" filter="{doc.blur(1.8)}" /></g>')
    a.add("front", plump_hand(a, X(hx), Y(hy), 176, -1))
    sl = doc.radial("side-sleeve", 80, 80, 34, shirt_stops(shirt), fx=74, fy=68)
    a.add("front", f'<path d="{arm}" fill="none" stroke="{sl}" stroke-width="14.5" stroke-linecap="round" stroke-linejoin="round" />')
    a.add("front", f'<path d="M 79 76 Q 85 91.5 64 95.6" fill="none" stroke="{w["highlight"]}" stroke-opacity="0.4" stroke-width="2.8" stroke-linecap="round" filter="{doc.blur(0.9)}" />')
    return a


PROFS = {
    "2695": spec_health, "1f393": spec_student, "1f3eb": spec_teacher, "2696": spec_judge, "1f33e": spec_farmer,
    "1f373": spec_cook, "1f527": spec_mechanic, "1f3ed": spec_factory, "1f4bc": spec_office, "1f52c": spec_scientist,
    "1f4bb": spec_technologist, "1f3a4": spec_singer, "1f3a8": spec_artist, "2708": spec_pilot, "1f680": spec_astronaut,
    "1f692": spec_firefighter,
}
GENDERED = {"1f46e": spec_police, "1f575": spec_detective, "1f482": spec_guard, "1f477": spec_construction}

# role-specific hair so the three gender variants stay recognisably one family
ROLE_HAIR = {
    "man": dict(hair="dark", style="short"), "woman": dict(hair="chestnut", style="long"), "person": dict(hair="dark", style="bob"),
}


def register(REG, bust):
    def mk1(specfn, gender="person", **extra):
        def fn(doc, T):
            kw = dict(ROLE_HAIR[gender])
            kw.update(extra)
            return [bust(doc, T[0], gender=gender, outfit=specfn(), **kw)]
        return fn

    REG["1f977"] = mk1(spec_ninja)
    REG["1fac5"] = mk1(spec_crown)
    REG["1f934"] = mk1(spec_prince, "man", hair="chestnut")
    REG["1f478"] = mk1(spec_princess, "woman")
    REG["1f473"] = mk1(lambda: spec_turban(False))
    REG["1f473-200d-2642"] = mk1(lambda: spec_turban(True), "man", beard=True)
    REG["1f473-200d-2640"] = mk1(lambda: spec_turban(False), "woman")
    REG["1f472"] = mk1(spec_skullcap, "man")
    REG["1f9d5"] = mk1(spec_headscarf, "woman")
    for base, args in (("1f935", {}), ):
        REG["1f935"] = mk1(spec_tuxedo)
        REG["1f935-200d-2642"] = mk1(spec_tuxedo, "man")
        REG["1f935-200d-2640"] = mk1(spec_tuxedo, "woman", style="bun")
    REG["1f470"] = mk1(lambda: spec_veil("dress"))
    REG["1f470-200d-2642"] = mk1(lambda: spec_veil("tux"), "man")
    REG["1f470-200d-2640"] = mk1(lambda: spec_veil("dress"), "woman")
    REG["1f930"] = lambda doc, T: [pregnant_side(doc, T[0], "woman", "pink", "chestnut", "long")]
    REG["1fac3"] = lambda doc, T: [pregnant_side(doc, T[0], "man", "blue", "dark", "short", beard=True)]
    REG["1fac4"] = lambda doc, T: [pregnant_side(doc, T[0], "person", "green", "dark", "bob")]

    def mk(specfn, gender, **extra):
        def fn(doc, T):
            kw = dict(ROLE_HAIR[gender])
            kw.update(extra)
            return [bust(doc, T[0], gender=gender, outfit=specfn(), **kw)]
        return fn

    for cp, specfn in PROFS.items():
        REG[f"1f9d1-200d-{cp}"] = mk(specfn, "person")
        REG[f"1f468-200d-{cp}"] = mk(specfn, "man")
        REG[f"1f469-200d-{cp}"] = mk(specfn, "woman", **({"style": "bun"} if cp in ("1f3eb", "1f52c") else {}))
    for base, specfn in GENDERED.items():
        REG[base] = mk(specfn, "person")
        REG[f"{base}-200d-2642"] = mk(specfn, "man")
        REG[f"{base}-200d-2640"] = mk(specfn, "woman")
