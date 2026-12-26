"""Lane A: professions & role people (person-role subgroup).  Each role is a spec dict for gen_lane_A.bust():
   top   local extent above head centre (hat height)     pre(a) set shirt/collar/hair flags before layout
   post  draws garments/props after layout (Actor.p coordinates)   solo  kwargs for Actor.solo
"""
from lib_lane_A import *


# -------------------------------------------------------------------- props
def stethoscope(a):
    tube = HAIR["dark"]["mid"]
    # one tube round the neck: clipped at the shoulder line, where it passes behind, and run under the chest piece
    a.add("outfit", clip_group(a, a.torso_clip(), S(a, "M -8.4 18 C -14.4 33 -7 42 8.8 41.8 M 8.4 18 C 12.8 29 10.4 35 8.8 38.6", tube, 1.7)))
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
    glass = a.doc.linear(f"glass-{a.u}", a.X(x - 10), a.Y(y - 17), a.X(x + 10), a.Y(y + 8), [(0, "#FFFFFF", 0.95), (60, "#E3E9FA", 0.92), (100, "#C5CCE6", 0.94)])
    a.add("front", shadow(a, body, op=0.3))
    a.add("front", P(a, body, glass))
    clip = a.doc.clip(f"clip-flask-{a.u}", f'<path d="{a.p(body)}" />')
    liq = f"M {x - 8.6} {y + 1.2} C {x - 3} {y - 1} {x + 3} {y + 3} {x + 9} {y + 0.6} L {x + 12} {y + 9} L {x - 12} {y + 9} Z"
    a.add("front", clip_group(a, clip, P(a, liq, rg(a, "liq", liquid, x - 10, y - 1, x + 10, y + 8))))
    a.add("front", clip_group(a, clip, S(a, "".join(f"M {x + 2.8 + dy * 0.49 + 1} {y - 9 + dy} L {x + 2.8 + dy * 0.49 - w} {y - 9 + dy} " for dy, w in ((2.4, 2.6), (5.2, 3.8), (8.0, 2.6))),
                                         "#7F8CC4", 0.9, 0.8, cap="butt")))
    a.add("front", S(a, body, "#7F8CC4", 1.5, 0.95))
    a.add("front", S(a, f"M {x - 4.2} {y - 17} L {x + 4.2} {y - 17}", "#7F8CC4", 2.4))
    a.add("front", E(a, x - 2.4, y + 4, 1.1, 1.1, "#FFFFFF", ' fill-opacity="0.85"'))
    a.add("front", E(a, x + 2.6, y + 2.2, 0.8, 0.8, "#FFFFFF", ' fill-opacity="0.85"'))
    a.add("front", sheen_line(a, f"M {x - 1.0} {y - 14.5} L {x - 1.0} {y - 8}", "#FFFFFF", 1.2, 0.9))


def microphone(a):
    """Hand-held mic raised to the mouth: grille beside the chin, handle angled down to the hand at the chest."""
    gx, gy, gr = 13.6, 17.6, 5.8
    handle = bar(a, gx + 1.6, gy + 3.2, 24, 40, 4.4, rg(a, "mich", "slate", 14, 20, 27, 42))
    wand_arm(a, 22.6, 36.6, "")
    a.add("front", handle)
    wand_fist(a, 22.6, 36.6, -0.9)
    mic_ramp = {"metal": True, "highlight": "#F4F6FC", "core": "#B8C4E3", "falloff": "#7D8BB8", "deep": "#4D5882"}
    hx, hy = gx + 3.2, gy + 6.2   # neck of the handle; the ring lies square across it
    ux, uy = 24 - gx, 40 - gy
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    a.add("front", S(a, f"M {hx - uy * 4.4} {hy + ux * 4.4} L {hx + uy * 4.4} {hy - ux * 4.4}", "#92A0C4", 3.6, cap="butt"))
    a.add("front", S(a, f"M {hx - uy * 4.4 - ux * 0.5} {hy + ux * 4.4 - uy * 0.5} L {hx + uy * 4.4 - ux * 0.5} {hy - ux * 4.4 - uy * 0.5}", "#D4DDF2", 1.6, cap="butt"))
    a.add("front", E(a, gx, gy, gr, gr, rg(a, "micb", mic_ramp, gx - gr, gy - gr, gx + gr, gy + gr)))
    mclip = a.doc.clip(f"clip-mic-{a.u}", E(a, gx, gy, gr, gr, None))
    a.add("front", clip_group(a, mclip, E(a, gx, gy, gr, gr, "none", f' stroke="#5C678F" stroke-opacity="0.48" stroke-width="{f(1.7 * a.s)}"')))
    mesh = "".join(rot_path(f"M {-gr} {v} Q 0 {v * 2.1} {gr} {v} ", deg, 0, 0, gx, gy) for deg in (32, -58) for v in (-2.4, 0, 2.4))
    a.add("front", clip_group(a, mclip, S(a, mesh, "#4D5882", 0.7, 0.62, cap="butt")))
    a.add("front", E(a, gx - 2.1, gy - 2.4, 1.7, 1.2, "#FFFFFF", ' fill-opacity="0.72"'))
    a.add("front", sparkle(a, 27.5, 10.4, 3.0, "#FFF587"))
    a.add("front", sparkle(a, 29.6, 20.0, 1.7, "#FFFFFF", 0.9))


def palette_prop(a):
    d = "M -33 40 C -34 30 -22 25 -12 28 C -4 30 -1 36 -5 42 C -7.5 45.6 -11 44 -14 46 C -19 49.6 -32 48 -33 40 Z"
    d += " " + ellipse_path(-14.6, 38.6, -2.6, 2.4)   # wound the other way round, so it is a hole
    a.add("front", shadow(a, d, op=0.2))
    a.add("front", P(a, d, rg(a, "pal", "white", -34, 25, -1, 50)))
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
    a.add("front", E(a, -22.4, 33, 6.6, 6.6, rg(a, "mgl", "teal", -29, 26, -16, 40, shine=True), ' fill-opacity="0.55"'))
    a.add("front", sheen_line(a, "M -26.6 29.4 C -25 27.6 -23.2 27 -21.4 27", "#FFFFFF", 1.4, 0.9))


def shuriken(a):
    d = ("M 24 28 L 26.4 33.6 L 32 36 L 26.4 38.4 L 24 44 L 21.6 38.4 L 16 36 L 21.6 33.6 Z")
    a.add("front", shadow(a, d, op=0.25))
    a.add("front", P(a, d, lg(a, "shu", "silver", 16, 28, 32, 44)))
    a.add("front", P(a, "M 24 28 L 24 36 L 26.4 33.6 Z M 32 36 L 24 36 L 26.4 38.4 Z M 24 44 L 24 36 L 21.6 38.4 Z M 16 36 L 24 36 L 21.6 33.6 Z", "#5C678F", ' fill-opacity="0.38"'))
    a.add("front", E(a, 24, 36, 1.5, 1.5, "#5C678F"))


