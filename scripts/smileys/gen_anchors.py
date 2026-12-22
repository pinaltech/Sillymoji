"""Generates the anchor glyphs: the hand-tuned originals that lib_lane_A/B were derived from (spec v1.0 anchors).

usage: python3 scripts/smileys/gen_anchors.py [STEM...]

They keep their own helpers because their halos, ridges and capsules differ slightly from the lane libraries; routing them
through those libraries would change glyphs every other face is matched against.
"""
import math
import os
import sys

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "regular", "01-smileys-emotion")
REG = {}


def anchor(stem):
    def deco(fn):
        REG[stem] = fn
        return fn
    return deco


def svg(stem, title, desc, defs, layers, gap="    \n", end=""):
    """'@' in defs and layers becomes the stem prefix. gap: the indented blank line between sections in the original files."""
    lgap = gap[2:]
    body = ("\n\n" + lgap).join(layers)
    text = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-{stem} desc-{stem}">\n'
            f'  <title id="title-{stem}">{title}</title>\n'
            f'  <desc id="desc-{stem}">{desc}</desc>\n\n'
            f'  <defs>\n{gap}' + ("\n\n" + gap).join(defs) + f'\n  </defs>\n\n{lgap}{body}\n</svg>{end}')
    return text.replace("@", f"s{stem}-")


def n1(v):
    return f"{v:.1f}"


def n2(v):
    return f"{v:.2f}"


# ---------------------------------------------------------------- defs
def grad(kind, name, attrs, stops):
    rows = "".join(f'      <stop offset="{s[0]}%" stop-color="{s[1]}"' + (f' stop-opacity="{s[2]}"' if len(s) > 2 else "") + " />\n" for s in stops)
    return f'    <{kind}Gradient id="@{name}" {attrs}>\n{rows}    </{kind}Gradient>'


def lin(name, attrs, *stops):
    return grad("linear", name, attrs, stops)


def rad(name, attrs, *stops):
    return grad("radial", name, attrs, stops)


def clips(*items):
    return "\n".join(f'    <clipPath id="@clip-{name}">\n      {shape}\n    </clipPath>' for name, shape in items)


def blurs(*items):
    return "\n".join(f'    <filter id="@blur-{name}" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n'
                     f'      <feGaussianBlur stdDeviation="{sd}" />\n    </filter>' for name, sd in items)


def join(*grads):
    return "\n\n".join(grads)


SHADOW, RIDGE, SOFT = ("shadow", 1.6), ("ridge", 1.15), ("soft", 1.1)
FACE_CLIP = ("face", '<circle cx="64" cy="64" r="56" />')
USER = 'gradientUnits="userSpaceOnUse"'
VERT = 'x1="50%" y1="0%" x2="50%" y2="100%"'


def face_grads():
    return (rad("face-base", f'{USER} cx="58" cy="46" r="76" fx="46" fy="24"',
                (0, "#FFF587"), (28, "#FFE03D"), (58, "#FFB326"), (82, "#FF832B"), (94, "#F7645C"), (100, "#F25782")),
            rad("face-bounce", f'{USER} cx="64" cy="122" r="44"', (0, "#FF6BA6", 0.72), (46, "#FF668E", 0.34), (100, "#FF7D54", 0)),
            rad("face-crown", f'{USER} cx="56" cy="24" r="34"', (0, "#FFFCE0", 0.52), (55, "#FFF49E", 0.18), (100, "#FFE03D", 0)))


def eye_base(mid, low):
    return lin("eye-base", 'x1="46%" y1="0%" x2="54%" y2="100%"', (0, "#26111F"), (mid, "#36182B"), (low, "#582344"), (100, "#873865"))


CATCHLIGHT = lin("catchlight", 'x1="20%" y1="0%" x2="80%" y2="100%"', (0, "#FFFFFF", 0.96), (100, "#FFF4EA", 0.86))


def eye_grads():
    return join(lin("eye-halo", 'x1="50%" y1="45%" x2="50%" y2="100%"', (0, "#FFF2EE", 0), (52, "#FFF2EE", 0.28), (100, "#FFF9F7", 0.62)),
                eye_base(52, 82),
                rad("eye-berry", 'cx="50%" cy="58%" r="50%"', (0, "#BD5B8D", 0.46), (60, "#8F3A68", 0.18), (100, "#36182B", 0)),
                CATCHLIGHT)


def big_eye_grads():
    halo = lin("socket-halo", 'x1="50%" y1="36%" x2="50%" y2="100%"', (0, "#FFF2EE", 0), (42, "#FFF2EE", 0.34), (100, "#FFF9F7", 0.76))
    return halo, join(eye_base(50, 80),
                      rad("eye-berry", 'cx="50%" cy="56%" r="50%" fx="50%" fy="58%"', (0, "#BD5B8D", 0.54), (58, "#8F3A68", 0.22), (100, "#36182B", 0)),
                      rad("eye-rim", 'cx="50%" cy="48%" r="54%" fx="50%" fy="48%"', (0, "#26111F", 0), (76, "#26111F", 0), (100, "#1D0B17", 0.36)),
                      CATCHLIGHT)


# ---------------------------------------------------------------- layers
def ell(cx, cy, rx, ry, attrs):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" {attrs} />'


def sphere(extra=(), outline=None):
    shape = f'<path d="{outline}" fill="url(#@face-base)" />' if outline else '<circle cx="64" cy="64" r="56" fill="url(#@face-base)" />'
    rows = [ell(64, 121, 50, 22, 'fill="url(#@face-bounce)"'),
            ell(56, 24, 34, 18, 'transform="rotate(-10 56 24)" fill="url(#@face-crown)"'), *extra]
    return (f'  <g id="layer-face-sphere">\n    {shape}\n    <g clip-path="url(#@clip-face)">\n'
            + "".join(f"      {r}\n" for r in rows) + "    </g>\n  </g>")


def blush(xs, cy, rx, ry):
    return [ell(x, cy, rx, ry, 'fill="url(#@blush)"') for x in xs]


SIDES = (("left", "l", -1), ("right", "r", 1))


