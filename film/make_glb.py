"""Export the four retro cars as GLBs with named, coloured parts (Z-up, mm), straight from the CAD build."""
import sys, importlib.util, json
import numpy as np, trimesh
R = '/home/user/toy-car-collection'
sys.path.insert(0, R + '/shared')
from garage import *  # noqa

def mat(hexc, rough, metal):
    c = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)] + [1.0]
    return trimesh.visual.material.PBRMaterial(baseColorFactor=c, roughnessFactor=rough, metallicFactor=metal)

for n in sys.argv[1:]:
    spec = importlib.util.spec_from_file_location(n, f'{R}/cars/{n}/src/{n}.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    c = m.build(); cols = {x['part']: x['hex'] for x in json.load(open(f'{R}/cars/{n}/car.json'))['colours']}
    vb = c.body; paint = vb ^ c.base
    for a in c.adds: paint += vb ^ a
    top = vb - c.base
    for a in c.adds: top -= a
    trim = None
    if c.trim is not None:
        trim = vb ^ c.trim; paint -= c.trim; top -= c.trim
    sc = trimesh.Scene()
    def add(name, man, hexc, rough, metal):
        if man is None or man.is_empty(): return
        t = tm(man); t.merge_vertices()
        t = trimesh.graph.smooth_shade(t, angle=np.radians(32), facet_minarea=None)   # crisp edges, smooth curves
        t.visual = trimesh.visual.TextureVisuals(material=mat(hexc, rough, metal))
        sc.add_geometry(t, node_name=name, geom_name=name)
    add('Body paint', paint, cols['paint'], 0.32, 0.0)
    add('Roof', top, cols.get('top', cols['paint']), 0.32, 0.0)
    add('Glass', c.inl.get('glass'), cols['glass'], 0.08, 0.4)
    add('Accent', c.inl.get('accent'), cols['accent'], 0.3, 0.0)
    add('Trim', trim, cols['hub'], 0.45, 0.6)
    add('Baseplate', c.plate, cols.get('plate', '#2a2a2d'), 0.6, 0.0)
    for i, ws in enumerate(c.sets):
        t = tm(ws['mesh'].rotate([90, 0, 0]).translate([ws['x'], 0, ws['R']]))
        cen = t.triangles_center; r2 = (cen[:, 0] - ws['x']) ** 2 + (cen[:, 2] - ws['R']) ** 2
        hub = r2 < (0.78 * ws['R'] + 0.05) ** 2
        tag = 'front' if ws['x'] > 0 else 'rear'
        for nm, sel, hx, ro, me in ((f'Wheel {tag} tyre', ~hub, cols['tire'], 0.9, 0.0), (f'Wheel {tag} hub', hub, cols['hub'], 0.4, 0.6)):
            p = t.submesh([np.where(sel)[0]], append=True); p.merge_vertices()
            p = trimesh.graph.smooth_shade(p, angle=np.radians(32), facet_minarea=None)
            p.visual = trimesh.visual.TextureVisuals(material=mat(hx, ro, me))
            sc.add_geometry(p, node_name=nm, geom_name=nm)
    out = f'/home/user/ndn-studio/film/{n}.glb'; sc.export(out)
    print(n, cols['paint'], round(sum(len(g.faces) for g in sc.geometry.values()) / 1000, 1), 'k tris', __import__('os').path.getsize(out) // 1024, 'KB')
