"""Bind text-default extended glyphs through cmap format 14 (Spec 27.2, "Variation Selector Safety").

For every single-code-point stem of the given directories whose code point has a valid `<cp> FE0F` emoji-style sequence in
scripts/font/emoji-variation-sequences.txt, the colour glyph is reachable ONLY via the UVS pair (cp, U+FE0F); the bare code point is
removed from the Unicode cmap subtables so prose and UI symbols keep falling back to monochrome fonts.

usage: uvs.py FONT.ttf OUT.ttf DIR [DIR ...]
"""
import os, re, sys
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable

font_path, out_path, dirs = sys.argv[1], sys.argv[2], sys.argv[3:]
here = os.path.dirname(os.path.abspath(__file__))
valid = set()
for line in open(os.path.join(here, "emoji-variation-sequences.txt")):
    m = re.match(r"([0-9A-F]+) FE0F\s*;\s*emoji style", line)
    if m:
        valid.add(int(m.group(1), 16))
stems = set()
for d in dirs:
    for _, _, fs in os.walk(d):  # <group>/ and <group>/sequences/ subfolders
        for f in fs:
            if f.endswith(".svg") and "-" not in f:
                stems.add(int(f[:-4], 16))
bind = sorted(stems & valid)
font = TTFont(font_path)
cmap = font["cmap"]
uni = font.getBestCmap()
uvs = {0xFE0F: []}
for cp in bind:
    gname = uni.get(cp)
    if not gname:
        continue
    uvs[0xFE0F].append((cp, None if False else gname))
    for st in cmap.tables:
        if st.isUnicode() and st.format != 14 and cp in st.cmap:
            del st.cmap[cp]
if uvs[0xFE0F]:
    st = next((t for t in cmap.tables if t.format == 14), None)
    if st is None:
        st = CmapSubtable.newSubtable(14)
        st.platformID, st.platEncID, st.language, st.cmap = 0, 5, 0, {}
        cmap.tables.append(st)
    st.uvsDict = uvs
font.save(out_path)
print(f"uvs: {len(uvs[0xFE0F])} code point(s) bound through cmap 14 ({len(stems)} single-cp stems checked)")
