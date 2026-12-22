"""Lane B full-body figure rig built on scripts/people/core.py (read-only) and kit_lane_B.

A Figure is an ordered stack of body segments (tapered capsule chains, blobs, ellipses), props
and one Tier-4 head.  Everything is authored in a local frame facing LEFT (spec 02 side-profile
rule); `flip=True` mirrors the geometry about the fitted centre while lighting stays at 315 deg
(all gradients are userSpaceOnUse world gradients, never mirrored).
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import core as C
from kit_lane_B import (Part, chain, blob, ell, as_body, tubular, SkinShape, render_skin, Place, fit_place, palette, RAMPS, RAMP_BOUNCE,
                        RAMP_SHADOW, SKIN as KSKIN, mix, f, pt, poly_d, cr_d, solid, tcap_d, layer, CP_TONE, TONE_CP,
                        xf_part, METAL)


class PDoc(C.Doc):
    """core.Doc plus the kit_lane_B drawing API (rad/lin/filt)."""

    def _kit_grad(self, kind, name, attrs, stops):
        out = []
        for st in stops:
            if len(st) == 3:
                out.append(f'      <stop offset="{f(st[0])}%" stop-color="{st[1]}" stop-opacity="{f(st[2])}" />')
            else:
                out.append(f'      <stop offset="{f(st[0])}%" stop-color="{st[1]}" />')
        return self.add_def(name, f'    <{kind}Gradient id="{self.id(name)}" {attrs}>\n' + "\n".join(out) + f'\n    </{kind}Gradient>')

    def rad(self, name, attrs, stops):
        return self._kit_grad("radial", name, attrs, stops)

    def lin(self, name, attrs, stops):
        return self._kit_grad("linear", name, attrs, stops)

    def filt(self, sd):
        return self.blur(sd)


# ------------------------------------------------------------------ materials
def ramp_pal(name):
    st = RAMPS[name]
    c = [s[1] for s in st]
    if len(c) == 4:
        stops = [(0, c[0]), (35, c[1]), (58, mix(c[1], c[2], 0.5)), (80, c[2]), (92, mix(c[2], c[3], 0.5)), (100, c[3])]
    else:
        stops = [(0, c[0]), (30, c[1]), (52, c[2]), (80, c[3]), (92, mix(c[3], c[4], 0.5)), (100, c[4])]
    tint = "#F2D6FF" if name == "slate" else "#FFFCE0"
    return palette(stops, RAMP_BOUNCE[name], RAMP_SHADOW[name], mix(RAMP_SHADOW[name], "#2E1E3D", 0.4),
                   RAMP_SHADOW[name], mix(c[0], tint, 0.4), mix(c[0], tint, 0.5))


def custom_pal(stops, bounce, shadow):
    return palette(stops, bounce, shadow, mix(shadow, "#2E1E3D", 0.4), shadow, mix(stops[0][1], "#FFFFFF", 0.4), mix(stops[0][1], "#FFFCE0", 0.5))


GENDER_DEF = {
    "man": dict(hair="dark", style="short", shirt="blue", pants="slate"),
    "woman": dict(hair="chestnut", style="long", shirt="pink", pants="purple"),
    "person": dict(hair="dark", style="bob", shirt="teal", pants="brown"),
}

UA, FA, TH, SH = 15.5, 14.5, 19.0, 18.0


def fk(p0, *links):
    pts = [tuple(p0)]
    x, y = p0
    for a, L in links:
        x += math.sin(math.radians(a)) * L
        y += math.cos(math.radians(a)) * L
        pts.append((x, y))
    return pts


def arm_chain(sh, a1, a2, r=(5.8, 5.3, 4.9), ua=UA, fa=FA):
    p = fk(sh, (a1, ua), (a2, fa))
    return chain([(p[0][0], p[0][1], r[0]), (p[1][0], p[1][1], r[1]), (p[2][0], p[2][1], r[2])], cast=True, sheen=True), p


def leg_chain(hip, a1, a2, r=(8.0, 7.0, 6.0), th=TH, sh=SH):
    p = fk(hip, (a1, th), (a2, sh))
    return chain([(p[0][0], p[0][1], r[0]), (p[1][0], p[1][1], r[1]), (p[2][0], p[2][1], r[2])], cast=True, sheen=True), p


def shoe(ankle, dx=-1.0, ln=10.5, r=5.0, drop=3.2):
    """Shoe from the ankle toward direction dx (-1 left, +1 right, 0 front).  Not a tube (no tubular shading)."""
    x, y = ankle
    if dx == 0:
        c = chain([(x - 3.6, y + 3.4, 4.8), (x + 3.6, y + 3.4, 4.8)], cast=True, sheen=False)
    else:
        c = chain([(x - dx * 1.5, y + 2.6, r + 0.4), (x + dx * ln, y + drop, r - 0.6)], cast=True, sheen=False)
    c.tube = False
    return c


def hand_part(p, r=4.7):
    """Placeholder hand at p.  Figure.build's limb pass (spec 15.7) re-shapes it into a mitten that grows out from under
    the sleeve of the arm ending there; a hand with no arm ending near it stays a small round hand."""
    e = ell(p[0], p[1], r, r, 0, cast=True)
    e.hand = True
    return e


def mitten(wrist, prev, r):
    """Hand continuing the forearm direction: a short capsule, slimmer at the wrist and fuller at the knuckles, whose
    root sits inside the sleeve end (the sleeve is drawn over it) so the hand comes out of the cuff instead of sitting
    on the end of the arm like a ball."""
    dx, dy = wrist[0] - prev[0], wrist[1] - prev[1]
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    a = (wrist[0] + ux * r * 0.15, wrist[1] + uy * r * 0.15)
    b = (wrist[0] + ux * r * 1.55, wrist[1] + uy * r * 1.55)
    m = chain([(a[0], a[1], r * 0.86), (b[0], b[1], r * 1.06)], cast=True, sheen=False)
    m.hand = True
    return m


def melt_limb(c, split=0.55):
    """Split a limb chain so its root dissolves into the body it grows from (spec 15.7): the outer part casts the
    contact shadow and carries the sheen; the root (shoulder to part-way down the upper arm) is drawn after it with no
    shadow and no sheen, in the same garment gradient as the torso, so no round shoulder cap or shadow arc shows."""
    p = c.pts
    (x0, y0, r0), (x1, y1, r1) = p[0], p[1]
    q = (x0 + (x1 - x0) * split, y0 + (y1 - y0) * split, r0 + (r1 - r0) * split)
    tip = chain([q] + list(p[1:]), cast=c.cast, sheen=c.sheen)
    root = chain([p[0], q], cast=False, sheen=False)
    root.melted_root = True
    return [tip, root]


SHARED_BOX_SKIP = ("skin", "skin2", "shoe", "glove")


class Figure:
    def __init__(self, tone="", gender="person", flip=False, shirt=None, pants=None, hair=None, style=None,
                 beard=False, shoe_ramp="slate", head_s=0.8, tone2=None):
        d = GENDER_DEF[gender]
        self.tone, self.gender, self.flip = tone, gender, flip
        self.tone2 = tone if tone2 is None else tone2
        self.mats = {"skin": KSKIN[tone], "shirt": ramp_pal(shirt or d["shirt"]), "pants": ramp_pal(pants or d["pants"]),
                     "shoe": ramp_pal(shoe_ramp), "skin2": KSKIN[self.tone2]}
        self.hair, self.style = hair or d["hair"], style or d["style"]
        self.beard = beard
        self.items = []
        self.head = None
        self.head_s = head_s
        self.extra = []

    def mat(self, name, pal):
        self.mats[name] = pal

    def seg(self, mat, *parts):
        self.items.append(("seg", mat, list(parts)))

    def prop(self, fn, pts=()):
        self.items.append(("fn", fn, list(pts)))

    def place_head(self, cx, cy, tilt=0.0, look=0.0, mouth="smile", eyes="open", brows=None, s=None, hat=None, hide_hair=False,
                   extra=None, hair=None, style=None, beard=None, shirt=None, top=0.0, second=False, layer=None):
        self.items.append(("head", dict(cx=cx, cy=cy, tilt=tilt, look=look, mouth=mouth, eyes=eyes, brows=brows,
                                         s=s or self.head_s, hat=hat, hide_hair=hide_hair, extra=extra, hair=hair, style=style,
                                         beard=beard, top=top, second=second, layer=layer), []))

    # ------------------------------------------------------------ fitting
    def place_bust_head(self, cx, cy, s=1.2, **kw):
        """Head of a bust: returns a callable that adds everything but the back hair, which goes in now, behind the torso."""
        self.place_head(cx, cy, s=s, layer="back", **kw)
        return lambda: self.place_head(cx, cy, s=s, layer="front", **kw)

    def _all_parts(self):
        ps = []
        for kind, a, pts in self.items:
            if kind == "seg":
                ps += pts if isinstance(pts, list) else []
                ps += []
            if kind == "fn":
                ps += [ell(x, y, 2.4, 2.4) for x, y in pts]
            if kind == "head":
                h = a
                s = h["s"]
                ky = 1.0
                ps.append(ell(h["cx"], h["cy"] - 3.0 * s, 17.5 * s, 24.5 * s + 1.5, 0))
                if self.style in ("long",) and not h["hide_hair"]:
                    ps.append(ell(h["cx"], h["cy"] + 4 * s, 21.0 * s, 24 * s, 0))
        return ps

    def parts_flat(self):
        out = []
        for kind, a, pts in self.items:
            if kind == "seg":
                out += pts
        return out

    def _attach_limbs(self):
        """Limb attachment pass (spec 15.7).  Every placeholder hand is matched to the arm chain that ends at it (the
        nearest chain end drawn earlier); the hand becomes a mitten along the forearm, moved to just BEFORE that arm so
        the sleeve covers its root, and the arm's shoulder end is melted into the torso."""
        segs = [it for it in self.items if it[0] == "seg"]
        moves, melts = [], []
        for k, it in enumerate(self.items):
            if it[0] != "seg":
                continue
            for h in [p for p in it[2] if getattr(p, "hand", False) and p.kind == "ell"]:
                hx, hy, hr = h.pts[0], h.pts[1], h.pts[2]
                best = None
                for j in range(k - 1, -1, -1):
                    jt = self.items[j]
                    if jt[0] != "seg":
                        continue
                    for c in jt[2]:
                        if c.kind != "chain" or getattr(c, "hand", False) or len(c.pts) < 2:
                            continue
                        ex, ey, er = c.pts[-1]
                        dd = math.hypot(ex - hx, ey - hy)
                        if dd <= hr + 3.5 and (best is None or dd < best[0] - 0.5):
                            best = (dd, jt, c)
                    if best is not None:
                        break
                if best is None:
                    continue
                _, jt, c = best
                ex, ey, er = c.pts[-1]
                px, py, _ = c.pts[-2]
                it[2].remove(h)
                moves.append((jt, ("seg", it[1], [mitten((ex, ey), (px, py), max(hr, er * 0.98))])))
                melts.append((jt, c))
        for jt, c in melts:
            if c in jt[2] and len(c.pts) >= 3:
                i = jt[2].index(c)
                ml = melt_limb(c)
                c._split = ml[0]
                jt[2][i:i + 1] = ml
        for (jt, hand_item), (_, c) in zip(moves, melts):
            # the hand goes directly under ITS arm: split the arm's seg so a second arm in the same seg still covers
            # nothing but its own hand (two hands meeting overhead stay visible)
            first = getattr(c, "_split", c)
            j, cut = next((j, i) for j, it in enumerate(self.items) if it[0] == "seg"
                          for i, p in enumerate(it[2]) if p is first)
            it = self.items[j]
            self.items[j:j + 1] = [("seg", it[1], it[2][:cut]), hand_item, ("seg", it[1], it[2][cut:])]
        self.items = [it for it in self.items if not (it[0] == "seg" and not it[2])]

    def build(self, doc, box=(11, 10, 116, 117), maxsc=1.0, center=(63.5, 63.5), sc=None):
        self._attach_limbs()
        ps = self.parts_flat()
        for kind, a, pts in self.items:
            if kind == "fn":
                ps += [ell(x, y, 2.4, 2.4) for x, y in pts]
            if kind == "head":
                s = a["s"]
                ps.append(ell(a["cx"], a["cy"] - 3.0 * s - a["top"] * s / 2, 17.5 * s, 24.5 * s + 1.5 + a["top"] * s / 2, 0))
                if self.style == "long" and not a["hide_hair"]:
                    ps.append(ell(a["cx"], a["cy"] + 4 * s, 21.0 * s, 24 * s, 0))
        pl = fit_place(ps, 0.0, self.flip, box, maxsc, center, sc)
        self.pl = pl
        # one garment = one gradient box (spec 15.7): a sleeve drawn in its own run shades exactly like the torso it grows
        # from, so its melted shoulder root is invisible.  Skin, shoes and gloves keep per-run boxes (small round volumes).
        matbox = {}
        for kind, a, pts in self.items:
            if kind == "seg" and a not in SHARED_BOX_SKIP:
                b = SkinShape(pts, pl).bbox
                o = matbox.get(a, b)
                matbox[a] = (min(o[0], b[0]), min(o[1], b[1]), max(o[2], b[2]), max(o[3], b[3]))
        out = []
        under_els = []
        dark_rim_els = []
        run_mat, run_parts = None, []
        n = [0]

        def flush():
            nonlocal run_mat, run_parts
            if run_parts:
                n[0] += 1
                sh = SkinShape(run_parts, pl)
                casters = [p for p in run_parts if not getattr(p, "melted_root", False)]
                ssh = SkinShape(casters, pl) if len(casters) < len(run_parts) and casters else None
                # Spec 12.8: no floating whole-glyph drop shadow; cast shadows ONLY onto layers already drawn beneath
                smask = doc.mask(f"under-{n[0]}", "".join(under_els)) if under_els else None
                out.extend(render_skin(doc, sh, self.mats[run_mat], f"r{n[0]}",
                                       shadow=bool(smask), shadow_mask=smask, shadow_k=0.72, bbox=matbox.get(run_mat),
                                       shadow_shape=ssh))
                under_els.append(sh.all_els("#FFFFFF"))
                # Spec 15.2: collect dark-skin (1f3fe/1f3ff) limb/hand silhouettes for soft #A9B4FF perimeter rim light
                if (run_mat == "skin" and self.tone in ("fe", "ff")) or (run_mat == "skin2" and self.tone2 in ("fe", "ff")):
                    dark_rim_els.append(sh.all_els("#A9B4FF", ' stroke="#A9B4FF" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"'))
            run_mat, run_parts = None, []

        for kind, a, pts in self.items:
            if kind == "seg":
                if a != run_mat:
                    flush()
                    run_mat = a
                run_parts += pts
            else:
                flush()
                if kind == "fn":
                    out.extend(a(doc, pl))
                elif kind == "head":
                    out.append(self._head_xml(doc, pl, a))
                    if a.get("layer") == "back":
                        continue
                    hcx, hcy = pl(a["cx"], a["cy"])
                    hs = a["s"] * pl.sc
                    htilt = -a["tilt"] if pl.mirror else a["tilt"]
                    t = f' transform="rotate({f(htilt)} {f(hcx)} {f(hcy)})"' if abs(htilt) > 0.01 else ""
                    under_els.append(f'<ellipse cx="{f(hcx)}" cy="{f(hcy)}" rx="{f(17.5 * hs)}" ry="{f(21.5 * hs)}"{t} fill="#FFFFFF" />')
        flush()
        if dark_rim_els:
            guard = doc.clip("clip-fig-rimguard", '<rect x="5" y="5" width="118" height="118" />')
            rim_layer = (f'<g clip-path="{guard}"><g id="layer-fig-rim" opacity="0.72" filter="{doc.filt(1.0)}">'
                         + "".join(dark_rim_els) + "</g></g>")
            out.insert(0, rim_layer)
        return out

    # ------------------------------------------------------------ head
    @staticmethod
    def _fullbody_back_hair(style, look):
        """Back-hair silhouette in unit-head coords that frames top/sides/back cleanly WITHOUT dropping under the chin (y=21)."""
        if abs(look) >= 0.35:
            # Side-profile: face looks toward sign(look); hair frames crown & sweeps behind the back of the head (bk = -sign(look))
            bk = 1.0 if look < 0 else -1.0
            if style == "long":
                return (f"M {f(-bk * 17.8)} -2 C {f(-bk * 18.6)} -19.5 {f(-bk * 10.5)} -27.8 0 -27.8 "
                        f"C {f(bk * 12.2)} -27.8 {f(bk * 21.4)} -20.2 {f(bk * 21.8)} -3 "
                        f"C {f(bk * 22.4)} 9 {f(bk * 23.0)} 20 {f(bk * 18.6)} 25.5 "
                        f"C {f(bk * 14.5)} 28.5 {f(bk * 9.5)} 25.0 {f(bk * 7.8)} 17.5 "
                        f"C {f(bk * 5.0)} 11.5 {f(-bk * 6.0)} 10.0 {f(-bk * 14.5)} 6.0 "
                        f"C {f(-bk * 16.8)} 4.0 {f(-bk * 17.6)} 1.0 {f(-bk * 17.8)} -2 Z")
            # bob side-profile: neat rounded nape behind the back of the head, clear of the chin
            return (f"M {f(-bk * 17.8)} -2 C {f(-bk * 18.4)} -19.5 {f(-bk * 10.5)} -27.6 0 -27.6 "
                    f"C {f(bk * 12.0)} -27.6 {f(bk * 20.6)} -20.0 {f(bk * 20.6)} -3 "
                    f"C {f(bk * 20.6)} 7.5 {f(bk * 19.2)} 14.8 {f(bk * 14.8)} 17.8 "
                    f"C {f(bk * 10.5)} 19.8 {f(bk * 5.5)} 16.5 {f(bk * 2.0)} 12.5 "
                    f"C {f(-bk * 4.5)} 10.5 {f(-bk * 12.0)} 9.0 {f(-bk * 16.0)} 4.0 "
                    f"C {f(-bk * 17.4)} 2.0 {f(-bk * 17.8)} 0 {f(-bk * 17.8)} -2 Z")
        # Front-facing: symmetric top & side framing with a high concave arch behind the jaw (center y=11 << chin y=21)
        if style == "long":
            return ("M -20.8 -4 C -20.4 -20.6 -11.6 -27.8 0 -27.8 C 11.6 -27.8 20.4 -20.6 20.8 -4 "
                    "C 21.6 9 22.8 19.5 19.8 25.5 C 17.6 28.5 13.8 27.5 12.4 22.5 "
                    "C 10.6 16.0 6.5 11.5 0 11.5 C -6.5 11.5 -10.6 16.0 -12.4 22.5 "
                    "C -13.8 27.5 -17.6 28.5 -19.8 25.5 C -22.8 19.5 -21.6 9 -20.8 -4 Z")
        # Front-facing bob: frames ears & upper cheeks, arches cleanly up behind the jaw (ZERO ring under chin!)
        return ("M -19.8 -3.5 C -19.4 -20.4 -11.4 -27.6 0 -27.6 C 11.4 -27.6 19.4 -20.4 19.8 -3.5 "
                "C 20.2 5.5 20.4 12.8 18.0 16.8 C 15.8 19.6 12.2 18.8 10.6 15.2 "
                "C 8.2 11.5 4.8 10.5 0 10.5 C -4.8 10.5 -8.2 11.5 -10.6 15.2 "
                "C -12.2 18.8 -15.8 19.6 -18.0 16.8 C -20.4 12.8 -20.2 5.5 -19.8 -3.5 Z")

    @staticmethod
    def _hair_under_hat(style, look):
        """Hair that comes out from under a cap or helmet, unit-head coords: it starts inside the hat, leaves flush with the
        hat's edge and hangs behind the ear.  A full hairstyle behind a hat shows as a loose crescent beside the dome."""
        s = -1.0 if look > 0 else 1.0
        d = {"long": "M 8 -8 L 18.2 -3 C 19.8 4 21.4 13 20.6 20 C 20 26.4 15.6 28 12.4 25 C 9.6 22 9 16 6 12 Z",
             "bob": "M 8 -8 L 18.2 -3 C 19.4 3 20.2 10 18.8 14.6 C 17.2 18.8 12.6 18.6 9.6 15.4 L 4 8 Z",
             "short": "M 8 -8 L 18.0 -3 C 18.4 2 18 7 16.2 11 C 15 13.4 12.6 13 11 11 L 4 4 Z"}[style]
        return C.map_path(d, lambda x, y: (s * x, y))

    def _head_xml(self, doc, pl, h):
        cx, cy = pl(h["cx"], h["cy"])
        s = h["s"] * pl.sc
        tilt = -h["tilt"] if pl.mirror else h["tilt"]
        look = -h["look"] if pl.mirror else h["look"]
        tn = self.tone2 if h.get("second") else self.tone
        skin = "yellow" if tn == "" else TONE_CP[tn]
        d = self.gender
        style = "none" if h["hide_hair"] else (h["style"] or self.style)
        a = C.Actor(doc, cx=cx, cy=cy, s=s, kind="adult", skin=skin, hair=h["hair"] or self.hair, style=style,
                    beard=self.beard if h["beard"] is None else h["beard"],
                    shirt="blue", collar="none", gender=d, eyes=False, smile=False, tilt=tilt)
        under_hat = getattr(h["hat"], "covers_hair", False) and style in ("short", "bob", "long")
        a.hide_hair = h["hide_hair"] or under_hat
        # Boost dark-hair sheen when skin is medium-dark/dark (§15.2) without emitting a dummy torso rim
        is_dark = tn in ("fe", "ff")
        a.rim_light = False
        # goggle lenses are smaller than the eyes behind them: drawn eyes would show below the frame
        eyes = "hidden" if getattr(h["hat"], "covers_eyes", False) else h["eyes"]
        a.add("face", face_xml(a, look, h["mouth"], eyes, h["brows"]))
        if h.get("extra"):
            a.add("front", h["extra"](a, pl))
        if h["hat"]:
            a.add("hat", h["hat"](a, pl))
        a.build()
        a.parts["torso"] = []
        a.parts["neck"] = []
        # Replace chin-wrapping core back_bob/back_long with clean chin-free full-body back-hair
        if under_hat:
            a.parts["back"] = [a.path(self._hair_under_hat(style, look), a.hair_fill(reach=32), head=True)]
        elif not h["hide_hair"] and style in ("bob", "long"):
            hf = a.hair_fill(reach=36 if style == "long" else 32)
            a.parts["back"] = [a.path(C.HAIR_PATHS[f"back_{style}"] if h.get("layer") else self._fullbody_back_hair(style, look), hf, head=True)]
        # Spec 15.2: soft #A9B4FF rim light on dark-skin heads/hair, clipped to safe rect (5..123)
        if is_dark:
            import re as _re
            sw = f(max(3.0, 3.4 * a.s))
            def tint(xml, col):
                return _re.sub(r'fill="url\(#[^)]*\)"', f'fill="{col}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"', xml, count=1)
            rim_shapes = []
            for key, lim in (("back", None), ("head", 1), ("hair", None)):
                for x in (a.parts[key] if lim is None else a.parts[key][:lim]):
                    if (x.startswith("<path") or x.startswith("<ellipse")) and 'fill="url(' in x:
                        rim_shapes.append(tint(x, "#A9B4FF"))
            if rim_shapes:
                guard = doc.clip(f"clip-rimguard-{a.u}", '<rect x="5" y="5" width="118" height="118" />')
                a.parts["back"].insert(0, f'<g clip-path="{guard}"><g id="rim-{a.u}" opacity="0.76" filter="{doc.blur(1.0)}">' + "".join(rim_shapes) + "</g></g>")
            # Also brighten hair sheen for dark hair on dark skin (§15.2)
            if not a.hide_hair and style not in ("bald", "none"):
                hk = C.HAIR[a.hair]
                op = min(0.85, hk["sheenOpacity"] + 0.30)
                a.parts["hair"].append(
                    f'<path d="{a.h("M -10.8 -17.2 C -6.2 -22.0 0.9 -23.4 7.5 -21.6")}" fill="none" stroke="{hk["sheen"]}" '
                    f'stroke-opacity="{f(op)}" stroke-width="{f(3.2 * a.s)}" stroke-linecap="round" filter="{doc.blur(0.9)}" />')
        if h.get("layer"):
            for k in a.parts:
                if (k == "back") != (h["layer"] == "back"):
                    a.parts[k] = []
        return a.render()


