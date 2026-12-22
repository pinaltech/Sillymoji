"""Speedups for the serial COLRv1 assembly in the pinned nanoemoji / fontTools (output-identical), and glyph packing (`packed=True` only)."""
from fontTools.colorLib import builder
from fontTools.ttLib.tables import otTables as ot

MAX_DONORS = 32
MAX_UPSCALE = 2  # reuse magnifies the donor's rounding to whole font units by this much


class LayerReuse(builder.LayerReuseCache):
    """fontTools hashes every slice of 2..33 layers as nested tuples. A trie over interned paints finds the same longest known run in one
    walk per start index, and later registrations overwrite earlier ones exactly like the original dict."""

    MAX_LEN = builder._MAX_REUSE_LEN + 1

    def __init__(self):
        super().__init__()
        self.interned = {}
        self.ids = {}
        self.children = {}
        self.first = [-1]

    def paint_id(self, paint):
        out = self.ids.get(id(paint))
        if out is None:
            out = self.ids[id(paint)] = self.interned.setdefault(self._paint_tuple(paint), len(self.interned))
        return out

    def try_reuse(self, layers):
        while True:
            ids = [self.paint_id(p) for p in layers]
            best, where = (1, 0, 0), -1
            for lbound in range(len(ids) - 1):
                node = 0
                for n, i in enumerate(ids[lbound:lbound + self.MAX_LEN], 1):
                    node = self.children.get((node, i))
                    if node is None:
                        break
                    if n > 1 and (n, lbound + n, lbound) > best:
                        best, where = (n, lbound + n, lbound), self.first[node]
            if where < 0:
                return layers
            n, ubound, lbound = best
            run = ot.Paint()
            run.Format = int(ot.PaintFormat.PaintColrLayers)
            run.NumLayers = n
            run.FirstLayerIndex = where
            layers = layers[:lbound] + [run] + layers[ubound:]

    def add(self, layers, first_layer_index):
        ids = [self.paint_id(p) for p in layers]
        for lbound in range(len(ids) - 1):
            node = 0
            for i in ids[lbound:lbound + self.MAX_LEN]:
                child = self.children.get((node, i))
                if child is None:
                    child = self.children[node, i] = len(self.first)
                    self.first.append(-1)
                node = child
                self.first[node] = first_layer_index + lbound


def pack(inputs, glyphs):
    """Union neighbouring layers that share one opaque paint, when no other glyph reuses their shapes. Looks the same, needs fewer glyphs."""
    import dataclasses
    from collections import Counter
    import pathops
    from nanoemoji.paint import PaintColrLayers, PaintGlyph
    from nanoemoji import color_glyph
    from picosvg import svg_pathops
    from picosvg.svg_types import SVGPath

    uses = Counter()

    def count(paint):
        if isinstance(paint, PaintGlyph):
            uses[glyphs[paint.glyph][1]] += 1
        return paint

    def mergeable(paint):
        return isinstance(paint, PaintGlyph) and uses[glyphs[paint.glyph][1]] == 1 and all(c.alpha == 1 for c in paint.colors())

    def union(run):
        if len(run) == 1:
            return run
        outlines = [glyphs[p.glyph][2] for p in run]
        try:
            cmds = svg_pathops.union(outlines, ["nonzero"] * len(outlines))
        except pathops.PathOpsError:
            return run
        path = SVGPath.from_commands(cmds)
        if not path.d:
            return run
        glyphs[path.d] = (path.d, path.d, path.as_cmd_seq())
        return [dataclasses.replace(run[0], glyph=path.d)]

    def merge(layers):
        out, run = [], []
        for paint in layers:
            if run and mergeable(paint) and paint.paint == run[0].paint:
                run.append(paint)
                continue
            out += union(run) if run else []
            run = [paint] if mergeable(paint) else []
            if not run:
                out.append(paint)
        return tuple(out + (union(run) if run else []))

    def merge_group(paint):
        return dataclasses.replace(paint, layers=merge(paint.layers)) if isinstance(paint, PaintColrLayers) else paint

    for glyph in inputs:
        for paint in glyph.svg.layers:
            color_glyph._mutating_traverse(paint, count)
    for glyph in inputs:
        glyph.svg.layers = merge([color_glyph._mutating_traverse(p, merge_group) for p in glyph.svg.layers])


