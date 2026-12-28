"""Lane A outfit / headwear / prop kit built on scripts/people/core.py.

All drawing happens in actor-local coordinates (head centre = 0,0; chin at +21 for adults, torso
base at a.yb()) and is baked to absolute coordinates through Actor.p()/hp(), so every gradient
stays userSpaceOnUse.  Outfits are functions `fn(a)`; they add SVG to Actor.parts
('torso' under the neck, 'outfit' over neck/under head, 'hat' above hair, 'front' over everything).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *  # noqa: F401,F403
from core import f, mix, INK, PLUM, WARDROBE, HAIR, SKIN, shirt_stops, hair_stops, skin_stops  # explicit for linters


# ------------------------------------------------------------------ drawing primitives
def ramp_of(r):
    return WARDROBE[r] if isinstance(r, str) else r


def rg(a, name, ramp, x0, y0, x1, y1, grow=0.95, shine=None):
    """Radial ramp across a local bbox, lit from the upper left; only glass and metal ramps show a hotspot there."""
    w, h = x1 - x0, y1 - y0
    if not (shines(ramp) if shine is None else shine):
        return a.doc.linear(f"{name}-{a.u}", a.X(x0 + 0.1 * w), a.Y(y0 + 0.1 * h), a.X(x1 - 0.1 * w), a.Y(y1 - 0.1 * h), lit_stops(ramp_of(ramp)))
    r = max(w, h) * grow
    return a.doc.radial(f"{name}-{a.u}", a.X(x0 + 0.42 * w), a.Y(y0 + 0.40 * h), r * a.s, shirt_stops(ramp_of(ramp)),
                        fx=a.X(x0 + 0.18 * w), fy=a.Y(y0 + 0.08 * h), shine=shines(ramp) if shine is None else shine)


def lg(a, name, ramp, x0, y0, x1, y1):
    """Diagonal 135deg linear ramp across a bbox (hard goods / metals)."""
    return a.doc.linear(f"{name}-{a.u}", a.X(x0), a.Y(y0), a.X(x1), a.Y(y1), shirt_stops(ramp_of(ramp)))


def P(a, d, fill, extra=""):
    return f'<path d="{a.p(d)}" fill="{fill}"{extra} />'


def E(a, x, y, rx, ry, fill, extra=""):
    return a.ell(x, y, rx, ry, fill, extra)


def S(a, d, color, w, op=None, cap="round", extra=""):
    o = f' stroke-opacity="{op}"' if op is not None else ""
    return (f'<path d="{a.p(d)}" fill="none" stroke="{color}" stroke-width="{f(w * a.s)}" stroke-linecap="{cap}" '
            f'stroke-linejoin="round"{o}{extra} />')


def shadow(a, d, color="#2D1236", op=0.22, std=1.6, dy=1.4, on="torso"):
    """Soft chromatic contact shadow = the shape shifted down-right and blurred, clipped to the receiving surface
    ('torso' or 'hair') so it never spills outside the figure (spec 12.8)."""
    sd = map_path(d, lambda x, y: (a.cx + (x + 0.5) * a.s, a.cy + (y + dy) * a.s), a.s, a.s)
    if on == "hair":
        clip = a.doc.clip(f"clip-haircap-{a.u}", f'<path d="{a.h(HAIR_PATHS["cap_short" if a.style == "short" else "back_cap"])}" />')
    else:
        clip = a.torso_clip()
    return f'<g clip-path="{clip}"><path d="{sd}" fill="{color}" fill-opacity="{op}" filter="{a.doc.blur(std)}" /></g>'


def hand(a, x, y, r=5.0):
    """A small skin-toned fist/hand ball holding a prop (same ramp as the actor's skin)."""
    k = SKIN[a.skin]
    g = a.doc.radial(f"hand-{a.u}", a.X(x - r * 0.3), a.Y(y - r * 0.4), r * 1.7 * a.s, skin_stops(a.skin),
                     fx=a.X(x - r * 0.6), fy=a.Y(y - r * 0.9))
    return E(a, x, y, r, r * 1.1, g)


def hair_grad(a, hair=None):
    return a.hair_fill()


def sparkle(a, x, y, r, fill="#FFF587", op=0.95):
    d = (f"M {x} {y - r} Q {x + r * 0.16} {y - r * 0.16} {x + r} {y} Q {x + r * 0.16} {y + r * 0.16} {x} {y + r} "
         f"Q {x - r * 0.16} {y + r * 0.16} {x - r} {y} Q {x - r * 0.16} {y - r * 0.16} {x} {y - r} Z")
    return P(a, d, fill, f' fill-opacity="{op}"')


def glasses(a, color=PLUM, w=1.3):
    """Round glasses on the face (head coords)."""
    a.brows = False   # the rims are the dark bar over each eye
    ex, ey, _, _ = a.g["eye"]
    out = []
    for sg in (-1, 1):
        cx, cy = a.hp(sg * ex, ey)
        r = 5.6 * a.s * a.kx
        out.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(r)}" ry="{f(r * 0.95)}" fill="#FFFFFF" fill-opacity="0.12" '
                   f'stroke="{color}" stroke-width="{f(w * a.s)}" />')
    bx1, by1 = a.hp(-ex + 5.5, ey - 0.4)
    bx2, by2 = a.hp(ex - 5.5, ey - 0.4)
    out.append(f'<path d="M {f(bx1)} {f(by1)} Q {f((bx1 + bx2) / 2)} {f(by1 - 1.6 * a.s)} {f(bx2)} {f(by2)}" fill="none" '
               f'stroke="{color}" stroke-width="{f(w * a.s)}" stroke-linecap="round" />')
    return "".join(out)


