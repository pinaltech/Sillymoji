"""Sillymoji Extended set, wave 3 (Spec 27.2): power/UI/retro tech, hands/faces/figures, alchemy, vehicles & objects, checkboxes/flags/crosses, Xiangqi."""
import math
from waves.wave1_games import *  # noqa: F401,F403
from waves.wave1_games import INK, text_shape, rr_d, kanji, TILE_INK, TILE_GROW
from waves.wave2_board_astro import Z, ln, strk, pol, gear_d, crescent_d, wheel, side_car  # noqa: F401
from objlib import *  # noqa: F401,F403
from objects.media import bell_moulding, desk_phone, grip_grooves, rim_seam  # also registers the RGI phones, printers and disks reused by REG[stem]
from reg import REG, sym
from travel.ground import arch, stripe, windscreen

# the handset of the RGI desk phone 260e
CURVED_HANDSET = ("M 8 47 C 8 30 22 22 36 24 C 54 27 74 27 92 24 C 106 22 120 30 120 47 C 120 58 112 60 104 59 C 96 58 93 54 91 50 "
                  "C 88 45 84 43 78 43 H 50 C 44 43 40 45 37 50 C 35 54 32 58 24 59 C 16 60 8 58 8 47 Z")

RAMPS["lips"] = dict(highlight="#FF9AA8", core="#FF4D6A", falloff="#D41F5C", deep="#8E1048", bounce="#FF8DA8")





# ------------------------------------------------------------------------------ 1. power, UI & retro tech
@sym("23fb", "power symbol: a thick green open ring with a vertical bar through the gap at the top")
def _(g):
    Z(g, strk(arc(64, 68, 42, -50, 230), 12) + ln(64, 14, 64, 62, 12), "green", bbox=(14, 10, 114, 114))


@sym("23fe", "power sleep symbol: a plump blue crescent moon with a small gold star")
def _(g):
    P(g, crescent_d(64, 66, 50, 92, 42), "blue", sh=False, bbox=(14, 16, 86, 116), gloss=True, crown=0.6)
    P(g, star_d(98, 36, 14, 0.5, 4, 2), "yellow", sh=False, bbox=(84, 22, 112, 50), gloss=True)


@sym("23ff", "observer eye symbol: an eye in side view, two blue lids meeting at the left and a curved eyeball with a teal iris at the right")
def _(g):
    lens = "M 94 25 C 120 41 120 87 94 103 C 72 87 72 41 94 25 Z"
    P(g, lens, "pearl", hem="#7E8BC4", sh=False, bbox=(77, 25, 114, 103), gloss=False)
    P(g, ell(99, 64, 13, 24), "teal", sh=False, bbox=(86, 40, 112, 88), gloss=False, clip=lens)
    P(g, ell(102, 64, 6, 13), "plum", sh=False, bbox=(96, 51, 108, 77), gloss=False, flat=True)
    P(g, circ(97, 53, 4.5), "pearl", sh=False, bbox=(92, 48, 102, 58), gloss=False, flat=True)
    Z(g, strk("M 110 18 L 14 64 L 110 110", 11), "blue", bbox=(8, 12, 116, 116), gloss=False)


@sym("2325", "option key: a blue option-key glyph made of a bent line with a short bar at the top right")
def _(g):
    Z(g, strk("M 14 30 H 44 L 80 98 H 114", 12) + ln(70, 30, 114, 30, 12), "blue", bbox=(8, 24, 120, 104))


@sym("2387", "alternative key: a blue alternate-key glyph, a low bar stepping up to a high bar that ends in an open triangle, beside a separate low bar")
def _(g):
    s = strk("M 13 99 H 39 L 66 52 H 80", 11) + strk("M 82 32 L 116 52 L 82 72 Z", 10) + ln(70, 99, 115, 99, 11)
    Z(g, s, "blue", bbox=(7, 26, 121, 105), gloss=False)


@sym("1f5b3", "old personal computer: a cream beige desktop case under a boxy CRT monitor showing a green prompt")
def _(g):
    P(g, rr(42, 78, 44, 14, 3), "sand", sh=False)
    P(g, rr(14, 86, 100, 28, 6), "cream", hem="#C98A55", sh=True, bbox=(14, 86, 114, 114), gloss=True)
    P(g, rr(76, 96, 28, 5, 2.5), "plum", sh=False, bbox=(76, 96, 104, 101), gloss=False, flat=True)
    P(g, circ(26, 100, 3.5), "green", sh=False, bbox=(22, 96, 30, 104), gloss=True)
    P(g, rr(24, 8, 80, 76, 12), "cream", hem="#C98A55", sh=True, bbox=(24, 8, 104, 84), gloss=True)
    P(g, rr(34, 18, 60, 52, 8), "navy", sh=False, bbox=(34, 18, 94, 70), gloss=True)
    I(g, "M 44 34 L 54 42 L 44 50", "#5CEAD4", w=4)
    I(g, "M 60 52 H 76", "#5CEAD4", w=4)


