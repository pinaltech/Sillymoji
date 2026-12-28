"""People who stand facing the viewer (1f9cd and the pairs holding hands): every part is one closed outline lit from the upper left
(Pen.lit()).  Shoulders, sleeves and body are a single outline, which the segments of the shared rig cannot give."""
import math

from rig_lane_B import *
import core as C
from hands import smooth
from light import LIGHT, even, facing
from skeleton import stretched

SHIRTS = {"blue": dict(light="#7CCBFF", core="#2E9DFA", shade="#2B6FEA", deep="#2745B8"),
          "green": dict(light="#8CF08F", core="#38CC66", shade="#17A56F", deep="#0D7668")}
SLATE = dict(light="#75659A", core="#51426B", shade="#3D2E55", deep="#26183A")
SHOES = dict(light="#6E5F90", core="#3F3057", shade="#302244", deep="#1E1129")
CAP = dict(light="#8D7FB0", core="#665686", shade="#54456F", deep="#3A2B50")


def cloth(name):
    if name == "slate":
        return SLATE
    w = C.WARDROBE[name]
    return SHIRTS.get(name) or dict(light=mix(w["highlight"], w["core"], 0.35), core=w["core"], shade=w["falloff"], deep=w["deep"])


def spine(pts, flat_end=False, n=9):
    return sweep(smooth(pts, n), flat_end)


def curve(points, n=6):
    """Closed Catmull-Rom outline through a few points, sampled."""
    m, out = len(points), []
    for i in range(m):
        p0, p1, p2, p3 = (points[(i + k) % m] for k in (-1, 0, 1, 2))
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    return out


class Pen:
    def __init__(self, doc, pl):
        self.doc, self.pl, self.out = doc, pl, []

    def d(self, poly, close=True):
        return poly_d([self.pl(*p) for p in poly], close=close)

    def clip(self, tag, poly):
        return self.doc.clip(f"clip-{tag}", f'<path d="{self.d(poly)}" />')

    def fill(self, tag, box, c):
        (x0, y0), (x1, y1) = self.pl(*box[0]), self.pl(*box[1])
        return self.doc.lin(f"lit-{tag}", f'gradientUnits="userSpaceOnUse" x1="{f(x0)}" y1="{f(y0)}" x2="{f(x1)}" y2="{f(y1)}"',
                            [(0, mix(c["core"], c["light"], 0.3)), (38, c["core"]), (100, c["shade"])])

    def lit(self, tag, poly, c, box=None, skip=None, w=1.0, light=0.7, shade=0.45, group=None):
        xs, ys = [p[0] for p in poly], [p[1] for p in poly]
        fill = self.fill(group or tag, box or ((min(xs), min(ys)), (max(xs), max(ys))), c)
        r = self.pl.r
        o = [f'<path d="{self.d(poly)}" fill="{fill}" />']
        edges = ""
        for way, col, op, wide, blur, least in (((-LIGHT[0], -LIGHT[1]), c["deep"], shade, 3.6 * w, 1.3 * w, 0.3), (LIGHT, c["light"], light, 2.2 * w, 0.7 * w, 0.5)):
            runs = " ".join(self.d(q, False) for q in facing(poly, way, least, skip))
            if runs:
                edges += (f'<path d="{runs}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="{f(r(wide))}" stroke-linecap="round" '
                          f'stroke-linejoin="round" filter="{self.doc.filt(blur)}" />')
        self.out += o + ([f'<g clip-path="{self.clip(tag, poly)}">{edges}</g>'] if edges else [])

    def cast(self, poly, on, col, op=0.45, dx=0.8, dy=1.6, blur=1.3):
        """Contact shadow of poly, cut to the outline named on."""
        self.out.append(f'<g clip-path="{self.doc.ref("clip-" + on)}"><path d="{self.d([(x + dx, y + dy) for x, y in poly])}" '
                        f'fill="{col}" fill-opacity="{op}" filter="{self.doc.filt(blur)}" /></g>')

    def line(self, tag, pts, col, w, op=1.0, blur=0):
        """Open stroke cut to the outline tag."""
        flt = f' filter="{self.doc.filt(blur)}"' if blur else ""
        self.out.append(f'<g clip-path="{self.doc.ref("clip-" + tag)}"><path d="{cr_d([self.pl(*p) for p in pts], False)}" fill="none" stroke="{col}" '
                        f'stroke-opacity="{op}" stroke-width="{f(self.pl.r(w))}" stroke-linecap="round"{flt} /></g>')


