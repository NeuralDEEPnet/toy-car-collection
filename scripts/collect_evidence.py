#!/usr/bin/env python3
"""File the print-check results and refresh 3MF exports.

    python3 scripts/collect_evidence.py EVIDENCE_DIR

EVIDENCE_DIR holds one 3DJ Design Evidence Pack v1 JSON (and optional .md report) per part,
named like the build output (comet_body.json), produced by the print-check tool on build/stl/*.stl.
Writes cars/<name>/print-check/, exports/*.3mf, the print-check table in each car README and
the verdict in car.json.  Needs trimesh, networkx and lxml for 3MF.
"""
import datetime, glob, json, os, re, shutil, sys
import trimesh
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = sys.argv[1]
build = json.load(open(os.path.join(ROOT, 'build', 'build.json')))
for cj_path in sorted(glob.glob(os.path.join(ROOT, 'cars', '*', 'car.json'))):
    d = os.path.dirname(cj_path)
    cj = json.load(open(cj_path))
    k = cj['slug']
    if k not in build or not all(os.path.exists(os.path.join(EV, os.path.basename(p['file'])[:-4].replace('-', '_') + '.json')) for p in cj['parts']):
        continue                      # only cars with a fresh evidence pack for every part
    os.makedirs(os.path.join(d, 'print-check'), exist_ok=True)
    packs, rows, verdicts = {}, [], []
    for p in cj['parts']:
        dash = os.path.basename(p['file'])[:-4]
        under = dash.replace('-', '_')
        ev = json.load(open(os.path.join(EV, under + '.json')))
        ev['files'][0]['name'] = dash + '.stl'
        for q in ev.get('parts', []):
            q['name'] = dash + '.stl'
        packs[dash] = ev
        if os.path.exists(os.path.join(EV, under + '.md')):
            shutil.copy(os.path.join(EV, under + '.md'), os.path.join(d, 'print-check', dash + '.md'))
        g = ev['gates']
        verdicts.append(ev['verdict'])
        rows.append(f"| {p['name']} | {p['quantity']} | {' × '.join('%.1f' % x for x in ev['totals']['bbox_mm'])} | {g['wall']['min_mm']:.2f} mm | {g['overhang']['area_pct']:.2f}% | {ev['verdict']} |")
        m = trimesh.load(os.path.join(d, p['file']))
        m.merge_vertices()
        m.export(os.path.join(d, p['file'])[:-4] + '.3mf')
    b = build[k]
    json.dump(dict(spec='3DJ Design Evidence Pack v1',
                   note='One evidence pack per part, inspected in print orientation. Assembly clearance was measured on the CAD assembly by scripts/build.py.',
                   assembly=dict(min_gap_wheelset_to_body_mm=min(b['min_gap_mm']), interference_mm3=b['clash_mm3']), parts=packs),
              open(os.path.join(d, 'print-check', 'evidence.json'), 'w'), indent=1)
    verdict = 'fail' if 'fail' in verdicts else 'review' if 'review' in verdicts else 'pass'
    cj['print_check'].update(verdict=verdict, date=datetime.date.today().isoformat())
    cj['dimensions_mm'] = dict(length=b['bbox'][0], width=b['bbox'][1], height=b['bbox'][2])
    with open(cj_path, 'w') as fh:
        json.dump(cj, fh, indent=2)
        fh.write('\n')
    readme = os.path.join(d, 'README.md')
    if os.path.exists(readme):
        s = open(readme).read()
        s = re.sub(r'(\| Part \| Qty \|[^\n]*\n\|[- |]*\n)(?:\|[^\n]*\n)+', lambda m: m.group(1) + '\n'.join(rows) + '\n', s)
        open(readme, 'w').write(s)
    print(k, verdict)