@sym("1f5b4", "hard disk: an open steel hard drive standing upright, with a mirror platter, a slate read arm reaching in from the lower right, a green label and corner screws")
def _(g):
    # upright 3.5 inch proportions: a landscape case with a round pivot reads as a record player
    P(g, rr(19, 6, 90, 116, 9), "steel", hem=True, sh=True, bbox=(19, 6, 109, 122), gloss=False)
    I(g, Shape().disc(64, 51, 39.5), "#5C678F", op=0.55)
    P(g, circ(64, 51, 38), "pearl", hem=True, sh=False, bbox=(26, 13, 102, 89), gloss=False)
    disc = circ(64, 51, 37)
    for a0, op in ((-75, 0.5), (105, 0.5)):
        (x0, y0), (x1, y1) = arc_pt(64, 51, 60, a0), arc_pt(64, 51, 60, a0 + 34)
        I(g, poly_d([(64, 51), (x0, y0), (x1, y1)]), "#9CA8D6", op=op, clip=disc)
    P(g, circ(64, 51, 12), "steel", sh=True, bbox=(52, 39, 76, 63), gloss=False)
    P(g, circ(64, 51, 4), "slate", sh=False, flat=True)
    P(g, rr(68, 92, 34, 23, 5), "slate", sh=True, bbox=(68, 92, 102, 115), gloss=False)
    P(g, Shape().fill(rpoly([(78.5, 107.3), (91.5, 90.7), (52, 65), (47, 69)], 2)).disc(85, 99, 10.5), "slate", sh=True, bbox=(47, 65, 95.5, 109.5), gloss=False)
    P(g, circ(85, 99, 6), "silver", sh=False, bbox=(79, 93, 91, 105), gloss=False)
    P(g, rr(28, 100, 30, 13, 3), "green", sh=False, bbox=(28, 100, 58, 113), gloss=False)
    I(g, Shape().disc(27, 14, 2.8).disc(101, 14, 2.8).disc(27, 91, 2.8), "#5C678F")


@sym("1f580", "telephone on top of modem: a red desk phone with its handset on the cradle, standing on a cream modem box with indicator lights")
def _(g):
    P(g, rr(10, 82, 108, 36, 9), "cream", hem="#C98A55", sh=True, bbox=(10, 82, 118, 118), gloss=False)
    for x, c in ((26, "green"), (42, "yellow"), (58, "green")):
        P(g, circ(x, 101, 5), c, sh=False, bbox=(x - 5, 96, x + 5, 106), gloss=False)
    P(g, rr(78, 98, 28, 6, 3), "plum", sh=False, flat=True)
    g.xf = mm(T(0, -31), S(0.82, 0.82, 64, 112))
    desk_phone(g, CURVED_HANDSET, (8, 23, 120, 60))
    I(g, "M 0 50 Q 20 53.5 40 50 M 128 50 Q 108 53.5 88 50", "#8F1245", w=1.8, op=0.4, clip=CURVED_HANDSET)
    I(g, "M 0 110 H 128", "#8F1245", w=1.8, op=0.4, clip=rr(8, 76, 112, 40, 14))
    g.xf = None


@sym("1f5d4", "desktop window: a pearl application window with a blue title bar, three round buttons above a sky-glass picture and four text lines")
def _(g):
    P(g, rr(10, 16, 108, 96, 12), "pearl", hem=True, sh=True, bbox=(10, 16, 118, 112), gloss=False)
    P(g, "M 10 28 Q 10 16 22 16 H 106 Q 118 16 118 28 V 38 H 10 Z", "blue", sh=False, bbox=(10, 16, 118, 38), gloss=True)
    for x, c in ((24, "red"), (38, "yellow"), (52, "green")):
        P(g, circ(x, 27, 4.5), c, sh=False, bbox=(x - 5, 22, x + 5, 32), gloss=False, flat=True)
    P(g, rr(22, 50, 52, 48, 5), "glass", sh=False, bbox=(22, 50, 74, 98), gloss=False, flat=True)
    for y, w in ((53, 22), (67, 18), (81, 22), (95, 12)):
        I(g, Shape().line(84, y, 84 + w, y, 6), "#9CA8D6", op=0.9)


def horn(g, ox=0):
    grip = rr(30 + ox, 70, 14, 36, 5)
    P(g, grip, "slate", sh=True, bbox=(30 + ox, 76, 44 + ox, 106), gloss=True)
    grip_grooves(g, grip, (89, 94.5, 100))
    cone = rpoly([(x + ox, y) for x, y in ((14, 46), (38, 46), (92, 15), (92, 105), (38, 80), (14, 80))], [6, 5, 2, 2, 5, 6])
    P(g, cone, "red", sh=True, bbox=(14 + ox, 15, 94 + ox, 105), gloss=True)
    rim_seam(g, cone, 37 + ox, "#7A1040")
    P(g, rr(86 + ox, 14, 12, 92, 6), "yellow", sh=False, bbox=(86 + ox, 14, 98 + ox, 106), gloss=True)