def eyes(xs, cy, rx, ry, berry_rx, catch_dx, dot_dy):
    halo = "".join("    " + ell(n1(x + s * 0.3), n1(cy + 1.6), n1(rx + 0.8), n1(ry + 0.8), 'fill="#D95E32" fill-opacity="0.14" filter="url(#@blur-shadow)"') + "\n"
                   for x, s in zip(xs, (-1, 1)))
    halo += "".join("    " + ell(n1(x + s * 0.2), n1(cy + 0.8), n1(rx + 0.8), n1(ry + 0.7), 'fill="url(#@eye-halo)"') + "\n" for x, s in zip(xs, (-1, 1)))
    out = []
    for (side, k, _), x in zip(SIDES, xs):
        hx, hy = n1(x - catch_dx), n1(cy - 5.1)
        out.append(f'    <g id="eye-{side}">\n'
                   f'      {ell(x, cy, rx, ry, "fill=" + chr(34) + "url(#@eye-base)" + chr(34))}\n'
                   f'      <g clip-path="url(#@clip-eye-{k})">\n'
                   f'        {ell(x, n1(cy + 7), berry_rx, 5.5, "fill=" + chr(34) + "url(#@eye-berry)" + chr(34))}\n      </g>\n'
                   f'      <ellipse cx="{hx}" cy="{hy}" rx="2.9" ry="3.7" transform="rotate(-20 {hx} {hy})" fill="url(#@catchlight)" />\n'
                   f'      <circle cx="{n1(x + 3.5)}" cy="{n1(cy + dot_dy)}" r="1.6" fill="#FFFDF8" fill-opacity="0.86" />\n    </g>')
    return f'  <g id="layer-eyes">\n{halo}\n' + "\n\n".join(out) + "\n  </g>"


def big_eyes(cy, dot_dy, dot_r):
    """Oversized pleading eyes (rx 15, ry 16.5): halo layer + eye layer."""
    xs = (42, 86)
    halo = "\n".join("    " + ell(n1(x + s * dx), n1(cy + dy), 16.4, 17.8, look)
                     for dx, dy, look in ((0.8, 3.1, 'fill="#D95E32" fill-opacity="0.16" filter="url(#@blur-shadow)"'), (0.6, 1.7, 'fill="url(#@socket-halo)"'))
                     for x, s in zip(xs, (-1, 1)))
    out = []
    for (side, k, _), x in zip(SIDES, xs):
        hx, hy = n1(x - 5.4), n1(cy - 7.7)
        out.append(f'''    <g id="eye-{side}">
      <ellipse cx="{x}" cy="{cy}" rx="15" ry="16.5" fill="url(#@eye-base)" />
      <g clip-path="url(#@clip-eye-{k})">
        <ellipse cx="{x}" cy="{n1(cy + 10.3)}" rx="11.8" ry="8" fill="url(#@eye-berry)" />
        <ellipse cx="{x}" cy="{cy}" rx="15" ry="16.5" fill="url(#@eye-rim)" />
      </g>
      <ellipse cx="{hx}" cy="{hy}" rx="5.1" ry="6.3" transform="rotate(-22 {hx} {hy})" fill="url(#@catchlight)" />
      <circle cx="{n1(x + 6.2)}" cy="{n1(cy + dot_dy)}" r="{dot_r}" fill="#FFFDF8" fill-opacity="0.9" />
    </g>''')
    return f'  <g id="layer-eye-halos">\n{halo}\n  </g>', '  <g id="layer-eyes">\n' + "\n\n".join(out) + "\n  </g>"


def eye_clips(xs, cy, rx, ry):
    return [(f"eye-{k}", f'<ellipse cx="{x}" cy="{cy}" rx="{rx}" ry="{ry}" />') for (_, k, _), x in zip(SIDES, xs)]


def capsule(p0, c, p1, r):
    """Round-capped tube around a quadratic centreline. Each side's control point is solved so that the side sits exactly r
    from the centreline at t=0.5; offsetting the control point itself makes tight arcs swell in the middle."""
    def normal(a, b):
        l = math.hypot(b[0] - a[0], b[1] - a[1])
        return ((b[1] - a[1]) / l, -(b[0] - a[0]) / l)
    na, nb, nm = normal(p0, c), normal(c, p1), normal(p0, p1)
    mid = [0.25 * p0[i] + 0.5 * c[i] + 0.25 * p1[i] for i in (0, 1)]

    def side(d):
        a, b = [p0[i] + na[i] * d for i in (0, 1)], [p1[i] + nb[i] * d for i in (0, 1)]
        return a, [2 * (mid[i] + nm[i] * d) - (a[i] + b[i]) / 2 for i in (0, 1)], b
    p = lambda v: f"{n2(v[0])} {n2(v[1])}"
    (oa, oc, ob), (ia, ic, ib) = side(r), side(-r)
    return f"M {p(oa)} Q {p(oc)} {p(ob)} A {n2(r)} {n2(r)} 0 0 1 {p(ib)} Q {p(ic)} {p(ia)} A {n2(r)} {n2(r)} 0 0 1 {p(oa)} Z"


def quad(pts, dy=0.0):
    a, c, b = [f"{n1(x)} {n1(y + dy)}" for x, y in pts]
    return f"M {a} Q {c} {b}"


def shift(pts, dx):
    return [(x + dx, y) for x, y in pts]


def flip(pts):
    return [(128 - x, y) for x, y in reversed(pts)]


