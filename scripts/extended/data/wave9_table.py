"""Pure data for wave 9 of the Extended set (shared by waves/wave9_block_fill.py, extract.py --target fonts5 and the worklist)."""
import os

S2 = "/usr/share/fonts/noto/NotoSansSymbols2-Regular.ttf"

# (cp, font, ramp, style, size, grow)
ITEMS = []


def add(cps, ramp, style="bare", size=100, grow=1.4):
    for c in cps:
        ITEMS.append((c, S2, ramp, style, size, grow))


add([0x10190, 0x10191, 0x10192, 0x10193, 0x10194, 0x10195, 0x10197, 0x10199, 0x1019B], "brown", size=92, grow=1.5)
add([0x1F53E, 0x1F53F], "blue")
add([0x1F543, 0x1F544], "teal")
add([0x1F545], "purple", size=96)
add([0x1F900, 0x1F901, 0x1F902], "gold", size=104)
add([0x1F903, 0x1F904, 0x1F905, 0x1F906], "teal", size=96)
add([0x1F908, 0x1F909, 0x1F90A, 0x1F90B], "purple", size=96)
add([0x1F5F2], "orange", style="tab", size=74, grow=0.8)
add([0x1F5F4, 0x1F5F6], "red", size=96)
