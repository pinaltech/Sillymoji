"""Contact sheet: python3 sheet.py OUT.png [--bg #FFFFFF] [--size 128] [--cols 8] STEM...  (dev aid, uses rsvg-convert)"""
import sys, os, re, subprocess, argparse
ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("stems", nargs="*")
ap.add_argument("--dir", default="09-symbols"); ap.add_argument("--bg", default="#FFFFFF"); ap.add_argument("--size", type=int, default=128); ap.add_argument("--cols", type=int, default=8)
a = ap.parse_args()
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "regular", a.dir)
stems = a.stems or sorted(x[:-4] for x in os.listdir(D))
pad = 8; sz = a.size
rows = (len(stems) + a.cols - 1) // a.cols
W = a.cols * (sz + pad) + pad; H = rows * (sz + pad) + pad
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{a.bg}"/>']
for i, s in enumerate(stems):
    x = pad + (i % a.cols) * (sz + pad); y = pad + (i // a.cols) * (sz + pad)
    t = open(os.path.join(D, s + ".svg")).read()
    t = re.sub(r'<svg [^>]*>', f'<svg x="{x}" y="{y}" width="{sz}" height="{sz}" viewBox="0 0 128 128">', t, count=1)
    parts.append(t)
parts.append("</svg>")
open("/tmp/sheet.svg", "w").write("\n".join(parts))
subprocess.run(["rsvg-convert", "/tmp/sheet.svg", "-o", a.out], check=True)