def open_mouth_xml(a, sh, kind):
    """Open mouths at figure scale: 'grin' is a wide smile with an upper tooth band and a tongue, 'open' a smaller round one with
    only the tongue, 'grit' two clenched rows of teeth."""
    d = a.doc
    hw, y, _, _ = a.g["smile"]
    if kind == "grit":
        w, t, b = hw * 1.12, y - 1.6, y + 5.0
        c = (f"M {sh - w} {t + 2.2} C {sh - w} {t + 0.4} {sh - w + 1} {t} {sh - w + 2.4} {t} L {sh + w - 2.4} {t} C {sh + w - 1} {t} {sh + w} {t + 0.4} {sh + w} {t + 2.2} "
             f"L {sh + w} {b - 2.2} C {sh + w} {b - 0.4} {sh + w - 1} {b} {sh + w - 2.4} {b} L {sh - w + 2.4} {b} C {sh - w + 1} {b} {sh - w} {b - 0.4} {sh - w} {b - 2.2} Z")
        mid = (t + b) / 2
        bars = f"M {sh - w} {mid} L {sh + w} {mid} " + " ".join(f"M {sh + x} {t} L {sh + x} {b}" for x in (-2.9, 0, 2.9))
        clip = d.clip(f"clip-mouth-{a.u}", f'<path d="{a.h(c)}" />')
        return (f'<path d="{a.h(c)}" fill="#FFFFFF" /><g clip-path="{clip}"><path d="{a.h(bars)}" fill="none" stroke="#A7B2DB" stroke-width="{f(0.7 * a.s)}" /></g>'
                f'<path d="{a.h(c)}" fill="none" stroke="{C.PLUM}" stroke-width="{f(1.5 * a.s)}" />')
    w, t, dep = (hw * 1.26, y - 2.2, 9.6) if kind == "grin" else (hw * 0.72, y - 1.2, 7.6)
    top = f"C {sh - w * 0.4} {t + 0.9} {sh + w * 0.4} {t + 0.9}"
    c = (f"M {sh - w + 0.9} {t} {top} {sh + w - 0.9} {t} C {sh + w + 0.3} {t - 0.1} {sh + w + 0.5} {t + 0.7} {sh + w + 0.3} {t + 1.6} "
         f"C {sh + w - 0.4} {t + dep * 0.72} {sh + w * 0.52} {t + dep} {sh} {t + dep} C {sh - w * 0.52} {t + dep} {sh - w + 0.4} {t + dep * 0.72} {sh - w - 0.3} {t + 1.6} "
         f"C {sh - w - 0.5} {t + 0.7} {sh - w - 0.3} {t - 0.1} {sh - w + 0.9} {t} Z")
    clip = d.clip(f"clip-mouth-{a.u}", f'<path d="{a.h(c)}" />')
    tg = d.linear("mouth-tongue", 0.5, 0, 0.5, 1, [(0, "#FFA595"), (100, "#EE6058")], user=False)
    teeth = f"M {sh - w - 1} {t - 1} L {sh + w + 1} {t - 1} L {sh + w + 1} {t + 2.5} C {sh + w * 0.4} {t + 3.7} {sh - w * 0.4} {t + 3.7} {sh - w - 1} {t + 2.5} Z"
    return (f'<path d="{a.h(c)}" fill="{C.INK["plumTop"]}" /><g clip-path="{clip}">' + a.ell(sh, t + dep + 0.3, w * 0.6, dep * 0.42, tg, head=True)
            + (f'<path d="{a.h(teeth)}" fill="#FFFFFF" />' if kind == "grin" else "")
            # the lip line goes over teeth and tongue, so both sit inside the mouth (rubric R10, spec 14.2)
            + f'<path d="{a.h(c)}" fill="none" stroke="{C.PLUM}" stroke-width="{f(2.3 * a.s)}" stroke-linejoin="round" /></g>')