def board(a):
    # Rounded chalkboard shifted right (x <= 40.5 -> canvas <= 122) so bob/long hair never overlaps "A+"
    a.add("back", P(a, "M 14.2 -21.5 L 37.5 -21.5 Q 40.5 -21.5 40.5 -18.5 L 40.5 3.5 Q 40.5 6.5 37.5 6.5 L 14.2 6.5 Q 11.2 6.5 11.2 3.5 L 11.2 -18.5 Q 11.2 -21.5 14.2 -21.5 Z", rg(a, "bdfr", "brown", 11, -22, 41, 7)))
    a.add("back", P(a, "M 15.6 -19.0 L 36.2 -19.0 Q 38.1 -19.0 38.1 -17.1 L 38.1 2.1 Q 38.1 4.0 36.2 4.0 L 15.6 4.0 Q 13.7 4.0 13.7 2.1 L 13.7 -17.1 Q 13.7 -19.0 15.6 -19.0 Z", rg(a, "bdin", "green", 13, -19, 39, 4)))
    a.add("back", S(a, "M 22.4 -6.8 L 25.8 -12.6 L 29.2 -6.8 M 23.6 -8.7 L 28.0 -8.7", "#FFFFFF", 1.35, 0.94))
    a.add("back", S(a, "M 31.8 -9.7 L 36.2 -9.7 M 34.0 -11.9 L 34.0 -7.5", "#FFFFFF", 1.35, 0.94))


# -------------------------------------------------------------------- small garment and hat marks
def described(a, text):
    a.doc.desc = a.doc.desc.rstrip(".") + f"; {text}."


def on_shirt(a, xml):
    """Clip to the torso drawn slightly smaller: a second antialiased edge on the silhouette would thicken it."""
    d = map_path(a.torso_d(), lambda x, y: (x * 0.985, y + (0.5 if y < 40 else -0.5)))
    return clip_group(a, a.doc.clip(f"clip-shirt-{a.u}", f'<path d="{a.p(d)}" />'), xml)


def cut_base(a, d):
    """Keep the plain torso only inside d, so it leaves no fringe round a garment of another colour (spec 12.10).  Call it last."""
    a.build()
    a.parts["torso"][0] = clip_group(a, a.doc.clip(f"clip-base-{a.u}", f'<path d="{a.p(d)}" />'), a.parts["torso"][0])


def neckline_band(a, ramp, dip, flare):
    """Band round an open neckline, in the tone of the crew collar.  Goes under the neck."""
    a.add("neck", torso_overlay(a, neck_d(a.g["ry"], dip=dip + 2.0, flare=flare + 1.6), ramp_of(ramp)["deep"], ' fill-opacity="0.34"'))


def seam(a, d, ramp, w=0.8, op=0.5):
    """Tone-on-tone line on the shirt."""
    return on_shirt(a, S(a, d, ramp_of(ramp)["deep"], w, op, cap="butt"))


def jacket_front(a, ramp, v, spread, notch, op=0.5):
    """Outer lapel edges (collar point -> bottom of the V) and the front opening below them."""
    a.add("outfit", seam(a, "".join(f"M {sg * spread} 20.6 L {sg * notch[0]} {notch[1]} L {sg * 0.4} {v} " for sg in (-1, 1)) + f"M 0 {v} L 0 49", ramp, 0.8, op))


def gown_front(a, ramp, y, op=0.34):
    """Two facing bands that hang from the collar to the hem and meet at the opening."""
    deep = ramp_of(ramp)["deep"]
    a.add("outfit", on_shirt(a, P(a, f"M -9.4 20 L 0 {y} L 9.4 20 L 13.4 20 L 7 34 L 7 49 L -7 49 L -7 34 L -13.4 20 Z", deep, f' fill-opacity="{op}"')))
    a.add("outfit", seam(a, f"M 0 {y} L 0 49", ramp, 0.9, 0.7))


def flap_pocket(a, x, y, ramp, w=9.0, h=8.0, button=None):
    deep = ramp_of(ramp)["deep"]
    l, r_ = x - w / 2, x + w / 2
    a.add("outfit", on_shirt(a, P(a, f"M {l} {y} L {r_} {y} L {r_} {y + 2.4} L {x} {y + 3.8} L {l} {y + 2.4} Z", deep, ' fill-opacity="0.42"')))
    a.add("outfit", seam(a, f"M {l + 0.4} {y + 2.4} L {l + 0.4} {y + h - 1.4} Q {l + 0.4} {y + h} {l + 1.8} {y + h} L {r_ - 1.8} {y + h} Q {r_ - 0.4} {y + h} {r_ - 0.4} {y + h - 1.4} L {r_ - 0.4} {y + 2.4}", ramp))
    if button:
        a.add("outfit", E(a, x, y + 2.0, 0.9, 0.9, ramp_of(button)["core"]))


def shoulder_boards(a, ramp, stripes=0, stripe="#FFCF38", span=(0.32, 0.64)):
    """Straps lying on the shoulder: they follow the shoulder curve of the torso, whatever its width."""
    top, end = 21.0, float(a.torso_d().split()[5])
    hw = a.hw

    def at(t, off):
        u = 1 - t
        bx, by = (0, hw * 0.6, hw, hw), (top, top, top + (end - top) * 0.7, end)
        x, y = (u ** 3 * b[0] + 3 * u * u * t * b[1] + 3 * u * t * t * b[2] + t ** 3 * b[3] for b in (bx, by))
        dx, dy = (3 * (u * u * (b[1] - b[0]) + 2 * u * t * (b[2] - b[1]) + t * t * (b[3] - b[2])) for b in (bx, by))
        n = math.hypot(dx, dy)
        return x - dy / n * off, y + dx / n * off

    for sg in (-1, 1):
        q = lambda t, off: "{} {}".format(sg * at(t, off)[0], at(t, off)[1])
        ts = [span[0] + (span[1] - span[0]) * i / 6 for i in range(7)]
        d = "M " + " L ".join([q(t, -1) for t in ts] + [q(t, 4.6) for t in reversed(ts)]) + " Z"
        xs = sorted((sg * at(span[0], 0)[0], sg * at(span[1], 0)[0]))
        marks = "".join(S(a, f"M {q(t, -1)} L {q(t, 4.6)}", stripe, 1.1, cap="butt") for t in [span[1] - 0.05 - 0.08 * i for i in range(stripes)])
        a.add("outfit", on_shirt(a, P(a, d, rg(a, f"board{sg}", ramp, xs[0], 22, xs[1], 36, shine=False)) + marks))


def hat_marks(a, name, d, marks):
    """Marks clipped to one part of a hat, given that part's own path."""
    a.add("hat", clip_group(a, a.doc.clip(f"clip-{name}-{a.u}", f'<path d="{a.p(d)}" />'), marks))


HARDHAT_DOME = "M -19.5 -11.5 C -19.5 -26 -11 -32.5 0 -32.5 C 11 -32.5 19.5 -26 19.5 -11.5 Z"
CAP_DOME = "M -19 -10.5 C -19.5 -25 -10 -30 0 -30 C 10 -30 19.5 -25 19 -10.5 C 12 -13 -12 -13 -19 -10.5 Z"
STRAW_BRIM = "M -33 -11.4 C -33 -17 -12 -18.4 0 -18.4 C 12 -18.4 33 -17 33 -11.4 C 33 -6.6 14 -5 0 -5 C -14 -5 -33 -6.6 -33 -11.4 Z"
STRAW_CROWN = "M -18.4 -14 C -19 -26 -10.4 -32 0 -32 C 10.4 -32 19 -26 18.4 -14 C 10 -17.6 -10 -17.6 -18.4 -14 Z"
BERET = "M -20 -13 C -26 -22 -14 -32 2 -31.4 C 16 -31 28 -26 24 -17 C 22 -13 12 -11 2 -12.2 C -8 -13.6 -14 -12.4 -20 -13 Z"
FIRE_BRIM = "M -23 -10.4 C -12 -15.4 12 -15.4 23 -10.4 C 28 -7.6 27 -3.4 22 -3.8 C 12 -8.6 -12 -8.6 -22 -3.8 C -27 -3.4 -28 -7.6 -23 -10.4 Z"