@sym("1f56b", "bullhorn: a red megaphone with a gold flared rim, a seam behind the horn and a ridged slate handle")
def _(g):
    horn(g, 4)


@sym("1f56c", "bullhorn with sound waves: a red megaphone with a gold flared rim, a ridged slate handle and three gold curved sound waves in front")
def _(g):
    horn(g, -14)
    for i, r_ in enumerate((14, 28, 42)):
        Z(g, strk(arc(88, 60, r_, -45, 45), 8), "yellow", bbox=(80, 10, 126, 110))


def bell(g, cx=64, cy=0, s=1.0):
    """The RGI bell (1f514) at a size that leaves room for sound arcs."""
    g.xf = mm(T(cx, cy + 1 * s), mm(S(0.78 * s), T(-64, -8)))
    P(g, circ(64, 108, 12), "gold", sh=True, bbox=(52, 96, 76, 120), gloss=False)
    L(g, circle_d(64, 16, 6), 5, "gold", sh=False)
    P(g, "M 64 22 C 40 22 34 44 34 62 C 34 78 24 86 14 96 H 114 C 104 86 94 78 94 62 C 94 44 88 22 64 22 Z", "gold", bbox=(14, 22, 114, 96), gloss=True, crown=0.7)
    bell_moulding(g)
    P(g, rr(10, 94, 108, 11, 5.5), "gold", sh=True)
    HL(g, "M 44 36 C 40 50 40 66 38 78", 4.5, 0.65)
    g.xf = None


@sym("1f56d", "ringing bell: a gold bell with a clapper and curved motion arcs on both sides")
def _(g):
    bell(g, 64, 14, 1.0)
    for a0, a1 in ((150, 210), (-30, 30)):
        Z(g, strk(arc(64, 56, 53, a0 + 4 * (1 if a0 > 0 else -1), a1 + 4 * (1 if a0 > 0 else -1)), 7), "orange", bbox=(4, 20, 124, 100), gloss=False)


def envelope_seams(g, x, y, w, h, r):
    """Flap and lower folds of the RGI envelope 2709, cut off at the paper's edge."""
    d = rr(x, y, w, h, r)
    I(g, f"M {x - 2} {y + h} L {f(x + w * 0.37)} {f(y + h * 0.44)} M {x + w + 2} {y + h} L {f(x + w * 0.63)} {f(y + h * 0.44)}", "#B9C2E4", w=2.2, clip=d)
    I(g, f"M {x - 2} {y + 2} L {f(x + w / 2)} {f(y + h * 0.56)} L {x + w + 2} {y + 2}", "#9CA8D6", w=3.4, clip=d)


@sym("1f584", "envelope with lightning: a pearl envelope with a V-shaped flap seam, two lower folds and a yellow lightning bolt across its corner")
def _(g):
    P(g, rr(8, 26, 104, 72, 10), "pearl", hem="#7E8BC4", sh=True, bbox=(8, 26, 112, 98), gloss=False)
    envelope_seams(g, 8, 26, 104, 72, 10)
    P(g, bolt_d(98, 82, 1.25), "yellow", sh=True, shadow=RAMPS["pearl"]["deep"], bbox=(70, 52, 126, 118), gloss=True)


@sym("1f585", "flying envelope: a pearl envelope with a V-shaped flap seam and two lower folds, lifted by two feathered wings, with three soft speed lines below")
def _(g):
    wing = "M 82 70 C 84 40 98 14 119 11 C 124 21 121 30 114 35 C 121 37 120 47 110 51 C 114 56 108 67 96 70 Z"
    for sx in (1, -1):
        s = Shape().fill(wing, 2).tf((sx, 0, 0, 1, 64 - sx * 64, 0))
        P(g, Shape().fill(wing).tf((sx, 0, 0, 1, 64 - sx * 64, 0)), "storm", hem="#7E8BC4", sh=True, bbox=s.bbox(), gloss=False)
        g.xf = (sx, 0, 0, 1, 64 - sx * 64, 0)
        I(g, "M 118 33.5 C 106 38 100 41 95 47 L 86 59 M 114 49.7 C 104 53 100 55 96 59", "#7E8BC4", w=2.4, op=0.75, clip=wing)
        g.xf = None
    g.xf = R(-8, 64, 66)
    P(g, rr(30, 46, 68, 48, 8), "pearl", hem="#7E8BC4", sh=True, bbox=(30, 46, 98, 94), gloss=False)
    envelope_seams(g, 30, 46, 68, 48, 8)
    g.xf = None
    for x, y0, y1 in ((46, 106, 113), (64, 104, 119), (82, 102, 109)):
        I(g, f"M {x} {y0} V {y1}", "#9CA8D6", w=5, op=0.8)