def face_xml(a, look=0.0, mouth="smile", eyes="open", brows=None):
    d = a.doc
    ex, ey, rx, ry = a.g["eye"]
    hw, y, dep, w = a.g["smile"]
    sh = look * 5.0
    ink = C.PLUM
    eg = d.linear("eye-simple", 0.5, 0, 0.5, 1, [(0, C.INK["eyeSimpleTop"]), (100, C.INK["eyeSimpleBottom"])], user=False)
    out = []
    if eyes == "hidden":
        pass
    elif eyes == "closed":
        sw = 1.9 * a.s
        out.append("".join(f'<path d="{a.h(f"M {sg * ex + sh - 2.8} {ey + 0.8} Q {sg * ex + sh} {ey - 2.6} {sg * ex + sh + 2.8} {ey + 0.8}")}" fill="none" stroke="{ink}" stroke-width="{f(sw)}" stroke-linecap="round" />' for sg in (-1, 1)))
    elif eyes == "down":
        sw = 1.9 * a.s
        out.append("".join(f'<path d="{a.h(f"M {sg * ex + sh - 2.8} {ey - 0.6} Q {sg * ex + sh} {ey + 2.8} {sg * ex + sh + 2.8} {ey - 0.6}")}" fill="none" stroke="{ink}" stroke-width="{f(sw)}" stroke-linecap="round" />' for sg in (-1, 1)))
    else:
        out.append(f'<g fill="{eg}">' + a.ell(-ex + sh, ey, rx, ry, eg, head=True) + a.ell(ex + sh, ey, rx, ry, eg, head=True) + "</g>")
    if brows:
        sw = f(1.7 * a.s)
        for sg in (-1, 1):
            bx = sg * ex + sh
            if brows == "worried":
                d_ = f"M {bx + sg * 3.6} {ey - 5.0} L {bx - sg * 3.0} {ey - 7.8}"
            elif brows == "angry":
                d_ = f"M {bx - sg * 3.0} {ey - 5.0} L {bx + sg * 3.6} {ey - 7.6}"
            elif brows == "raised":
                d_ = f"M {bx - 3.2} {ey - 7.6} Q {bx} {ey - 9.4} {bx + 3.2} {ey - 7.6}"
            else:
                d_ = f"M {bx - 3.2} {ey - 6.4} L {bx + 3.2} {ey - 6.4}"
            out.append(f'<path d="{a.h(d_)}" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round" />')
    sw = f(w * a.s)
    m = mouth
    if m == "smile":
        dd = f"M {-hw + sh} {y} Q {sh} {y + dep} {hw + sh} {y}"
    elif m == "frown":
        dd = f"M {-hw * 0.85 + sh} {y + 3.4} Q {sh} {y - dep * 0.8 + 1.2} {hw * 0.85 + sh} {y + 3.4}"
    elif m == "flat":
        dd = f"M {-hw * 0.8 + sh} {y + 1.6} L {hw * 0.8 + sh} {y + 1.6}"
    elif m == "smirk":
        dd = f"M {-hw * 0.8 + sh} {y + 1.6} Q {sh + hw * 0.1} {y + dep} {hw * 1.0 + sh} {y - 0.8}"
    elif m == "pout":
        dd = f"M {-hw * 0.55 + sh} {y + 3.0} Q {sh} {y - 0.8} {hw * 0.55 + sh} {y + 3.0}"
    elif m in ("open", "grin", "grit"):
        out.append(open_mouth_xml(a, sh, m))
        return "".join(out)
    else:
        dd = f"M {-hw + sh} {y} Q {sh} {y + dep} {hw + sh} {y}"
    out.append(f'<path d="{a.h(dd)}" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round" />')
    return "".join(out)