def hardhat_ribs(a, ramp):
    deep = ramp_of(ramp)["deep"]
    hat_marks(a, "ribs", HARDHAT_DOME, "".join(S(a, f"M {sg * 6.4} -33 C {sg * 9.6} -28 {sg * 11} -20 {sg * 11.2} -11", deep, 1.2, 0.36, cap="butt") for sg in (-1, 1))
              + S(a, "M -20 -11.9 L 20 -11.9", deep, 1.4, 0.3, cap="butt"))


def cap_braid(a):
    a.add("hat", S(a, "M -15.4 -12.6 C -8 -14.2 8 -14.2 15.4 -12.6", ramp_of("gold")["core"], 1.6))
    for sg in (-1, 1):
        a.add("hat", E(a, sg * 15.4, -12.6, 1.4, 1.4, rg(a, f"braid{sg}", "gold", sg * 15.4 - 1.4, -14, sg * 15.4 + 1.4, -11.2)))


def bib_overalls(a):
    clip = a.torso_clip()
    g = rg(a, "denim", "blue", -14, 20, 14, 50)
    parts = [P(a, "M -12.6 31 L 12.6 31 L 15 52 L -15 52 Z", g),
             P(a, "M -12.6 31.2 L -7.8 31.2 L -6.4 20 L -11.3 20 Z", g), P(a, "M 12.6 31.2 L 7.8 31.2 L 6.4 20 L 11.3 20 Z", g),
             E(a, -9.6, 31.4, 1.7, 1.7, rg(a, "obt", "gold", -12, 29, -7, 34)), E(a, 9.6, 31.4, 1.7, 1.7, rg(a, "obt2", "gold", 7, 29, 12, 34)),
             P(a, "M -6.6 38.6 L 6.6 38.6 L 6.6 46 L -6.6 46 Z", ramp_of("blue")["deep"], ' fill-opacity="0.35"'),
             S(a, "M -11.4 33.4 L 11.4 33.4", "#FFCF38", 0.7, 0.8, cap="butt", extra=f' stroke-dasharray="{f(1.5 * a.s)} {f(0.9 * a.s)}"'),
             S(a, "M -6.6 40.4 L 6.6 40.4", ramp_of("blue")["deep"], 0.8, 0.5, cap="butt")]
    a.add("outfit", clip_group(a, clip, "".join(parts)))


# -------------------------------------------------------------------- role specs
def spec_health():
    def pre(a):
        a.shirt, a.collar = "white", "none"

    def post(a):
        inner_v(a, "teal", 19, 10)
        lapels(a, "white", 19, 16)
        jacket_front(a, "white", 38, 16, (6, 36.5), 0.8)
        skin_vneck(a, 11)
        stethoscope(a)
        red_cross(a, -19.5, 39.5, 4.2)
        described(a, "a white coat with lapels, a stethoscope and a red cross badge")
    return dict(top=27.5, pre=pre, post=post)


def spec_student():
    def pre(a):
        a.shirt, a.collar = "purple", "none"

    def post(a):
        inner_v(a, "white", 16, 8.6)
        skin_vneck(a, 4.6)
        gown_front(a, "purple", 34)
        collar_shirt(a, "white", 21)
        hat_mortar(a)
        a.add("hat", S(a, "M 22.5 -4.6 L 27.5 -4.6", ramp_of("gold")["deep"], 0.9, 0.7, cap="butt"))
        described(a, "a mortarboard with a gold tassel and a purple gown with darker facings")
    return dict(top=32, pre=pre, post=post)


def spec_teacher():
    def pre(a):
        a.shirt, a.collar = "green", "none"

    def post(a):
        board(a)
        inner_v(a, "white", 16, 8.6)
        skin_vneck(a, 4.6)
        collar_shirt(a, "white", 21)
        a.add("face", glasses(a))
        described(a, "round glasses, a white collar over a green top and a chalkboard marked A+")
    return dict(top=27.5, pre=pre, post=post)


def spec_judge():
    def pre(a):
        a.shirt, a.collar = "slate", "none"

    def post(a):
        gown_front(a, "slate", 30, 0.42)
        skin_vneck(a, 9)
        for sg in (-1, 1):
            d = f"M {sg * 2.0} 20 L {sg * 8.6} 20.4 L {sg * 7.6} 38 L {sg * 1.6} 33.4 Z"
            a.add("outfit", P(a, d, rg(a, f"jab{sg}", "white", -9, 20, 9, 38)))
            folds = f"M {sg * 1} 24.6 L {sg * 9} 24.8 M {sg * 1} 28.5 L {sg * 9} 29.4 M {sg * 1} 32.2 L {sg * 9} 33.4"
            a.add("outfit", clip_group(a, a.doc.clip(f"clip-jab{sg}-{a.u}", f'<path d="{a.p(d)}" />'), S(a, folds, "#A7B2DB", 0.7, 0.8, cap="butt")))
        gavel(a)
        described(a, "a dark robe with facings, white neck bands and a gavel")
    return dict(top=27.5, pre=pre, post=post)


def spec_farmer():
    def pre(a):
        a.shirt, a.collar = "orange", "crew"

    def post(a):
        bib_overalls(a)
        hat_straw(a)
        deep = ramp_of("gold")["deep"]
        # each ring leaves the crown on one side, runs round the front of the brim and returns to the other
        hat_marks(a, "brim", STRAW_BRIM, "".join(S(a, f"M -18.3 {y} A {rx} {ry} 0 1 0 18.3 {y}", deep, 0.8, 0.34, cap="butt")
                                                 for rx, ry, y in ((29.0, 4.7, -15.2), (24.4, 2.7, -13.3))))
        hat_marks(a, "crown", STRAW_CROWN, "".join(S(a, f"M -20 {y} C -10 {y - 3.4} 10 {y - 3.4} 20 {y}", deep, 0.8, 0.34) for y in (-20.4, -23.8, -27.2)))
        described(a, "a woven straw hat with a red band and stitched blue overalls")
    return dict(top=33, pre=pre, post=post)


def spec_cook():
    def pre(a):
        a.shirt, a.collar = "white", "none"

    def post(a):
        skin_vneck(a, 8)
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, P(a, "M -9 20 L 9 20 L 0 34 Z", rg(a, "kerchief", "pink", -9, 20, 9, 34)) +
                                   S(a, "M -5.4 20 Q -2.6 25 -0.8 31 M 5.4 20 Q 2.6 25 0.8 31", ramp_of("pink")["deep"], 0.9, 0.5)))
        a.add("outfit", clip_group(a, clip, "".join(S(a, f"M {sg * 8.6} 18 L {sg * 8.6} 52", "#A7B2DB", 1.0, 0.45) for sg in (-1, 1))))
        for sg in (-1, 1):
            for y in (36, 43):
                a.add("outfit", E(a, sg * 5.6, y, 1.5, 1.5, rg(a, f"cbt{sg}{y}", "blue", sg * 5.6 - 1.5, y - 1.5, sg * 5.6 + 1.5, y + 1.5)))
        hat_toque(a)
        described(a, "a pleated toque, a folded pink neckerchief and a double-breasted jacket")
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
        a.add("outfit", seam(a, "".join(f"M -2.2 {y} L 0.3 {y} M -0.3 {y + 1.3} L 2.2 {y + 1.3} " for y in (34, 36.6, 39.2, 41.8, 44.4)), "gold", 0.9, 0.55))
        a.add("outfit", P(a, "M -1 28.6 L 1 28.6 L 1.4 32 Q 0 33 -1.4 32 Z", ramp_of("gold")["falloff"]))
        flap_pocket(a, -14.5, 34.5, "blue")
        hat_cap(a, "orange")
        deep = ramp_of("orange")["deep"]
        hat_marks(a, "cap", CAP_DOME, S(a, "M 0 -28.9 C -6 -26 -9 -19 -9.4 -11 M 0 -28.9 C 6 -26 9 -19 9.4 -11", deep, 0.9, 0.42) + E(a, 0, -28.7, 2.4, 1.0, deep, ' fill-opacity="0.7"'))
        wrench(a, 25, 34, -42)
        described(a, "a panelled cap, zipped blue overalls with a chest pocket and a wrench")
    return dict(top=31, pre=pre, post=post)