def largest_donors(glyphs):
    """nanoemoji reuses the first shape it meets, so a tiny circle may be blown up 30x along with its rounding to whole font units.
    Map each reuse key to its largest outline, which makes every reuse a reduction."""
    from picosvg import svg_pathops

    donors = {}
    for d, norm, cmds in glyphs.values():
        x0, y0, x1, y1 = svg_pathops.bounding_box(cmds)
        donors[norm] = max(donors.get(norm, (0, "")), ((x1 - x0) * (y1 - y0), d))
    return {norm: d for norm, (_, d) in donors.items()}


def install(glyphs, packed=False):
    """`glyphs` maps each SVG-space path to its precompiled (font-space path, reuse key, drawing commands)."""
    from nanoemoji import color_glyph, colors, glyph_reuse, util, write_font
    from picosvg.svg_transform import Affine2D
    from picosvg.svg_types import SVGPath

    outlines = {src: d for src, (d, _, _) in glyphs.items()}
    norms = {d: SVGPath(d=norm) for d, norm, _ in glyphs.values()}
    commands = {d: cmds for d, _, cmds in glyphs.values()}

    class Outline(SVGPath):
        def apply_transform(self, _):
            return SVGPath(d=outlines[self.d])

        def as_cmd_seq(self):
            return commands[self.d]

    def create_glyph(color_glyph, _paint, path):
        base = color_glyph.ufo_glyph
        if packed and not base.contours:
            # COLR ignores the outline of a base glyph, so it can carry one of the layers instead of staying empty
            write_font.draw_svg_path(Outline(d=path), base.getPen())
            return base
        glyph = write_font._init_glyph(color_glyph)
        write_font.draw_svg_path(Outline(d=path), glyph.getPen())
        color_glyph.ufo.lib["public.glyphOrder"].append(glyph.name)  # the glyphOrder property copies the whole list
        return glyph

    donors = largest_donors(glyphs) if packed else None
    migrate = write_font._migrate_paths_to_ufo_glyphs
    current = []

    def migrate_paths(color_glyph, cache):
        current[:] = [color_glyph]
        return migrate(color_glyph, cache)

    class Reuse(glyph_reuse.GlyphReuseCache):
        """Tries every known shape of a family instead of only the latest one, largest first."""

        def __init__(self, tolerance):
            super().__init__(tolerance)
            self.families = {}

        def try_reuse(self, path):
            family = self.families.setdefault(norms[path].d, [])
            donor = donors[norms[path].d]
            if not family and donor != path:
                self.add_glyph(create_glyph(current[0], None, donor).name, donor)
            for name, known in family[:MAX_DONORS]:
                affine = glyph_reuse.affine_between(SVGPath(d=known), SVGPath(d=path), self._reuse_tolerance)
                if affine and glyph_reuse.fixed_safe(*affine) and max(map(abs, affine[:4])) <= MAX_UPSCALE:
                    return glyph_reuse.ReuseResult(name, affine)
            return None

        def add_glyph(self, name, path):
            self.families.setdefault(norms[path].d, []).append((name, path))
            self._known_glyphs.add(name)

    make_ttfont = write_font._make_ttfont

    def checked_make_ttfont(config, ufo, color_glyphs):
        if len(ufo.glyphOrder) > 0xFFFF:
            raise ValueError(f"{config.output_file} needs {len(ufo.glyphOrder)} glyphs, but OpenType allows 65535")
        print(f"{config.output_file}: {len(ufo.glyphOrder)} of 65535 glyphs used", flush=True)
        return make_ttfont(config, ufo, color_glyphs)

    palettes = {}

    def index_from(self, palette):
        if self.is_current_color():
            return 0xFFFF
        if id(palette) not in palettes:
            index = {}
            for i, c in enumerate(palette):
                index.setdefault(c, i)
            palettes[id(palette)] = palette, index
        return palettes[id(palette)][1][self]

    affine_between = glyph_reuse.affine_between
    builder.LayerReuseCache = LayerReuse
    colors.Color.index_from = index_from
    color_glyph._painted_layers = lambda _hint, _cfg, svg, _width: svg.layers
    glyph_reuse.normalize = lambda shape, _tolerance: norms[shape.d]
    glyph_reuse.affine_between = lambda a, b, tol: Affine2D.identity() if a.d == b.d else affine_between(a, b, tol)
    write_font.SVGPath = Outline
    write_font._create_glyph = create_glyph
    write_font._migrate_paths_to_ufo_glyphs = migrate_paths
    if packed:
        write_font.GlyphReuseCache = Reuse
    write_font._make_ttfont = checked_make_ttfont
    util.load_fully = lambda font: font  # a save + reload that only the formats with an apply_ttfont step need