def brows(a, tilt=0.0, color=None, w=1.9, dy=-6.2):
    a.brows = False
    ex, ey, _, _ = a.g["eye"]
    c = color or HAIR[a.hair]["shadow"]
    out = []
    for sg in (-1, 1):
        x0, x1 = sg * ex - 3.0, sg * ex + 3.0
        d = f"M {x0} {ey + dy + sg * tilt} Q {sg * ex} {ey + dy - 1.2} {x1} {ey + dy - sg * tilt}"
        out.append(f'<path d="{a.h(d)}" fill="none" stroke="{c}" stroke-width="{f(w * a.s)}" stroke-linecap="round" />')
    return "".join(out)


# ------------------------------------------------------------------ hats / headwear
def hat_shadow(a, d):
    """Soft warm shadow cast on the forehead by headwear (clipped to head)."""
    clip = a.doc.clip(f"clip-head-{a.u}", a.ell(0, 0, 17, 21, None, head=True))
    sc = INK["contactShadowWarm"] if a.skin == "yellow" else SKIN[a.skin]["edge"]
    return (f'<g clip-path="{clip}"><path d="{a.h(d, dy=2.6)}" fill="{sc}" fill-opacity="0.2" filter="{a.doc.blur(0.9)}" /></g>')


def hat_hardhat(a, ramp="gold"):
    x0, y0, x1, y1 = -21, -32, 21, -9
    g = rg(a, "hat", ramp, x0, y0, x1, y1, shine=False)
    dome = "M -19.5 -11.5 C -19.5 -26 -11 -32.5 0 -32.5 C 11 -32.5 19.5 -26 19.5 -11.5 Z"
    brim = "M -23.5 -11.5 L 23.5 -11.5 C 25 -11.5 25.5 -9.2 23.5 -8.6 L -23.5 -8.6 C -25.5 -9.2 -25 -11.5 -23.5 -11.5 Z"
    a.add("hat", hat_shadow(a, "M -20 -10 L 20 -10 L 20 -20 L -20 -20 Z"))
    a.add("hat", P(a, brim, rg(a, "hatbrim", ramp, -25, -12, 25, -8, shine=False)))
    a.add("hat", P(a, dome, g))
    a.add("hat", P(a, "M -3.4 -32 L 3.4 -32 L 3.8 -11.5 L -3.8 -11.5 Z", mix(ramp_of(ramp)["highlight"], "#FFFFFF", 0.2), ' fill-opacity="0.38"'))
    a.hide_hair_top = True


def hat_cap(a, ramp="blue", band=True, peak=True):
    dome = "M -19 -10.5 C -19.5 -25 -10 -30 0 -30 C 10 -30 19.5 -25 19 -10.5 C 12 -13 -12 -13 -19 -10.5 Z"
    g = rg(a, "cap", ramp, -20, -30, 20, -10)
    a.add("hat", hat_shadow(a, "M -19 -11 L 19 -11 L 19 -20 L -19 -20 Z"))
    if peak:
        a.add("hat", P(a, "M -18.4 -11 C -9 -15 9 -16 18 -12 C 22 -11.4 28 -9.2 27.5 -6.2 C 27 -4.4 22 -5 15 -5.6 C 6 -3.6 -6 -3.6 -15.6 -6.2 C -18 -6.9 -19 -9.4 -18.4 -11 Z",
                       rg(a, "peak", ramp, -16, -12, 28, -3)))
    a.add("hat", P(a, dome, g))


def hat_toque(a):
    # hair may only show below the band: the crown puffs do not cover the top of the head, so it showed between them
    a.hair_top = -13.0
    a.add("hat", hat_shadow(a, "M -17 -13 L 17 -13 L 17 -22 L -17 -22 Z"))
    # one scalloped puff: every lobe feeds a single mask so the crown shares one gradient
    lobes = [(-14.0, -26.5, 8.2), (-7.0, -33.0, 8.8), (4.5, -34.6, 9.4), (14.0, -27.5, 8.4)]
    mask = a.doc.mask(f"toque-{a.u}", "".join(E(a, x, y, r, r, "#FFFFFF") for x, y, r in lobes) + P(a, "M -18 -27 L 18 -27 L 19 -19 L -19 -19 Z", "#FFFFFF"))
    g = rg(a, "toquepuff", "white", -23, -45, 23, -17)
    folds = "".join(S(a, d, "#8E9DCE", 1.6, 0.45) for d in ("M -9.6 -21 Q -11.6 -26 -10 -30", "M 0.6 -21 Q -0.6 -28 0.8 -33", "M 10.4 -21 Q 12 -26 10.6 -29"))
    a.add("hat", f'<g mask="{mask}">' + P(a, "M -24 -45 L 24 -45 L 24 -18 L -24 -18 Z", g) + f'<g filter="{a.doc.blur(0.6)}">{folds}</g></g>')
    a.add("hat", P(a, "M -19.4 -23 C -8 -20.6 8 -20.6 19.4 -23 L 20.9 -11.4 C 11 -7.4 -11 -7.4 -20.9 -11.4 Z", rg(a, "toqueband", "white", -19, -25, 19, -9)))
    band = a.doc.clip(f"clip-toqueband-{a.u}", f'<path d="{a.p("M -19.4 -24 C -8 -21.6 8 -21.6 19.4 -24 L 20.9 -11.4 C 11 -7.4 -11 -7.4 -20.9 -11.4 Z")}" />')
    a.add("hat", clip_group(a, band, S(a, "M -21 -22.8 C -8 -20 8 -20 21 -22.8", "#A7B2DB", 1.2, 0.6, cap="butt")))