def clasp(pen, a, b):
    """The joined hands, drawn before the shirts so both wrists come out of their cuffs: one smooth hand behind, the other closed over
    it, and one thumb.  Separate fingers turn into a heap at this size."""
    box = ((57, 80), (72, 95))
    back = stretched([(58.6, 80, 3.6), (59.4, 85.2, 4.3), (62.6, 88.4, 4.3)], 0.7)
    grip = stretched([(69.4, 80, 3.6), (68.9, 85.4, 4.4), (65.2, 89.0, 4.7)], 0.7)
    thumb = spine([(68.2, 83.4, 1.9), (65.2, 84.7, 2.0), (62.5, 87.0, 1.75)], n=12)
    pen.lit("back", back, a, w=0.7, box=box)
    pen.cast(grip, "back", a["deep"], 0.7, -0.8, 0.8, 0.9)
    pen.lit("grip", grip, b, w=0.7, box=box)
    tip = [q for q in thumb if q[0] < 66.4]
    for on, c in (("grip", b), ("back", a)):
        pen.cast(tip, on, c["deep"], 0.55, 0.1, 0.9, 0.6)
    pen.lit("thumb", thumb, b, w=0.4, box=box, group="grip", skip=lambda q: q[0] > 65.8)


FEET, HEM, SHOULDER_Y = 127.4, 88.4, 55.4
DARK = "#170C22"
WAIST = {"man": 0.0, "woman": 0.9, "person": 0.4}


def shirt(m):
    """Shoulders, sleeves and body as ONE outline.  Sleeves laid over a body show where they start, however soft the edge."""
    w = WAIST[m["g"]]

    def half(elbow, wrist):
        arm = spine([(11.8, SHOULDER_Y, 5.6), (elbow, 69.4, 5.0), (wrist, 81.4, 4.3)], True, n=8)
        k = arm.index(max(arm, key=lambda q: q[1]))
        outside, inside = [q for q in arm[:k] if q[1] > 62], [q for q in arm[k:] if q[1] > 69]
        return ([(4.5, 46.4), (8.6, 48.2), (12.4, 49.9), (15.4, 52.4), (17.7, 56.4)] + outside + inside
                + [(12.7, 65.4), (11.6 - w * 0.4, 65.6), (11.2 - w, 72), (11.6 - w * 0.5, 82), (11.9, HEM - 1.9), (10.8, HEM - 0.2), (6, HEM + 0.75)])
    # the inner arm bows out at the elbow and comes back in to the hands: a straight sleeve on both sides makes a V
    out, inn = half(17.4, 18.2), half(18.7, 19.6)
    left, right = {-1: (out, inn), 1: (inn, out), 0: (out, out)}[m["sg"]]
    cx = m["cx"]
    return even(curve([(cx + x, y) for x, y in right] + [(cx, HEM + 1.05)] + [(cx - x, y) for x, y in left[::-1]], 4))


def legs(pen, m, i):
    cx = m["cx"]
    for k in (-1, 1):
        tag, c = f"shoe{i}{k}", cx + k * 8.6
        up = [(-5.0, -0.4), (-6.3, -1.6), (-6.5, -4.0), (-5.0, -7.6), (-2.6, -9.6), (0.6, -10), (3.4, -9.0), (5.4, -6.6), (6.5, -3.6), (6.2, -1.5), (5.0, -0.4), (0, -0.2)]
        foot = curve([(c + k * (x + 0.5), FEET + y) for x, y in up])
        # the sole is the whole shoe and the upper ends above it, so no dark hairline shows along the ground (spec 12.10)
        pen.out.append(f'<path d="{pen.d(foot)}" fill="{SOLE}" />')
        pen.lit(tag, [(x, min(y, FEET - 1.6)) for x, y in foot], SHOES)
        cap = curve([(c + k * (x + 0.9), FEET + y) for x, y in ((-4.9, 0.6), (-5.0, -2.2), (-3.0, -4.7), (0, -5.4), (3.0, -4.7), (5.0, -2.2), (4.9, 0.6), (0, 1))])
        pen.out.append(f'<g clip-path="{pen.doc.ref("clip-" + tag)}">')
        pen.lit(f"cap{i}{k}", cap, CAP, w=0.55, shade=0.5)
        pen.out.append("</g>")
    half = [(9.6, 80), (11.3, 90), (12.5, 104), (12.6, 117), (12.3, 119.4), (8.4, 120), (4.6, 119.4), (4.3, 117), (3.0, 106), (1.5, 97), (0.6, 93.6)]
    pants = curve([(cx + x, y) for x, y in half] + [(cx, 93)] + [(cx - x, y) for x, y in half[::-1]] + [(cx, 79.6)])
    for k in (-1, 1):
        pen.cast(pants, f"shoe{i}{k}", DARK, 0.5, 0.4, 1.4, 0.9)
    pen.lit(f"pants{i}", pants, m["pants"], skip=lambda p: p[1] < 92 or p[1] > 117, light=0.42, shade=0.45)


