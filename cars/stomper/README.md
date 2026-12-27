# Stomper

Monster pickup on 24 mm wheels: a tall cab, a roll bar with roof lamps, twin stacks, a bull bar and coil springs in relief along the sides.

![Stomper](renders/stomper-hero.png)

| | |
| --- | --- |
| Style | monster pickup |
| Size | 83.5 × 53.0 × 44.6 mm |
| Wheels | 24 mm hex by default, 2 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and 2 wheelsets. No screw, no glue |
| Ages | 3 and over: the roof add-ons are small parts |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its underside, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.2 mm layers, PLA): body 87 min and 24.2 g, wheelsets together 101 min and 19.9 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 83.5 × 37.4 × 36.1 | 1.60 mm | 2.37% | pass |
| wheelset | 2 | 24.0 × 24.0 × 53.0 | 2.16 mm | 0.52% | pass |

Each clip is calculated to hold its axle against a straight pull of about 36 N in PLA and 20 N in PETG. A pull on one wheel levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Rides the big wheelset: 24 mm wheels, 53 mm over the wheel faces, with the same 7 mm axle and clip as every other car.
- The roll bar has two pointed openings and three roof lamps. Coil springs are raised bars between the arches; they are decoration and do not move.
- Body solids are modelled in 3DJ CAD: [`src/stomper-shell.3dj.js`](src/stomper-shell.3dj.js). [`src/stomper.py`](src/stomper.py) adds windows, lamps, arches and bearings. There is no STEP export yet.
- An original design. It carries no brand name, model name, logo or badge.
