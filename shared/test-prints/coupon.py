#!/usr/bin/env python3
"""Clearance coupon: one block with three bearing channels at 0.25, 0.35 and 0.45 mm radial gap.

    python3 shared/test-prints/coupon.py     # writes shared/test-prints/bearing-coupon.stl

Print it flat with any car's wheelset, turn it over, lay the axle in each channel and flick the wheel.
One, two or three notches on the block mark the gap. Log the result in shared/README.md.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from garage import AXLE_R, arch, box, ext_y, save, shift  # noqa: E402

GAPS = (0.25, 0.35, 0.45)
block = box(-30, 30, -7, 7, 0, 15)
for i, gap in enumerate(GAPS):
    x = -20 + 20 * i
    block -= ext_y(shift(arch(AXLE_R + gap), x, 8), -20, 20)
    for k in range(i + 1):
        block -= box(x - 6 + 2.4 * k, x - 6 + 2.4 * k + 1.2, -8, -5.4, 13.6, 16)
save(block, os.path.join(HERE, 'bearing-coupon.stl'))
print('pieces', len(block.decompose()), 'size', [round(v, 1) for v in block.bounding_box()])