class Ink:
    """Shader 4 tube: contact shadow, plum capsule, feathered ridge (its line is hand-placed, not a plain offset)."""
    def __init__(self, name, pts, r, ridge, ridge_w, shadow_w, shadow="#CC5229", dy=1.7):
        self.name, self.pts, self.r, self.ridge, self.ridge_w, self.shadow_w, self.shadow, self.dy = name, pts, r, ridge, ridge_w, shadow_w, shadow, dy
        self.outline = capsule(*pts, r)

    def moved(self, name, fn):
        return Ink(name, fn(self.pts), self.r, fn(self.ridge), self.ridge_w, self.shadow_w, self.shadow, self.dy)

    def clip(self):
        return self.name, f'<path d="{self.outline}" />'

    def xml(self, pad):
        return (f'{pad}<path d="{quad(self.pts, self.dy)}" fill="none" stroke="{self.shadow}" stroke-opacity="0.22" stroke-width="{n1(self.shadow_w)}" stroke-linecap="round" filter="url(#@blur-shadow)" />\n'
                f'{pad}<g clip-path="url(#@clip-{self.name})">\n'
                f'{pad}  <path d="{self.outline}" fill="#3B1A2E" />\n'
                f'{pad}  <path d="{quad(self.ridge)}" fill="none" stroke="#8C5978" stroke-opacity="0.58" stroke-width="{n1(self.ridge_w)}" stroke-linecap="round" filter="url(#@blur-ridge)" />\n'
                f'{pad}</g>')


def ink_mouth(ink):
    return f'  <g id="layer-mouth">\n{ink.xml("    ")}\n  </g>'


def ink_pair(layer, kind, left, right, squash=None):
    """squash: (sx, sy, cy) scales each side about its own centre."""
    out = []
    for side, ink in (("left", left), ("right", right)):
        t = ""
        if squash:
            sx, sy, cy = squash
            cx = ink.pts[1][0]
            t = f' transform="translate({cx} {cy}) scale({sx} {sy}) translate(-{cx} -{cy})"'
        out.append(f'    <g id="{kind}-{side}"{t}>\n{ink.xml("      ")}\n    </g>')
    return f'  <g id="{layer}">\n' + "\n\n".join(out) + "\n  </g>"


# ---------------------------------------------------------------- faces
@anchor("1f600")
def g_1f600():
    xs, cy, rx, ry = (44, 84), 52, 8.6, 11.6
    mouth = "M 35.5 75.5 C 35.3 73.1 37.2 71.5 39.8 71.9 Q 64.0 75.2 88.2 71.9 C 90.8 71.5 92.7 73.1 92.5 75.5 C 91.2 92.8 79.8 103.8 64.0 103.8 C 48.2 103.8 36.8 92.8 35.5 75.5 Z"
    teeth = "M 36.8 72.2 Q 64.0 75.5 91.2 72.2 L 91.0 77.0 C 90.8 78.6 89.4 79.6 87.4 79.9 Q 64.0 82.6 40.6 79.9 C 38.6 79.6 37.2 78.6 37.0 77.0 Z"
    defs = [clips(FACE_CLIP, *eye_clips(xs, cy, rx, ry), ("mouth", f'<path d="{mouth}" />')),
            blurs(SHADOW, SOFT), join(*face_grads()), eye_grads(),
            join(lin("mouth-cavity", VERT, (0, "#26101E"), (55, "#451732"), (100, "#6B2046")),
                 lin("teeth", VERT, (0, "#FFFFFF"), (70, "#F6F7FC"), (100, "#DDE3F3")),
                 rad("tongue", f'{USER} cx="64" cy="96.5" r="20" fx="60" fy="93"', (0, "#FF8DA8"), (55, "#FF5480"), (100, "#D1285C")))]
    grin = f'''  <g id="layer-mouth">
    <path d="{mouth}" transform="translate(0 1.4)" fill="#C9483B" fill-opacity="0.16" filter="url(#@blur-shadow)" />

    <path d="{mouth}" fill="url(#@mouth-cavity)" />

    <g clip-path="url(#@clip-mouth)">
      <path d="M 35.0 78.8 Q 64.0 82.0 93.0 78.8 L 93.0 81.8 Q 64.0 85.0 35.0 81.8 Z" fill="#1D0B17" fill-opacity="0.32" filter="url(#@blur-soft)" />
      <path d="{teeth}" fill="url(#@teeth)" />
      <path d="{mouth}" fill="none" stroke="#331528" stroke-width="2.6" />
      <ellipse cx="64" cy="102.8" rx="19.5" ry="10.4" fill="url(#@tongue)" />
    </g>
  </g>'''
    return svg("1f600", "Grinning Face (U+1F600)", "Sillymoji grinning face emoji on a lineless circular sunset-shaded sphere with glossy warm-plum vertical-oval eyes, dual specular catchlights, and a joyful open grin featuring a tucked upper tooth bar framed by a clean plum lip seam and a smooth rosy tongue.",
               defs, [sphere(), eyes(xs, cy, rx, ry, 6.8, 2.9, 5.2), grin])


@anchor("1f60a")
def g_1f60a():
    left = Ink("eye-l", [(31, 62.5), (42, 47), (53, 62.5)], 3.6, [(30.8, 60.2), (42, 44.8), (53.2, 60.2)], 3.0, 7.4)
    right = left.moved("eye-r", lambda p: shift(p, 44))
    smile = Ink("mouth", [(44.5, 80.5), (64, 99.5), (83.5, 80.5)], 3.6, [(44.8, 78.3), (64, 97), (83.2, 78.3)], 3.0, 7.4, "#C9483B")
    defs = [clips(FACE_CLIP, left.clip(), right.clip(), smile.clip()), blurs(SHADOW, RIDGE), join(*face_grads()),
            rad("blush", 'cx="50%" cy="50%" r="50%"', (0, "#FF5E8A", 0.46), (54, "#FF6B8A", 0.22), (100, "#FF832B", 0))]
    return svg("1f60a", "Smiling Face with Smiling Eyes (U+1F60A)", "Sillymoji smiling face with smiling eyes on a lineless circular sunset-shaded sphere with sculpted warm-plum open-ended upward eye arcs, soft rose-coral cheek blush blooms, and a warm curved smile.",
               defs, [sphere(blush((29, 99), 76, 16.5, 12.5)), ink_pair("layer-eyes", "eye", left, right, (0.83, 0.8, 58.6)), ink_mouth(smile)])


