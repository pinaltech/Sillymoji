"""Food & Drink kit (Spec 06 directive 5): food ramps, 3/4 tabletop primitives and shared garnishes.

Camera: 18 degree tabletop tilt, so every round top (plate, bowl, cup, pie) is an ellipse with
ry ~ 0.3 rx and the front wall is visible below it.  Baked goods only ever use caramel / cinnamon
shadows (never a cool grey), and glass carries caustics.
"""
import re

from objlib import *

# ---------------------------------------------------------------------------- food ramps
RAMPS["crust"] = dict(highlight="#FFE3A8", core="#EBA955", falloff="#BA7342", deep="#854434", bounce="#E8785E")
RAMPS["toast"] = dict(highlight="#FFD98A", core="#D98A3E", falloff="#A8552E", deep="#6E2E2A", bounce="#D6604E")
RAMPS["crumb"] = dict(highlight="#FFFFF0", core="#FFF4CC", falloff="#F7DCA0", deep="#D9A062", bounce="#FFB88A")
RAMPS["choc"] = dict(highlight="#C98A68", core="#8A4A36", falloff="#5E2E2C", deep="#3A1A28", bounce="#B85E6B")
RAMPS["cheese"] = dict(highlight="#FFF6A8", core="#FFD84A", falloff="#F0A82A", deep="#B8661E", bounce="#FF9E6B")
RAMPS["meat"] = dict(highlight="#FFC9CE", core="#F2727E", falloff="#CF3F5A", deep="#8C1F45", bounce="#FF8FB0")
RAMPS["roast"] = dict(highlight="#E8A36E", core="#B8602E", falloff="#8A3A26", deep="#4F1E26", bounce="#C9604E")
RAMPS["tomato"] = dict(highlight="#FFB58A", core="#FF4B3E", falloff="#D4223F", deep="#8F1245", bounce="#FF78A8")
RAMPS["plum2"] = dict(highlight="#C9A3F2", core="#7A44C9", falloff="#4C2A9A", deep="#2A1466", bounce="#B060E0")
RAMPS["berry"] = dict(highlight="#9DB4FF", core="#4A5FE0", falloff="#2E3AA8", deep="#1B1F6E", bounce="#8A6BFF")
RAMPS["melon"] = dict(highlight="#F6FFC4", core="#CDEE7A", falloff="#9BCF52", deep="#4E8F3A", bounce="#7CE0A8")
RAMPS["flesh"] = dict(highlight="#FFFDE6", core="#FFF3A6", falloff="#FFD966", deep="#E8A030", bounce="#FFB07A")
RAMPS["milk"] = dict(highlight="#FFFFFF", core="#FFFDFB", falloff="#F3EBF8", deep="#D8D0EE", bounce="#E3DCF8")
RAMPS["tea"] = dict(highlight="#FFE29A", core="#F2A648", falloff="#C26A2E", deep="#7A3326", bounce="#E8785E")
RAMPS["coffee"] = dict(highlight="#C98A68", core="#8A4A36", falloff="#5E2E2C", deep="#3A1A28", bounce="#B85E6B")
RAMPS["beer"] = dict(highlight="#FFF0A0", core="#FFC836", falloff="#EE9422", deep="#A8541E", bounce="#FF9E6B")
RAMPS["wine"] = dict(highlight="#FF8DA0", core="#C9164B", falloff="#8C1038", deep="#5A0C2E", bounce="#E8506E")
RAMPS["ice"] = dict(highlight="#FFFFFF", core="#DDF6FF", falloff="#A9DCF7", deep="#6FA6E8", bounce="#B8C8F5")
RAMPS["glassw"] = dict(highlight="#FFFFFF", core="#E9F8FF", falloff="#C2E4FA", deep="#8FB4EC", bounce="#C5CCF8")
RAMPS["leafd"] = dict(highlight="#9DE86A", core="#2EB85A", falloff="#0F8C6A", deep="#0A5560", bounce="#4ED8C0")
RAMPS["sage"] = dict(highlight="#E6F7A8", core="#A5D86A", falloff="#6FB75A", deep="#2F7A55", bounce="#7CE0B0")
RAMPS["sunny"] = dict(highlight="#FFFDEA", core="#FFE866", falloff="#FFC428", deep="#E8892A", bounce="#FF9E7A")
RAMPS["carrot"] = dict(highlight="#FFC27A", core="#FF8A1F", falloff="#E3511F", deep="#A82E3A", bounce="#FF7388")
RAMPS["spud"] = dict(highlight="#F5D9A3", core="#D9A46A", falloff="#B0703E", deep="#6E3A26", bounce="#D6804E")
RAMPS["noodle"] = dict(highlight="#FFF6C4", core="#FFE59A", falloff="#F0C25E", deep="#C28A3A", bounce="#FFB07A")
RAMPS["salmon"] = dict(highlight="#FFD0C0", core="#FF8E72", falloff="#EE5A56", deep="#A8283E", bounce="#FF8FA0")
RAMPS["nori"] = dict(highlight="#5E5A8E", core="#3A3560", falloff="#262046", deep="#150F2E", bounce="#5C4AD0")
RAMPS["rice"] = dict(highlight="#FFFFFF", core="#FFFDFC", falloff="#F1ECF8", deep="#CBC6E6", bounce="#E3DCF8")
RAMPS["pinkcake"] = dict(highlight="#FFF0F6", core="#FFC6DC", falloff="#FF93BC", deep="#D45A92", bounce="#FFA3D2")
RAMPS["ceramic"] = dict(highlight="#FFFFFF", core="#F6F4FF", falloff="#D9DEF4", deep="#AEB8E2", bounce="#C5CCF2")
RAMPS["terra"] = dict(highlight="#FFC4A0", core="#E07A4A", falloff="#B8483A", deep="#6E2A33", bounce="#E8788A")
RAMPS["tin"] = dict(highlight="#FFFFFF", core="#DCE4F8", falloff="#A5B2DA", deep="#5F6C9E", bounce="#B8C8F5")
RAMPS["honey"] = dict(highlight="#FFF0A0", core="#FFB82E", falloff="#E8801E", deep="#9E4A1E", bounce="#FF9E6B")
RAMPS["cream2"] = dict(highlight="#FFFFFF", core="#FFF8EE", falloff="#FBE6D2", deep="#E0B79A", bounce="#FFC0A8")
RAMPS["lemonpeel"] = dict(highlight="#FFFBB0", core="#FFE81F", falloff="#FFBE1F", deep="#E07A1E", bounce="#FF9E6B")
RAMPS["limeg"] = dict(highlight="#E0FF9A", core="#8CE03A", falloff="#3DB24A", deep="#14784E", bounce="#5CEAD4")
RAMPS["avo"] = dict(highlight="#F2FF9C", core="#C4E85A", falloff="#8CC74A", deep="#4E8F3A", bounce="#7CE0A8")
RAMPS["avoskin"] = dict(highlight="#7FB05A", core="#3F7A3E", falloff="#265A3A", deep="#17343A", bounce="#3FA088")
RAMPS["shell"] = dict(highlight="#C9936A", core="#8A5636", falloff="#5E3228", deep="#3A1A28", bounce="#B85E6B")