# ------------------------------------------------------------------------------ 2. hands, faces & figures
@sym("263b", "black smiling face: a plum-black ball with two yellow oval eyes and a wide yellow smile")
def _(g):
    ball(g, 64, 64, 56, "plum", sh=False, crown=0.5)
    dark_rim(g, circ(64, 64, 56), op=0.5)
    for x in (45, 83):
        P(g, ell(x, 50, 8.6, 12.4), "yellow", sh=False, gloss=False, flat=True)
    Z(g, strk("M 32 74 Q 64 112 96 74", 8), "yellow", bbox=(28, 70, 100, 100))


@sym("1f5e2", "lips: plump rose-red lips with a gentle cupid's bow and a berry mouth line that tapers into both corners")
def _(g):
    # one body for both lips: a separate upper lip showed its lower edge as a second line beside the seam
    lips = Shape().fill("M 14 64 C 38 68 90 68 114 64 C 100 90 82 101 64 101 C 46 101 28 90 14 64 Z", 8).fill("M 14 64 C 30 46 48 32 64 47 C 80 32 98 46 114 64 C 90 67 38 67 14 64 Z", 8)
    P(g, lips, "lips", sh=False, bbox=(10, 34, 118, 106))
    HL(g, "M 24 67.5 C 48 73 80 73 104 67.5", w=3, op=0.3, color="#8E1048", blur=1.4)
    # the seam runs into both corners, as on 1f48b
    I(g, "M 10.6 63.6 C 38 69.6 90 69.6 117.4 63.6 C 90 74 38 74 10.6 63.6 Z", "#6E1038", op=0.8)


def stick(g, kind):
    lean = {"left": -16, "right": 16}.get(kind, 0)
    arms = "M 38 24 L 64 47 L 90 24" if kind == "up" else "M 37 66 L 64 47 L 91 66"
    legs = "M 54 92 V 115 M 74 92 V 115" if kind == "dress" else "M 44 114 L 64 76 L 84 114"
    # one outline and one gradient for the whole figure: separate limbs showed a seam at every joint
    body = Shape().disc(64, 20, 13) + strk(f"M 64 24 V 76 {arms} {legs}", 11)
    g.xf = R(lean, 64, 66) if lean else None
    Z(g, body, "blue", bbox=(20, -14, 108, 120), gloss=False, crown=0.15)
    if kind == "dress":
        P(g, rpoly([(64, 36), (94, 97), (34, 97)], 7), "pink", sh=False, gloss=True)
    g.xf = None


for _k, _cp, _n in (("plain", 0x1FBC5, "stick figure"), ("up", 0x1FBC6, "stick figure with arms raised"), ("left", 0x1FBC7, "stick figure leaning left"),
                    ("right", 0x1FBC8, "stick figure leaning right"), ("dress", 0x1FBC9, "stick figure with dress")):
    _parts = "a round head, thick rounded blue limbs and a pink triangular dress" if _k == "dress" else "a round head and thick rounded blue limbs"
    sym(f"{_cp:x}", f"{_n}: a simple figure made of {_parts}")(lambda g, k=_k: stick(g, k))


# ------------------------------------------------------------------------------ 3. alchemy
def tri(g, up, bar, ramp):
    pts = [(64, 14), (116, 102), (12, 102)] if up else [(12, 26), (116, 26), (64, 114)]
    s = Shape().stroke(rpoly(pts, 5), 11)
    if bar:
        y = 78 if up else 50
        x = 22 if up else 22
        s = s + ln(26 if up else 28, y, 102 if up else 100, y, 10)
    Z(g, s, ramp)


sym("1f701", "alchemical symbol for air: a sky-blue upward triangle crossed by a horizontal bar")(lambda g: tri(g, True, True, "teal"))
sym("1f702", "alchemical symbol for fire: a bold orange upward triangle")(lambda g: tri(g, True, False, "orange"))
sym("1f703", "alchemical symbol for earth: a brown downward triangle crossed by a horizontal bar")(lambda g: tri(g, False, True, "brown"))
sym("1f704", "alchemical symbol for water: a blue downward triangle")(lambda g: tri(g, False, False, "blue"))


# both follow the 18.0 code chart; the sun and the crescent are 2609 and 263d
@sym("1f71a", "alchemical symbol for gold: a gold ring with two straight lines running from its sides to one point at the upper right")
def _(g):
    x, y, r, tip = 38.5, 89.5, 20, (109.5, 18.5)
    half = math.degrees(math.acos(r / math.dist((x, y), tip)))
    sh = Shape().ring(x, y, r, 11)
    for side in (-half, half):  # tangent points
        a = math.radians(-45 + side)
        sh = sh + ln(x + r * math.cos(a), y + r * math.sin(a), *tip, 11)
    Z(g, sh, "gold", bbox=(14, 14, 114, 114), shine=False)


@sym("1f71b", "alchemical symbol for silver: a silver ring with three small rings around it, one on top and two at the lower sides")
def _(g):
    sh = Shape().ring(64, 74, 28, 10.5)
    for deg in (-90, 30, 150):
        a = math.radians(deg)
        sh = sh.ring(64 + 40.5 * math.cos(a), 74 + 40.5 * math.sin(a), 12.5, 10.5)
    Z(g, sh, "alloy", bbox=(14, 14, 114, 114), gloss=False)  # the small hole would cut the glint in two