@anchor("1f62d")
def g_1f62d():
    brow_l = Ink("brow-l", [(25, 40.8), (36.5, 38.9), (44.2, 30.2)], 3.3, [(25, 38.8), (36, 36.9), (43.2, 28.6)], 2.7, 6.8)
    brow_r = brow_l.moved("brow-r", flip)
    # drawn by hand: up to 0.1px fuller than capsule() gives for this centreline
    brow_l.outline = "M 24.44 37.55 Q 34.81 35.74 41.73 28.01 A 3.30 3.30 0 0 1 46.67 32.39 Q 38.19 42.06 25.56 44.05 A 3.30 3.30 0 0 1 24.44 37.55 Z"
    brow_r.outline = "M 86.27 28.01 Q 93.19 35.74 103.56 37.55 A 3.30 3.30 0 0 1 102.44 44.05 Q 89.81 42.06 81.33 32.39 A 3.30 3.30 0 0 1 86.27 28.01 Z"
    eye_l = Ink("eye-l", [(27.5, 60.5), (39, 47.5), (50.5, 60.5)], 2.9, [(27.4, 58.6), (39, 45.6), (50.6, 58.6)], 2.5, 6.0, "#1E4B9E", 1.6)
    eye_r = eye_l.moved("eye-r", lambda p: shift(p, 50))
    # both streams and the pool are one outline, so there is no seam where they meet
    tears = ("M 31.8 56.8 Q 39.0 52.4 46.2 56.8 L 44.6 105.0 C 44.5 109.2 47.6 110.8 53.0 110.8 Q 64.0 110.2 75.0 110.8 C 80.4 110.8 83.5 109.2 83.4 105.0 "
             "L 81.8 56.8 Q 89.0 52.4 96.2 56.8 L 96.4 105.8 C 96.5 109.2 99.0 110.8 104.0 111.4 C 110.6 112.2 114.5 114.6 114.5 117.5 "
             "C 114.5 121.4 100.5 123.6 64.0 123.6 C 27.5 123.6 13.5 121.4 13.5 117.5 C 13.5 114.6 17.4 112.2 24.0 111.4 C 29.0 110.8 31.5 109.2 31.6 105.8 Z")
    mouth = ("M 51.5 96.8 C 51.5 83.4 56.5 76.4 64.0 76.4 C 71.5 76.4 76.5 83.4 76.5 96.8 C 76.5 100.3 74.0 102.2 70.8 101.6 "
             "C 66.2 100.8 61.8 100.8 57.2 101.6 C 54.0 102.2 51.5 100.3 51.5 96.8 Z")
    defs = [clips(FACE_CLIP, brow_l.clip(), brow_r.clip(), eye_l.clip(), eye_r.clip(), ("tears", f'<path d="{tears}" />'), ("mouth", f'<path d="{mouth}" />')),
            blurs(SHADOW, RIDGE), join(*face_grads()),
            join(lin("tear-body", f'{USER} x1="48" y1="56" x2="78" y2="124"', (0, "#B0F3FF", 0.96), (26, "#3DBBFF", 0.95), (72, "#2B6AF0", 0.94), (100, "#3C46C9", 0.96)),
                 rad("pool-surface", f'{USER} cx="56" cy="116" r="52" fx="42" fy="114"', (0, "#B8F6FF", 0.62), (48, "#4CC2FF", 0.28), (100, "#2B6AF0", 0)),
                 lin("pool-rim-bounce", f'{USER} x1="64" y1="117" x2="64" y2="124"', (0, "#7080FF", 0), (65, "#7D88FF", 0.34), (100, "#9CA8FF", 0.52)),
                 lin("tear-sheen", VERT, (0, "#FFFFFF", 0.86), (60, "#C4FFFF", 0.38), (100, "#A3F0FF", 0)),
                 lin("pool-glint", 'x1="0%" y1="50%" x2="100%" y2="50%"', (0, "#FFFFFF", 0), (22, "#FFFFFF", 0.86), (50, "#F0FDFF", 0.92), (78, "#FFFFFF", 0.82), (100, "#FFFFFF", 0))),
            join(lin("mouth-cavity", VERT, (0, "#26111F"), (56, "#451933"), (100, "#6E2046")),
                 rad("tongue", f'{USER} cx="64" cy="97.8" r="14" fx="61" fy="94.5"', (0, "#FF8DA8"), (52, "#FF5480"), (100, "#C92458")))]
    water = f'''  <g id="layer-tears">
    <g clip-path="url(#@clip-face)">
      <path d="{tears}" transform="translate(1.2 1.8)" fill="#C94563" fill-opacity="0.22" filter="url(#@blur-shadow)" />
    </g>

    <path d="{tears}" fill="url(#@tear-body)" />

    <g clip-path="url(#@clip-tears)">
      <ellipse cx="64" cy="116.5" rx="48" ry="6.2" fill="url(#@pool-surface)" />
      <rect x="12" y="117" width="104" height="8" fill="url(#@pool-rim-bounce)" />

      <path d="M 35.8 63.5 L 35.2 106.0" fill="none" stroke="url(#@tear-sheen)" stroke-width="2.8" stroke-linecap="round" />
      <path d="M 86.4 63.5 L 87.0 106.0" fill="none" stroke="url(#@tear-sheen)" stroke-width="2.8" stroke-linecap="round" />

      <ellipse cx="38.2" cy="114.2" rx="10.5" ry="2.2" fill="none" stroke="#E0FBFF" stroke-opacity="0.62" stroke-width="1.3" />
      <ellipse cx="89.8" cy="114.2" rx="10.5" ry="2.2" fill="none" stroke="#E0FBFF" stroke-opacity="0.62" stroke-width="1.3" />

      <path d="M 22.0 116.8 Q 36.0 119.0 54.0 118.4" fill="none" stroke="url(#@pool-glint)" stroke-width="2.2" stroke-linecap="round" />
      <path d="M 74.0 118.2 Q 89.0 118.8 103.0 116.8" fill="none" stroke="url(#@pool-glint)" stroke-width="1.8" stroke-linecap="round" stroke-opacity="0.78" />
      <circle cx="64.0" cy="119.2" r="1.6" fill="#FFFFFF" fill-opacity="0.82" />
    </g>
  </g>'''
    wail = f'''  <g id="layer-mouth">
    <path d="{mouth}" transform="translate(0 1.3)" fill="#C9483B" fill-opacity="0.16" filter="url(#@blur-shadow)" />
    <path d="{mouth}" fill="url(#@mouth-cavity)" />
    <g clip-path="url(#@clip-mouth)">
      <ellipse cx="64" cy="101.6" rx="11.5" ry="7.6" fill="url(#@tongue)" />
    </g>
  </g>'''
    return svg("1f62d", "Loudly Crying Face (U+1F62D)", "Sillymoji loudly crying face on a lineless circular sunset-shaded sphere with clean upward-arching open-ended sculpted closed eyes, glossy blue tear waterfalls pouring into a shimmering bottom tear pool, uniform round-capped concave-up eyebrows, and an open wailing mouth.",
               defs, [sphere(), water, ink_pair("layer-eyes", "eye", eye_l, eye_r, (0.86, 0.8, 57.25)), ink_pair("layer-eyebrows", "brow", brow_l, brow_r), wail])