SHD = "#4A2A66"
DARK = "#3B1A2E"


# ---------------------------------------------------------------------------- shape helpers
def blob(cx, cy, rx, ry, k=0.0):
    return ell(cx, cy, rx, ry)


def ball(g, cx, cy, r, ramp, **kw):
    kw.setdefault("gloss", True)
    kw.setdefault("crown", 0.6)
    P(g, circ(cx, cy, r), ramp, bbox=(cx - r, cy - r, cx + r, cy + r), **kw)


def oval(g, cx, cy, rx, ry, ramp, rot=0, **kw):
    kw.setdefault("gloss", True)
    kw.setdefault("crown", 0.6)
    s = Shape().fill(ell(cx, cy, rx, ry))
    if rot:
        s = s.tf(R(rot, cx, cy))
    m = max(rx, ry)
    P(g, s, ramp, bbox=(cx - rx, cy - ry, cx + rx, cy + ry) if not rot else (cx - m, cy - m, cx + m, cy + m), **kw)


def seeds(g, pts, color="#3B1A2E", rx=1.6, ry=2.6, rot=0, op=1.0):
    s = Shape()
    for x, y in pts:
        s = s + Shape().fill(ell(x, y, rx, ry)).tf(R(rot, x, y))
    I(g, s, color, op=op)