@sym("1f70d", "alchemical symbol for sulfur: a yellow upward triangle over a cross")
def _(g):
    Z(g, Shape().stroke(rpoly([(64, 8), (108, 68), (20, 68)], 4), 10) + ln(64, 68, 64, 118, 10) + ln(44, 96, 84, 96, 10), "yellow")


@sym("1f714", "alchemical symbol for salt: a steel ring bisected by a horizontal bar")
def _(g):
    Z(g, Shape().ring(64, 64, 44, 11) + ln(20, 64, 108, 64, 11), "alloy", bbox=(14, 14, 114, 114))


# ------------------------------------------------------------------------------ 4. vehicles, weather & objects
@sym("1f6f1", "oncoming fire engine: a red fire truck seen head-on with a glass windscreen, wipers, two yellow headlights, a dark slatted grille, a silver bumper, a roof ladder and two blue siren lights")
def _(g):
    for x in (27, 101):
        tyre = rr(x - 9, 92, 18, 29, 5)
        P(g, tyre, "slate", sh=True, bbox=(x - 9, 92, x + 9, 121))
    ladder = Shape().fill(rr(42, 7, 5, 24, 2)).fill(rr(81, 7, 5, 24, 2))
    for y in (9.5, 16):
        ladder.fill(rr(42, y, 44, 3, 1))
    P(g, ladder, "storm", sh=False, bbox=(42, 7, 86, 31))
    for x in (30, 98):
        P(g, rr(x - 8, 12, 16, 14, 5), "blue", sh=False, bbox=(x - 8, 12, x + 8, 26), gloss=True)
    P(g, rr(18, 28, 92, 80, 13), "red", sh=True, bbox=(18, 28, 110, 108), gloss=True)
    P(g, rr(20, 22, 88, 9, 4.5), "silver", sh=True, bbox=(20, 22, 108, 31), shadow=RAMPS["red"]["deep"])
    windscreen(g, 28, 38, 72, 27, 8)
    P(g, rr(45, 73, 38, 17, 5), "slate", sh=False, bbox=(45, 73, 83, 90))
    for y in (78, 84):
        I(g, ln(51, y, 77, y, 2.4), "#9CA8D6", op=0.7)
    for x in (32, 96):
        P(g, circ(x, 81, 8), "yellow", sh=False, bbox=(x - 8, 73, x + 8, 89), gloss=True)
    P(g, rr(12, 95, 104, 14, 6), "storm", sh=True, bbox=(12, 95, 116, 109), gloss=True, shadow=RAMPS["slate"]["deep"])


@sym("1f6e6", "military airplane: a steel fighter jet seen from above with swept wings, tailplanes, a dark dorsal fin and a glass cockpit")
def _(g):
    R_ = [(64, 6), (70, 30), (72, 50), (120, 94), (120, 106), (72, 92), (70, 108), (86, 118), (86, 124), (64, 118)]
    pts = R_ + [(128 - x, y) for x, y in reversed(R_[1:-1])]
    P(g, rpoly(pts, 2.5), "steel", hem=True, sh=False, bbox=(8, 6, 120, 124), gloss=True)
    panels = ("M 71 49.1 L 120 94 V 106 L 74 92.6 L 71 93 Z M 57 49.1 L 8 94 V 106 L 54 92.6 L 57 93 Z "
              "M 69.2 107.5 L 86 118 V 124 L 69.2 119.4 Z M 58.8 107.5 L 42 118 V 124 L 58.8 119.4 Z")
    I(g, "M 72 45 V 95 M 56 45 V 95 M 72 86 L 125 101.5 M 56 86 L 3 101.5 M 70 104 V 124 M 58 104 V 124", RAMPS["steel"]["deep"], w=1.4, op=0.42, clip=panels)
    P(g, ell(64, 40, 6, 14), "glass", sh=False, bbox=(58, 26, 70, 54), gloss=True)
    P(g, rr(61, 60, 6, 42, 3), "slate", sh=False, bbox=(61, 60, 67, 102), gloss=False, flat=True)