# ------------------------------------------------------------------ prop helpers (world drawing from local points)
def prop_solid(tag, pts_local, ramp, close=True, smooth=False, tension=1.0, shadow=False, **kw):
    def fn(doc, pl):
        W = [pl(*p) for p in pts_local]
        d = cr_d(W, True, tension) if smooth else poly_d(W, close=True)
        xs, ys = [p[0] for p in W], [p[1] for p in W]
        return solid(doc, tag, d, (min(xs), min(ys), max(xs), max(ys)), ramp, shadow=shadow, **kw)
    return fn


def prop_capsule(tag, a, b, r, ramp, shadow=False, **kw):
    def fn(doc, pl):
        A, B = pl(*a), pl(*b)
        R = pl.r(r)
        d = tcap_d(A, R, B, R)
        return solid(doc, tag, d, (min(A[0], B[0]) - R, min(A[1], B[1]) - R, max(A[0], B[0]) + R, max(A[1], B[1]) + R), ramp, shadow=shadow, **kw)
    return fn


def prop_circle(tag, c, r, ramp, shadow=False, **kw):
    def fn(doc, pl):
        C_ = pl(*c)
        R = pl.r(r)
        d = f"M {f(C_[0] - R)} {f(C_[1])} A {f(R)} {f(R)} 0 1 0 {f(C_[0] + R)} {f(C_[1])} A {f(R)} {f(R)} 0 1 0 {f(C_[0] - R)} {f(C_[1])} Z"
        return solid(doc, tag, d, (C_[0] - R, C_[1] - R, C_[0] + R, C_[1] + R), ramp, shadow=shadow, **kw)
    return fn


