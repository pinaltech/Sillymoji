#!/usr/bin/env python3
"""Lane B QA: stems present, xmllint, bleed guard (alpha 0 in the 4px guard at 128px), contact sheets."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = "/tmp/people_B"


def path_of(stem):
    for d in ("src/regular/02-people-body", "src/regular/02-people-body/sequences"):
        p = os.path.join(ROOT, d, stem + ".svg")
        if os.path.exists(p):
            return p
    return None


def bleed_ok(p):
    png = subprocess.run(["rsvg-convert", "-w", "128", "-h", "128", p], capture_output=True, check=True).stdout
    raw = subprocess.run(["magick", "png:-", "-channel", "A", "-separate", "-depth", "8", "gray:-"], input=png, capture_output=True, check=True).stdout[-128 * 128:]
    for y in range(128):
        row = raw[y * 128:(y + 1) * 128]
        if y < 4 or y >= 124:
            if any(row):
                return False
        elif any(row[:4]) or any(row[124:]):
            return False
    return True


def main():
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(HERE, "lane_B.txt")) if l.strip()]
    missing = bad_xml = bad_bleed = 0
    for stem, name, sub, ver in rows:
        p = path_of(stem)
        if not p:
            missing += 1
            print("MISSING", stem)
            continue
        if subprocess.run(["xmllint", "--noout", p], capture_output=True).returncode:
            bad_xml += 1
            print("XML", stem)
        if not bleed_ok(p):
            bad_bleed += 1
            print("BLEED", stem)
    print(f"total={len(rows)} missing={missing} xml_errors={bad_xml} bleed_failures={bad_bleed}")


if __name__ == "__main__":
    main()
