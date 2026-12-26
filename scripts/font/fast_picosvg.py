"""Speedups for the pinned picosvg. They change its output in one case only: a boolean operation that Skia fails on is tried again.

picosvg keeps every path as a string and re-parses / re-prints it on each step, which is ~90% of its run time. Here a path holds its
parsed commands and prints them only when `d` is read, derived results are memoised, and rewrites that cannot change anything are
skipped. Call `clear()` between glyphs to bound memory.
"""
import re
from functools import lru_cache

import pathops
from picosvg import svg, svg_meta, svg_path_iter, svg_pathops, svg_types
from picosvg.geometric_types import Point
from picosvg.svg_types import SVGPath, SVGShape

_ARGS = svg_meta._CMD_ARGS
_COORDS = svg_meta._CMD_COORDS
_ABSOLUTE = frozenset("MLCQZ")
_SPLIT = re.compile(r"([MZLHVCSQTAmzlhvcsqta])").split
_INTEGRAL = re.compile(r"\.0(?![0-9])").sub
_EPS = 1e-9  # picosvg's DEFAULT_ALMOST_EQUAL_TOLERANCE
_slow_parse = svg_path_iter.parse_svg_path
_parsed = {}


def _parse(d):
    out = _parsed.get(d)
    if out is None:
        out = _parsed[d] = _parse_uncached(d)
    return out


def _parse_uncached(d):
    parts = _SPLIT(d)
    out = []
    try:
        for i in range(1, len(parts), 2):
            cmd = parts[i]
            args = tuple(map(float, parts[i + 1].replace(",", " ").split()))
            if cmd in "Aa":
                if len(args) != 7 or args[3] not in (0, 1) or args[4] not in (0, 1):
                    return tuple(_slow_parse(d, exploded=True))
                args = (*args[:3], int(args[3]), int(args[4]), *args[5:])
            elif len(args) != _ARGS[cmd]:
                return tuple(_slow_parse(d, exploded=True))
            out.append((cmd, args))
    except ValueError:  # compact number syntax such as "1-2" or ".5.5"
        return tuple(_slow_parse(d, exploded=True))
    return tuple(out)


def parse_svg_path(d, exploded=False):
    return iter(_parse(d)) if exploded else _slow_parse(d)


def _as_parsed(cmds):
    """What parsing the printed form would give: plain floats (no ints, no negative zero), and integer arc flags."""
    out = []
    for cmd, args in cmds:
        if cmd in "Aa":
            rx, ry, rot, large, sweep, x, y = args
            out.append((cmd, (rx + 0.0, ry + 0.0, rot + 0.0, int(large), int(sweep), x + 0.0, y + 0.0)))
        else:
            n = _ARGS[cmd]
            if len(args) != n:
                raise ValueError(f"{cmd} takes {n} args, got {len(args)}")
            out.append((cmd, tuple([a + 0.0 for a in args])))
    return tuple(out)


def _print(cmds):
    out = []
    for cmd, args in cmds:
        n = len(args)
        if n == 2 and cmd not in "HhVv":
            out.append("%s%r,%r" % (cmd, *args))
        elif n == 6:
            out.append("%s%r,%r %r,%r %r,%r" % (cmd, *args))
        elif n == 4:
            out.append("%s%r,%r %r,%r" % (cmd, *args))
        elif n == 7:
            out.append("%s%r %r %r %d %d %r,%r" % (cmd, *args))
        else:
            out.append(cmd + " ".join(map(repr, args)))
    return _INTEGRAL("", " ".join(out))


def _get_d(self):
    state = self.__dict__
    d = state.get("_d")
    if d is None:
        cmds = state.get("_cmds")
        if cmds is None:
            return ""
        d = state["_d"] = _print(cmds)
        _parsed.setdefault(d, cmds)
    return d


def _set_d(self, d):
    state = self.__dict__
    state["_d"] = d
    state["_cmds"] = state["_seq"] = None


def _cmds(self):
    out = self.__dict__.get("_cmds")
    if out is None:
        out = self.__dict__["_cmds"] = _parse(self.d)
    return out


def _set_cmds(self, cmds):
    state = self.__dict__
    state["_cmds"] = cmds
    state["_d"] = state["_seq"] = None
    return self