def hand(pen, tag, m, x, y, sg):
    """Relaxed hand below a cuff, thumb towards the body."""
    s = m["skin"]
    palm = spine([(x, y, 3.5), (x + sg * 0.3, y + 5.2, 4.2), (x - sg * 0.6, y + 9.4, 3.2)])
    thumb = spine([(x - sg * 1.6, y + 3.4, 1.7), (x - sg * 3.7, y + 6.0, 1.75), (x - sg * 3.9, y + 8.2, 1.5)])
    pen.lit(tag, palm, s, w=0.75)
    pen.cast(thumb, tag, s["deep"], 0.6, 0.3, 0.5, 0.6)
    pen.lit(tag + "t", thumb, s, w=0.4, box=((x - 4, y), (x + 4, y + 13)), group=tag, shade=0.7)


def stand(F, people):
    """One person, or two holding hands.  sg is the outer side: -1 left, 1 right, 0 for someone alone."""
    def draw(doc, pl):
        pen = Pen(doc, pl)
        shapes = [shirt(m) for m in people]
        hands = [{side: f"hand{i}{side}" for side in ((m["sg"],) if m["sg"] else (-1, 1))} for i, m in enumerate(people)]
        for i, m in enumerate(people):
            legs(pen, m, i)
            body = [q for q in shapes[i] if abs(q[0] - m["cx"]) < 12.6]
            pen.cast(body, f"pants{i}", mix(m["pants"]["deep"], DARK, 0.6), 0.62, 0.6, 2.6, 1.2)
            for side, tag in hands[i].items():
                hand(pen, tag, m, m["cx"] + side * 18.3, 81.6, side)
        if len(people) == 2:
            clasp(pen, people[0]["skin"], people[1]["skin"])
            hands[0][1], hands[1][-1] = "back", "grip"
        for i, m in enumerate(people):
            x, c, tag = m["cx"], m["shirt"], f"shirt{i}"
            sleeves = [q for q in shapes[i] if q[1] > 74 and abs(q[0] - x) > 12.8]
            for side, on in hands[i].items():
                pen.cast([q for q in sleeves if (q[0] - x) * side > 0], on, m["skin"]["deep"], 0.55, 0.3, 1.4, 0.9)
            # no edge light or shade in the armpits: there it is a smudge in the middle of the cloth
            pen.lit(tag, shapes[i], c, box=((x - 20, 47), (x + 18, 90)), skip=lambda q: 58 < q[1] < 73 and 9 < abs(q[0] - x) < 15)
            pen.line(tag, [(x - 12.6, HEM - 3.3), (x, HEM - 1.9), (x + 12.6, HEM - 3.3)], c["deep"], 0.8, 0.5)
            for side in (-1, 1):
                u = side * (18.1 if side in hands[i] and hands[i][side].startswith("hand") else 19.5)
                pen.line(tag, [(x + u - 4.6, 80.7), (x + u, 81.2), (x + u + 4.6, 80.7)], c["deep"], 0.8, 0.5)
            hx = m["head"]
            chin = [(hx + 0.2 + 11 * math.cos(math.radians(t)), 43 + 8.6 * math.sin(math.radians(t))) for t in range(0, 360, 12)]
            pen.cast(chin, tag, c["deep"], 0.6, 0.8, 1.2, 1.2)
        return pen.out
    (x0, x1) = (people[0]["cx"] - 21, people[-1]["cx"] + 21)
    F.prop(draw, [(x0, 124.9), (x1, 124.9), ((x0 + x1) / 2, 60)])
    for i, m in enumerate(people):
        F.place_head(m["head"], 31, s=0.8, tilt=m["tilt"], hair=m["hair"], style=m["style"], second=bool(i), beard=False, top=3, face=m["face"], part=m["part"])


def pose_stand_plain(F):
    d = GENDER_DEF[F.gender]
    stand(F, [dict(cx=64, sg=0, g=F.gender, skin=skin_pal(F.tone)["lit"], shirt=cloth(d["shirt"]), pants=cloth(d["pants"]), head=64, tilt=0,
                   hair=F.hair, style=F.style, face=None, part=1)])


def pose_pair(F, genders):
    """Two people holding hands (1f46b, 1f46c, 1f46d and every 1f91d pair).  Two of one gender differ in clothes, hair and face."""
    same = genders[0] == genders[1]
    second = {"man": ("green", "slate", "chestnut", "short"), "woman": ("purple", "slate", "dark", "long"), "person": ("orange", "slate", "chestnut", "short")}
    faces = C.two_faces(*genders)
    people = []
    for i, g in enumerate(genders):
        d = GENDER_DEF[g]
        top, legs_, hair, style = second[g] if i and same else (d["shirt"], d["pants"], d["hair"], d["style"])
        people.append(dict(cx=(39, 89)[i], sg=(-1, 1)[i], g=g, skin=skin_pal((F.tone, F.tone2)[i])["lit"], shirt=cloth(top), pants=cloth(legs_), head=(39.6, 88.6)[i],
                           tilt=(6, -2.5)[i], hair=hair, style=style, face=faces[i], part=-1 if i and style == "short" else 1))
    stand(F, people)