def spec_factory():
    def pre(a):
        a.shirt, a.collar = "blue", "crew"

    def post(a):
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, P(a, "M -34 41 L 34 41 L 34 45 L -34 45 Z", "#FF8C24", ' fill-opacity="0.9"')))
        a.add("outfit", gear(a, -17.5, 34.5, 6.4, "gold"))
        flap_pocket(a, 16, 31, "blue", 9, 8)
        hat_hardhat(a, "orange")
        hardhat_ribs(a, "orange")
        described(a, "a ribbed hard hat and a work shirt with a gear badge and a chest pocket")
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
            a.add("outfit", torso_overlay(a, f"M {sg * 8.6} 20.2 L {sg * 15.5} 21 L {sg * 6.6} 38.6 L {sg * 3.4} 34 Z", rg(a, f"sl{sg}", "slate", -16, 20, 16, 40)))
        jacket_front(a, "slate", 41, 15.5, (6.6, 38.6), 0.75)
        a.add("outfit", E(a, 2.6, 44.6, 1.2, 1.2, ramp_of("slate")["deep"]))
        a.add("outfit", seam(a, "M 14 34.6 L 21.6 33.8", "slate", 1.6, 0.9))
        described(a, "a dark suit jacket with lapels, a white collar and a red tie")
    return dict(top=27.5, pre=pre, post=post)


def spec_scientist():
    def pre(a):
        a.shirt, a.collar = "white", "none"

    def post(a):
        inner_v(a, "green", 19, 10)
        lapels(a, "white", 19, 16)
        jacket_front(a, "white", 38, 16, (6, 36.5), 0.8)
        skin_vneck(a, 11)
        a.add("face", glasses(a))
        a.add("outfit", torso_overlay(a, "M -21.4 33 L -20 33 L -20 37 L -21.4 37 Z", ramp_of("blue")["core"]))
        a.add("outfit", torso_overlay(a, "M -23.6 36 L -14.4 36 L -14.4 37.6 L -23.6 37.6 Z", ramp_of("white")["falloff"]))
        a.add("outfit", seam(a, "M -23.2 37 L -23.2 43 Q -23.2 44.4 -21.8 44.4 L -16.2 44.4 Q -14.8 44.4 -14.8 43 L -14.8 37", "white", 0.8, 0.8))
        flask(a, 23.5, 38.5, "green")
        described(a, "a lab coat with a pen in the pocket and a graduated flask")
    return dict(top=27.5, pre=pre, post=post)


def spec_technologist():
    def pre(a):
        a.shirt, a.collar = "purple", "crew"

    def post(a):
        # an open laptop seen from behind the lid, both hands on the keyboard edge behind it
        yb = a.yb()
        top, hinge = yb - 24.6, yb - 3.2
        silver = {"metal": True, "highlight": "#F4F6FC", "core": "#D4DDF2", "falloff": "#A5B1D6", "deep": "#7483B0"}
        lid = (f"M -21.4 {hinge} L -20.6 {top + 3.2} Q -20.5 {top} -17.3 {top} L 17.3 {top} Q 20.5 {top} 20.6 {top + 3.2} L 21.4 {hinge} Z")
        base = f"M -26 {hinge} L 26 {hinge} C 26 {yb - 0.6} 25 {yb} 23 {yb} L -23 {yb} C -25 {yb} -26 {yb - 0.6} -26 {hinge} Z"
        k = SKIN[a.skin]
        for sg in (-1, 1):
            g = a.doc.radial(f"typing{sg}-{a.u}", a.X(sg * 22 - 2), a.Y(yb - 9), 11 * a.s, skin_stops(a.skin), fx=a.X(sg * 22 - 4), fy=a.Y(yb - 12))
            hand_d = "".join(f"M {sg * (x0)} {y0} L {sg * (x0 - 5.6)} {y0 + 1.2} " for x0, y0 in ((26.4, yb - 9.8), (26.8, yb - 6.6)))
            a.add("front", clip_group(a, a.torso_clip(), S(a, hand_d, ramp_of("purple")["deep"], 6.4, 0.4, extra=f' transform="translate({f(-0.8 * a.s)} {f(-0.8 * a.s)})" filter="{a.doc.blur(1.2)}"')))
            a.add("front", S(a, hand_d, g, 5.0))
            a.add("front", S(a, f"M {sg * 26.6} {yb - 8.2} L {sg * 22.6} {yb - 7.4}", k["edge"], 0.8, 0.45))
        a.add("front", shadow(a, lid, op=0.3))
        a.add("front", P(a, lid, lg(a, "lap", silver, -21, top, 21, yb)))
        a.add("front", E(a, 0, (top + hinge) / 2 + 0.4, 3.5, 3.5, "#F4F6FC", ' fill-opacity="0.95"'))
        a.add("front", P(a, base, lg(a, "lapbase", {"highlight": "#C5CEE8", "core": "#A5B1D6", "falloff": "#8391BE", "deep": "#6474A4"}, -26, hinge, 26, yb)))
        described(a, "both hands on an open silver laptop with a round mark on its lid")
    return dict(top=27.5, pre=pre, post=post)


def spec_singer():
    def pre(a):
        a.shirt, a.collar = "pink", "crew"

    def post(a):
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, star(a, -15, 38, 5.4, "#FFF587", 0.95) + sparkle(a, -6, 44, 2.4, "#FFFFFF", 0.9)))
        microphone(a)
        described(a, "a pink top with a star and a hand-held microphone with a mesh head")
    return dict(top=27.5, pre=pre, post=post)


def spec_artist():
    def pre(a):
        a.shirt, a.collar = "orange", "crew"

    def post(a):
        hat_beret(a, "red")
        hat_marks(a, "beret", BERET, S(a, "M -21 -13.4 C -14 -12.8 -8 -14 2 -12.6 C 12 -11.4 22 -13.4 25 -18", ramp_of("red")["deep"], 4.2, 0.4, cap="butt"))
        described(a, "a red beret with a headband, a paint-spotted smock, a palette and a brush")
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, E(a, 14, 33, 2.4, 1.6, "#2EA6FF", ' fill-opacity="0.85"') + E(a, 8, 41.6, 1.8, 1.4, "#3BD466", ' fill-opacity="0.85"')))
        palette_prop(a)
        paintbrush(a)
    return dict(top=34, pre=pre, post=post)