def _next_pos(pos, cmd, args):
    xs, ys = _COORDS[cmd]
    x, y = pos
    if cmd.isupper():
        if xs:
            x = 0
        if ys:
            y = 0
    if xs:
        x += args[xs[-1]]
    if ys:
        y += args[ys[-1]]
    return Point(x, y)


def _walk(self, callback):
    pos = start = Point()
    out = []
    prev = (None, None, None)
    for idx, (cmd, args) in enumerate(_cmds(self)):
        if idx == 0 and cmd == "m":
            cmd = "M"
        for new_cmd, new_args in callback(start, pos, cmd, args, *prev):
            nxt = start if new_cmd in "Zz" else _next_pos(pos, new_cmd, new_args)
            prev, pos = (pos, new_cmd, new_args), nxt
            if new_cmd in "Mm":
                start = pos
            out.append((new_cmd, new_args))
    return _set_cmds(self, _as_parsed(out))


def _snap(cmds):
    """`_rewrite_path` for paths that are already absolute: only its snapping of near-closed end points is left to do."""
    out = None
    sx = sy = px = py = 0
    for i, (cmd, args) in enumerate(cmds):
        if cmd == "Z":
            px, py = sx, sy
            continue
        x, y = args[-2:]
        if (x != sx or y != sy) and abs(x - sx) <= _EPS and abs(y - sy) <= _EPS:
            x, y = sx, sy
            out = out or list(cmds)
            out[i] = (cmd, (*args[:-2], x + 0.0, y + 0.0))
        px, py = x, y
        if cmd == "M":
            sx, sy = px, py
    return tuple(out) if out else cmds


def _only(cmds, allowed):
    return all(cmd in allowed for cmd, _ in cmds)


def _skippable(method, needs_work, shortcut=None):
    def patched(self, inplace=False):
        cmds = _cmds(self)
        if (cmds and cmds[0][0] == "m") or needs_work(cmds):
            return method(self, inplace)
        target = self if inplace else _shallow(self, None)
        return _set_cmds(target, shortcut(cmds) if shortcut else cmds)

    return patched


def _relative(self, inplace=False):
    out = self._rewrite_path(svg_types._absolute_to_relative, inplace)
    cmds = _cmds(out)
    return _set_cmds(out, (("M", cmds[0][1]), *cmds[1:])) if cmds[0][0] == "m" else out


def _update_path(self, svg_cmds, inplace=False):
    cmds = _as_parsed(svg_cmds)  # before touching the target: svg_cmds may be a generator over it
    return _set_cmds(self if inplace else _shallow(self, None), cmds)


def _subpaths(self):
    groups = [[]]
    for cmd, args in _cmds(self.absolute_moveto()):
        if cmd in "Mm":
            groups.append([])
        groups[-1].append((cmd, args))
        if cmd in "Zz":
            groups.append([])
    return tuple(_print(g) for g in groups if g)


def _round_floats(self, ndigits, inplace=False):
    target = SVGShape.round_floats(self, ndigits, inplace)
    return _set_cmds(target, _as_parsed([(cmd, [round(n, ndigits) for n in args]) for cmd, args in _cmds(self)]))


def _round_multiple(self, multiple_of, inplace=False):
    target = SVGShape.round_multiple(self, multiple_of, inplace)
    return _set_cmds(target, _as_parsed([(cmd, [svg_types._round_multiple(n, multiple_of) for n in args]) for cmd, args in _cmds(self)]))


def _shallow(self, _memo):
    # every field is an immutable scalar, so a deep copy is a shallow one
    new = object.__new__(type(self))
    new.__dict__.update(self.__dict__)
    return new


_slow_cmd_seq = SVGPath.as_cmd_seq


def _as_cmd_seq(self):
    out = self.__dict__.get("_seq")
    if out is None:
        out = _cmds(_slow_cmd_seq(self))
        self.__dict__["_seq"] = out
    return out


_slow_bounds = svg_pathops.bounding_box
_slow_area = svg_pathops.path_area
_bounds = lru_cache(maxsize=None)(_slow_bounds)
_area = lru_cache(maxsize=None)(_slow_area)


