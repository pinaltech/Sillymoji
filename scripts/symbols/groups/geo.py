"""Geometric shapes (34): spheres, satin tiles, diamonds, triangles and buttons."""
from symlib import *
from pics import *
from reg import sym

COL = {"red": "red", "orange": "orange", "yellow": "yellow", "green": "green", "blue": "blue", "purple": "purple",
       "brown": "brown", "black": "slate", "white": "pearl"}

for _stem, _c in (("1f534", "red"), ("1f7e0", "orange"), ("1f7e1", "yellow"), ("1f7e2", "green"), ("1f535", "blue"),
                  ("1f7e3", "purple"), ("1f7e4", "brown"), ("26ab", "black"), ("26aa", "white")):
    def _mk(c):
        def fn(g):
            r = 55 if c in ("white", "black") else 56
            sphere(g, COL[c], r=r, hem=("#7E8BC4" if c == "white" else ("#9C8CC4" if c == "black" else False)))
            edge_band(g, c, Shape().disc(64, 64, r))
        return fn
    sym(_stem, f"satin {_c} sphere filling the full circle keyline with a soft bottom bounce")(_mk(_c))


def sq(g, c, size):
    x = 64 - size / 2
    # black squares take the black sphere's lilac hem (they vanished on #1E1F22) and white squares a deeper
    # periwinkle hem (the default #A7B2DB at 38% vanished on #FFFFFF at 16-24px); one hem per colour across the family
    tile(g, COL[c], x=x, y=x, w=size, h=size, rx=round(size * 0.225, 1),
         hem={"white": "#7E8BC4", "black": "#9C8CC4"}.get(c, False))
    edge_band(g, c, shape_rrect(x, x, size, size, round(size * 0.225, 1)))


def edge_band(g, c, shape):
    """Black and white shapes merge with one UI theme each; a lower-right inner band (dark_rim construction, spec 21.1)
    separates them: periwinkle on black (for #1E1F22), deeper periwinkle on white (for #FFFFFF)."""
    if c == "black":
        dark_rim(g, shape)
    elif c == "white":
        dark_rim(g, shape, op=0.5, color="#7E8BC4")


for _stem, _c in (("1f7e5", "red"), ("1f7e7", "orange"), ("1f7e8", "yellow"), ("1f7e9", "green"), ("1f7e6", "blue"),
                  ("1f7ea", "purple"), ("1f7eb", "brown"), ("2b1b", "black"), ("2b1c", "white")):
    sym(_stem, f"large satin {_c} rounded square tile with deepened lower lip")(
        (lambda c: lambda g: sq(g, c, 98))(_c))

for _stem, _c, _s, _n in (("25fc", "black", 76, "medium"), ("25fb", "white", 76, "medium"), ("25fe", "black", 56, "medium-small"),
                          ("25fd", "white", 56, "medium-small"), ("25aa", "black", 38, "small"), ("25ab", "white", 38, "small")):
    sym(_stem, f"{_n} satin {'plum-black' if _c == 'black' else 'pearl-white'} rounded square tile")((lambda c, s: lambda g: sq(g, c, s))(_c, _s))


def diamond(g, ramp, R_, r):
    lit(g, "gem", Shape().fill(rpoly([(64, 64 - R_), (64 + R_, 64), (64, 64 + R_), (64 - R_, 64)], r)), ramp,
        bbox=(64 - R_, 64 - R_, 64 + R_, 64 + R_), shadow_op=0.26)


sym("1f536", "large satin orange diamond with rounded corners")(lambda g: diamond(g, "orange", 55, 11))
sym("1f537", "large satin blue diamond with rounded corners")(lambda g: diamond(g, "blue", 55, 11))
sym("1f538", "small satin orange diamond with rounded corners")(lambda g: diamond(g, "orange", 33, 8))
sym("1f539", "small satin blue diamond with rounded corners")(lambda g: diamond(g, "blue", 33, 8))


@sym("1f53a", "red upward triangle with rounded corners")
def _(g):
    lit(g, "tri", Shape().fill(rpoly([(64, 12), (120, 110), (8, 110)], 12)), "red", bbox=(8, 12, 120, 110), shadow_op=0.28)


@sym("1f53b", "red downward triangle with rounded corners")
def _(g):
    lit(g, "tri", Shape().fill(rpoly([(64, 116), (8, 18), (120, 18)], 12)), "red", bbox=(8, 18, 120, 116), shadow_op=0.28)


@sym("1f4a0", "blue diamond gem with a lighter inner facet and a white dot in the centre")
def _(g):
    diamond(g, "blue", 55, 11)
    lit(g, "facet", Shape().fill(rpoly([(64, 34), (94, 64), (64, 94), (34, 64)], 6)), "teal", bbox=(34, 34, 94, 94), shadow=None, gloss=False)
    lit(g, "dot", Shape().disc(64, 64, 12), "pearl", shadow=None, gloss=False)


@sym("1f518", "pearl radio button: a hemmed white sphere holding a blue sphere")
def _(g):
    sphere(g, "pearl", r=55, name="orb", hem="#7E8BC4")
    edge_band(g, "white", Shape().disc(64, 64, 55))
    lit(g, "core", Shape().disc(64, 64, 31), "blue", bbox=(33, 33, 95, 95), shadow_op=0.3)


@sym("1f533", "pearl-white square button with a plum square in the middle")
def _(g):
    tile(g, "pearl", hem="#7E8BC4")
    edge_band(g, "white", shape_rrect(15, 15, 98, 98, 22))
    lit(g, "core", Shape().rrect(37, 37, 54, 54, 9), "plum", shadow=None, gloss=False)


@sym("1f532", "dark plum square button with a pearl-white square in the middle")
def _(g):
    slate_tile(g)
    lit(g, "core", Shape().rrect(37, 37, 54, 54, 9), "pearl", shadow=None, gloss=False)