@sym("26df", "black truck: a plum-black truck in side view facing right with a panelled cargo box, a pale periwinkle stripe, a sky-glass cab window, yellow and red lights and two dark wheels")
def _(g):
    cab = "M 68 46 H 98 Q 107 46 111 55 L 119 71 Q 122 76 122 82 V 90 Q 122 96 116 96 H 68 Z"
    box = rr(6, 26, 74, 70, 8)
    for d, bb in ((cab, (74, 46, 122, 96)), (box, (6, 26, 80, 96))):
        P(g, d, "plum", hem="#B3BCFF", sh=True, bbox=bb, gloss=True)
        dark_rim(g, d, op=0.4, k=(1.6, 1.9))
        # the box covers the rear of the cab
        if d is cab:
            I(g, "M 74 77 H 128", "#9A8CC0", w=1.4, op=0.3, clip=cab)
            I(g, rr(83, 80, 7, 2.6, 1.3), "#9A8CC0", op=0.45)
    I(g, "M 24.5 20 V 100 M 43 20 V 100 M 61.5 20 V 100", "#9A8CC0", w=1.4, op=0.3, clip=box)
    stripe(g, box, 74, 6, "storm", -50, 130)  # wider than the box: the white end of the ramp would vanish on white
    P(g, rpoly([(87, 55), (99, 55), (109, 73), (87, 73)], 3), "glass", sh=False, bbox=(87, 55, 109, 73))
    P(g, rr(113, 79, 8, 9, 3), "yellow", sh=False, flat=True)
    P(g, rr(7, 83, 7, 9, 3), "red", sh=False, flat=True)
    for x, body in ((32, box), (98, cab)):
        arch(g, x, 96, 12, clip=body)
        wheel(g, x, 96)


@sym("26cd", "disabled car: a broken-down blue two-door car in side view behind a yellow warning triangle with a plum exclamation mark")
def _(g):
    g.xf = mm(T(0, -20), S(0.82, 0.82, 6, 64))
    side_car(g, "blue")
    g.xf = None
    P(g, rpoly([(92, 50), (123, 112), (61, 112)], 7), "yellow", sh=True, bbox=(61, 50, 123, 112), gloss=False, shadow=RAMPS["blue"]["deep"])
    # 8px wide on x=88..96 so the mark fills whole pixels at 16px
    I(g, ln(92, 75, 92, 85, 8) + Shape().dot(92, 100, 8))


@sym("26c7", "black snowman: a plum-black snowman with pearl eyes, a carrot nose, two pearl buttons, twig arms, a red scarf and a matte yellow top hat with a red band")
def _(g):
    edge = "#B3BCFF"
    shade = RAMPS["plum"]["deep"]
    for x0, y0, x1, y1 in ((40, 82, 17, 67), (88, 82, 111, 67)):
        P(g, ln(x0, y0, x1, y1, 5), "wood", sh=False)
    for y, r in ((90, 30), (46, 23)):
        P(g, circ(64, y, r), "plum", hem=edge, bbox=(64 - r, y - r, 64 + r, y + r), gloss=True)
        dark_rim(g, circ(64, y, r), op=0.45, k=(1.8, 2.1))
    P(g, rr(41, 63, 46, 11, 5.5), "red", bbox=(41, 63, 87, 74), shadow=shade)
    P(g, rr(70, 67, 10, 24, 4), "red", sh=False)
    P(g, rr(49, 6, 30, 22, 4), "gold", bbox=(49, 6, 79, 26), sh=False, shine=False)
    P(g, "M 49 18.5 H 79 V 26 H 49 Z", "red", sh=False)
    P(g, rr(42, 23, 44, 8, 4), "gold", bbox=(42, 23, 86, 31), shine=False, shadow=shade)
    for x in (55, 73):
        P(g, circ(x, 43, 3.8), "pearl", sh=False, flat=True)
    P(g, rpoly([(63, 47), (86, 54), (63, 57)], 3), "orange", sh=False, flat=True)
    for y in (88, 104):
        P(g, circ(61, y, 3.8), "pearl", sh=False, flat=True)


@sym("26fe", "cup on black square: a white cup of dark brown coffee with a lighter crema ring along the edge, a curved handle, a saucer with a ring around its well and three curls of steam on a slate-black rounded square")
def _(g):
    sq = rr(8, 8, 112, 112, 24)
    P(g, sq, "slate", hem="#9C8CC4", bbox=(8, 8, 120, 120))
    dark_rim(g, sq)
    g.xf = T(3, 0)
    for x in (46, 58, 70):
        I(g, f"M {x} 38 C {x - 6} 31 {x + 6} 25 {x} 18", "#C5CCE6", w=4.6)
    # the ceramic ramp's own shadow is lighter than the tile and glows there (spec 12.8)
    tile_shade, china_shade = RAMPS["slate"]["deep"], "#5B629E"
    P(g, Shape().stroke("M 84 59 C 106 55 106 83 80 82", 7.5), "ceramic", sh=True, bbox=(80, 53, 104, 87), shadow=tile_shade)
    saucer = ell(61, 97, 45, 10)
    P(g, saucer, "ceramic", sh=True, bbox=(16, 87, 106, 107), shadow=tile_shade)
    I(g, Shape().stroke(ell(61, 96.2, 36.5, 6.8), 1.4), "#A7B2DB", op=0.6)
    cup = "M 27 53 H 89 C 89 80 78 97 58 97 C 38 97 27 80 27 53 Z"
    soft(g, Shape().fill(cup).tf(T(1.4, 2.8)), china_shade, 0.6, 1.8, clip=saucer)
    soft(g, Shape().fill(cup).tf(T(1.4, 2)), china_shade, 0.42, 1.2, clip=tube_outline_d([((84, 59), (106, 55), (106, 83), (80, 82))], [(0, 7.5), (1, 7.5)]))
    P(g, cup, "ceramic", sh=True, bbox=(27, 53, 89, 98), crown=0.8, shadow=None)
    P(g, ell(58, 53, 31, 9), "pearl", sh=False, bbox=(27, 44, 89, 62))
    coffee = ell(58, 53.6, 26, 6.4)
    P(g, coffee, "coffee", sh=False, bbox=(32, 47, 84, 60))
    I(g, coffee, "#C98A68", w=2.6, op=0.6, clip=coffee)
    g.xf = None


