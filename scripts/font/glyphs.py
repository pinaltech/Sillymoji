"""Per-glyph compile steps for build.py. Results are cached against this file's content, so keep orchestration out of it."""
import hashlib, os, pickle, subprocess, sys, tempfile, zlib
from pathlib import Path

CACHE = Path(".build/cache")
STRIKES = {"sbix": (32, 64, 128, 256), "cbdt": (128,)}
BIN = Path(sys.executable).parent


def cached(key):
    return CACHE / key[:2] / key


def store(key, data):
    path = cached(key)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}")
    tmp.write_bytes(data)
    tmp.replace(path)


def font_config(fmt, **kw):
    from absl import flags
    from nanoemoji import config
    if not flags.FLAGS.is_parsed():
        flags.FLAGS(["build"])
    strikes = STRIKES.get(fmt)
    return config.load()._replace(family="Sillymoji", upem=1024, color_format=fmt, **({"bitmap_resolutions": strikes} if strikes else {}), **kw)


def init_worker():
    import fast_picosvg
    from nanoemoji import paint
    fast_picosvg.install()
    apply = paint.PaintRadialGradient.apply_transform

    def apply_transform(self, transform, check_overflows=True):
        try:
            return apply(self, transform, check_overflows)
        except OverflowError:
            # A thin shape needs a strongly non-uniform transform, and nanoemoji divides the glyph offset by its small axis to fold it
            # into the circle centre. Leaving the offset in the wrapping transform gives the same gradient within int16.
            scale, _ = paint._decompose_uniform_transform(transform)
            scale = scale._replace(e=0, f=0)
            rest = paint.Affine2D.compose_ltr((scale.inverse(), transform))
            return paint.transformed(rest.round(9), apply(self, scale, check_overflows))

    paint.PaintRadialGradient.apply_transform = apply_transform


def compile_colr(svg_path, source, key):
    """Everything about a glyph that does not depend on the other glyphs: its paint tree, font-space outlines and reuse keys."""
    import fast_picosvg, prep_colr
    from nanoemoji import color_glyph
    from nanoemoji.colors import Color
    from nanoemoji.paint import CompositeMode, PaintColrLayers, PaintComposite, PaintSolid
    from picosvg.svg import SVG
    from picosvg.svg_reuse import normalize
    from picosvg.svg_types import SVGPath

    cfg = font_config("glyf_colr_1")

    def paint(text):
        svg = SVG.fromstring(text).topicosvg()
        svg.clip_to_viewbox(inplace=True)
        svg = SVG.fromstring(svg.tostring(pretty_print=True))
        box = svg.view_box()
        width = color_glyph._advance_width(box, cfg)
        return box, width, color_glyph._painted_layers(svg_path, cfg, svg, width)

    def group(text):
        layers = paint(text)[2]
        return layers[0] if len(layers) == 1 else PaintColrLayers(layers)

    art, fades = prep_colr.convert(source.decode())
    box, width, layers = paint(art)
    fades = {Color.fromstring(marker)[:3]: PaintComposite(CompositeMode.SRC_IN, *map(group, docs)) for marker, docs in fades.items()}

    def fade(p):
        color = getattr(getattr(p, "paint", None), "color", None)
        out = fades.get(color[:3]) if color else None
        if out and color.alpha < 1:
            out = PaintComposite(CompositeMode.SRC_IN, out, PaintSolid(Color(0, 0, 0, color.alpha)))
        return out or p

    layers = tuple(color_glyph._mutating_traverse(layer, fade) for layer in layers)
    to_font = color_glyph.map_viewbox_to_font_space(box, cfg.ascender, cfg.descender, width, cfg.transform)
    outlines = {}

    def visit(paint):
        if paint.format == color_glyph.PaintGlyph.format and paint.glyph not in outlines:
            path = SVGPath(d=paint.glyph).apply_transform(to_font)
            outlines[paint.glyph] = (path.d, normalize(path, cfg.reuse_tolerance / 10).d, path.as_cmd_seq())
        return paint

    for layer in layers:
        color_glyph._mutating_traverse(layer, visit)
    store(key, zlib.compress(pickle.dumps((box, layers, outlines), pickle.HIGHEST_PROTOCOL), 1))
    fast_picosvg.clear()


def compile_png(source, key, size):
    import zopfli.png
    flags = font_config("sbix").pngquant_flags.split()
    with tempfile.TemporaryDirectory() as tmp:
        raw, quant = Path(tmp, "raw.png"), Path(tmp, "quant.png")
        subprocess.run([BIN / "resvg", "--skip-system-fonts", "--resources-dir", tmp, "-h", str(size), "-", raw], input=source, check=True)
        code = subprocess.run([BIN / "pngquant", "-f", *flags, "-o", quant, raw]).returncode
        if code not in (0, 98, 99):
            raise RuntimeError(f"pngquant failed ({code})")
        png = (raw if code else quant).read_bytes()  # 98/99: larger than the input, or below the quality floor
    best = zopfli.png.optimize(png)
    store(key, best if len(best) <= len(png) else png)


def run_task(task):
    svg_path, sha, key, size = task
    try:
        source = Path(svg_path).read_bytes()
        if hashlib.sha256(source).hexdigest() != sha:
            raise RuntimeError("changed while the build was running")  # caching it under the old key would poison later builds
        compile_png(source, key, size) if size else compile_colr(svg_path, source, key)
    except Exception as e:
        raise RuntimeError(f"{svg_path}: {type(e).__name__}: {e}") from None
