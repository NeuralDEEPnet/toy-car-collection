#!/usr/bin/env python3
"""Test coupons for the wheel and axle system. Print them before a batch of cars.

    python3 shared/test-prints/coupon.py     # writes bearing-coupon.stl and snap-coupon.stl beside this file

bearing-coupon.stl: one block with three open bearings at 0.25, 0.35 and 0.45 mm radial gap. Print it flat, turn it
over, lay the axle of any wheelset in each bearing and flick the wheel.

snap-coupon.stl: one block with three complete snap-in bearings, exactly as a car body carries them, whose clips are
0.3, 0.4 and 0.5 mm narrower than the axle on each side. Print it flat, turn it over and push a wheelset into each
one: it should click in under a firm push of the thumbs, spin freely once seated, and stay in when you pull on one
wheel. The block copies the hardest cases in the collection: it is as wide as the shortest bearing, so every wheelset
fits it and its clips are the shortest and weakest; its bearings sit as close to the bed as under the lowest car; and
it is as low as the lowest bonnet, so the roof over each clip is a flat bridge.

One, two or three notches on a block mark the stations in that order. Log the results in shared/README.md.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from garage import (AXLE_R, BEARING_GAP, POCKET_ROOF, RELIEF, RING_SIDE, SCALE, bearing, bore, box, clip_estimate, clip_outline,  # noqa: E402
                    ext_y, save, shift, wheel_radius, wheelset)

GAPS = (0.25, 0.35, 0.45)
SNAPS = (0.3, 0.4, 0.5)
R, W = wheel_radius(13), 48 * SCALE     # the widest wheels leave the shortest stretch of plain axle
ye = wheelset(R, W, 'spoke')[1]['ye']
RIM = 2.6                               # the axle is this far above the underside of the lowest car
half = AXLE_R + BEARING_GAP + RING_SIDE + RELIEF      # half the width of one bearing with its clip and the air round it


def notches(block, x, n, y, top):
    for k in range(n):
        block -= box(x - 3 + 2.4 * k, x - 3 + 2.4 * k + 1.2, y - 1.6, y + 1, top - 1.0, top + 1)
    return block


za, pitch, top = 5.0, 15.0, 11.0
block = box(-pitch - 8, pitch + 8, -ye, ye, 0, top)
for i, gap in enumerate(GAPS):
    x = pitch * (i - 1)
    block -= ext_y(shift(bore(gap=gap), x, za), -20, 20)
    block = notches(block, x, i + 1, -ye, top)
save(block, os.path.join(HERE, 'bearing-coupon.stl'))
print('bearing coupon: pieces', len(block.decompose()), 'size', [round(v, 1) for v in block.bounding_box()])

pitch = 2 * half + 2.0
top = RIM + clip_outline()[1] + RELIEF + POCKET_ROOF + 0.35      # just enough block for the air over a clip and its roof
block = box(-pitch - half - 2, pitch + half + 2, -ye, ye, 0, top)
for i, snap in enumerate(SNAPS):
    x = pitch * (i - 1)
    cut, clip, _ = bearing(block, x, RIM, 0, ye, snap)
    block -= cut
    block = notches(block, x, i + 1, -ye, top)
    est = clip_estimate(clip, snap=snap)
    print(f'snap {snap}: clip {clip:.1f} mm, calculated pull-out in PLA {est["pull_out_n"]} N, strain {est["peak_strain_pct"]}%')
save(block, os.path.join(HERE, 'snap-coupon.stl'))
print('snap coupon: pieces', len(block.decompose()), 'size', [round(v, 1) for v in block.bounding_box()])
