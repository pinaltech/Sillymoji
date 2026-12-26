"""Registry: @sym(stem, look) binds a builder to a worklist stem."""
import os
from symlib import G, esc

REG = {}
WORK = {}
for _l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "worklist.txt")):
    _p = _l.rstrip("\n").split("\t")
    if len(_p) >= 4:
        WORK[_p[0]] = dict(name=_p[1], sub=_p[2], ver=_p[3])


def sym(stem, look):
    def deco(fn):
        assert stem in WORK, stem
        assert stem not in REG, "duplicate " + stem
        REG[stem] = (look, fn)
        return fn
    return deco


def cp_label(stem):
    return " ".join("U+" + p.upper().zfill(4) for p in stem.split("-"))


def described(name, look):
    head, sep, rest = look.partition(": ")
    return f"Sillymoji {name}: {rest if sep and head.casefold() == name.casefold() else look}"


def make(stem):
    look, fn = REG[stem]
    name = WORK[stem]["name"]
    title = name[0].upper() + name[1:] if not name[:2].isupper() else name
    g = G(stem, esc(f"{title} ({cp_label(stem)})"), esc(described(name, look)))
    fn(g)
    return g
