#!/usr/bin/env python3
"""Lane B generator: People & Body hands, body parts, gestures, activities and sports.

Usage:  python3 scripts/people/gen_lane_B.py [--group GROUP] [--only STEM ...]
Groups: hands body gesture activity sport all (default).  Outputs go to src/02-people-body/(sequences/).
"""
import os, re, sys, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from kit_lane_B import *
import hands as H
import bodyparts_lane_B as B
import sasquatch_lane_B as SQ
import troll_lane_B as T

LANE = os.path.join(HERE, "lane_B.txt")


def load_lane():
    rows = []
    for ln in open(LANE, encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) >= 3:
            rows.append((p[0], p[1], p[2], p[3] if len(p) > 3 else ""))
    return rows


def parse_stem(stem):
    """-> (base tokens, tones list) where tones are tone keys ('fb'..'ff') in order of appearance."""
    toks = stem.split("-")
    tones = [CP_TONE[t] for t in toks if t in CP_TONE]
    return [t for t in toks if t not in CP_TONE], tones


SMALL = {"with", "of", "and", "the", "in", "a", "on"}


def pretty(name):
    def cap(w):
        if w in ("ok", "no"):
            return w.upper()
        return w if w.isupper() else (w if w in SMALL else w[:1].upper() + w[1:])
    base = ": ".join(
        " ".join(cap(w) for w in part.split(" ")).replace("Ok", "OK") for part in name.split(": "))
    base = base[:1].upper() + base[1:]
    return base


def cp_label(stem):
    return " ".join("U+" + t.upper() for t in stem.split("-"))


TONE_PHRASE = {"": "default honey-yellow", "fb": "light Fitzpatrick", "fc": "medium-light Fitzpatrick",
               "fd": "medium Fitzpatrick", "fe": "medium-dark Fitzpatrick", "ff": "dark Fitzpatrick"}


def make_desc(stem, name, tones, what):
    t = list(tones) or [""]
    if len(set(t)) == 2:
        skin = f"{TONE_PHRASE[t[0]]} and {TONE_PHRASE[t[1]]} skin ramps"
    else:
        skin = f"{TONE_PHRASE[t[0]]} skin ramp"
    return (f"Lineless Sillymoji {name.lower()} emoji: {what}, shaded with the {skin} (Shader 1 matte-satin volume with a "
            f"315 degree upper-left key light, rosy bottom bounce, warm contact shadow and soft finger seams), no outlines and no black.")