# Slate lifted one step: thin bones in the stock ramp sink into #1E1F22 at 16px.
RAMPS["boneblack"] = dict(highlight="#9488B4", core="#5D4D7C", falloff="#453659", deep="#2E1E3D", bounce="#8A5CA6")


@sym("1f571", "black skull and crossbones: a slate-black skull with a hairline crack in the crown, pearl eye sockets, nose and tooth seams over two crossed slate-black bones")
def _(g):
    for x0, y0, x1, y1 in ((22, 38, 106, 104), (106, 38, 22, 104)):
        q = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / q, (y1 - y0) / q
        nx, ny = -uy * 7, ux * 7
        s = ln(x0 + ux * 7, y0 + uy * 7, x1 - ux * 7, y1 - uy * 7, 14)
        for x, y in ((x0, y0), (x1, y1)):
            s.disc(x + nx, y + ny, 7.4).disc(x - nx, y - ny, 7.4)
        P(g, s, "boneblack", gloss=False, bbox=(4, 20, 150, 170))
        dark_rim(g, s, op=0.6, k=(1.3, 1.6))
    g.xf = mm(T(19.2, 1), S(0.7))
    skull = "M 64 10 C 94 10 113 31 113 58 C 113 74 106 84 94 90 V 104 C 94 111 89 116 82 116 H 46 C 39 116 34 111 34 104 V 90 C 22 84 15 74 15 58 C 15 31 34 10 64 10 Z"
    P(g, skull, "slate", gloss=True)
    dark_rim(g, skull, op=0.65, k=(1.8, 2.1))
    I(g, "M 99 17 L 90.4 26 L 93.8 32.2 L 87.2 41.5 L 91.8 32.4 L 88.2 25.6 L 97.4 15.6 Z", RAMPS["slate"]["deep"], clip=skull)
    for x, a in ((43, 8), (85, -8)):
        P(g, Shape().fill(ell(x, 60, 13.5, 15)).tf(R(a, x, 60)), "pearl", sh=False, flat=True)
    I(g, "M 64 77 C 61 77 56 87 58 91 C 59 93 62 92 64 90 C 66 92 69 93 70 91 C 72 87 67 77 64 77 Z", "#E6EAF8")
    I(g, ln(45, 101, 83, 101, 3.4) + ln(54.5, 102, 54.5, 109, 3.4) + ln(64, 102, 64, 109, 3.4) + ln(73.5, 102, 73.5, 109, 3.4), "#C5CCE6")
    g.xf = None


@sym("1f54f", "bowl of Hygieia: a gold stemmed cup with a green snake wound round its stem, rising behind it and bending its head over the rim")
def _(g):
    P(g, rr(51, 74, 12, 40, 5), "gold", sh=False, bbox=(51, 74, 63, 114), gloss=True)
    P(g, rpoly([(10, 43), (104, 43), (63, 81), (51, 81)], [5, 5, 6, 6]), "gold", sh=True, bbox=(10, 43, 104, 81), gloss=True)
    P(g, rpoly([(50, 106), (64, 106), (87, 120), (27, 120)], [2, 2, 5, 5]), "gold", sh=True, bbox=(27, 106, 87, 120), gloss=True)
    snake = (strk("M 76 104 C 62 106 37 101 43 91 C 50 81 82 83 101 68 C 117 54 117 24 96 15 C 81 9 67 17 58 24", 10)
             + pol([(75, 99), (86, 100), (96, 99.5), (85, 107), (75, 109)], [0.5, 3, 1.5, 4, 0.5]))
    P(g, snake, "green", sh=True, bbox=(38, 10, 116, 106), gloss=False)
    P(g, Shape().fill(ell(52, 28, 13, 9)).tf(R(-30, 52, 28)), "green", sh=True, bbox=(40, 18, 64, 38), gloss=False)
    I(g, Shape().disc(52.5, 25.5, 2.8), "#3B1A2E")


# ------------------------------------------------------------------------------ 5. checkboxes, flags & crosses
def box(g, ramp="slate"):
    P(g, rr(14, 14, 100, 100, 18), "pearl", sh=False, bbox=(14, 14, 114, 114), gloss=False)
    Z(g, Shape().stroke(rr_d(19, 19, 90, 90, 14), 11), ramp, bbox=(10, 10, 118, 118))


sym("2610", "ballot box: an empty pearl rounded checkbox framed in a thick slate-blue border")(lambda g: box(g))


