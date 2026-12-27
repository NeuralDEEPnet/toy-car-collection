#!/usr/bin/env python3
"""Generate shared/mark.json: the outlines of the maker's mark that shared/garage.py sinks into every underside.

    pip install fonttools shapely
    python3 scripts/make_mark.py path/to/poppins-latin-700-normal.woff

Only the outlines are stored, so building the cars needs no font. The face is Poppins Bold (SIL Open Font License).
Strokes are widened a little and tiny islands are filled, because a 0.4 mm nozzle cannot print them on the bed.
"""
import json, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon, MultiPolygon
from shapely.geometry.polygon import orient
from shapely.affinity import translate, scale
from shapely.ops import unary_union

LINES = [('designed by', 16.0), ('neuralDEEP.net', 26.6)]      # text and printed width, mm
GAP = 1.7                  # mm between the lines
WIDEN = 0.04               # mm added to each side of a stroke
TRACK = 0.08               # extra space between letters, in ems, so the walls between them print
MIN_ISLAND = 0.45          # mm2: a smaller counter is filled in
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def text(font, s):
    gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font['head'].unitsPerEm
    x, out = 0, []
    for ch in s:
        g = cmap[ord(ch)]
        pen = DecomposingRecordingPen(gs)
        gs[g].draw(pen)
        rings, cur = [], []
        for op, a in pen.value:
            if op in ('moveTo', 'lineTo'):
                cur.append(a[0])
            elif op == 'qCurveTo':
                pts, p0 = list(a), cur[-1]
                for i, c in enumerate(pts[:-1]):
                    p1 = pts[-1] if i == len(pts) - 2 else ((c[0] + pts[i + 1][0]) / 2, (c[1] + pts[i + 1][1]) / 2)
                    cur += [tuple((1 - t) ** 2 * p0[k] + 2 * t * (1 - t) * c[k] + t * t * p1[k] for k in (0, 1)) for t in (1 / 3, 2 / 3, 1)]
                    p0 = p1
            elif op == 'curveTo':
                p0, (c1, c2, p1) = cur[-1], a
                cur += [tuple((1 - t) ** 3 * p0[k] + 3 * t * (1 - t) ** 2 * c1[k] + 3 * t * t * (1 - t) * c2[k] + t ** 3 * p1[k] for k in (0, 1)) for t in (.2, .4, .6, .8, 1)]
            if op in ('closePath', 'endPath'):
                rings.append(cur)
                cur = []
        shape = Polygon()
        for r in sorted((Polygon(r).buffer(0) for r in rings if len(r) > 2), key=lambda p: -p.area):
            shape = shape.symmetric_difference(r)
        out.append(translate(shape, x))
        x += gs[g].width + TRACK * upm
    return unary_union(out)


font = TTFont(sys.argv[1])
rows, y = [], 0.0
for s, w in LINES:
    t = text(font, s)
    x0, y0, x1, y1 = t.bounds
    k = w / (x1 - x0)
    cap = 0.7 * font['head'].unitsPerEm * k
    t = scale(translate(t, -(x0 + x1) / 2, 0), k, k, origin=(0, 0))
    y -= cap
    rows.append(translate(t, 0, y))
    y -= GAP
m = unary_union(rows).buffer(WIDEN, join_style=2)
m = m.simplify(0.015)
polys = [Polygon(p.exterior, [r for r in p.interiors if Polygon(r).area >= MIN_ISLAND]) for p in (m.geoms if isinstance(m, MultiPolygon) else [m])]
m = MultiPolygon([orient(p) for p in polys])          # outlines counter-clockwise, holes clockwise
x0, y0, x1, y1 = m.bounds
m = translate(m, -(x0 + x1) / 2, -(y0 + y1) / 2)
rings = [[[round(a, 3), round(b, 3)] for a, b in r.coords[:-1]] for p in m.geoms for r in [p.exterior, *p.interiors]]
json.dump(dict(text=' '.join(s for s, _ in LINES), size_mm=[round(x1 - x0, 2), round(y1 - y0, 2)], rings=rings),
          open(os.path.join(ROOT, 'shared', 'mark.json'), 'w'), separators=(',', ':'))
lost = m.difference(m.buffer(-0.2).buffer(0.21)).area / m.area
print(m.bounds, 'letters', len(m.geoms), 'rings', len(rings), f'area thinner than 0.4 mm: {lost:.1%}')