@anchor("1f979")
def g_1f979():
    brow_l = Ink("brow-l", [(26.5, 44), (38.5, 41.8), (46.2, 32.8)], 3.4, [(26.5, 41.9), (38, 39.7), (45.2, 31)], 2.8, 7.0)
    brow_r = brow_l.moved("brow-r", flip)
    smile = Ink("mouth", [(53.5, 95.5), (64, 104.5), (74.5, 95.5)], 3.5, [(53.8, 93.7), (64, 102.5), (74.2, 93.7)], 2.8, 7.2, "#C9483B")
    tear_l = "M 27.6 72.4 Q 42.0 78.2 56.0 73.4 C 56.6 77.6 51.8 85.4 41.8 85.8 C 31.8 86.2 26.8 78.6 27.6 72.4 Z"
    tear_r = "M 100.4 72.4 Q 86.0 78.2 72.0 73.4 C 71.4 77.6 76.2 85.4 86.2 85.8 C 96.2 86.2 101.2 78.6 100.4 72.4 Z"
    halo, lens = big_eye_grads()
    defs = [clips(FACE_CLIP, *eye_clips((42, 86), 66.5, 15, 16.5), brow_l.clip(), brow_r.clip(), smile.clip()), blurs(SHADOW, RIDGE),
            join(*face_grads(), rad("blush", 'cx="50%" cy="50%" r="50%"', (0, "#FF5E8A", 0.32), (56, "#FF6B8A", 0.14), (100, "#FF832B", 0))),
            halo, lens,
            lin("tear-brim", 'x1="35%" y1="0%" x2="65%" y2="100%"', (0, "#C8F8FF", "0.92"), (48, "#52C5FF", "0.88"), (100, "#2B74F0", "0.90"))]
    shadows = "\n".join(f'    <path d="{t}" transform="translate({dx} 1.8)" fill="#C94563" fill-opacity="0.20" filter="url(#@blur-shadow)" />' for t, dx in ((tear_l, 0.4), (tear_r, -0.4)))
    pools = "\n\n".join(f'''    <g id="tear-{side}">
      <path d="{t}" fill="url(#@tear-brim)" />
      <path d="{glint}" fill="none" stroke="#FFFFFF" stroke-opacity="0.88" stroke-width="2.2" stroke-linecap="round" />
      <circle cx="{x}" cy="{y}" r="1.4" fill="#FFFDF8" fill-opacity="0.86" />
    </g>''' for side, t, glint, x, y in (("left", tear_l, "M 32.2 79.4 Q 38.5 83.2 46.2 81.8", 50.4, 79.2), ("right", tear_r, "M 78.0 81.8 Q 85.5 83.2 91.8 79.4", 95.4, 77.4)))
    return svg("1f979", "Face Holding Back Tears (U+1F979)", "Sillymoji face holding back tears emoji on a lineless circular sunset-shaded sphere with oversized glossy dark plum eyes, brimming translucent blue tears pooling along the lower rims, gentle concave-up eyebrows, soft rosy cheek blush, and a small tender closed smile.",
               defs, [sphere(blush((25.5, 102.5), 82, 14, 10.5)), *big_eyes(66.5, 6.7, 2.4), f'  <g id="layer-tears">\n{shadows}\n\n{pools}\n  </g>',
                      ink_pair("layer-eyebrows", "brow", brow_l, brow_r), ink_mouth(smile)])


@anchor("1f97a")
def g_1f97a():
    brow_l = Ink("brow-l", [(27, 46.5), (39.2, 44.2), (46.8, 34.8)], 3.6, [(27, 44.3), (38.6, 42), (45.8, 33)], 3.0, 7.4)
    brow_r = brow_l.moved("brow-r", flip)
    pout = Ink("mouth", [(55, 100.2), (64, 90.8), (73, 100.2)], 3.6, [(54.6, 97.9), (64, 88.6), (73.4, 97.9)], 2.9, 7.4, "#C9483B")
    defs = [clips(FACE_CLIP, *eye_clips((42, 86), 68.5, 15, 16.5), brow_l.clip(), brow_r.clip(), pout.clip()), blurs(SHADOW, RIDGE), join(*face_grads()), *big_eye_grads()]
    return svg("1f97a", "Pleading Face (U+1F97A) — Sillymoji v1.0 Anchor", "Lineless circular yellow pleading face emoji with silky multi-hue sunset shading from pale lemon crown through golden yellow and tangerine sides to a luminous rosy-pink bottom bounce, oversized glossy dark plum eyes seated on soft translucent cream-pink lower rims with berry-magenta lower glow and crisp dual catchlights, classic concave-up pleading eyebrows, and a small sculpted inverted-U frown.",
               defs, [sphere(), *big_eyes(68.5, 7.5, 2.6), ink_pair("layer-eyebrows", "brow", brow_l, brow_r), ink_mouth(pout)])