def hat_beret(a, ramp="red"):
    g = rg(a, "beret", ramp, -22, -30, 24, -10)
    a.add("hat", hat_shadow(a, "M -19 -12 L 19 -12 L 19 -20 L -19 -20 Z"))
    a.add("hat", P(a, "M -1 -30 L -1 -31.6 C 0.5 -35.4 4.6 -35.2 5 -31.4 L 5 -30 Z", ramp_of(ramp)["deep"]))   # behind the crown
    a.add("hat", P(a, "M -20 -13 C -26 -22 -14 -32 2 -31.4 C 16 -31 28 -26 24 -17 C 22 -13 12 -11 2 -12.2 C -8 -13.6 -14 -12.4 -20 -13 Z", g))


def hat_straw(a):
    g = rg(a, "straw", "gold", -34, -34, 34, -6, shine=False)
    a.add("hat", hat_shadow(a, "M -22 -12 L 22 -12 L 22 -20 L -22 -20 Z"))
    a.add("hat", P(a, "M -33 -11.4 C -33 -17 -12 -18.4 0 -18.4 C 12 -18.4 33 -17 33 -11.4 C 33 -6.6 14 -5 0 -5 C -14 -5 -33 -6.6 -33 -11.4 Z", g))
    a.add("hat", P(a, "M -18.4 -14 C -19 -26 -10.4 -32 0 -32 C 10.4 -32 19 -26 18.4 -14 C 10 -17.6 -10 -17.6 -18.4 -14 Z",
                   rg(a, "strawcrown", "gold", -20, -32, 20, -14, shine=False)))
    a.add("hat", P(a, "M -18.8 -17 C -10 -20 10 -20 18.8 -17 L 18.6 -13.8 C 10 -17.2 -10 -17.2 -18.6 -13.8 Z", rg(a, "strawband", "red", -19, -20, 19, -14)))


def hat_police(a):
    a.brows = False   # the brim lies on them and leaves slivers
    g = rg(a, "pcap", "slate", -22, -30, 22, -10)
    a.add("hat", hat_shadow(a, "M -20 -12 L 20 -12 L 20 -20 L -20 -20 Z"))
    a.add("hat", P(a, "M -14 -11 C -8 -15 8 -15 14 -11 C 18 -11 22 -10 21.4 -7.6 C 20 -5.2 8 -4.6 0 -4.6 C -8 -4.6 -20 -5.2 -21.4 -7.6 C -22 -10 -18 -11 -14 -11 Z",
                   rg(a, "ppeak", "slate", -22, -11, 22, -4)))
    a.add("hat", P(a, "M -23 -11 C -25 -24 -12 -32 0 -32 C 12 -32 25 -24 23 -11 C 14 -13.6 -14 -13.6 -23 -11 Z", g))
    # the band is clipped to the cap: below the hem it showed as see-through corners over the background
    cap = a.doc.clip(f"clip-pcap-{a.u}", f'<path d="{a.p("M -23 -11 C -25 -24 -12 -32 0 -32 C 12 -32 25 -24 23 -11 C 14 -13.6 -14 -13.6 -23 -11 Z")}" />')
    a.add("hat", clip_group(a, cap, P(a, "M -24 -13.4 C -14 -16.2 14 -16.2 24 -13.4 L 24 -10 L -24 -10 Z", "#26111F", ' fill-opacity="0.65"')))
    badge = rg(a, "pbadge", "gold", -4.6, -26, 4.6, -16)
    a.add("hat", P(a, "M 0 -26 L 4.2 -23.4 L 3.2 -18 L 0 -16 L -3.2 -18 L -4.2 -23.4 Z", badge))


def hat_helmet_fire(a):
    g = rg(a, "fhelm", "red", -24, -32, 24, -8)
    a.add("hat", hat_shadow(a, "M -20 -10 L 20 -10 L 20 -20 L -20 -20 Z"))
    a.add("hat", P(a, "M -20 -9 C -22 -25 -11 -33 0 -33 C 11 -33 22 -25 20 -9 C 12 -12.6 -12 -12.6 -20 -9 Z", g))
    a.add("hat", P(a, "M -3.2 -32.6 L 3.2 -32.6 L 3.4 -11.4 L -3.4 -11.4 Z", rg(a, "fcrest", "red", -4, -33, 4, -11), ' fill-opacity="0.9"'))
    a.add("hat", P(a, "M -23 -10.4 C -12 -15.4 12 -15.4 23 -10.4 C 28 -7.6 27 -3.4 22 -3.8 C 12 -8.6 -12 -8.6 -22 -3.8 C -27 -3.4 -28 -7.6 -23 -10.4 Z",
                   rg(a, "fbrim", "red", -28, -15, 28, -3)))
    a.add("hat", P(a, "M -8 -24 L 8 -24 L 8 -17.6 C 8 -15 5 -13.8 0 -13 C -5 -13.8 -8 -15 -8 -17.6 Z", rg(a, "fshield", "gold", -8, -24, 8, -13)))


