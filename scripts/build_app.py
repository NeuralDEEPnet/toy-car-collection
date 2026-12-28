#!/usr/bin/env python3
"""Generate the showcase data from the cars: app/data.js and app/models/<car>.json.

Run scripts/build.py and scripts/two_colour.py first. Reads each cars/<name>/car.json and print-check/evidence.json,
and packs the meshes from build/ as base64 binary STL so the page can be hosted anywhere
that serves only web file types.
"""
import base64, glob, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'shared'))
from garage import WHEEL_STYLES  # noqa: E402
B = os.path.join(ROOT, 'build')
build = json.load(open(os.path.join(B, 'build.json')))
swap = json.load(open(os.path.join(B, 'swap.json')))      # from scripts/two_colour.py
cars = []
os.makedirs(os.path.join(ROOT, 'app', 'models'), exist_ok=True)
for cj_path in sorted(glob.glob(os.path.join(ROOT, 'cars', '*', 'car.json'))):
    cj = json.load(open(cj_path))
    k = cj['slug']
    if k not in build:
        continue
    v = build[k]
    ev = json.load(open(os.path.join(os.path.dirname(cj_path), cj['print_check']['evidence'])))['parts']
    parts = []
    for p in cj['parts']:
        dash = os.path.basename(p['file'])
        f = dash.replace('-', '_')
        e = ev[dash[:-4]]
        g = e['gates']
        parts.append(dict(file=f, qty=p['quantity'], bytes=os.path.getsize(os.path.join(B, 'stl', f)), verdict=e['verdict'],
                          dims=e['totals']['bbox_mm'], vol=round(e['totals']['volume_mm3'] / 1000, 1), wall=g['wall']['min_mm'],
                          overhang=g['overhang']['area_pct'], watertight=g['watertight']['status'] == 'ok', sha=e['files'][0]['sha256'][:12]))
    cars.append(dict(id=k, name=cj['name'], style=cj['style'].capitalize(), kind=cj.get('kind', 'Car'), mount=v.get('mount'), track=cj.get('track'), steer=dict(lean=v['steer']['roll'], turn=v['steer']['yaw']) if v.get('steer') else None, plate=dict(file=f'{k}_printplate.stl', bytes=os.path.getsize(os.path.join(B, 'stl', f'{k}_printplate.stl')), layout=v['layout']), blurb=cj['summary'],
                     colors={c['part']: c['hex'] for c in cj['colours']}, L=v['bbox'][0], W=v['bbox'][1], H=v['bbox'][2], zb=v['zb'],
                     axles=v['axles'], gap=min(v['min_gap_mm']), clash=v['clash_mm3'], parts=parts, sliced=cj['print_settings'].get('sliced'),
                     view=[s for s in ('paint', 'top', 'glass', 'accent', 'lamp', 'trim') if os.path.exists(os.path.join(B, 'view', f'{k}_{s}.stl'))],
                     swap=swap[k], wheel_style=v.get('wheel_style'), wheel_files=v.get('wheel_files', {})))
    if 'see_through' in cj:
        st, o = cj['see_through'], v['see_through']
        extra = []
        for p in st['parts']:
            dash = os.path.basename(p['file'])
            g = ev[dash[:-4]]['gates']
            extra.append(dict(file=dash.replace('-', '_'), name=p['name'], qty=p['quantity'], bytes=os.path.getsize(os.path.join(B, 'stl', dash.replace('-', '_'))),
                              verdict=ev[dash[:-4]]['verdict'], dims=ev[dash[:-4]]['totals']['bbox_mm'], wall=g['wall']['min_mm'], overhang=g['overhang']['area_pct']))
        cars[-1]['open'] = dict(parts=extra, mount=o['mount'], blurb=st['summary'], sliced=st.get('sliced'),
                                view=[s for s in ('paint', 'top', 'glass', 'accent', 'lamp', 'trim', 'inside') if os.path.exists(os.path.join(B, 'view', f'{k}_open_{s}.stl'))])
    pack = {}
    for sub in ('stl', 'view'):
        for f in sorted(glob.glob(os.path.join(B, sub, f'{k}_*.stl'))):
            if f.endswith('_printplate.stl'):
                continue                      # the page assembles the plate from the parts
            pack[f'{sub}/{os.path.basename(f)}'] = base64.b64encode(open(f, 'rb').read()).decode()
    with open(os.path.join(ROOT, 'app', 'models', f'{k}.json'), 'w') as fh:
        fh.write('{\n' + ',\n'.join(json.dumps(a) + ': ' + json.dumps(b) for a, b in pack.items()) + '\n}\n')
    # one small pack per wheel face, loaded only when someone picks it
    os.makedirs(os.path.join(ROOT, 'app', 'models', 'wheels'), exist_ok=True)
    for st, files in v.get('wheel_files', {}).items():
        if st == v.get('wheel_style'):
            continue
        wp = {f'wheels/{f}': base64.b64encode(open(os.path.join(B, 'wheels', f), 'rb').read()).decode() for f in sorted(set(files))}
        with open(os.path.join(ROOT, 'app', 'models', 'wheels', f'{k}-{st}.json'), 'w') as fh:
            fh.write('{\n' + ',\n'.join(json.dumps(x) + ': ' + json.dumps(y) for x, y in wp.items()) + '\n}\n')
ORDER = ['touge', 'boxer', 'wangan', 'origami', 'comet', 'pebble', 'mesa', 'dart', 'vektor', 'hexa', 'pod', 'kaido', 'apex', 'emberwing', 'ironhorn', 'bigblock', 'stomper', 'chomper', 'longhaul']
cars.sort(key=lambda c: ORDER.index(c['id']) if c['id'] in ORDER else 99)
# add-on catalogue: its own data and its own mesh pack, so it can be gated separately later
cat = json.load(open(os.path.join(ROOT, 'shared', 'addons', 'addons.json')))['addons']
pack = {}
for a in cat:
    for suffix in ('', '_view', '_lit'):          # as printed, as mounted, and the recesses filled with the second colour
        f = os.path.join(B, 'addons', f"addon_{a['id']}{suffix}.stl")
        if suffix == '_lit' and not os.path.exists(f):
            continue
        pack[os.path.basename(f)] = base64.b64encode(open(f, 'rb').read()).decode()
    a['bytes'] = os.path.getsize(os.path.join(B, 'addons', f"addon_{a['id']}.stl"))
with open(os.path.join(ROOT, 'app', 'models', 'addons.json'), 'w') as fh:
    fh.write('{\n' + ',\n'.join(json.dumps(x) + ': ' + json.dumps(y) for x, y in pack.items()) + '\n}\n')
with open(os.path.join(ROOT, 'app', 'data.js'), 'w') as fh:
    fh.write('// Generated by scripts/build_app.py from cars/*/car.json, shared/addons/addons.json and the print-check evidence.\nwindow.GARAGE = ' + json.dumps(cars, indent=1) + ';\nwindow.ADDONS = ' + json.dumps(cat, indent=1) + ';\nwindow.WHEELS = ' + json.dumps([dict(id=k, name=n) for k, n in WHEEL_STYLES.items()], indent=1) + ';\n')
print(len(cars), 'cars')