def prop_ring(tag, c, r, w, ramp_color="#3B1A2E", op=1.0, shadow=False):
    """Tyre/hoop: stroked circle."""
    def fn(doc, pl):
        C_ = pl(*c)
        R = pl.r(r)
        out = []
        if shadow:
            out.append(f'<circle cx="{f(C_[0])}" cy="{f(C_[1])}" r="{f(R)}" transform="translate(1.0 1.8)" fill="none" stroke="#5A658A" stroke-opacity="0.3" stroke-width="{f(pl.r(w))}" filter="{doc.filt(1.4)}" />')
        out.append(f'<circle cx="{f(C_[0])}" cy="{f(C_[1])}" r="{f(R)}" fill="none" stroke="{ramp_color}" stroke-opacity="{op}" stroke-width="{f(pl.r(w))}" />')
        return out
    return fn


def prop_line(tag, pts, width, color, op=1.0, smooth=False, shadow=False, cap="round"):
    def fn(doc, pl):
        W = [pl(*p) for p in pts]
        d = poly_d(W) if not smooth else cr_d(W, closed=False)
        out = []
        if shadow:
            out.append(f'<path d="{d}" transform="translate(0.9 1.6)" fill="none" stroke="#5A658A" stroke-opacity="0.26" stroke-width="{f(pl.r(width))}" stroke-linecap="{cap}" stroke-linejoin="round" filter="{doc.filt(1.3)}" />')
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{f(pl.r(width))}" stroke-linecap="{cap}" stroke-linejoin="round" />')
        return out
    return fn


def gloss(a, b, w=1.6, op=0.7):
    """Specular streak (white) along local segment a->b."""
    def fn(doc, pl):
        A, B = pl(*a), pl(*b)
        return [f'<path d="M {pt(A)} L {pt(B)}" stroke="#FFFFFF" stroke-opacity="{op}" stroke-width="{f(pl.r(w))}" stroke-linecap="round" fill="none" />']
    return fn


def multi(*fns):
    def fn(doc, pl):
        out = []
        for g in fns:
            out += g(doc, pl)
        return out
    return fn