# deeper than the gold ramp's cream highlight, which vanishes on white
CROWN_TIP = {"highlight": "#FFE27A", "core": "#FFC02E", "falloff": "#E38D1E", "deep": "#A64E29"}


def hat_crown(a, ramp="gold", w=15.0, y=-26.0, gems=True, h=12.5):
    """Gold crown sitting on the head crown."""
    g = rg(a, "crown", ramp, -w, y - h, w, y + 2)
    d = (f"M {-w} {y + 2} L {-w - 1.6} {y - h + 1} L {-w * 0.5} {y - h * 0.4} L {-w * 0.0} {y - h - 0.5} L {w * 0.5} {y - h * 0.4} "
         f"L {w + 1.6} {y - h + 1} L {w} {y + 2} Q 0 {y + 4.6} {-w} {y + 2} Z")
    a.add("hat", shadow(a, d, color="#5A1F1A", op=0.5, std=1.1, dy=1.5, on="hair"))
    a.add("hat", P(a, d, g))
    for (x, yy, c) in [(0, y - 2.2, "#FF5454"), (-w * 0.55, y - 0.6, "#2EA6FF"), (w * 0.55, y - 0.6, "#3BD466")]:
        if gems:
            a.add("hat", E(a, x, yy, 1.9, 1.9, rg(a, f"gem{int(x)}", {"#FF5454": "red", "#2EA6FF": "blue", "#3BD466": "green"}[c], x - 2, yy - 2, x + 2, yy + 2)))
    for (x, yy) in [(-w - 1.6, y - h + 1), (0, y - h - 0.5), (w + 1.6, y - h + 1)]:
        a.add("hat", E(a, x, yy, 1.9, 1.9, rg(a, f"tip{int(x)}", CROWN_TIP, x - 2, yy - 2, x + 2, yy + 2)))


def hat_tophat(a):
    a.add("hat", P(a, "M -26 -12 C -26 -15 26 -15 26 -12 C 26 -8.4 12 -7.4 0 -7.4 C -12 -7.4 -26 -8.4 -26 -12 Z", rg(a, "thb", "slate", -26, -14, 26, -7)))
    a.add("hat", P(a, "M -16 -11.4 L -15 -37 C -15 -40 15 -40 15 -37 L 16 -11.4 C 8 -9.4 -8 -9.4 -16 -11.4 Z", rg(a, "thc", "slate", -16, -40, 16, -10)))
    a.add("hat", P(a, "M -15.6 -17.6 C -8 -15.4 8 -15.4 15.6 -17.6 L 15.8 -13 C 8 -10.8 -8 -10.8 -15.8 -13 Z", rg(a, "thband", "red", -16, -18, 16, -11)))


def hat_pointed(a, ramp="purple", h=30.0, stars=True):
    """Wizard / witch hat: brim + bent cone."""
    a.brows = False   # the brim lies on them and leaves slivers
    top = -18 - h
    a.hair_top = -11.0
    a.add("hat", hat_shadow(a, "M -20 -12 L 20 -12 L 20 -20 L -20 -20 Z"))
    a.add("hat", P(a, "M -30 -10.6 C -30 -15.6 -10 -17.6 0 -17.6 C 10 -17.6 30 -15.6 30 -10.6 C 30 -6.8 12 -5.2 0 -5.2 C -12 -5.2 -30 -6.8 -30 -10.6 Z",
                   rg(a, "wbrim", ramp, -30, -17, 30, -5)))
    a.add("hat", P(a, f"M -17.6 -13 C -15 -22 -8 {top + 12} 4 {top} C 9 {top + 2} 10 {top + 8} 8 {top + 10} C 11 {top + 16} 16 -18 17.6 -13 C 8 -16 -8 -16 -17.6 -13 Z",
                   rg(a, "wcone", ramp, -18, top, 18, -12)))
    a.add("hat", P(a, "M -17.8 -15.8 C -8 -18.6 8 -18.6 17.8 -15.8 L 18.4 -12.2 C 8 -15.2 -8 -15.2 -18.4 -12.2 Z", rg(a, "wband", "gold", -18, -19, 18, -12)))
    if stars:
        a.add("hat", sparkle(a, -3, -28, 2.8, "#FFF587"))
        a.add("hat", sparkle(a, 4.6, -35.4, 1.9, "#FFF587", 0.9))


def hat_mortar(a):
    a.add("hat", hat_shadow(a, "M -20 -12 L 20 -12 L 20 -20 L -20 -20 Z"))
    a.add("hat", P(a, "M -14.5 -16 L -14 -8.6 C -8 -5 8 -5 14 -8.6 L 14.5 -16 Z", rg(a, "mcap", "slate", -15, -16, 15, -5)))
    a.add("hat", P(a, "M -31 -20 L 0 -31.4 L 31 -20 L 0 -9.4 Z", lg(a, "mboard", "slate", -31, -31, 31, -9)))
    a.add("hat", E(a, 0, -20.4, 2.2, 1.4, "#FFCF38"))
    a.add("hat", P(a, "M 1 -20 L 25 -16 L 25 -6", "none", f' stroke="#FFCF38" stroke-width="{f(1.5 * a.s)}" stroke-linecap="round" stroke-linejoin="round"'))
    a.add("hat", P(a, "M 22.4 -7 L 27.6 -7 L 28.4 1 L 21.6 1 Z", lg(a, "tassel", "gold", 21, -7, 29, 1)))


