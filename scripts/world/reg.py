"""Registry for Objects (08-objects) and Travel & Places (06-travel-places)."""
import os
from objlib import W, finish, esc

HERE = os.path.dirname(os.path.abspath(__file__))
REG, WORK = {}, {}
DIRS = {"Smileys & Emotion": "01-smileys-emotion", "People & Body": "02-people-body", "Components": "03-components", "Animals & Nature": "04-animals-nature",
        "Food & Drink": "05-food-drink", "Travel & Places": "06-travel-places", "Activities": "07-activities", "Objects": "08-objects",
        "Symbols": "09-symbols", "Flags": "10-flags"}  # <group>/ folder names, shared by src/, preview/, extended/ and extended-preview/
TONES = ("1f3fb", "1f3fc", "1f3fd", "1f3fe", "1f3ff")


def group_dir(base, stem):
    """Spec 16 routing: <base>/<NN-group>/<stem>.svg, ZWJ or skin-tone stems in <base>/<NN-group>/sequences/."""
    d = os.path.join(base, DIRS[WORK[stem]["group"]])
    return os.path.join(d, "sequences") if "-200d-" in stem or ("-" in stem and any(p in TONES for p in stem.split("-"))) else d
for _l in open(os.path.join(HERE, "worklist.txt")):
    _p = _l.rstrip("\n").split("\t")
    if len(_p) >= 4:
        WORK[_p[0]] = dict(name=_p[1], group=_p[2], sub=_p[3])


def sym(stem, look):
    def deco(fn):
        assert stem in WORK, stem
        assert stem not in REG, "duplicate " + stem
        REG[stem] = (look, fn)
        return fn
    return deco


def cp_label(stem):
    return " ".join("U+" + p.upper().zfill(4) for p in stem.split("-"))


import json
FIT = {}
_fp = os.path.join(HERE, "fit.json")
if os.path.exists(_fp):
    FIT = json.load(open(_fp))


def described(name, look):
    head, sep, rest = look.partition(": ")
    return f"Sillymoji {name}: {rest if sep and head.casefold() == name.casefold() else look}"


def make(stem, fit=None):
    look, fn = REG[stem]
    name = WORK[stem]["name"]
    title = name if name[:2].isupper() else name[0].upper() + name[1:]
    g = W(stem, esc(f"{title} ({cp_label(stem)})"), esc(described(name, look)))
    g.fit = FIT.get(stem) if fit is None else (fit or None)
    fn(g)
    return finish(g)
