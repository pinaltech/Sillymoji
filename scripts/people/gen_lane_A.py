"""Generates every lane A People & Body emoji (see lane_A.txt) with scripts/people/core.py.

Usage:  python3 scripts/people/gen_lane_A.py                    # all stems -> src/02-people-body/
        python3 scripts/people/gen_lane_A.py 1f469 1f468-200d-2695   # selected base stems (tones auto-expand)
        python3 scripts/people/gen_lane_A.py --group role            # one subgroup: person|role|fantasy|resting|symbol|family
        python3 scripts/people/gen_lane_A.py --out /tmp/people_A/svg # scratch output dir
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lib_lane_A import *  # noqa: F401,F403
import roles_lane_A as R
import fantasy_lane_A as FA
import scenes_lane_A as SC

Actor.rim_light = True   # lane A: rim light for 1f3fe/1f3ff heads (core default is off)

LANE = {}   # stem -> (name, subgroup, version)
for line in open(os.path.join(HERE, "lane_A.txt")):
    if line.strip():
        stem, name, sub, ver = line.rstrip("\n").split("\t")
        LANE[stem] = (name, sub, ver)

SMALL = {"with", "of", "and", "in", "over", "the", "a", "under", "feeding"}


def titlecase(name):
    out = []
    for i, w in enumerate(name.split()):
        out.append(w if (i and w in SMALL) else "-".join(p[:1].upper() + p[1:] for p in w.split("-")))
    return " ".join(out)


def title_for(stem):
    cps = " ".join(("U+200D" if t == "200d" else "U+" + t.upper()) for t in stem.split("-"))
    return f"{titlecase(LANE[stem][0])} ({cps})"


def split_stem(stem):
    """-> (key without tones, [tone key per tone token, in order])"""
    toks = stem.split("-")
    tones = [t for t in toks if t in TONE_CODES]
    key = "-".join(t for t in toks if t not in TONE_CODES)
    return key, tones


REG = {}


def reg(*keys):
    def deco(fn):
        for k in keys:
            REG[k] = fn
        return fn
    return deco


# (skin, mouth, what the figure wears or holds) where the generic sentence below would describe something not drawn
FANTASY = {
    "1f385": (None, "an open smile", "a red cap and suit trimmed with white fur, a white beard, and a looped belt with a gold buckle"),
    "1f936": (None, None, "round glasses, a red cap and suit trimmed with white fur, two buttons and a white apron"),
    "1f9d1-200d-1f384": (None, None, "a red cap and suit trimmed with white fur, two buttons, and a looped belt with a gold buckle"),
    "1f9b8": (None, None, "a red mask and cape and a blue seamed suit with a ringed star emblem and a pouched gold belt"),
    "1f9b9": (None, "a sly smirk", "a violet mask and cape and a dark seamed suit with a ringed star emblem and a pouched gold belt"),
    "1f9d9": (None, None, "a starred violet hat, a violet robe with gold borders and a star-tipped wand"),
    "1f9da": (None, None, "veined pastel wings, a flower in the hair, a pink top and a star-tipped wand"),
    "1f9db": (None, "an open mouth with two fangs", "slanted brows and a high-collared dark cape with a pleated red lining over a coat with lapels"),
    "1f9dd": (None, None, "long pointed ears, a leafy circlet with a blue gem and a green tunic with a gold collar and hem"),
    "1f9de": ("blue", None, "a violet turban with a pink feather, a red vest edged in gold, and a wisp of violet smoke below the waist"),
    "1f9df": ("green", "a crooked mouth with loose teeth and stitches", "a ragged dark shirt with torn patches and a stitched tear"),
}


def desc_person(stem, extra=""):
    name = LANE[stem][0]
    key, _ = split_stem(stem)
    skin, mouth, look = FANTASY.get(key) or FANTASY.get(key.removesuffix("-200d-2640").removesuffix("-200d-2642")) or (None, None, None)
    extra = extra or (f"; {look}" if look else "")
    return (f"Sillymoji {name} emoji: lineless oval-headed person with {skin or 'warm'} skin shading, minimal Tier-4 plum eyes, "
            f"{mouth or 'a delicate smile'}, soft ears and neck and sculpted hair with a forehead shadow{extra}.")


# =============================================================================== person subgroup
def bust(doc, skin, kind="adult", gender="person", hair=None, style=None, beard=False, shirt=None, collar="crew", outfit=None, specs=None, **kw):
    """Solo bust.  `outfit` is a roles/fantasy spec dict (pre/post hooks, hat extents)."""
    defaults = {"man": ("dark", "short", "blue"), "woman": ("chestnut", "long", "pink"), "person": ("dark", "bob", "teal")}
    dh, ds, dsh = defaults[gender]
    if kind == "child":
        dh, ds = ("dark", "short") if gender == "man" else (("chestnut", "pigtails") if gender == "woman" else ("dark", "bob"))
    if kind == "baby":
        dh, ds, dsh = "dark", "tuft", "white"
    a = Actor(doc, skin=skin, kind=kind, gender=gender, hair=hair or dh, style=style or ds, beard=beard,
              shirt=shirt or dsh, collar=collar, **kw)
    top = a.top_extent()
    sp = outfit
    if sp:
        if sp.get("pre"):
            sp["pre"](a)
        top = max(a.top_extent(), sp.get("top", 0) / a.ky)
    a.solo(top=top, **(sp.get("solo", {}) if sp else {}))
    if sp and sp.get("post"):
        sp["post"](a)
    return a


def person_spec(**kw):
    return kw


PERSON_DEFS = {
    "1f476": dict(kind="baby", gender="person", shirt="white"),
    "1f9d2": dict(kind="child", gender="person", hair="chestnut", style="bob", shirt="green"),
    "1f466": dict(kind="child", gender="man", shirt="orange"),
    "1f467": dict(kind="child", gender="woman", shirt="purple"),
    "1f9d1": dict(gender="person"),
    "1f471": dict(gender="person", hair="blonde", style="bob", shirt="green"),
    "1f468": dict(gender="man"),
    "1f9d4": dict(gender="person", style="short", beard=True, hair="chestnut", shirt="green"),
    "1f9d4-200d-2642": dict(gender="man", beard=True, shirt="blue"),
    "1f9d4-200d-2640": dict(gender="woman", beard=True, style="long", shirt="pink"),
    "1f468-200d-1f9b0": dict(gender="man", hair="red", shirt="green"),
    "1f468-200d-1f9b1": dict(gender="man", style="curly", shirt="orange"),
    "1f468-200d-1f9b3": dict(gender="man", hair="silver", shirt="teal"),
    "1f468-200d-1f9b2": dict(gender="man", style="bald", shirt="purple"),
    "1f469": dict(gender="woman"),
    "1f469-200d-1f9b0": dict(gender="woman", hair="red", shirt="teal"),
    "1f9d1-200d-1f9b0": dict(gender="person", hair="red", shirt="blue"),
    "1f469-200d-1f9b1": dict(gender="woman", style="curly", shirt="orange"),
    "1f9d1-200d-1f9b1": dict(gender="person", style="curly", shirt="pink"),
    "1f469-200d-1f9b3": dict(gender="woman", hair="silver", shirt="purple"),
    "1f9d1-200d-1f9b3": dict(gender="person", hair="silver", shirt="orange"),
    "1f469-200d-1f9b2": dict(gender="woman", style="bald", shirt="blue"),
    "1f9d1-200d-1f9b2": dict(gender="person", style="bald", shirt="red"),
    "1f471-200d-2640": dict(gender="woman", hair="blonde", shirt="blue"),
    "1f471-200d-2642": dict(gender="man", hair="blonde", shirt="purple"),
    "1f9d3": dict(gender="person", hair="silver", style="bob", shirt="green", old=True),
    "1f474": dict(gender="man", hair="silver", shirt="slate", old=True),
    "1f475": dict(gender="woman", hair="silver", style="bun", shirt="purple", old=True),
}


def make_person(key):
    spec = dict(PERSON_DEFS[key])
    old = spec.pop("old", False)

    def fn(doc, T):
        o = None
        if old:
            o = {"post": lambda a: a.add("face", glasses(a))}
        a = bust(doc, T[0], outfit=o, **spec)
        return [a]
    return fn


for _k in PERSON_DEFS:
    REG[_k] = make_person(_k)


# =============================================================================== registry fill-in from other modules
R.register(REG, bust)
FA.register(REG, bust)
SC.register(REG, bust)


# =============================================================================== driver
def build_one(stem, out_dir=None):
    key, tones = split_stem(stem)
    fn = REG.get(key)
    if fn is None:
        raise KeyError(f"no builder for {stem} ({key})")
    T = [t for t in tones] or ["yellow"]
    doc = Doc(stem, title_for(stem), desc_person(stem))

    def build(d):
        d.title = title_for(stem)
        items = fn(d, T)
        return items

    doc2, path = assemble_with(doc, build, out_dir)
    return path


def assemble_with(doc, build, out_dir):
    for item in build(doc):
        if item is None:
            continue
        doc.add(item.render() if isinstance(item, Actor) else item)
    return doc, write_svg(doc, out_dir)


def main(argv):
    out_dir = None
    group = None
    stems = []
    i = 0
    while i < len(argv):
        if argv[i] == "--out":
            out_dir = argv[i + 1]
            i += 2
        elif argv[i] == "--group":
            group = argv[i + 1]
            i += 2
        else:
            stems.append(argv[i])
            i += 1
    todo = []
    for st in LANE:
        key, _ = split_stem(st)
        if stems and not (st in stems or key in stems):
            continue
        if group and LANE[st][1] != "person-" + group and LANE[st][1] != group:
            continue
        todo.append(st)
    ok = missing = 0
    for st in todo:
        key, _ = split_stem(st)
        if key not in REG:
            missing += 1
            continue
        build_one(st, out_dir)
        ok += 1
    print(f"wrote {ok} svgs ({missing} stems without builder yet) of {len(todo)} selected")


if __name__ == "__main__":
    main(sys.argv[1:])