def dots(g, pts, r, color, op=1.0):
    s = Shape()
    for x, y in pts:
        s.disc(x, y, r)
    I(g, s, color, op=op)


def leaf2(g, x0, y0, x1, y1, w=8, ramp="leaf", sh=True, vein=True):
    P(g, leaf_d(x0, y0, x1, y1, w), ramp, sh=sh, bbox=(min(x0, x1) - w, min(y0, y1) - w, max(x0, x1) + w, max(y0, y1) + w), gloss=False, crown=0.5)
    if vein:
        I(g, f"M {f(x0 + (x1 - x0) * 0.06)} {f(y0 + (y1 - y0) * 0.06)} L {f(x0 + (x1 - x0) * 0.86)} {f(y0 + (y1 - y0) * 0.86)}", "#0D696B", w=1.4, op=0.4)


def leaf_d(x0, y0, x1, y1, w):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    L_ = math.hypot(dx, dy) or 1
    nx, ny = -dy / L_ * w, dx / L_ * w
    return f"M {f(x0)} {f(y0)} Q {f(mx + nx)} {f(my + ny)} {f(x1)} {f(y1)} Q {f(mx - nx)} {f(my - ny)} {f(x0)} {f(y0)} Z"


def stalk(g, d, w=4.5, ramp="brown", sh=False):
    L(g, d, w, ramp, sh=sh, flat=True)


def lblob(g, pts, ramp, closed=True, **kw):
    """Smooth closed lit blob through points (Catmull-Rom)."""
    kw.setdefault("gloss", True)
    P(g, catmull(pts, closed=True), ramp, **kw)


def ring_d(cx, cy, ro, ri, ryo=None, ryi=None):
    ryo = ro if ryo is None else ryo
    ryi = ri if ryi is None else ryi
    return ell(cx, cy, ro, ryo) + " " + ell(cx, cy, ri, ryi)


def steam(g, x, y, h=22, n=1, dx=0, op=0.85, w=3.6):
    for i in range(n):
        xx = x + i * 11 + dx
        d = f"M {f(xx)} {f(y)} C {f(xx - 6)} {f(y - h * .3)} {f(xx + 6)} {f(y - h * .6)} {f(xx)} {f(y - h)}"
        I(g, d, "#B8C4F0", w=w, op=op)


def drip_d(x, y, w, h):
    """Rounded drip hanging from y (wide at top)."""
    return f"M {f(x - w / 2)} {f(y)} L {f(x + w / 2)} {f(y)} L {f(x + w / 2)} {f(y + h - w / 2)} " + arc(x, y + h - w / 2, w / 2, 0, 180, move=False) + " Z"


def sprinkle(g, x, y, ang, col, ln=7, w=3.2):
    dx, dy = ln / 2 * math.cos(math.radians(ang)), ln / 2 * math.sin(math.radians(ang))
    I(g, f"M {f(x - dx)} {f(y - dy)} L {f(x + dx)} {f(y + dy)}", col, w=w)


def sprinkles(g, pts, cols=("#FF5E8A", "#3DBBFF", "#FFE03D", "#3BD466", "#9E5CFF", "#FFFFFF")):
    for i, (x, y) in enumerate(pts):
        sprinkle(g, x, y, (i * 53) % 180, cols[i % len(cols)])


def table_ell(g, cx, cy, rx, ry, ramp="pearl", **kw):
    P(g, ell(cx, cy, rx, ry), ramp, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), **kw)


