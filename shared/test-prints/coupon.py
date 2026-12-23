#!/usr/bin/env python3
"""Test coupons for the wheel and axle system. Print them before a batch of cars.

    python3 shared/test-prints/coupon.py     # writes bearing-coupon.stl and snap-coupon.stl beside this file

bearing-coupon.stl: one block with three open bearings at 0.25, 0.35 and 0.45 mm radial gap. Print it flat, turn it
over, lay the axle of any wheelset in each bearing and flick the wheel.

snap-coupon.stl: one block with three complete snap-in bearings, exactly as a car body carries them, whose clips are
0.35, 0.5 and 0.65 mm narrower than the axle on each side. Print it flat, turn it over and push a wheelset into each
one: it should click in under a firm push of the thumbs, spin freely once seated, and stay in when you pull on one
wheel. The block is as wide as the shortest bearing in the collection, so every wheelset fits it.

One, two or three notches on a block mark the stations in that order. Log the results in shared/README.md.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from garage import AXLE_R, bearing, bore, box, clip_estimate, ext_y, save, shift, wheelset  # noqa: E402

GAPS = (0.25, 0.35, 0.45)
SNAPS = (0.35, 0.5, 0.65)


def notches(block, x, n, y, top):
    for k in range(n):
        block -= box(x - 6 + 2.4 * k, x - 6 + 2.4 * k + 1.2, y - 1.6, y + 1, top - 1.4, top + 1)
    return block


block = box(-30, 30, -7, 7, 0, 15)
for i, gap in enumerate(GAPS):
    x = -20 + 20 * i
    block -= ext_y(shift(bore(gap=gap), x, 8), -20, 20)
    block = notches(block, x, i + 1, -7, 15)
save(block, os.path.join(HERE, 'bearing-coupon.stl'))
print('bearing coupon: pieces', len(block.decompose()), 'size', [round(v, 1) for v in block.bounding_box()])

R, W = 13, 48                           # the widest wheels leave the shortest stretch of plain axle
ye = wheelset(R, W, 'spoke')[1]['ye']
rim = 4.6                               # the axle sits this far above the underside, as in the cars
block = box(-37, 37, -ye, ye, 0, 20)
for i, snap in enumerate(SNAPS):
    x = -24 + 24 * i
    cut, clip, top = bearing(block, x, rim, 0, ye, snap)
    block -= cut
    block = notches(block, x, i + 1, -ye, 20)
    est = clip_estimate(clip, snap=snap)
    print(f'snap {snap}: clip {clip:.1f} mm, calculated pull-out in PLA {est["pull_out_n"]} N, strain {est["peak_strain_pct"]}%')
save(block, os.path.join(HERE, 'snap-coupon.stl'))
print('snap coupon: pieces', len(block.decompose()), 'size', [round(v, 1) for v in block.bounding_box()])
