"""Which surfaces take an upper-left shine (spec 3.3). Glass, gems and metal do; everything else is matte."""

SHINY_RAMPS = {
    # metal
    "steel", "silver", "gold", "bronze", "alloy", "tin", "cutlery", "foil", "pan", "wire_c",
    # glass, gems and ice
    "glass", "glassw", "bottleg", "elixir", "ruby", "icecube", "ice",
}

# Coloured glass and metal: every part shines, whatever ramp it is painted with.
SHINY_STEMS = {
    "1f3c6", "1f48e", "1f48d", "1f4a1", "1f4a3", "1f4ce", "1f587", "1f52e", "1f576", "1f5dd", "1f9ef", "1f9ff",
    "1fa7f",
}

# Shiny ramps used only for their colour: fur, feathers, petals, water, maps, a planet's ring, white hair.
MATTE_STEMS = {
    "1f30a", "1f32c", "1f33b", "1f33e", "1f406", "1f413", "1f415", "1f424", "1f425", "1f426-200d-1f525", "1f42c",
    "1f433", "1f5fa", "1f5fe", "1f981", "1f984", "1f985", "1f99a", "1f9ae", "1f9b3", "1f9ec", "1fa90", "1faca",
    "2604", "2668",
}


def shines(ramp, stem=None):
    if stem in SHINY_STEMS:
        return True
    if isinstance(ramp, dict):
        return ramp.get("metal", False)
    return ramp in SHINY_RAMPS and stem not in MATTE_STEMS


def matte(stops):
    """Repeat the second stop at the focal point: the pale hotspot goes, the falloff to the lower right stays."""
    if len(stops) < 3:
        return list(stops)
    return [(stops[0][0], *stops[1][1:]), *stops[1:]]