def plate(g, cx, cy, rx, ry=None, ramp="ceramic"):
    """Tilted plate: lower rim wall, top ellipse, inner well."""
    ry = ry or rx * 0.3
    # one upright-sided wall: a second ellipse 4px lower crosses the top and leaves a notch at both ends
    wall = (f"M {f(cx - rx)} {f(cy)} L {f(cx - rx)} {f(cy + 4)} " + arc(cx, cy + 4, rx, 180, 0, move=False, ry=ry)
            + f" L {f(cx + rx)} {f(cy)} " + arc(cx, cy, rx, 0, -180, move=False, ry=ry) + " Z")
    P(g, wall, ramp, hem=True, sh=True, bbox=(cx - rx, cy - ry, cx + rx, cy + ry + 4), crown=0.2)
    P(g, ell(cx, cy, rx, ry), ramp, sh=False, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), crown=0.8)
    P(g, ell(cx, cy + 0.6, rx * 0.74, ry * 0.72), "white", sh=False, bbox=(cx - rx, cy - ry, cx + rx, cy + ry), flat=True, op=0.55)


def receive(g, d):
    """Register `d` as a surface that catches contact shadows without casting one: clear glass poured over a drink must
    not shadow its own contents (it turned beer, whisky and ice cream grey)."""
    s = sh_of(d)
    g.sh.append(s.tf(g.xf) if g.xf else s)


def cast(g, d, color, onto):
    """Contact shadow of `d` on the surface `onto` only (a path string): a part that lies over a dark and a pale surface needs
    one per surface, because a single colour glows on the first or stains the second (spec 12.8)."""
    soft(g, sh_of(d).tf(T(1, 1.8)), color, 0.22, 1.6, clip=onto)


def net(g, d, color, op, clip=None):
    """Translucent strokes that cross: the opacity sits on the group, so the crossings do not add up (spec 12.9)."""
    I(g, d, color, clip=clip)
    g.layers[-1] = g.layers[-1].replace('<g id="', f'<g opacity="{op}" id="', 1)


def glass_wall(g, d, ramp="glassw", op=0.5, hem="#8FA6E8", bbox=None):
    P(g, d, ramp, op=op, hem=hem, sh=False, bbox=bbox, crown=0.4, gloss=False)
    receive(g, d)


def open_rim(d):
    """Glass outline without its top edge; the rim ellipse draws that edge, and a straight line would cut across it."""
    m = re.match(r"M (\S+ \S+) L (.*) Z$", d)
    return f"M {m[2]} L {m[1]}" if m else d[:-2]


def tag(g, *a, **k):
    pass


def petals(cx, cy, n, dist, rx, ry, rot=0):
    sh = Shape()
    for i in range(n):
        a = rot + i * 360 / n
        sh = sh + Shape().fill(ell(cx, cy - dist, rx, ry)).tf(R(a, cx, cy))
    return sh

RAMPS.setdefault("leaf", dict(highlight="#C8FA75", core="#3BD466", falloff="#12A67C", deep="#0D696B", bounce="#5CEAD4"))


def fork_d(cx, top, bot, w=26, t=4.4):
    """Fork pointing up: four tines, a shoulder and a handle, as ONE outline (overlapping pieces show seams in the hem)."""
    hw, gap, sy = w / 2, (w - 4 * t) / 3, top + 32
    d = f"M {f(cx - hw)} {f(top + 30)} L {f(cx - hw)} {f(top + t / 2)} "
    for i in range(4):
        x = cx - hw + i * (t + gap)
        d += arc(x + t / 2, top + t / 2, t / 2, 180, 360, move=False) + " "
        if i < 3:
            d += f"L {f(x + t)} {f(sy)} " + arc(x + t + gap / 2, sy, gap / 2, 180, 0, move=False) + f" L {f(x + t + gap)} {f(top + t / 2)} "
    return d + (f"L {f(cx + hw)} {f(top + 30)} C {f(cx + hw)} {f(top + 48)} {f(cx + 5)} {f(top + 48)} {f(cx + 4)} {f(top + 58)} L {f(cx + 4)} {f(bot - 4)} "
                f"C {f(cx + 4)} {f(bot + 2)} {f(cx - 4)} {f(bot + 2)} {f(cx - 4)} {f(bot - 4)} L {f(cx - 4)} {f(top + 58)} "
                f"C {f(cx - 5)} {f(top + 48)} {f(cx - hw)} {f(top + 48)} {f(cx - hw)} {f(top + 30)} Z")