# ------------------------------------------------------------------ garments (call BEFORE solo; they only set flags)
def torso_overlay(a, d, fill, extra=""):
    clip = a.torso_clip()
    return f'<g clip-path="{clip}">' + P(a, d, fill, extra) + "</g>"


def inner_v(a, color_ramp, depth=22.0, wide=11.0):
    g = rg(a, "inner", color_ramp, -wide, 19, wide, 19 + depth)
    a.add("torso", torso_overlay(a, f"M {-wide} 19 L 0 {19 + depth} L {wide} 19 Z", g))


def lapels(a, ramp="white", depth=22.0, spread=17.0):
    for sg in (-1, 1):
        d = f"M {sg * 9.6} 20 L {sg * spread} 20.6 L {sg * 6} {19 + depth - 1.5} L {sg * 0.6} {19 + depth} Z"
        a.add("outfit", torso_overlay(a, d, rg(a, f"lap{sg}", ramp, -spread, 20, spread, 19 + depth)))
        a.add("outfit", torso_overlay(a, f"M {sg * 9.6} 20 L {sg * 0.6} {19 + depth} L {sg * 1.6} {19 + depth}", "none",
                                      f' stroke="{ramp_of(ramp)["deep"]}" stroke-opacity="0.35" stroke-width="{f(0.8 * a.s)}"'))


def skin_vneck(a, depth=12.5):
    """Skin V under the chin for open collars (draw after torso & inner layers)."""
    a.add("neck", a.neck(dip=depth - 1, vee=True))


def tie(a, ramp="red", y=21.0, ln=17.0, w=4.4):
    g = rg(a, "tie", ramp, -w, y, w, y + ln)
    a.add("outfit", P(a, f"M {-w * 0.6} {y + 1} L {w * 0.6} {y + 1} L {w * 0.8} {y + 4} L {w} {y + ln - 3} L 0 {y + ln} L {-w} {y + ln - 3} L {-w * 0.8} {y + 4} Z", g))
    a.add("outfit", P(a, f"M {-w * 0.75} {y} L {w * 0.75} {y} L {w * 0.6} {y + 3.6} L {-w * 0.6} {y + 3.6} Z", ramp_of(ramp)["deep"]))


def bowtie(a, ramp="red", y=24.0):
    g = rg(a, "bow", ramp, -9, y - 3.6, 9, y + 3.6)
    a.add("outfit", P(a, f"M 0 {y} L -8.6 {y - 4.4} C -10.4 {y - 1.6} -10.4 {y + 1.6} -8.6 {y + 4.4} Z M 0 {y} L 8.6 {y - 4.4} C 10.4 {y - 1.6} 10.4 {y + 1.6} 8.6 {y + 4.4} Z", g))
    a.add("outfit", E(a, 0, y, 2.1, 2.5, ramp_of(ramp)["deep"]))


def collar_shirt(a, ramp="white", y=20.5, edge=None):
    """Shirt collar wings around the neck (over torso). `edge` outlines wings that share the garment's own ramp."""
    for sg in (-1, 1):
        d = f"M {sg * 3} {y - 1} L {sg * 11} {y - 0.4} L {sg * 6.6} {y + 8.4} L {sg * 0.2} {y + 3.4} Z"
        a.add("outfit", P(a, d, rg(a, f"col{sg}", ramp, -11, y - 1, 11, y + 9)))
        if edge:
            a.add("outfit", S(a, f"M {sg * 11} {y - 0.4} L {sg * 6.6} {y + 8.4} L {sg * 0.2} {y + 3.4}", edge, 0.9, 0.5))


def buttons(a, ramp="gold", ys=(28, 34, 40), x=0.0, r=1.5):
    for y in ys:
        a.add("outfit", E(a, x, y, r, r, rg(a, f"btn{int(x)}-{int(y)}", ramp, x - r, y - r, x + r, y + r)))


def sash(a, ramp="gold"):
    d = "M -16 21.5 L -9 21 L 26 46 L 26 52 L 12 52 Z"
    a.add("outfit", torso_overlay(a, d, lg(a, "sash", ramp, -16, 21, 26, 52)))


def pocket_badge(a, x, y, ramp="gold", r=3.2):
    a.add("outfit", E(a, x, y, r, r, rg(a, "badge", ramp, x - r, y - r, x + r, y + r)))


def star(a, x, y, r, fill, op=1.0, ir=0.46):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * ir
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    d = "M " + " L ".join(f"{f(px)} {f(py)}" for px, py in pts) + " Z"
    return P(a, d, fill, f' fill-opacity="{op}"')


def heart(a, x, y, r, ramp="red"):
    d = (f"M {x} {y + r * 0.95} C {x - r * 1.5} {y - r * 0.1} {x - r * 0.95} {y - r * 1.15} {x} {y - r * 0.42} "
         f"C {x + r * 0.95} {y - r * 1.15} {x + r * 1.5} {y - r * 0.1} {x} {y + r * 0.95} Z")
    return P(a, d, rg(a, f"heart{int(x)}{int(y)}", ramp, x - r * 1.2, y - r, x + r * 1.2, y + r))


