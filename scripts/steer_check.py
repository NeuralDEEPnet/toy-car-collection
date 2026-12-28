#!/usr/bin/env python3
"""Do the steering trucks steer? For every car built with STEER it moves the finished wheelsets through the finished body.

  sweep   the wheelset at nine positions from full lock to full lock must not touch the body anywhere
  range   how far the axle can turn, in whole degrees, while the body leans by 0 to 10 degrees and rests on its seat

It is geometry, not a test print: friction, flex and layer lines are not in it.

    python3 scripts/steer_check.py [car ...]        # writes docs/steer-check.json
"""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, 'shared'), os.path.join(ROOT, 'scripts')]
from build import CARS, load  # noqa: E402
from garage import STEER, steer_pose  # noqa: E402


def turn_range(mesh, body, sign, lean):
    """Lowest and highest axle angle that fits with the axle up against its seat. The front axle's sign is 1."""
    ok, sink = [], STEER['seat'] * np.radians(lean)
    for turn in range(-6, 17):
        for dz in np.arange(-sink - 0.15, -sink + 0.56, 0.1):
            placed = [mesh.rotate([lean, 0, 0]).rotate([0, 0, sign * turn]).translate([0, dy, dz]) for dy in (0, 0.2, -0.2)]
            if any((p ^ body).volume() < 0.02 for p in placed):
                ok.append(turn)
                break
    return [ok[0], ok[-1]] if ok else None


out, bad = {}, []
for name in sys.argv[1:] or CARS:
    c = load(name).build()
    if not c.steer:
        continue
    out[name] = []
    for ws in c.sets:
        sign, body = 1 if ws['x'] > 0 else -1, c.body.translate([-ws['x'], 0, -ws['R']])
        mesh = ws['mesh'].rotate([90, 0, 0])
        touch = max((steer_pose(mesh, t, sign) ^ body).volume() for t in np.linspace(-1, 1, 9))
        r = {str(a): turn_range(mesh, body, sign, a) for a in ((0, 5, 9) if ws is c.sets[0] else (9,))}
        out[name].append(dict(axle_x=round(ws['x'], 1), sweep_overlap_mm3=round(touch, 3), turn_deg_at_lean=r))
        if touch > 0.01 or not r['9'] or r['9'][0] < 4:
            bad.append(name)
    print(name, out[name], flush=True)
json.dump(dict(design=STEER, cars=out), open(os.path.join(ROOT, 'docs', 'steer-check.json'), 'w'), indent=1)
if bad:
    sys.exit('does not steer cleanly: ' + ', '.join(sorted(set(bad))))
