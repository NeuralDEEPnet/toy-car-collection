#!/usr/bin/env python3
"""Does every normal car fit the common orange die-cast track? Run after scripts/build.py.

Measured on the finished car as it stands on its wheels:
  width      the widest point: mirrors, flares and wheel faces, against TRACK_W
  length     against TRACK_L, unless the car is marked as a long one
  loop       the tightest loop (radius to the running surface) in which nothing but the wheels touches the track
  crest      the sharpest hump the car clears without grounding between its wheels

    python3 scripts/track_fit.py            # prints the table, writes cars/<name>/car.json "track" and docs/track-fit.json
"""
import json, os, sys
import numpy as np
import trimesh
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'shared'))
from garage import TRACK_L, TRACK_W  # noqa: E402


def circle_under(V, xf, xr, up):
    """Radius of the circle through both wheel contacts that just touches the lowest skin: outside the wheels for a
    loop (up), between them for a crest."""
    mid, half = (xf + xr) / 2, (xf - xr) / 2
    u, z = np.abs(V[:, 0] - mid), V[:, 2]
    m = u > half + 0.5 if up else u < half - 0.5
    u, z = u[m], np.maximum(z[m], 0.05)
    d = np.abs(u * u - half * half)
    h = float(np.max((d + (z * z if up else -z * z)) / (2 * z))) if len(u) else 0.0
    return float(np.hypot(max(h, 0.0), half))


def main():
    build = json.load(open(os.path.join(ROOT, 'build', 'build.json')))
    out, bad = {}, []
    for n, r in build.items():
        path = os.path.join(ROOT, 'cars', n, 'car.json')
        car = json.load(open(path))
        if r['track_car']:
            V = trimesh.load(os.path.join(ROOT, 'build', 'stl', f'{n}_body.stl')).vertices + [0, 0, r['zb']]
            xs = [a['x'] for a in r['axles']]
            t = dict(width_mm=round(max(float(np.ptp(V[:, 1])), max(a['len'] for a in r['axles'])), 1), length_mm=round(float(np.ptp(V[:, 0])), 1),
                     height_mm=round(float(V[:, 2].max()), 1), min_loop_radius_mm=int(np.ceil(circle_under(V, max(xs), min(xs), True))),
                     min_crest_radius_mm=int(np.ceil(circle_under(V, max(xs), min(xs), False))), long=bool(r['long']))
            if t['width_mm'] > TRACK_W + 0.05 or (t['length_mm'] > TRACK_L + 0.05 and not t['long']):
                bad.append(n)
            car['track'] = dict(fits='straights and wide curves' if t['long'] else 'track, launcher and booster width', **t, tested_on_track=False)
            out[n] = t
            print(f"{n:10} width {t['width_mm']:5.1f}  length {t['length_mm']:5.1f}  height {t['height_mm']:4.1f}  loop radius >= {t['min_loop_radius_mm']:4d}  crest >= {t['min_crest_radius_mm']:3d}")
        else:
            car.pop('track', None)
        json.dump(car, open(path, 'w'), indent=2, ensure_ascii=False)
        open(path, 'a').write('\n')
    json.dump(dict(limits=dict(width_mm=TRACK_W, length_mm=TRACK_L), cars=out), open(os.path.join(ROOT, 'docs', 'track-fit.json'), 'w'), indent=1)
    if bad:
        sys.exit(f'too big for the track: {", ".join(bad)}')
    print(f'all {len(out)} normal cars are within {TRACK_W} mm wide')


if __name__ == '__main__':
    main()