# ---------------------------------------------------------------- cracking face
CHIPPED = ("M 15.90 35.33 L 22.80 34.50 L 19.99 29.37 A 56 56 0 0 1 86.78 12.84 L 82.80 22.80 L 90.00 29.00 L 99.50 36.50 L 105.00 34.00 L 114.33 39.45 "
           "A 56 56 0 0 1 71.41 119.51 L 66.90 115.50 L 64.78 119.99 A 56 56 0 0 1 17.30 94.91 L 17.20 88.50 L 13.58 88.37 A 56 56 0 0 1 15.90 35.33 Z")
# faint light and shade changes between neighbouring shards
PLATES = [
    ("M 103.5 20.2 L 90.0 29.0 L 75.5 25.5 L 62.0 19.8 L 55.0 5.0 L 118.0 5.0 Z", "#FFFCE0", "0.12"),
    ("M 18.0 32.0 L 29.5 38.0 L 36.5 31.0 L 50.5 25.2 L 44.0 6.0 L 6.0 6.0 Z", "#FFFCE0", "0.08"),
    ("M 11.9 91.7 L 24.0 84.5 L 33.0 92.0 L 43.5 100.5 L 40.0 123.0 L 6.0 123.0 Z", "#E65145", "0.10"),
    ("M 69.0 119.8 L 64.0 109.5 L 54.0 106.2 L 48.0 110.2 L 50.0 123.0 L 74.0 123.0 Z", "#E65145", "0.09"),
    ("M 114.0 95.3 L 102.0 88.0 L 95.0 99.0 L 86.5 103.5 L 92.0 123.0 L 122.0 123.0 Z", "#E65145", "0.10"),
]
# lit lower-right lip of each fissure: centreline, stroke width, opacity
CRACK_LIPS = [
    ("M 86.78 12.84 L 82.80 22.80 L 90.00 29.00 L 99.50 36.50 L 105.00 34.00 L 114.33 39.45", "2.2", "0.62"),
    ("M 91.1 30.1 L 76.6 26.6 L 64.6 37.6 L 68.9 48.1 L 63.9 58.6 L 68.1 68.6 L 63.6 76.6 L 66.3 82.3", "1.35", "0.8"),
    ("M 76.6 26.6 L 63.1 20.9 L 51.6 26.3 L 43.6 21.9 L 36.6 24.9", "1.15", "0.68"),
    ("M 100.6 37.6 L 109.6 45.1 L 114.9 54.1", "1.15", "0.68"),
    ("M 64.6 37.6 L 54.6 39.3 L 47.1 42.9", "0.95", "0.56"),
    ("M 13.0 92.8 L 25.1 85.6 L 34.1 93.1 L 44.6 101.6 L 52.6 99.6 L 57.6 103.6", "1.35", "0.8"),
    ("M 25.1 85.6 L 28.6 74.6 L 23.6 66.6 L 19.6 59.1", "0.95", "0.56"),
    ("M 115.1 96.4 L 103.1 89.1 L 94.1 82.6 L 85.1 78.6 L 77.1 80.6 L 72.6 77.6", "1.35", "0.8"),
    ("M 103.1 89.1 L 96.1 100.1 L 87.6 104.6 L 80.6 110.6 L 75.6 109.1", "1.15", "0.68"),
    ("M 19.1 33.1 L 30.6 39.1 L 37.6 32.1 L 45.1 36.6", "1.3", "0.78"),
    ("M 30.6 39.1 L 26.6 49.6 L 30.1 57.6", "0.95", "0.56"),
    ("M 70.1 120.9 L 65.1 110.6 L 69.1 102.9 L 64.6 97.9", "1.3", "0.75"),
    ("M 65.1 110.6 L 55.1 107.3 L 49.1 111.3", "1.0", "0.60"),
]
# tapered fissures: group name, gradient, outlines (trunk first, then branches)
CRACKS = [
    ("upper", "upper", [
        "M 92.6 26.8 L 75.0 23.8 L 62.0 36.1 L 66.6 47.0 L 61.9 57.5 L 66.2 67.5 L 61.9 75.4 L 65.2 81.2 L 63.1 75.6 L 67.8 67.5 L 63.7 57.5 L 69.0 47.0 L 65.0 36.9 L 76.0 27.2 L 91.2 31.2 Z",
        "M 76.0 24.3 L 62.0 18.8 L 50.5 24.4 L 42.5 20.2 L 35.5 23.8 L 42.5 21.4 L 50.5 26.0 L 62.0 20.8 L 75.0 26.7 Z",
        "M 98.4 37.4 L 107.9 44.5 L 113.8 53.0 L 109.1 43.5 L 100.6 35.5 Z",
        "M 63.4 35.7 L 53.3 37.5 L 46.0 41.8 L 53.7 38.9 L 63.6 37.3 Z",
    ]),
    ("lower-left", "lower", [
        "M 13.0 93.5 L 23.9 86.2 L 32.2 93.0 L 43.2 101.4 L 51.4 99.1 L 56.5 102.5 L 51.6 97.9 L 43.8 99.6 L 33.8 91.0 L 24.1 82.8 L 10.8 89.9 Z",
        "M 25.0 84.8 L 28.2 73.4 L 23.1 65.3 L 18.5 58.0 L 21.9 65.7 L 26.8 73.6 L 23.0 84.2 Z",
    ]),
    ("lower-right", "lr", [
        "M 115.0 93.6 L 102.8 86.6 L 93.5 80.5 L 84.1 76.7 L 76.1 78.9 L 71.5 76.5 L 75.9 80.1 L 83.9 78.3 L 92.5 82.5 L 101.2 89.4 L 113.0 97.0 Z",
        "M 101.1 87.4 L 94.4 98.5 L 86.1 103.0 L 79.5 108.9 L 74.5 108.0 L 79.5 110.1 L 86.9 104.0 L 95.6 99.5 L 102.9 88.6 Z",
    ]),
    ("upper-left", "ul", [
        "M 18.9 30.2 L 29.8 36.5 L 36.4 30.1 L 44.0 35.5 L 36.6 31.9 L 29.2 39.5 L 17.1 33.8 Z",
        "M 30.5 38.4 L 26.1 48.6 L 29.0 56.5 L 24.9 48.4 L 28.5 37.6 Z",
    ]),
    ("bottom", "bot", [
        "M 67.2 120.7 L 62.7 109.7 L 67.2 101.8 L 63.5 96.8 L 68.8 101.8 L 65.3 109.3 L 70.8 118.9 Z",
        "M 64.3 108.5 L 54.0 105.6 L 48.0 110.2 L 54.0 106.8 L 63.7 110.5 Z",
    ]),
]


