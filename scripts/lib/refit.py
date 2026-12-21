"""Shared 4px bleed-guard measurement and refit helper (used by world, preview, and extended generators)."""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
BBOX_SCRIPT = os.path.join(ROOT, "scripts", "tools", "bbox.ts")


def measure_bboxes(paths):
    if not paths:
        return {}
    proc = subprocess.run(
        ["bun", BBOX_SCRIPT] + list(paths),
        capture_output=True,
        text=True,
        cwd=ROOT,
        check=True,
    )
    return json.loads(proc.stdout)


def compose_affine(m, n):
    a, b, c, d, e, f_ = m
    A, B, C, D, E, F = n
    return [
        a * A + c * B,
        b * A + d * B,
        a * C + c * D,
        b * C + d * D,
        a * E + c * F + e,
        b * E + d * F + f_,
    ]


def refit_stems(stems, write_fn, fit_path, preserve_existing=False, max_passes=6):
    fits = json.load(open(fit_path)) if preserve_existing and os.path.exists(fit_path) else {}
    for s in stems:
        fits.pop(s, None)
    paths = {s: write_fn(s, False) for s in stems}
    for it in range(max_passes):
        if not paths:
            break
        bb = measure_bboxes(paths.values())
        bad = 0
        for s in stems:
            x0, y0, x1, y1 = bb[s]
            if x0 >= 5 and y0 >= 5 and x1 <= 122 and y1 <= 122:
                continue
            bad += 1
            ex0, ey0, ex1, ey1 = x0, y0, x1 + 1, y1 + 1
            sc = min(1.0, 116.0 / (ex1 - ex0), 116.0 / (ey1 - ey0))
            cx, cy = (ex0 + ex1) / 2, (ey0 + ey1) / 2
            nx0, nx1 = cx + sc * (ex0 - cx), cx + sc * (ex1 - cx)
            ny0, ny1 = cy + sc * (ey0 - cy), cy + sc * (ey1 - cy)
            dx = max(0, 6.0 - nx0) - max(0, nx1 - 122.0)
            dy = max(0, 6.0 - ny0) - max(0, ny1 - 122.0)
            delta = [sc, 0, 0, sc, cx - sc * cx + dx, cy - sc * cy + dy]
            old = fits.get(s, [1, 0, 0, 1, 0, 0])
            fits[s] = [round(v, 4) for v in compose_affine(delta, old)]
            paths[s] = write_fn(s, fits[s])
        print(f"refit pass {it}: {bad} stems adjusted")
        if not bad:
            break
    with open(fit_path, "w") as fh:
        json.dump(fits, fh, indent=0, sort_keys=True)
    print(f"fit.json: {len(fits)} stems")
    return fits