# ------------------------------------------------------------------ catalogue: hands & body parts
WEB = 12.5  # soft thumb-web fillet (hands.thumb_palm)
HAND_POSES = {
    "1f44b": (H.pose_wave, "a waving open hand tilted to the right with two rose motion arcs"),
    "1f91a": (H.pose_back, "the back of a raised hand"),
    "1f590": (H.pose_splayed, "an open hand with fingers splayed wide"),
    "270b": (H.pose_raised, "a raised open palm with fingers together"),
    "1f596": (H.pose_vulcan, "a Vulcan salute with a split between middle and ring fingers"),
    "1faf1": (H.pose_rightwards, "a hand reaching to the right from a blue cuff"),
    "1faf2": (H.pose_leftwards, "a hand reaching to the left from a blue cuff"),
    "1faf3": (H.pose_palm_down, "a hand held out palm down with fingers pointing left"),
    "1faf4": (lambda: H.pose_palm_up(cupped=True), "a hand held out palm up with fingers pointing left"),
    "1faf7": (lambda: H.pose_push_left(tidy=True), "a side-on hand with a blue cuff, palm facing left, pushing to the left with three motion dashes"),
    "1faf8": (lambda: H.pose_push_right(tidy=True), "a side-on hand with a blue cuff, palm facing right, pushing to the right with three motion dashes"),
    "1f44c": (H.pose_ok_loop, "a thumb and index finger bent toward each other into a ring, their tips just apart, with three fingers raised"),
    "1f90c": (H.pose_pinched, "an upright hand from a blue cuff seen from the thumb side, its four fingers bent at the knuckles and gathered against the tip of the thumb"),
    "1f90f": (H.pose_pinching, "a hand seen from the thumb side, index finger and thumb pointing left with a small gap between their pads, and three folded fingers below the thumb"),
    "270c": (H.pose_victory, "index and middle fingers raised in a V"),
    "1f91e": (H.pose_crossed, "index finger crossed in front of the middle finger, the other fingers folded under the thumb"),
    "1faf0": (H.pose_cross_thumb, "index finger and thumb crossed over each other"),
    "1f91f": (H.pose_lovesign, "thumb, index and pinky extended in the love-you sign"),
    "1f918": (H.pose_horns, "index and pinky raised in the sign of the horns"),
    "1f919": (H.pose_callme, "thumb and pinky extended in a tilted call-me hand"),
    "1f448": (lambda: H.pose_backhand_up(True, -90, True), "the back of a hand with the index finger pointing left from a blue cuff"),
    "1f449": (lambda: H.pose_backhand_up(False, 90, True), "the back of a hand with the index finger pointing right from a blue cuff"),
    "1f446": (lambda: H.pose_backhand_up(False, 0, True), "the back of a hand with the index finger pointing up from a blue cuff"),
    "1f595": (lambda: H.pose_middle(crease=False), "a raised middle finger over a curled fist"),
    "1f447": (lambda: H.pose_backhand_up(False, 180, True), "the back of a hand with the index finger pointing down from a blue cuff"),
    "261d": (lambda: H.pose_point_up(crease=False), "an index finger pointing up over a curled fist"),
    "1faf5": (H.pose_point_viewer, "a closed fist from a blue cuff at the upper right, its index finger pointing straight at the viewer and ending in a round pad"),
    "1f44d": (H.pose_thumbs_up, "a thumbs-up fist"),
    "1f44e": (H.pose_thumbs_down, "a thumbs-down fist"),
    "1faf9": (H.pose_thumb_sign_left, "a fist with the thumb pointing left"),
    "1fafa": (H.pose_thumb_sign_right, "a fist with the thumb pointing right"),
    "270a": (H.pose_raised_fist, "a raised fist seen from the palm side, four curled fingers side by side with the thumb folded across them"),
    "1f44a": (H.pose_oncoming_fist, "an oncoming fist seen knuckles-first"),
    "1f91b": (H.pose_fist_left, "a fist pointing left from a blue cuff"),
    "1f91c": (H.pose_fist_right, "a fist pointing right from a blue cuff"),
    "1f44f": (H.pose_clap, "two hands clapping, joined at the heels and open at the fingertips, the near one seen from the back, with three rose impact rays"),
    "1f64c": (H.pose_raising_hands, "two open hands raised in celebration"),
    "1faf6": (H.pose_heart_hands, "two hands joined into a heart, the bent fingers meeting at the top and the straight thumbs at the bottom point"),
    "1f450": (lambda: H.pose_open_hands(WEB, apart=44.5), "two open hands spread outward"),
    "1f932": (H.pose_palms_up, "two palms held up together side by side"),
    "1f64f": (H.pose_pray, "two hands pressed together in prayer"),
    "270d": (H.pose_writing, "a hand writing with a ringed violet pen and a violet ink squiggle"),
    "1f485": (lambda: H.pose_nail_polish(matte=True), "a hand with pink painted nails and a violet polish brush touching the middle nail"),
    "1f933": (H.pose_selfie, "a hand from a blue cuff holding up a phone whose screen shows a smiling person in a blue shirt"),
}

BODY_SKIN = {
    "1f4aa": (B.pose_biceps, "a flexed bicep arm with a fist"),
    "1f9b5": (B.pose_leg, "a bent bare leg with a full calf, a rounded heel and a foot"),
    "1f9b6": (B.pose_foot, "a bare foot with five toes"),
    "1f442": (B.pose_ear, "a human ear"),
    "1f9bb": (lambda: B.pose_ear(True), "an ear fitted with a teal hearing aid with a button and a battery door"),
    "1f443": (B.pose_nose, "a nose with soft nostrils"),
}
BODY_SOLID = {
    "1f9be": ("a silver mechanical arm with panel seams, a dark wrist collar and a cyan elbow light", "mech_arm"),
    "1f9bf": ("a silver mechanical leg with a socket rim, shin rings, dark joints and a cyan knee light", "mech_leg"),
    "1f9e0": ("a pink brain with folded gyri", B.doc_brain),
    "1fac0": ("an anatomical heart with open red, blue and pink vessels and branching coronary arteries", B.doc_heart),
    "1fac1": ("a pair of pink lungs with lobe fissures and a branching airway", B.doc_lungs),
    "1f9b7": ("a white molar tooth with an enamel line above two darker roots", B.doc_tooth),
    "1f9b4": ("an ivory bone with a cleft in each end", B.doc_bone),
    "1f440": ("a pair of white eyeballs with a periwinkle hem and glossy dark plum lenses turned to the left", B.doc_eyes),
    "1f441": ("a single glossy blue eye", B.doc_eye),
    "1f445": ("a rosy tongue with a centre groove", B.doc_tongue),
    "1f444": ("closed rosy lips", B.doc_mouth),
    "1fae6": ("lips with the two upper front teeth biting into a tucked lower lip", B.doc_bitelip),
}