@anchor("1faeb")
def g_1faeb():
    xs, cy, rx, ry = (43.5, 84.5), 58.5, 8.8, 11.5
    smile = Ink("mouth", [(47, 84.5), (64, 95.5), (81, 84.5)], 3.4, [(47.4, 82.4), (64, 93.2), (80.6, 82.4)], 2.8, 7.0, "#C9483B")
    crack = lambda name, x1, y1, x2, y2, mid: lin(f"crack-{name}", f'{USER} x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"', (0, "#3B1A2E"), (mid, "#7A2E26"), (100, "#B84434"))
    defs = [clips(("face", f'<path d="{CHIPPED}" />'), *eye_clips(xs, cy, rx, ry), smile.clip()), blurs(SHADOW, RIDGE), join(*face_grads()),
            join(crack("upper", 90, 29, 62, 82, 46), crack("lower", 12, 92, 57, 102, 50), crack("lr", 114, 95, 71, 77, 48),
                 crack("ul", 18, 32, 44, 56, 48), crack("bot", 69, 120, 54, 97, 48)),
            eye_grads()]
    plates = [f'<path d="{d}" fill="{c}" fill-opacity="{o}" />' for d, c, o in PLATES]
    lips = "\n".join(f'      <path d="{d}" stroke-width="{w}" stroke-opacity="{o}" />' for d, w, o in CRACK_LIPS)
    groups = [f'    <g id="crack-{name}" fill="url(#@crack-{g})">\n' + "\n".join(f'      <path d="{d}" />' for d in ds) + "\n    </g>" for name, g, ds in CRACKS]
    cracks = ('  <g id="layer-cracks" clip-path="url(#@clip-face)">\n    \n'
              f'    <g fill="none" stroke="#FFFCE0" stroke-linecap="round" stroke-linejoin="round">\n{lips}\n    </g>\n\n    \n'
              + "\n\n    \n".join(groups[:3]) + "\n\n" + "\n\n".join(groups[3:]) + "\n  </g>")
    return svg("1faeb", "Cracking Face (U+1FAEB)", "Sillymoji cracking face emoji on a lineless circular sunset-shaded sphere with tiny chipped rim notches, glossy warm-plum eyes, a composed closed smile, and five balanced branching porcelain fissures radiating from the upper-left, upper-right, lower-left, bottom, and lower-right edges.",
               defs, [sphere(plates, CHIPPED), cracks, eyes(xs, cy, rx, ry, "7.0", 3.0, 5.3), ink_mouth(smile)])


# ---------------------------------------------------------------- objects
@anchor("2764")
def g_2764():
    heart = ("M 64.0 113.5 C 60.8 113.5 57.6 111.8 54.2 109.1 C 33.4 92.6 10.5 74.4 10.5 47.5 C 10.5 29.0 24.6 16.5 41.2 16.5 C 51.6 16.5 59.5 21.8 64.0 29.4 "
             "C 68.5 21.8 76.4 16.5 86.8 16.5 C 103.4 16.5 117.5 29.0 117.5 47.5 C 117.5 74.4 94.6 92.6 73.8 109.1 C 70.4 111.8 67.2 113.5 64.0 113.5 Z")
    defs = [clips(("heart", f'<path d="{heart}" />')),
            join(rad("heart-base", f'{USER} cx="56" cy="46" r="76" fx="42" fy="28"', (0, "#FFB58A"), (26, "#FF5454"), (56, "#EE2B47"), (84, "#C9164B"), (100, "#9C1143")),
                 rad("heart-bounce", f'{USER} cx="64" cy="116" r="46"', (0, "#FF78A8", 0.72), (48, "#FF5C8D", 0.34), (100, "#D91E4D", 0)),
                 rad("lobe-glow-l", f'{USER} cx="37" cy="36" r="24"', (0, "#FFD4B8", 0.62), (55, "#FF8C7A", 0.22), (100, "#FF5454", 0)),
                 rad("lobe-glow-r", f'{USER} cx="89" cy="37" r="20"', (0, "#FFC7A8", 0.42), (55, "#FF7878", 0.14), (100, "#EE2B47", 0)),
                 lin("spec-pill", 'x1="20%" y1="0%" x2="80%" y2="100%"', (0, "#FFFDF8", 0.58), (100, "#FFD8C4", 0.12)))]
    body = f'''  <g id="layer-heart">
    <path d="{heart}" fill="url(#@heart-base)" />
    <g clip-path="url(#@clip-heart)">
      <ellipse cx="64" cy="112" rx="48" ry="26" fill="url(#@heart-bounce)" />
      <ellipse cx="37" cy="36" rx="22" ry="17" transform="rotate(-18 37 36)" fill="url(#@lobe-glow-l)" />
      <ellipse cx="89" cy="37" rx="18" ry="14" transform="rotate(14 89 37)" fill="url(#@lobe-glow-r)" />
      <ellipse cx="32.5" cy="34.5" rx="9.5" ry="5.0" transform="rotate(-34 32.5 34.5)" fill="url(#@spec-pill)" />
    </g>
  </g>'''
    return svg("2764", "Red Heart (U+2764)", "Sillymoji plump lineless red heart emoji shaded with our multi-hue Red Ramp from sunlit peach-coral highlight through vermilion and crimson-berry to a hot rose-pink bottom ambient bounce.", defs, [body])