def wings_badge(a, x, y):
    """Straight pilot wings: two flat feathered bars either side of a small shield."""
    gold = ramp_of("gold")
    for sg in (-1, 1):
        d = f"M {x + sg * 1.4} {y - 2.4} L {x + sg * 11.6} {y - 2.4} C {x + sg * 11.4} {y - 0.4} {x + sg * 9.6} {y + 0.6} {x + sg * 7.4} {y + 0.7} C {x + sg * 6.4} {y + 1.8} {x + sg * 4} {y + 2.4} {x + sg * 1.4} {y + 2.4} Z"
        a.add("outfit", P(a, d, lg(a, f"wing{sg}", "gold", x - 11, y - 4, x + 11, y + 3)))
        a.add("outfit", S(a, f"M {x + sg * 2.4} {y - 0.2} L {x + sg * 9.4} {y - 0.5}", gold["deep"], 0.7, 0.55))
    a.add("outfit", P(a, f"M {x - 2.7} {y - 3.4} L {x + 2.7} {y - 3.4} L {x + 2.7} {y + 0.6} C {x + 2.7} {y + 2.6} {x + 1} {y + 3.6} {x} {y + 4.2} C {x - 1} {y + 3.6} {x - 2.7} {y + 2.6} {x - 2.7} {y + 0.6} Z", rg(a, "wingc", "gold", x - 3, y - 4, x + 3, y + 4)))
    a.add("outfit", S(a, f"M {x - 2.7} {y - 1.2} L {x + 2.7} {y - 1.2}", gold["deep"], 0.9, 0.6, cap="butt"))


def spec_pilot():
    def pre(a):
        a.shirt, a.collar = "white", "none"

    def post(a):
        inner_v(a, "white", 14, 8.6)
        skin_vneck(a, 8)
        collar_shirt(a, "white", 21)
        for sg in (-1, 1):   # white on white: the edge of each wing in the hem colour, kept inside the wing
            wing = f"M {sg * 3} 20 L {sg * 11} 20.6 L {sg * 6.6} 29.4 L {sg * 0.2} 24.4 Z"
            clip = a.doc.clip(f"clip-pcol{sg}-{a.u}", f'<path d="{a.p(wing)}" />')
            a.add("outfit", clip_group(a, clip, S(a, f"M {sg * 11} 20.6 L {sg * 6.6} 29.4 L {sg * 0.2} 24.4", ramp_of("white")["deep"], 1.9, 0.75)))
        tie(a, "slate", 22.5, 15, 3.4)
        shoulder_boards(a, "slate", stripes=3)
        wings_badge(a, -15.6, 40)
        hat_police(a)
        cap_braid(a)
        described(a, "a peaked cap with gold braid, striped shoulder boards and a wings badge")
    return dict(top=32.5, pre=pre, post=post)


def spec_astronaut():
    def pre(a):
        a.shirt, a.collar = "white", "none"
        a.smile_dy = 0.0

    def post(a):
        ring = rg(a, "ring", "silver", -22, 14, 22, 30)
        a.add("torso", torso_overlay(a, "M -36 27 C -18 19 18 19 36 27 L 36 41 C 16 30 -16 30 -36 41 Z", ring))
        a.add("neck", a.neck(dip=6.0, flare=12.4))
        a.add("outfit", torso_overlay(a, "M -36 27 C -18 19 18 19 36 27 L 36 31 C 18 23 -18 23 -36 31 Z", "#FFFFFF", ' fill-opacity="0.35"'))
        # patches
        # generic mission patches (no national flag): gold-rimmed star badge on the left, blue round patch on the right
        a.add("outfit", E(a, -19, 41, 4.4, 4.4, rg(a, "patchg", "gold", -23.4, 36.6, -14.6, 45.4)))
        a.add("outfit", E(a, -19, 41, 3.2, 3.2, rg(a, "patchb", "blue", -22.2, 37.8, -15.8, 44.2)))
        a.add("outfit", sparkle(a, -19, 41, 2.4, "#FFFFFF", 0.95))
        a.add("outfit", E(a, 18, 41, 3.4, 3.4, rg(a, "patch", "blue", 14, 37, 22, 45)))
        a.add("outfit", torso_overlay(a, "M -6.4 37 L 6.4 37 Q 8 37 8 38.6 L 8 44 Q 8 45.6 6.4 45.6 L -6.4 45.6 Q -8 45.6 -8 44 L -8 38.6 Q -8 37 -6.4 37 Z", rg(a, "panel", "slate", -8, 37, 8, 46)))
        for x, ramp in ((-4.4, "red"), (0, "gold"), (4.4, "green")):
            a.add("outfit", E(a, x, 41.3, 1.5, 1.5, ramp_of(ramp)["core"]))
        described(a, "a white space suit with a glass helmet, a control panel and mission patches")
        # glass bubble
        glass = a.doc.radial(f"glass-{a.u}", a.X(-6), a.Y(-12), 30 * a.s, [(0, "#FFFFFF", 0.46), (45, "#BFE9FF", 0.20), (100, "#9CA8FF", 0.14)],
                             fx=a.X(-10), fy=a.Y(-18), shine=True)
        a.add("hat", E(a, 0, -1.0, 25.6, 29.0, glass))
        helmet = lg(a, "rimb", "silver", -25, -30, 25, 26)
        a.add("hat", S(a, "M -12 24.6 C -21 19 -25.4 9 -25.4 -1 C -25.4 -17 -14 -29.6 0 -29.6 C 14 -29.6 25.4 -17 25.4 -1 C 25.4 9 21 19 12 24.6", helmet, 3.4))
        a.add("hat", S(a, "M -13.6 24 Q 0 30.6 13.6 24", helmet, 4.6))
        a.add("hat", P(a, "M -22 -13 C -19 -21 -12 -25 -4 -25.6 C -10 -23 -15 -18 -17 -10 Z", "#FFFFFF", ' fill-opacity="0.7"'))
        a.add("hat", E(a, 16, 12, 2.6, 4.6, "#FFFFFF", ' fill-opacity="0.35" transform="rotate(24 {} {})"'.format(f(a.X(16)), f(a.Y(12)))))
        cut_base(a, "M -36 40 C -16 29 16 29 36 40 L 36 60 L -36 60 Z")
    return dict(top=32, pre=pre, post=post)


def spec_firefighter():
    def pre(a):
        a.shirt, a.collar = "orange", "crew"

    def post(a):
        clip = a.torso_clip()
        a.add("outfit", clip_group(a, clip, P(a, "M -36 37 L 36 37 L 36 40.4 L -36 40.4 Z", "#FFF4EA", ' fill-opacity="0.9"') +
                                   P(a, "M -36 44 L 36 44 L 36 47.4 L -36 47.4 Z", "#FFF4EA", ' fill-opacity="0.9"')))
        a.add("outfit", clip_group(a, clip, S(a, "M -36 38.7 L 36 38.7 M -36 45.7 L 36 45.7", ramp_of("silver")["falloff"], 1.1, 0.9, cap="butt")))
        a.add("outfit", seam(a, "M 0 27 L 0 49", "orange", 1.0, 0.7))
        hat_helmet_fire(a)
        deep = ramp_of("red")["deep"]
        # one crease under the shield, leaving the brim where the dome does
        hat_marks(a, "firebrim", FIRE_BRIM, S(a, "M -22 -11 C -13 -13 -7 -12.3 0 -12.3 C 7 -12.3 13 -13 22 -11", deep, 1.4, 0.5, cap="butt"))
        a.add("hat", S(a, "M -6 -22.2 L 6 -22.2 L 6 -17.8 C 6 -16.2 3.8 -15.4 0 -14.8 C -3.8 -15.4 -6 -16.2 -6 -17.8 Z", ramp_of("gold")["deep"], 0.9, 0.6))
        described(a, "a red helmet with a gold shield and a coat with reflective bands")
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
        a.add("outfit", star(a, -14, 38.6, 2.5, ramp_of("gold")["deep"], 0.7))
        flap_pocket(a, 14, 34, "blue", 9.4, 8.4, button="gold")
        shoulder_boards(a, "gold")
        hat_police(a)
        cap_braid(a)
        described(a, "a peaked cap with gold braid, gold shoulder boards and a star badge")
    return dict(top=33, pre=pre, post=post)