def build_hand_or_body(stem, name):
    toks, tones = parse_stem(stem)
    base = toks[0]
    if base == "1faf1" and "1faf2" in toks:
        base = "1f91d"  # two-tone handshake sequence
    title = f"{pretty(name)} ({cp_label(stem)}) — Sillymoji v0.1.0"
    if base in HAND_POSES:
        fn, what = HAND_POSES[base]
        pose = fn()
        if base == "1f91d":
            pass
        tt = tuple(tones) if tones else ("",)
        if len(tt) == 1:
            tt = (tt[0], tt[0])
        return H.build_pose(stem, title, pose, tt, make_desc(stem, name, tt, what))
    if base == "1f91d":
        tt = tuple(tones) if tones else ("",)
        if len(tt) == 1:
            tt = (tt[0], tt[0])
        return H.build_pose(stem, title, H.pose_handshake(), tt, make_desc(stem, name, tt, "two hands clasped in a handshake, rising from blue and purple cuffs"))
    if base == "1fac8":
        return H.build_pose(stem, title, SQ.pose_sasquatch(), SQ.TONES,
                            "Lineless Sillymoji hairy creature emoji: a hulking sasquatch with a cone-shaped head set into broad shoulders, a bare tan face with a "
                            "heavy brow ridge and flat nose, long arms, big bare feet and shaggy brown fur hanging in tiers, lit from the upper left with a rosy bounce.")
    if base == "1f9cc":
        return H.build_pose(stem, title, T.pose_troll(), T.TONES,
                            "Lineless Sillymoji troll emoji: a stout green troll with shaggy plum hair, big pointed ears, a round nose, ivory underbite "
                            "tusks, long arms, a ragged brown leather tunic with a brass belt buckle and a grained wooden club, lit from the upper left with a teal bounce.")
    if base in BODY_SKIN:
        fn, what = BODY_SKIN[base]
        tt = tuple(tones) if tones else ("",)
        return H.build_pose(stem, title, fn(), tt, make_desc(stem, name, tt, what))
    if base in BODY_SOLID:
        what, fn = BODY_SOLID[base]
        if fn in ("mech_arm", "mech_leg"):
            pose = B.pose_mech_arm() if fn == "mech_arm" else B.pose_mech_leg()
            return H.build_pose(stem, title, pose, (METAL,), f"Lineless Sillymoji {name.lower()} emoji: {what}, brushed silver metal (Shader 8) lit from the upper left with a periwinkle bounce.")
        finish = ("lit from the upper left at 315 degrees with unmirrored catchlights and a warm amber glow at the bottom of each lens" if base == "1f440"
                  else "shaded with matte-satin ramps lit from the upper left at 315 degrees with a soft bounce and warm contact shadow")
        d = Doc(stem, title, f"Lineless Sillymoji {name.lower()} emoji: {what}, {finish}, no outlines.")
        d.add(layer("layer-body-part", *fn(d)))
        return d
    return None


# ------------------------------------------------------------------ driver
GROUPS = {"hands": ("hand-", "hands", "hand-prop"), "body": ("body-parts",), "gesture": ("person-gesture",),
          "activity": ("person-activity",), "sport": ("person-sport",)}


def in_group(sub, group):
    if group == "all":
        return True
    if group == "hands":
        return sub.startswith("hand-") or sub == "hands"
    return sub == {"body": "body-parts", "gesture": "person-gesture", "activity": "person-activity", "sport": "person-sport"}[group]


def builder_for(stem, name, sub):
    if sub.startswith("hand-") or sub in ("hands", "body-parts") or stem in ("1f9cc", "1fac8"):
        return build_hand_or_body(stem, name)
    try:
        import sports_lane_B as PL
    except ImportError:
        return None
    return PL.build_person(stem, name, sub)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", default="all", choices=["all", "hands", "body", "gesture", "activity", "sport"])
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--outdir")
    a = ap.parse_args()
    n = skipped = 0
    for stem, name, sub, ver in load_lane():
        if a.only and stem not in a.only:
            continue
        if not in_group(sub, a.group):
            continue
        d = builder_for(stem, name, sub)
        if d is None:
            skipped += 1
            continue
        d.write(a.outdir)
        n += 1
    print(f"wrote {n} files, skipped {skipped}")


if __name__ == "__main__":
    main()