@anchor("1f480")
def g_1f480():
    """2620 embeds this skull: gen_lane_B.skull_group() re-namespaces the returned SVG."""
    skull = "M 64 9 C 92 9 113 27 113 54 C 113 70 105 80 94 85 L 94 100 C 94 110 88 117 78 117 L 50 117 C 40 117 34 110 34 100 L 34 85 C 23 80 15 70 15 54 C 15 27 36 9 64 9 Z"
    jaw = "M 34 96 L 94 96 L 94 100 C 94 110 88 117 78 117 L 50 117 C 40 117 34 110 34 100 Z"
    socket = lambda x, rot: f'<ellipse cx="{x}" cy="60" rx="13" ry="14.5" transform="rotate({rot} {x} 60)" />'
    defs = [clips(("skull", f'<path d="{skull}" />'), ("eye-l", socket(44, 8)), ("eye-r", socket(84, -8)), ("jaw", f'<path d="{jaw}" />')),
            blurs(SHADOW, ("soft", 3.2)),
            "\n".join([rad("base", f'{USER} cx="58" cy="46" r="76" fx="46" fy="24"', (0, "#FFFFFF"), (24, "#FAF9FF"), (52, "#E9EBF6"), (86, "#C5CCE6"), (100, "#A7B2DB")),
                       rad("bounce", f'{USER} cx="64" cy="122" r="44"', (0, "#9CA8FF", 0.62), (50, "#B9B4F5", 0.26), (100, "#9CA8FF", 0)),
                       rad("crown", f'{USER} cx="56" cy="24" r="34"', (0, "#FFFFFF", 0.8), (55, "#FFFFFF", 0.28), (100, "#FFFFFF", 0)),
                       rad("cheek", f'{USER} cx="0" cy="0" r="1" gradientTransform="translate(26 84) scale(14 10)"', (0, "#FFC9DA", 0.34), (100, "#FFC9DA", 0)),
                       lin("socket", 'x1="46%" y1="0%" x2="54%" y2="100%"', (0, "#26111F"), (46, "#36182B"), (82, "#582344"), (100, "#873865")),
                       rad("caustic-l", f'{USER} cx="44" cy="70" r="10"', (0, "#BD5B8D", 0.5), (100, "#BD5B8D", 0)),
                       rad("caustic-r", f'{USER} cx="84" cy="70" r="10"', (0, "#BD5B8D", 0.5), (100, "#BD5B8D", 0)),
                       rad("vignette", f'{USER} cx="64" cy="60" r="46"', (0, "#1D0B17", 0), (100, "#1D0B17", 0.3))])]
    body = f'''  <g id="layer-skull">
    <path d="{skull}" fill="url(#@base)" />
    <g clip-path="url(#@clip-skull)">
      <ellipse cx="64" cy="121" rx="50" ry="22" fill="url(#@bounce)" />
      <ellipse cx="56" cy="24" rx="34" ry="18" transform="rotate(-10 56 24)" fill="url(#@crown)" />
      <ellipse cx="26" cy="84" rx="14" ry="10" fill="url(#@cheek)" />
      <ellipse cx="102" cy="84" rx="14" ry="10" fill="url(#@cheek)" />

      <!-- cool contact shadow cushioning the sockets and nose -->
      <g fill="#7E88B5" fill-opacity="0.26" filter="url(#@blur-shadow)">
        <ellipse cx="45.2" cy="62" rx="14" ry="15.5" transform="rotate(8 45.2 62)" />
        <ellipse cx="82.8" cy="62" rx="14" ry="15.5" transform="rotate(-8 82.8 62)" />
        <path d="M 65 78 C 62 78 57 88 59 92 C 60 94 63 93 65 91 C 67 93 70 94 71 92 C 73 88 68 78 65 78 Z" />
      </g>

      <!-- eye sockets: deep plum lens with berry caustic -->
      <ellipse cx="44" cy="60" rx="13" ry="14.5" transform="rotate(8 44 60)" fill="url(#@socket)" />
      <ellipse cx="84" cy="60" rx="13" ry="14.5" transform="rotate(-8 84 60)" fill="url(#@socket)" />
      <g clip-path="url(#@clip-eye-l)">
        <ellipse cx="44" cy="70" rx="11" ry="7" fill="url(#@caustic-l)" />
        <rect x="28" y="44" width="34" height="34" fill="url(#@vignette)" />
      </g>
      <g clip-path="url(#@clip-eye-r)">
        <ellipse cx="84" cy="70" rx="11" ry="7" fill="url(#@caustic-r)" />
        <rect x="66" y="44" width="34" height="34" fill="url(#@vignette)" />
      </g>

      <!-- nose cavity -->
      <path d="M 64 77 C 61 77 56 87 58 91 C 59 93 62 92 64 90 C 66 92 69 93 70 91 C 72 87 67 77 64 77 Z" fill="#3B1A2E" />
      <path d="M 64 78.5 C 62.5 80 61 82.5 60.6 85" fill="none" stroke="#8C5978" stroke-opacity="0.5" stroke-width="1.2" stroke-linecap="round" />

      <!-- jaw: soft under-lip shade and tooth seams -->
      <g clip-path="url(#@clip-jaw)">
        <rect x="34" y="97" width="60" height="3" fill="#7E88B5" fill-opacity="0.22" filter="url(#@blur-shadow)" />
      </g>
      <g stroke="#3B1A2E" stroke-opacity="0.88" stroke-width="2.6" stroke-linecap="round" fill="none">
        <path d="M 44 103 L 84 103" />
        <path d="M 54 103 L 54 112" />
        <path d="M 64 103 L 64 112" />
        <path d="M 74 103 L 74 112" />
      </g>
    </g>
  </g>'''
    return svg("1f480", "Skull (U+1F480)", "Sillymoji skull emoji: a plump lineless pearl-white cranium and jaw shaded with periwinkle-lavender hems, deep plum eye sockets with a berry caustic glow, an inverted-heart nose cavity, and soft plum tooth seams along the jaw.", defs, [body], gap="", end="\n")


def render(stem):
    return REG[stem]()


def main(argv):
    for stem in argv or REG:
        with open(os.path.join(OUT_DIR, f"{stem}.svg"), "w") as fh:
            fh.write(render(stem))
        print("wrote", stem)


if __name__ == "__main__":
    main(sys.argv[1:])
