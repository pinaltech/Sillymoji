"""Mouth outlines shared by both smiley lanes."""


def kiss_d(cx, cy, s=1.0):
    """Centreline of the kiss pucker. The lower lip is the smaller lobe, because a larger one reads as the digit 3 (spec 14.2)."""
    def p(x, y):
        return f"{cx + x * s:.2f} {cy + y * s:.2f}"
    return (f"M {p(-5.5, -9.6)} C {p(-0.5, -9.8)} {p(6.2, -8.4)} {p(6.2, -4.6)} C {p(6.2, -1.8)} {p(2.6, -0.2)} {p(-1.2, 0.6)} "
            f"C {p(2, 1)} {p(4.6, 2.4)} {p(4.6, 4.8)} C {p(4.6, 7.8)} {p(-0.5, 9.4)} {p(-4.7, 9.6)}")