def hat_fedora(a):
    a.add("hat", hat_shadow(a, "M -20 -12 L 20 -12 L 20 -20 L -20 -20 Z"))
    a.add("hat", P(a, "M -31 -9.4 C -31 -15 -14 -17 0 -17 C 14 -17 31 -15 31 -9.4 C 31 -5.6 15 -4.4 0 -4.4 C -15 -4.4 -31 -5.6 -31 -9.4 Z", rg(a, "fbr", "brown", -31, -17, 31, -4)))
    a.add("hat", P(a, "M -18.4 -11.6 C -19.4 -26 -11 -33 -3 -32 C -1 -29.6 1 -29.6 3 -32 C 11 -33 19.4 -26 18.4 -11.6 C 8 -14.4 -8 -14.4 -18.4 -11.6 Z", rg(a, "fcr", "brown", -19, -33, 19, -11)))
    a.add("hat", P(a, "M -18.6 -16.4 C -8 -19 8 -19 18.6 -16.4 L 18.4 -12.4 C 8 -15 -8 -15 -18.4 -12.4 Z", "#26111F", ' fill-opacity="0.78"'))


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
        jacket_front(a, "brown", 41, 18, (7.8, 40), 0.6)
        a.add("outfit", E(a, 2.8, 44.6, 1.3, 1.3, ramp_of("brown")["deep"]))
        hat_fedora(a)
        magnifier(a)
        described(a, "a fedora, a buttoned trench coat and a magnifying glass")
    return dict(top=34, pre=pre, post=post)


def bearskin(a):
    """Tall bearskin, higher than it is wide, pulled down to just above the eyes.  Its edge is a row of uneven fur tufts."""
    top = [(21.2 * math.cos(t), -32.0 - 19.6 * math.sin(t)) for t in (math.pi * (1 - i / 15) for i in range(16))]
    ring = [(-20.6, -7.0), (-21.2, -15), (-21.5, -23.5)] + top + [(21.5, -23.5), (21.2, -15), (20.6, -7.0)]
    d = f"M {f(ring[0][0])} {f(ring[0][1])}"
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(ring, ring[1:])):
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        n, out = math.hypot(mx, my + 24) or 1, (2.2, 1.4, 1.9, 1.2)[i % 4]
        d += f" Q {f(mx + mx / n * out)} {f(my + (my + 24) / n * out)} {f(x1)} {f(y1)}"
    d += " C 11 -11.4 -11 -11.4 -20.6 -7 Z"
    a.add("hat", hat_shadow(a, "M -18 -9 L 18 -9 L 18 -18 L -18 -18 Z"))
    a.add("hat", P(a, d, rg(a, "bear", "slate", -23, -53, 23, -7)))


def spec_guard():
    def pre(a):
        a.shirt, a.collar = "red", "crew"
        a.hair_top = -9.0

    def post(a):
        bearskin(a)
        plume_d = "M 18.8 -13.6 C 25.4 -18 28 -26.6 25.2 -34.6 C 20.8 -31.4 17.6 -22.8 17.4 -14.4 Z"
        a.add("hat", P(a, plume_d, rg(a, "plume", "red", 15, -34, 26, -14)))
        # stand collar with a gold edge
        col = "M -10.6 18 L 10.6 18 L 11.6 26.4 C 6 28.6 -6 28.6 -11.6 26.4 Z"
        a.add("outfit", P(a, col, rg(a, "stand", "slate", -12, 18, 12, 28)))
        a.add("outfit", S(a, "M -11.6 26.4 C -6 28.6 6 28.6 11.6 26.4", ramp_of("gold")["core"], 1.3))
        buttons(a, "gold", (32.4, 38), -4.6, 1.5)
        buttons(a, "gold", (32.4, 38), 4.6, 1.5)
        a.add("outfit", seam(a, "M 0 28 L 0 49", "red", 0.9, 0.6))
        shoulder_boards(a, "gold", span=(0.47, 0.76))
        yb = a.yb()
        a.add("outfit", torso_overlay(a, f"M -40 {yb - 6.4} L 40 {yb - 6.4} L 40 {yb + 2} L -40 {yb + 2} Z", rg(a, "gbelt", "white", -36, yb - 6, 36, yb)))
        a.add("outfit", P(a, f"M -4.4 {yb - 6.4} L 4.4 {yb - 6.4} L 4.4 {yb} L -4.4 {yb} Z", rg(a, "gbuckle", "gold", -5, yb - 7, 5, yb)))
        cut_base(a, f"M -60 0 L 60 0 L 60 {yb - 5.2} L -60 {yb - 5.2} Z")
        described(a, "a tall bearskin hat with a red plume, a scarlet tunic with a dark stand collar, gold shoulder straps and a white belt")
    return dict(top=54, pre=pre, post=post)


def spec_construction():
    def pre(a):
        a.shirt, a.collar = "blue", "crew"

    def post(a):
        clip = a.torso_clip()
        vest = rg(a, "vest", "orange", -34, 20, 34, 50)
        a.add("outfit", clip_group(a, clip, P(a, "M -34 52 L -34 18 L -10.6 18 L -10.6 20 L -5 26 L -5 52 Z M 34 52 L 34 18 L 10.6 18 L 10.6 20 L 5 26 L 5 52 Z", vest) +
                                   P(a, "M -34 37 L -5 37 L -5 40.4 L -34 40.4 Z M 34 37 L 5 37 L 5 40.4 L 34 40.4 Z", "#FFF4EA", ' fill-opacity="0.92"')))
        a.add("outfit", clip_group(a, clip, P(a, "M -17 20 L -13.4 20 L -13.4 37 L -17 37 Z M 17 20 L 13.4 20 L 13.4 37 L 17 37 Z", "#FFF4EA", ' fill-opacity="0.92"')))
        hat_hardhat(a, "gold")
        hardhat_ribs(a, "gold")
        described(a, "a ribbed hard hat and an orange safety vest with reflective tapes")
        cut_base(a, "M -11.8 14 L 11.8 14 L 11.8 20.4 L 6 26.6 L 6 60 L -6 60 L -6 26.6 L -11.8 20.4 Z")
    return dict(top=33, pre=pre, post=post)


