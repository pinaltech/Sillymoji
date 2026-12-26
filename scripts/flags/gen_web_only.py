"""Flags of self-governing states that have no emoji sequence or ISO 3166 code  ->  src/web-only/10-flags/flag-<name>.svg

They ship in the web bundle only: a font glyph would need an invented code point sequence that no other font or app understands.

Usage: python3 scripts/flags/gen_web_only.py [name-substring ...]   (no args = all)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import emblem
import flaglib
import heraldry
from flaglib import H, crescent, dens, fx, fy, hband, rect, star
from gen_lane_A import keys_used

flaglib.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "web-only", "10-flags")
CX, CY = fx(0.5), fy(0.5)


def somaliland():
    # stays on the wave (no rigid): a straight block this wide runs into the white stripe
    # stacked like the Saudi flag: the calligraphic block of the real flag is about as wide, and one line would shrink to hairlines
    script = [heraldry.arabic("shahada_1", CX, fy(1 / 6) - 4.8, 0.0083, "pearl"), heraldry.arabic("shahada_2", CX, fy(1 / 6) + 4.6, 0.0083, "pearl")]
    return [hband(0, "green"), hband(2, "red")] + script + emblem.rigid([(star(CX, CY + 0.6, 8), "ink", ("ink", 0.8))])


def northern_cyprus():
    cx, r = fx(1 / 3), 0.25 * H
    stripes = [(rect(0, fy(a), 130, fy(a + 0.1)), "red", None) for a in (0.1, 0.8)]
    # the charge leans less than the stripes, which would leave the crescent nearer the lower one
    cy = CY - 0.5
    charge = [(dens(crescent((cx, cy), r, (cx + 0.25 * r, cy), 0.8 * r), 1.2), "red", ("red", 0.6)),
              (star(cx + 1.283 * r, cy, 0.5 * r, rot=-90), "red", ("red", 0.6))]
    return stripes + emblem.rigid(charge)


def south_ossetia():
    return [hband(1, "red"), hband(2, "gold")]


FLAGS = {
    "somaliland": ("Somaliland", "green, pearl-white and crimson-red horizontal stripes, the shahada in pearl-white script on the green stripe and a plum-black star at the center", somaliland),
    "northern-cyprus": ("Northern Cyprus", "a pearl-white field with a crimson-red crescent and star between two crimson-red horizontal stripes", northern_cyprus),
    "south-ossetia": ("South Ossetia", "pearl-white, crimson-red and sunny gold horizontal stripes", south_ossetia),
}


def main(filters):
    os.makedirs(flaglib.OUT, exist_ok=True)
    n = 0
    for key, (name, phrase, fn) in FLAGS.items():
        if filters and not any(f.lower().removeprefix("flag-") in key for f in filters):
            continue
        layers = fn()
        flaglib.build(f"flag-{key}", f"Flag: {name}", f"Sillymoji flag of {name}: a softly waving cloth with {phrase}, with soft wave shading and periwinkle hem.",
                      layers, keys_used(layers, "pearl"))
        n += 1
    print(f"wrote {n} of {len(FLAGS)} web-only flags")


if __name__ == "__main__":
    main(sys.argv[1:])