def _bounding_box(cmds):
    return _bounds(cmds) if type(cmds) is tuple else _slow_bounds(cmds)


def _path_area(cmds, fill_rule):
    return _area(cmds, fill_rule) if type(cmds) is tuple else _slow_area(cmds, fill_rule)


_slow_pathop = svg_pathops._do_pathop


def _pathop(op, seqs, fill_rules):
    # Skia gives up on some near-tangent crossings, and moving one path by a few thousandths of a pixel gets it past them
    for nudge in (0, 0.003, -0.004, 0.007, -0.011):
        moved = [[(cmd, tuple(a + nudge for a in args)) for cmd, args in seqs[0]], *seqs[1:]] if nudge else seqs
        try:
            return _slow_pathop(op, moved, fill_rules)
        except pathops.PathOpsError:
            pass
    return _slow_pathop(op, seqs, fill_rules)


@lru_cache(maxsize=None)
def _supported(tag, name):
    tag = svg_meta.strip_ns(tag)
    return tag not in svg._VALID_FIELDS or svg._field_name(name) in svg._VALID_FIELDS[tag]


def _inherit_attrib(attrib, child, skip_unhandled=False, skips=frozenset()):
    rest = dict(attrib)
    for name in sorted(rest):
        if name in skips or not _supported(child.tag, name):
            del rest[name]
        elif name in svg._INHERIT_ATTRIB_HANDLERS:
            svg._INHERIT_ATTRIB_HANDLERS[name](rest, child, name)
            del rest[name]
    if rest and not skip_unhandled:
        raise ValueError(f"Unable to process attrib {rest}")


_slow_pass_on = svg._attrib_to_pass_on
_INHERITED = frozenset(svg._INHERITABLE_ATTRIB)


class _Holder:
    def __init__(self, attrib):
        self.attrib = attrib


@lru_cache(maxsize=None)
def _pass_on(current, own, skips):
    return _slow_pass_on(dict(current), _Holder(dict(own)), skips)


def _attrib_to_pass_on(current_attrib, el, skips=svg._ATTRIB_W_CUSTOM_INHERITANCE):
    own = tuple([kv for kv in el.attrib.items() if kv[0] in _INHERITED])
    return dict(_pass_on(tuple(current_attrib.items()), own, skips))


def clear():
    _parsed.clear()
    _bounds.cache_clear()
    _area.cache_clear()
    _pass_on.cache_clear()


def install():
    svg_pathops._do_pathop = _pathop
    svg_types.parse_svg_path = parse_svg_path
    svg_types._next_pos = _next_pos
    svg_pathops.bounding_box = _bounding_box
    svg_pathops.path_area = _path_area
    svg._inherit_attrib = _inherit_attrib
    svg._attrib_to_pass_on = _attrib_to_pass_on
    svg.strip_ns = lru_cache(maxsize=None)(svg_meta.strip_ns)
    SVGShape.__deepcopy__ = _shallow
    SVGPath.d = property(_get_d, _set_d)
    SVGPath.__iter__ = lambda self: iter(_cmds(self))
    SVGPath.walk = _walk
    SVGPath.update_path = _update_path
    SVGPath.subpaths = _subpaths
    SVGPath.round_floats = _round_floats
    SVGPath.round_multiple = _round_multiple
    SVGPath.as_cmd_seq = _as_cmd_seq
    SVGPath.relative = _relative
    SVGPath.explicit_lines = _skippable(SVGPath.explicit_lines, lambda c: any(cmd in "HhVv" for cmd, _ in c))
    SVGPath.expand_shorthand = _skippable(SVGPath.expand_shorthand, lambda c: any(cmd in "SsTt" for cmd, _ in c))
    SVGPath.arcs_to_cubics = _skippable(SVGPath.arcs_to_cubics, lambda c: any(cmd in "Aa" for cmd, _ in c))
    SVGPath.absolute = _skippable(SVGPath.absolute, lambda c: not _only(c, _ABSOLUTE), _snap)
    SVGPath.absolute_moveto = _skippable(SVGPath.absolute_moveto, lambda c: not _only(c, _ABSOLUTE), _snap)