def spec_ninja():
    def pre(a):
        a.shirt, a.collar, a.style = "slate", "none", "none"
        a.hide_ears = True

    def post(a):
        hood = rg(a, "hood", "slate", -22, -25, 22, 24)
        a.add("outfit", E(a, 0, 21, 10.6, 6.6, hood))
        outer = "M -18.8 4 C -19.8 -18 -10 -25 0 -25 C 10 -25 19.8 -18 18.8 4 C 18.2 14.4 10 24.4 0 24.4 C -10 24.4 -18.2 14.4 -18.8 4 Z"
        slit = "M -9.6 -4.4 L 9.6 -4.4 C 12.8 -4.4 14.6 -2.4 14.6 0.4 C 14.6 3.2 12.8 5.4 9.6 5.4 L -9.6 5.4 C -12.8 5.4 -14.6 3.2 -14.6 0.4 C -14.6 -2.4 -12.8 -4.4 -9.6 -4.4 Z"
        a.add("hat", f'<path d="{a.h(outer + " " + slit)}" fill="{hood}" fill-rule="evenodd" />')
        for d in ("M 17 -9.4 C 24 -8.4 29 -4.4 31 2.2 L 27.6 3.2 C 26 -0.8 22 -3.8 17 -4.8 Z", "M 17 -7.4 C 23.4 -3 27.4 2.6 27.4 9.6 L 24 9 C 23.8 4.4 20.4 0.4 16 -2.2 Z"):
            a.add("hat", P(a, d, rg(a, "tail", "red", 16, -10, 31, 10)))
        a.add("hat", P(a, "M -18.6 -5.4 C -10 -8.6 10 -8.6 18.6 -5.4 L 18.8 -11.2 C 10 -14.4 -10 -14.4 -18.8 -11.2 Z", rg(a, "hband", "red", -19, -14, 19, -5)))
        a.add("hat", E(a, 17.4, -7.4, 2.4, 2.4, ramp_of("red")["deep"]))
        a.add("outfit", seam(a, "M -13 21 L 8 42 M 13 21 L 3 37", "slate", 1.6, 0.9))
        a.add("outfit", torso_overlay(a, "M -34 41 L 34 41 L 34 45.4 L -34 45.4 Z", rg(a, "belt", "red", -34, 40, 34, 46)))
        shuriken(a)
        described(a, "a dark hood with a red headband, a wrapped jacket and a throwing star")
    return dict(top=27.5, pre=pre, post=post)


def spec_crown():
    def pre(a):
        a.shirt, a.collar = "purple", "crew"

    def post(a):
        hat_crown(a, "gold", 13.5, -21.5, True, 11.0)
        a.add("outfit", torso_overlay(a, "M -34 52 L 34 52 L 34 40 C 14 44 -14 44 -34 40 Z", rg(a, "ermine", "white", -34, 40, 34, 52)))
        # tails sit on the middle of the band, which narrows toward the centre
        for x, tilt in ((-26, -10), (-17.6, 7), (-9, -6), (0, 5), (8.8, -7), (17.4, 8), (26, -6)):
            y = 45.4 - (x / 26) ** 2 * 1.3
            a.add("outfit", on_shirt(a, P(a, rot_path("M 0 -1.8 C 1.2 -0.8 1.5 1.5 0 1.6 C -1.5 1.5 -1.2 -0.8 0 -1.8 Z", tilt, 0, 0, x, y), PLUM)))
        described(a, "a jewelled gold crown and a purple robe with an ermine hem")
        a.add("front", sparkle(a, 27, 21, 3.4, "#FFF587"))
        a.add("front", sparkle(a, -29, 30, 2.4, "#FFFFFF", 0.9))
        cut_base(a, "M -36 10 L 36 10 L 36 41.2 C 14 45 -14 45 -36 41.2 Z")
    return dict(top=34, pre=pre, post=post)


def spec_prince():
    def pre(a):
        a.shirt, a.collar = "red", "none"
        a.rb, a.hem_curve = 9.5, 1.4

    def post(a):
        yb = a.yb()
        cape_d = (f"M -36.5 {yb - 8.5} L -33 26 C -24 14 24 14 33 26 L 36.5 {yb - 8.5} "
                  f"Q 37 {yb} 28.5 {yb} Q 0 {yb - 2.0} -28.5 {yb} Q -37 {yb} -36.5 {yb - 8.5} Z")
        a.add("back", P(a, cape_d, rg(a, "cape", "purple", -37, 14, 37, yb)))
        skin_vneck(a, 8)
        collar_shirt(a, "white", 21)
        # the opening and its buttons lie under the sash
        a.add("outfit", seam(a, "M 0 27 L 0 50", "red", 0.9, 0.6))
        buttons(a, "gold", (31, 37, 43.4), 0.0, 1.6)
        a.add("outfit", torso_overlay(a, "M -16 21.5 L -9 21 L 36 53.1 L 36 54 L 12 54 Z", lg(a, "sash", "gold", -16, 21, 26, 54)))
        a.add("outfit", seam(a, "M -14 21.6 L 14.6 52 M -10.8 21.4 L 34 53.4", "gold", 0.9, 0.45))
        shoulder_boards(a, "gold")
        hat_crown(a, "gold", 11.6, -22, True, 9.4)
        described(a, "a gold crown, a purple cape and a red tunic with a gold sash and shoulder boards")
    return dict(top=33, pre=pre, post=post)


def spec_princess():
    def pre(a):
        a.shirt, a.collar = "pink", "none"
        a.hair, a.style = "blonde", "long"

    def post(a):
        neckline_band(a, "pink", 6.8, 12.2)
        a.add("neck", a.neck(dip=6.8, flare=12.2))
        for i in (0, 1, 2, 3, 5, 6, 7, 8):
            x = -10.6 + i * 2.65
            y = 25.6 + 2.6 * (1 - ((x / 10.6) ** 2)) * 1.0
            a.add("outfit", E(a, x, y, 1.15, 1.15, "#FFFFFF"))
        a.add("outfit", E(a, 0, 29.3, 1.8, 1.8, rg(a, "pgem", "blue", -2, 27.5, 2, 31.5)))
        a.add("outfit", torso_overlay(a, "M -34 52 L -34 44 C -14 41 14 41 34 44 L 34 52 Z", rg(a, "skirt", "pink", -34, 40, 34, 52)))
        hat_crown(a, CROWN_TIP, 10.6, -21, True, 8.6)
        described(a, "a small jewelled gold crown, long blonde hair and a pink gown with a pearl necklace and a blue gem")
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
        described(a, "an orange wrapped turban with a red jewel" + (", a full beard" if beard else "") + " and a teal top")
    return dict(top=40, pre=pre, post=post)


def spec_skullcap():
    def pre(a):
        a.shirt, a.collar = "red", "none"
        a.hide_hair = True

    def post(a):
        skin_vneck(a, 7)
        a.add("outfit", torso_overlay(a, "M -8.6 20 L -2 20.4 L -2 30 Z M 8.6 20 L 2 20.4 L 2 30 Z", rg(a, "mand", "gold", -9, 20, 9, 30)))
        a.add("outfit", seam(a, "M 0 28 L 0 49", "red", 0.9, 0.6))
        a.add("outfit", "".join(S(a, f"M -5.4 {y} L 5.4 {y}", ramp_of("gold")["core"], 1.3) for y in (33, 39, 45)))
        buttons(a, "gold", (33, 39, 45), 0.0, 1.5)
        dome = "M -19 -5.6 C -20.4 -22 -10 -29.4 0 -29.4 C 10 -29.4 20.4 -22 19 -5.6 C 11 -8.6 -11 -8.6 -19 -5.6 Z"
        a.add("hat", hat_shadow(a, "M -19 -9 L 19 -9 L 19 -20 L -19 -20 Z"))
        a.add("hat", P(a, dome, rg(a, "scap", "slate", -20, -30, 20, -5)))
        clip = a.doc.clip(f"clip-scap-{a.u}", f'<path d="{a.h(dome)}" />')
        a.add("hat", clip_group(a, clip, S(a, "M 0 -29 C -6 -22 -9.4 -14 -10.4 -6 M 0 -29 C 6 -22 9.4 -14 10.4 -6", "#FFCF38", 1.3, 0.9)))
        a.add("hat", E(a, 0, -30.2, 2.6, 2.6, rg(a, "sbtn", "red", -3, -33, 3, -27)))
        described(a, "a skullcap with gold piping and a red jacket with gold frog fastenings")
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
        drape = a.doc.clip(f"clip-drape-{a.u}", f'<path d="{a.p(outer + " " + face)}" clip-rule="evenodd" />')
        # a fold that leaves the left edge and follows the cloth down into the hem
        fold = "M -25 17 C -21 26 -17 34 -8 43"
        deep = ramp_of("teal")["deep"]
        a.add("hat", clip_group(a, drape, S(a, fold, deep, 4.6, 0.34, extra=f' filter="{a.doc.blur(1.4)}"') +
                                S(a, "M 24 19 C 22 27 17 34 9 43", deep, 3.6, 0.22, extra=f' filter="{a.doc.blur(1.4)}"')))
        described(a, "a teal headscarf draped over the shoulders of a blue top")
    return dict(top=30, pre=pre, post=post)