# ------------------------------------------------------------------ geometry helpers
def rot_path(d, deg, cx=0.0, cy=0.0, dx=0.0, dy=0.0):
    """Rotate a local-coords path about (cx, cy), then translate by (dx, dy)."""
    t = math.radians(deg)
    c, s_ = math.cos(t), math.sin(t)
    return map_path(d, lambda x, y: (cx + (x - cx) * c - (y - cy) * s_ + dx, cy + (x - cx) * s_ + (y - cy) * c + dy))


def bar(a, x1, y1, x2, y2, w, fill, extra=""):
    """Rounded bar (capsule) between two local points."""
    ang = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
    d = (f"M {x1 + nx} {y1 + ny} L {x2 + nx} {y2 + ny} L {x2 - nx} {y2 - ny} L {x1 - nx} {y1 - ny} Z")
    return P(a, d, fill, extra) + E(a, x1, y1, w / 2, w / 2, fill, extra) + E(a, x2, y2, w / 2, w / 2, fill, extra)


def gear(a, x, y, r, ramp="gold", hole="#26111F"):
    n = 8
    pts = []
    for i in range(n * 2):
        ang = i * math.pi / n
        rr = r if (i // 1) % 2 == 0 else r * 0.76
        for off in (-0.16, 0.16):
            pts.append((x + rr * math.cos(ang + off), y + rr * math.sin(ang + off)))
    d = "M " + " L ".join(f"{f(px)} {f(py)}" for px, py in pts) + " Z"
    return P(a, d, rg(a, f"gear{int(x)}", ramp, x - r, y - r, x + r, y + r)) + E(a, x, y, r * 0.36, r * 0.36, hole, ' fill-opacity="0.8"')


def clip_group(a, clip, inner):
    return f'<g clip-path="{clip}">{inner}</g>'


def tube_shade(mat):
    """Shade colour of the tubular shading, derived like lane B's render_skin palettes: falloff/edge mix for skin,
    falloff/deep midpoint for a garment ramp."""
    if isinstance(mat, tuple) and mat[0] == "skin":
        k = SKIN[mat[1]]
        return mix(k["falloff"], k["edge"], 0.55)
    r = ramp_of(mat)
    return mix(r["falloff"], r["deep"], 0.5)


def tube_abs(doc, x1, y1, x2, y2, w, mat, light=(-0.7071, -0.7071)):
    """Tubular shading (spec 15.5 D.14) for a capsule limb/digit from root (x1,y1) to tip (x2,y2), width w, in
    absolute coordinates: one shade stroke 0.62 r away from the 315 deg light (width 0.7 r, opacity .3, blur 1.3), trimmed 18% from the root and 8% from the tip and
    clipped to the capsule.  The same numbers as lane B, so busts, scenes and full-body figures shade alike."""
    L = math.hypot(x2 - x1, y2 - y1)
    if L < 1e-6:
        return ""
    tx, ty = (x2 - x1) / L, (y2 - y1) / L
    dot = light[0] * tx + light[1] * ty
    nx, ny = light[0] - dot * tx, light[1] - dot * ty
    nl = math.hypot(nx, ny)
    if nl < 1e-6:
        return ""
    nx, ny = nx / nl, ny / nl
    r = w / 2
    ax, ay = x1 + tx * L * 0.18, y1 + ty * L * 0.18
    bx, by = x2 - tx * L * 0.08, y2 - ty * L * 0.08
    sh_ = tube_shade(mat)
    cap = (f"M {f(x1 + -ty * r)} {f(y1 + tx * r)} L {f(x2 + -ty * r)} {f(y2 + tx * r)} A {f(r)} {f(r)} 0 0 0 {f(x2 + ty * r)} {f(y2 - tx * r)} "
           f"L {f(x1 + ty * r)} {f(y1 - tx * r)} A {f(r)} {f(r)} 0 0 0 {f(x1 + -ty * r)} {f(y1 + tx * r)} Z")
    clip = doc.clip(doc.uid("clip-tube-"), f'<path d="{cap}" />')
    seg = lambda o: f"M {f(ax + nx * r * o)} {f(ay + ny * r * o)} L {f(bx + nx * r * o)} {f(by + ny * r * o)}"
    return (f'<g clip-path="{clip}">'
            f'<path d="{seg(-0.62)}" fill="none" stroke="{sh_}" stroke-opacity="0.3" stroke-width="{f(r * 0.7)}" stroke-linecap="round" filter="{doc.blur(1.3)}" />'
            f'</g>')


def tube(a, x1, y1, x2, y2, w, mat):
    """tube_abs() for actor-local coordinates."""
    return tube_abs(a.doc, a.X(x1), a.Y(y1), a.X(x2), a.Y(y2), w * a.s, mat)


def sheen_line(a, d, color="#FFFFFF", w=1.6, op=0.5):
    return S(a, d, color, w, op, extra=f' filter="{a.doc.blur(0.9)}"')


def ellipse_path(cx, cy, rx, ry, deg=0.0):
    """Closed 4-segment bezier ellipse (optionally rotated), local coords."""
    k = 0.5523
    pts = [(cx + rx, cy), (cx + rx, cy + ry * k, cx + rx * k, cy + ry, cx, cy + ry), (cx - rx * k, cy + ry, cx - rx, cy + ry * k, cx - rx, cy),
           (cx - rx, cy - ry * k, cx - rx * k, cy - ry, cx, cy - ry), (cx + rx * k, cy - ry, cx + rx, cy - ry * k, cx + rx, cy)]
    d = f"M {pts[0][0]} {pts[0][1]} " + " ".join("C " + " ".join(f"{v}" for v in p) for p in pts[1:]) + " Z"
    return rot_path(d, deg, cx, cy) if deg else d


def wrapped_turban(a, ramp="purple", jewel=False):
    """Turban that wraps the head (§15.6): wider than the skull, its lower edge dipping over the forehead, built from broad
    crossing folds that each cast a soft contact shadow, with the sides rolling into shade."""
    r = ramp_of(ramp)
    sil = ("M -20 -7.5 C -27 -9 -28.6 -20 -25 -27.5 C -20 -37.5 -9 -41.5 0 -41.5 C 9 -41.5 20 -37.5 25 -27.5 "
           "C 28.6 -20 27 -9 20 -7.5 C 13 -8.4 7 -11 0 -11 C -7 -11 -13 -8.4 -20 -7.5 Z")
    a.add("hat", hat_shadow(a, "M -21 -8 Q 0 -13 21 -8 L 21 -18 L -21 -18 Z"))
    g = rg(a, "gturb", ramp, -27, -42, 27, -7)
    a.add("hat", f'<path d="{a.h(sil)}" fill="{g}" />')
    clip = a.doc.clip(f"clip-gturb-{a.u}", f'<path d="{a.h(sil)}" />')
    light = a.doc.linear(f"wrap-{a.u}", a.X(-22), a.Y(-40), a.X(20), a.Y(-6), [(0, r["highlight"]), (45, r["core"]), (100, r["falloff"])])
    # each wrap is a broad band; drawn back to front so the later one lies over the earlier
    wraps = ["M -30 -30 C -16 -32 2 -38 12 -46 L 22 -40 C 12 -30 -8 -23 -28 -20 Z",
             "M 30 -30 C 16 -32 0 -36 -12 -45 L -20 -38 C -8 -26 10 -19 28 -18 Z",
             "M -30 -20 C -14 -18 4 -24 17 -38 L 27 -30 C 16 -16 -4 -8 -26 -7 Z",
             "M 30 -19 C 20 -13 10 -13.4 0 -18.4 C -5 -14 -14 -9 -24 -6 L -20 -3 C -12 -6 -6 -9.4 0 -10 C 9 -9.6 18 -5 30 -7 Z"]
    inner = []
    for d in wraps:
        inner.append(f'<path d="{a.h(d, dy=1.9)}" fill="{r["deep"]}" fill-opacity="0.55" filter="{a.doc.blur(1.0)}" />')
        inner.append(f'<path d="{a.h(d)}" fill="{light}" />')
    for x, op in ((26, 0.5), (-28, 0.22)):
        c = a.hp(x, -20)
        inner.append(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(8 * a.s)}" ry="{f(20 * a.s)}" fill="{r["deep"]}" fill-opacity="{op}" filter="{a.doc.blur(2.6)}" />')
    a.add("hat", clip_group(a, clip, "".join(inner)))
    if jewel:
        a.add("hat", E(a, 0, -16.4, 3.2, 3.6, rg(a, "tgem", "red", -3.2, -20, 3.2, -13)))
        a.add("hat", sparkle(a, -0.8, -17.6, 1.1, "#FFFFFF", 0.9))


FLUFF = {"highlight": "#FFFFFF", "core": "#F3F5FC", "falloff": "#D3DAF0", "deep": "#A7B2DB"}


def fluff_row(pts, r):
    """Circles for a strip of fleece along a centre line: a core plus an irregular fringe of small tufts on both edges.
    The sizes and gaps come from a fixed jitter table (rubric R8), so the edge never turns into a row of equal balls."""
    segs = [math.dist(p, q) for p, q in zip(pts, pts[1:])]
    total = sum(segs)

    def at(s):
        for (p, q), L in zip(zip(pts, pts[1:]), segs):
            if s <= L or q is pts[-1]:
                t = min(s / L, 1.0)
                return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, -(q[1] - p[1]) / L, (q[0] - p[0]) / L
            s -= L
    out = []
    n = max(6, round(total / (r * 0.6)))
    for i in range(n + 1):
        x, y, _, _ = at(total * i / n)
        out.append((x, y, r * 0.92))
    jit = (0.0, 0.32, -0.2, 0.42, 0.08, -0.34, 0.24, -0.08, 0.38, -0.28)
    m = max(6, round(total / (r * 1.3)))
    for side in (-1, 1):
        for i in range(m + 1):
            j = jit[(i * 3 + (4 if side > 0 else 0)) % len(jit)]
            x, y, nx, ny = at(min(max(total * (i + j * 0.6) / m, 0), total))
            k = side * r * (0.62 + 0.14 * j)
            out.append((x + nx * k, y + ny * k, r * (0.74 + 0.26 * j)))
    return out


def fluff_ball(x, y, r):
    """Circles for a pom-pom."""
    jit = (0.0, 0.6, -0.4, 0.8, -0.2, 0.4, -0.5, 0.3)
    out = [(x, y, r * 0.84)]
    for i, j in enumerate(jit):
        t = 2 * math.pi * (i + j * 0.25) / len(jit)
        out.append((x + math.cos(t) * r * 0.74, y + math.sin(t) * r * 0.74, r * (0.4 + 0.07 * j)))
    return out


def fluff(a, name, circles):
    """Fleece trim: the union of many small tufts under ONE gradient, with soft short curls of shade inside it.  A gradient
    per circle turns each tuft into a polished ball, which is what made the old trim read as a string of beads."""
    x0, x1 = min(x - r for x, _, r in circles), max(x + r for x, _, r in circles)
    y0, y1 = min(y - r for _, y, r in circles), max(y + r for _, y, r in circles)
    h = y1 - y0
    m = a.doc.mask(f"{name}-{a.u}", "".join(E(a, x, y, r, r, "#FFFFFF") for x, y, r in circles))
    g = a.doc.linear(f"fluff-{name}-{a.u}", a.X((x0 + x1) / 2 - h * 0.06), a.Y(y0), a.X((x0 + x1) / 2 + h * 0.06), a.Y(y1), shirt_stops(FLUFF))
    rect = lambda fill: f'<rect x="{f(a.X(x0))}" y="{f(a.Y(y0))}" width="{f((x1 - x0) * a.s)}" height="{f(h * a.s)}" fill="{fill}" />'
    curls = ""
    for i, (x, y, r) in enumerate(c for c in circles if c[2] != circles[0][2]):
        # a short arc under each tuft, on the side facing away from the light
        q = r * 0.92
        t0 = 0.1 + 0.5 * ((i * 7) % 5) / 5
        p = [(x + q * math.cos(t0 + k * 0.6), y + q * math.sin(t0 + k * 0.6)) for k in range(4)]
        curls += S(a, f"M {p[0][0]} {p[0][1]} C {p[1][0]} {p[1][1]} {p[2][0]} {p[2][1]} {p[3][0]} {p[3][1]}", "#8E9DCE", 1.1, 0.42)
    return (f'<g mask="{m}">' + rect(g) + f'<g filter="{a.doc.blur(0.6)}">{curls}</g></g>')


def grip(a, x, y, sleeve_ramp, sleeve_from, lean=0.0):
    """A small fist wrapped round a handle at (x, y), with a sleeve leading in from sleeve_from."""
    sx, sy = sleeve_from
    wx, wy = x + (sx - x) * 0.24, y + (sy - y) * 0.24
    k = SKIN[a.skin]
    ramp = ramp_of(sleeve_ramp)
    sleeve = (S(a, f"M {sx} {sy} L {wx} {wy}", ramp["deep"], 11.4, 0.6, extra=f' transform="translate({f(-0.6 * a.s)} {f(-0.9 * a.s)})"') +
              S(a, f"M {sx} {sy} L {wx} {wy}", ramp["core"], 9.6))
    a.add("front", clip_group(a, a.torso_clip(), sleeve))
    g = a.doc.radial(f"grip-{a.u}", a.X(x - 2), a.Y(y - 3), 10 * a.s, skin_stops(a.skin), fx=a.X(x - 3), fy=a.Y(y - 4))
    a.add("front", E(a, x, y, 5.0, 5.6, g))
    for i in (-1, 0, 1):
        yy = y + i * 3.6
        d = f"M {x - 4.6} {yy + lean} L {x + 3.0} {yy - lean}"
        a.add("front", S(a, d, k["edge"], 4.4, 0.34, extra=f' transform="translate({f(0.4 * a.s)} {f(0.8 * a.s)})"'))
        a.add("front", S(a, d, g, 3.6))


def wand_arm(a, x, y, band):
    """Sleeve in the garment's own gradient, bent from the shoulder to the wrist, with the hem band carried across it."""
    d = f"M 27 25 Q 37 48 {x + 2.0} {y + 1.6}"
    deep = ramp_of(a.shirt)["deep"]
    soft = S(a, d, deep, 12.4, 0.62, extra=f' transform="translate({f(-1.0 * a.s)} {f(-1.0 * a.s)})" filter="{a.doc.blur(1.2)}"')
    on = a.doc.mask(f"sleeve-{a.u}", S(a, d, "#FFFFFF", 10.0))
    a.add("front", clip_group(a, a.torso_clip(), soft + S(a, d, a.shirt_fill(), 10.0) + f'<g mask="{on}">{band}</g>'))


def wand_fist(a, x, y, lean=0.0):
    k = SKIN[a.skin]
    g = a.doc.radial(f"grip-{a.u}", a.X(x - 2), a.Y(y - 3), 10 * a.s, skin_stops(a.skin), fx=a.X(x - 3), fy=a.Y(y - 4))
    rows = [f"M {x - 4.6} {y + i * 3.6 + lean} L {x + 3.0} {y + i * 3.6 - lean}" for i in (-1, 0, 1)]

    def shape(fill):
        return E(a, x, y, 5.0, 5.6, fill) + "".join(S(a, d, fill, 3.6) for d in rows)
    cast = (f'<g opacity="0.36" transform="translate({f(0.9 * a.s)} {f(1.5 * a.s)})">'
            f'<g filter="{a.doc.blur(1.6)}">{shape("#2D1236")}</g></g>')
    a.add("front", clip_group(a, a.torso_clip(), cast))
    a.add("front", E(a, x, y, 5.0, 5.6, g))
    on = a.doc.mask(f"fist-{a.u}", shape("#FFFFFF"))
    for d in rows:
        edge = S(a, d, k["edge"], 4.4, 0.34, extra=f' transform="translate({f(0.4 * a.s)} {f(0.8 * a.s)})"')
        a.add("front", f'<g mask="{on}">{edge}</g>' + S(a, d, g, 3.6))
