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


def report(ev):
    """The short Markdown report for one part, from its evidence pack."""
    g, t = ev['gates'], ev['totals']
    word = lambda k: {'ok': 'PASS', 'review': 'REVIEW', 'fail': 'FAIL'}[g[k]['status']]
    size = ' × '.join('%.1f' % x for x in t['bbox_mm'])
    wt, w, o = g['watertight'], g['wall'], g['overhang']
    closed = 'closed, one shell' if wt['status'] == 'ok' else f"{wt['open_edges']} open edges, {wt['nonmanifold_edges']} non-manifold edges, {wt['shells']} shells"
    air = '' if not o.get('layers_starting_in_air') else f", {o['layers_starting_in_air']} layers start in mid-air"
    return (f"**Print check: {ev['verdict'].upper()}** · {ev['spec']}\n\n"
            '| Gate | Result | Detail |\n|---|---|---|\n'
            f"| Watertight | {word('watertight')} | {closed} |\n"
            f"| Wall thickness | {word('wall')} | min {w['min_mm']} mm, p5 {w['p5_mm']} mm; {w['area_below_0_8mm_pct']}% of area under 0.8 mm, {w['area_below_1_2mm_pct']}% under 1.2 mm |\n"
            f"| Overhang | {word('overhang')} | {o['area_pct']}% of area past {o['limit_deg']}°{air} |\n"
            f"| Build envelope | {word('bed')} | {size} mm in a {' × '.join(str(x) for x in g['bed']['envelope_mm'])} mm volume |\n\n"
            f"Size {size} mm · volume {t['volume_mm3'] / 1000:.2f} cm³ · ≈{t['mass_g']} g of {t['mass_material']} (solid)\n")


for cj_path in sorted(glob.glob(os.path.join(ROOT, 'cars', '*', 'car.json'))):
    d = os.path.dirname(cj_path)
    cj = json.load(open(cj_path))
    k = cj['slug']
    parts = cj['parts'] + cj.get('see_through', {}).get('parts', [])
    if k not in build or not all(os.path.exists(os.path.join(EV, os.path.basename(p['file'])[:-4].replace('-', '_') + '.json')) for p in parts):
        continue                      # only cars with a fresh evidence pack for every part
    os.makedirs(os.path.join(d, 'print-check'), exist_ok=True)
    packs, rows, verdicts = {}, [], []
    for p in parts:
        dash = os.path.basename(p['file'])[:-4]
        under = dash.replace('-', '_')
        ev = json.load(open(os.path.join(EV, under + '.json')))
        ev['files'][0]['name'] = dash + '.stl'
        for q in ev.get('parts', []):
            q['name'] = dash + '.stl'
        packs[dash] = ev
        g = ev['gates']
        if os.path.exists(os.path.join(EV, under + '.md')):
            shutil.copy(os.path.join(EV, under + '.md'), os.path.join(d, 'print-check', dash + '.md'))
        else:                             # no report came with the pack: write one, so no older report is left beside new numbers
            with open(os.path.join(d, 'print-check', dash + '.md'), 'w') as fh:
                fh.write(report(ev))
        if p in cj['parts']:          # the car's verdict is about its standard parts; a see-through body keeps its own
            verdicts.append(ev['verdict'])
        else:
            cj['see_through']['print_check'] = dict(verdict=ev['verdict'], date=datetime.date.today().isoformat(),
                                                    note='The cabin ceiling and window tops are bridges, anchored at both ends and about 10 mm or less. The check counts them as overhang, so this reads review until a test print shows they are clean.' if ev['verdict'] == 'review' else '')
        rows.append(f"| {p['name']} | {p['quantity']} | {' × '.join('%.1f' % x for x in ev['totals']['bbox_mm'])} | {g['wall']['min_mm']:.2f} mm | {g['overhang']['area_pct']:.2f}% | {ev['verdict']} |")
        m = trimesh.load(os.path.join(d, p['file']))
        m.merge_vertices()
        m.export(os.path.join(d, p['file'])[:-4] + '.3mf')
    keep = {dash + '.md' for dash in packs} | {'evidence.json'}
    for f in os.listdir(os.path.join(d, 'print-check')):        # a part the car no longer has leaves no report behind
        if f.endswith('.md') and f not in keep:
            os.remove(os.path.join(d, 'print-check', f))
    b = build[k]
    json.dump(dict(spec='3DJ Design Evidence Pack v1',
                   note='One evidence pack per part, inspected in print orientation. Assembly clearance was measured on the CAD assembly by scripts/build.py. '
                        'The snap figures are beam-theory calculations from shared/garage.py, not measurements.',
                   assembly=dict(min_gap_wheelset_to_body_mm=min(b['min_gap_mm']), interference_mm3=b['clash_mm3'], snap=b['snap']),
                   **({'see_through': b['see_through']} if 'see_through' in b else {}), parts=packs),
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