def tux_front(a):
    for sg in (-1, 1):
        a.add("outfit", torso_overlay(a, f"M {sg * 9.6} 20.2 L {sg * 16.4} 21.2 L {sg * 5.6} 40 L {sg * 2.6} 38 Z", rg(a, f"tl{sg}", "slate", -17, 20, 17, 40)))
    jacket_front(a, "slate", 41, 16.4, (5.6, 40), 0.75)
    a.add("outfit", E(a, 2.6, 44.6, 1.2, 1.2, ramp_of("slate")["deep"]))
    a.add("outfit", E(a, 0, 32, 0.9, 0.9, ramp_of("slate")["falloff"]))


def spec_tuxedo(bow="red"):
    def pre(a):
        a.shirt, a.collar = "slate", "none"

    def post(a):
        inner_v(a, "white", 19, 9.6)
        skin_vneck(a, 8)
        collar_shirt(a, "white", 21)
        tux_front(a)
        bowtie(a, bow, 24.4)
        a.add("outfit", torso_overlay(a, "M 14 33 L 20 33 L 20.6 36.4 L 13.6 36.4 Z", rg(a, "poc", "pink", 13, 33, 21, 37)))
        a.add("outfit", seam(a, "M 13 36.6 L 21.2 36.2", "slate", 1.6, 0.9))
        described(a, "a tuxedo with a bow tie, a shirt stud and a pocket square")
    return dict(top=27.5, pre=pre, post=post)


def veil_shape(a):
    veil_ramp = {"highlight": "#FAF9FF", "core": "#E0E6F7", "falloff": "#B5C0E4", "deep": "#8D9BCE"}
    g = rg(a, "veil", veil_ramp, -32, -31, 32, 46)
    vd = "M -21.4 -4 C -22 -26 -10 -31 0 -31 C 10 -31 22 -26 21.4 -4 C 22 8 25 24 30 41 C 14 46 -14 46 -30 41 C -25 24 -22 8 -21.4 -4 Z"
    vclip = a.doc.clip(f"clip-veil-{a.u}", f'<path d="{a.p(vd)}" />')
    a.add("back", P(a, vd, g, ' fill-opacity="0.92"'))
    a.add("back", clip_group(a, vclip, P(a, vd, "none", f' stroke="#8695C9" stroke-opacity="0.45" stroke-width="{f(2.2 * a.s)}"')))
    a.add("back", clip_group(a, vclip, sheen_line(a, "M 22 8 C 23 20 25 30 27 38", "#9CA8D8", 1.4, 0.45)))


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
            tux_front(a)
            bowtie(a, "pink", 24.4)
        else:
            neckline_band(a, "white", 6.8, 12.2)
            a.add("neck", a.neck(dip=6.8, flare=12.2))
            a.add("outfit", torso_overlay(a, "M -34 52 L -34 46 C -14 42 14 42 34 46 L 34 52 Z", "#FFFFFF", ' fill-opacity="0.5"'))
            hem = lambda x: 46.6 - 3 * (1 - (x / 34) ** 2)
            lace = f"M -30 {hem(-30)} " + " ".join(f"Q {x + 2} {hem(x + 2) + 2.6} {x + 4} {hem(x + 4)}" for x in range(-30, 30, 4))
            a.add("outfit", seam(a, lace, "white", 0.8, 0.8))
        # flower crown on the veil line
        for i, (x, y, col) in enumerate([(-12, -17, "pink"), (-6.4, -22, "gold"), (0.4, -24, "pink"), (7, -22, "gold"), (12.6, -17, "pink")]):
            g = rg(a, f"fl{i}", col, x - 3.4, y - 3.4, x + 3.4, y + 3.4, shine=False)
            petals = [(x + 1.95 * math.cos(math.radians(72 * k - 90 + i * 17)), y + 1.95 * math.sin(math.radians(72 * k - 90 + i * 17))) for k in range(5)]
            a.add("hat", "".join(E(a, px, py, 1.6, 1.6, g) for px, py in petals))
            a.add("hat", E(a, x, y, 1.2, 1.2, "#FFFAD1"))
        described(a, "a sheer veil under a crown of five-petalled flowers and " + ("a tuxedo with a pink bow tie" if kind == "tux" else "a white dress with a scalloped lace hem"))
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
    if beard:   # face_xml ignores the beard's mouth drop, which left the moustache covering the smile
        hw_, sy_, *tail_ = a.g["smile"]
        a.g = {**a.g, "smile": (hw_, sy_ + a.smile_dy, *tail_)}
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
    # the near ear sits at the back of the head; the nose breaks the outline at the front
    a.parts["hair"].append(a.ell(15.4, 3.2, 3.3, 4.4, a._ear_fill(), head=True))
    nose = a.ell(-16.9, 5.0, 2.7, 2.3, a.skin_fill(), head=True)
    if beard:   # with no ear on the far side, hair and beard met in a point that let the background through
        a.parts["hair"].append(a.path("M -17.5 -5 C -17.6 -2 -17.55 0.5 -17.3 2.6 L -15.8 3.8 C -16.5 1 -16.7 -1.5 -16.4 -5 Z", a.hair_fill(), head=True))
    a.parts["hair" if beard else "head"].append(nose)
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
    arm, forearm = "M 82 75 Q 90 97 62 99.5", "M 84.4 85.6 Q 83.4 97.6 62 99.5"
    hx, hy = 57, 99
    X = lambda v: (v - a.cx) / a.s
    Y = lambda v: (v - a.cy) / a.s
    a.add("front", f'<g clip-path="{clip}"><path d="{forearm}" transform="translate(1 3)" fill="none" stroke="{w["deep"]}" stroke-opacity="0.5" stroke-width="15" stroke-linecap="round" filter="{doc.blur(1.8)}" /></g>')
    a.add("front", plump_hand(a, X(hx), Y(hy), 176, -1))
    # one garment, one gradient (spec 15.7): the shoulder dissolves into the shirt and only the lower arm casts a shadow
    dusk = doc.linear("side-sleeve", 85, 80, 58, 102, [(0, w["deep"], 0), (100, w["deep"], 0.5)])
    for paint in (fill, dusk):
        a.add("front", f'<path d="{arm}" fill="none" stroke="{paint}" stroke-width="14.5" stroke-linecap="round" stroke-linejoin="round" />')
    described(a, f"a {shirt} top, turned to the left, with one hand resting on the round belly")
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