@sym("2612", "ballot box with X: a pearl rounded checkbox with a slate-blue border and a bold red X")
def _(g):
    box(g)
    Z(g, ln(40, 40, 88, 88, 13) + ln(88, 40, 40, 88, 13), "red", bbox=(30, 30, 98, 98))


@sym("1f5f9", "ballot box with bold check: a pearl rounded checkbox with a slate-blue border and a bold green check mark")
def _(g):
    box(g)
    Z(g, strk("M 39 68 L 57 86 L 89 43", 14), "green", bbox=(26, 26, 106, 96))


@sym("237b", "not check mark: a green check mark whose long arm is crossed out by a short red bar")
def _(g):
    Z(g, strk("M 17 70 L 50 102 L 101 15", 15), "green", bbox=(8, 8, 110, 110))
    Z(g, ln(55, 48, 109, 48, 12), "red", bbox=(48, 42, 116, 54))


def flag(g, ramp, hem):
    P(g, rr(18, 8, 10, 112, 5), "rock", sh=True, bbox=(18, 8, 28, 120), gloss=True)
    cloth = "M 28 16 C 52 4 68 28 94 18 C 104 14 110 14 114 16 V 74 C 106 72 100 72 94 76 C 68 86 52 62 28 74 Z"
    P(g, cloth, ramp, hem=hem, sh=True, bbox=(28, 4, 114, 86), gloss=True)
    if ramp == "plum":
        dark_rim(g, cloth, op=0.6, k=(2.2, 2.6))
    P(g, circ(23, 8, 8), "gold", sh=False, bbox=(15, 0, 31, 16), gloss=True)


sym("2690", "white flag: a pearl pennant waving on a stone-coloured pole with a gold finial")(lambda g: flag(g, "pearl", True))
sym("2691", "black flag: a plum-black pennant waving on a stone-coloured pole with a gold finial")(lambda g: flag(g, "plum", "#9C8CC4"))


@sym("1f548", "celtic cross: a gold cross with a ring around the crossing")
def _(g):
    Z(g, ln(64, 8, 64, 120, 14) + ln(22, 44, 106, 44, 14) + Shape().ring(64, 44, 26, 9), "gold", bbox=(14, 4, 114, 124))


@sym("2628", "cross of Lorraine: a gold cross with two horizontal bars, the upper one shorter")
def _(g):
    Z(g, ln(64, 10, 64, 118, 14) + ln(44, 30, 84, 30, 14) + ln(26, 62, 102, 62, 14), "gold", bbox=(14, 4, 114, 124))


@sym("2629", "cross of Jerusalem: a gold potent cross with T-shaped arm ends and four small crosses in its corners")
def _(g):
    s = ln(64, 24, 64, 104, 12) + ln(24, 64, 104, 64, 12)
    for x, y, dx, dy in ((64, 22, 1, 0), (64, 106, 1, 0), (22, 64, 0, 1), (106, 64, 0, 1)):
        s = s + ln(x - 14 * dx, y - 14 * dy, x + 14 * dx, y + 14 * dy, 10)
    Z(g, s, "gold", bbox=(8, 8, 120, 120))
    small = Shape()
    for x, y in ((36, 36), (92, 36), (36, 92), (92, 92)):
        small = small + ln(x - 8, y, x + 8, y, 6) + ln(x, y - 8, x, y + 8, 6)
    Z(g, small, "gold", bbox=(8, 8, 120, 120), shine=False)  # the metal hotspot bleached the upper left one


# ------------------------------------------------------------------------------ 6. Xiangqi U+1FA60-1FA6D
XQ_RED = "帥仕相傌俥炮兵"
XQ_BLACK = "將士象馬車砲卒"
XQ_NAMES = ["general", "mandarin", "elephant", "horse", "chariot", "cannon", "soldier"]


def xq(g, ch, red):
    P(g, arc(64, 70, 54, 0, 180) + " L 10 62 H 118 Z", "wood", sh=False, bbox=(10, 16, 118, 124), gloss=False, crown=0.4)
    P(g, circ(64, 62, 54), "sand", hem=True, sh=False, bbox=(10, 8, 118, 116), gloss=True, crown=0.55)
    I(g, Shape().ring(64, 62, 43, 3.6), "#C21B4B" if red else "#2B1A40", op=0.55)
    kanji(g, ch, 64, 62, 54, TILE_INK["red"] if red else "chessb", TILE_GROW)


for _i in range(7):
    sym(f"{0x1FA60 + _i:x}", f"xiangqi red {XQ_NAMES[_i]}: a round boxwood piece with a thin ring and the red character {XQ_RED[_i]}")(lambda g, c=XQ_RED[_i]: xq(g, c, True))
    sym(f"{0x1FA67 + _i:x}", f"xiangqi black {XQ_NAMES[_i]}: a round boxwood piece with a thin ring and the plum-black character {XQ_BLACK[_i]}")(lambda g, c=XQ_BLACK[_i]: xq(g, c, False))
