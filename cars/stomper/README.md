# Stomper

Monster pickup on 24 mm wheels: a tall cab, a roll bar with roof lamps, twin stacks, a bull bar and coil springs in relief along the sides.

![Stomper](renders/stomper-hero.png)

| | |
| --- | --- |
| Style | monster pickup |
| Size | 83.5 × 56.0 × 44.6 mm |
| Wheels | 24 mm hex by default, 2 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and 2 wheelsets. No screw, no glue |
| Ages | 3 and over: the roof add-ons are small parts |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its underside, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.2 mm layers, PLA): body 98 min and 23.9 g, wheelsets together 105 min and 20.2 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 83.5 × 37.4 × 36.1 | 0.87 mm | 3.07% | review |
| wheelset | 2 | 24.0 × 24.0 × 56.0 | 2.16 mm | 0.51% | pass |

**Review.** It reads `review` because a little over 0.5% of the surface is within 0.8 mm of another face. Those spots are the thin edges round the wheel arches and lamps, not walls. Feel them on the first print and sand any that are sharp. No layer starts in mid-air.

**Steering.** Press down on one side and both axles turn 7 to 12 degrees by CAD, so the truck carves that way; let go and it runs straight. Not test-printed yet. See [steering trucks](../../docs/steering.md).

Each clip is calculated to hold its axle against a straight pull of about 39 N in PLA and 22 N in PETG. A pull on one wheel levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Rides the big wheelset: 24 mm wheels, 56 mm over the wheel faces, with the same 7 mm axle and clip as every other car.
- The roll bar has two pointed openings and three roof lamps. Coil springs are raised bars between the arches; they are decoration and do not move.
- Body solids are modelled in 3DJ CAD: [`src/stomper-shell.3dj.js`](src/stomper-shell.3dj.js). [`src/stomper.py`](src/stomper.py) adds windows, lamps, arches and bearings. There is no STEP export yet.
- An original design. It carries no brand name, model name, logo or badge.
