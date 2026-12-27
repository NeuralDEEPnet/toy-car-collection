# Chomper

Dinosaur monster truck on 24 mm wheels: a jaw full of blunt teeth, two big eyes, claw stripes and a row of back plates.

![Chomper](renders/chomper-hero.png)

| | |
| --- | --- |
| Style | monster dinosaur truck |
| Size | 82.2 × 53.0 × 45.4 mm |
| Wheels | 24 mm petal by default, 2 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and 2 wheelsets. No screw, no glue |
| Ages | 3 and over: the roof add-ons are small parts |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its underside, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.2 mm layers, PLA): body 82 min and 22.7 g, wheelsets together 94 min and 19.3 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 82.2 × 34.8 × 36.9 | 1.57 mm | 2.69% | pass |
| wheelset | 2 | 24.0 × 24.0 × 53.0 | 4.99 mm | 0.83% | pass |

Each clip is calculated to hold its axle against a straight pull of about 36 N in PLA and 20 N in PETG. A pull on one wheel levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Rides the big wheelset: 24 mm wheels, with the same 7 mm axle and clip as every other car.
- Teeth, eyes and back plates are thick blunt shapes that are part of the body. The surfboard add-on does not sit flat on this roof and the kayak touches it very slightly; the other ten add-ons fit in CAD.
- Body solids are modelled in 3DJ CAD: [`src/chomper-shell.3dj.js`](src/chomper-shell.3dj.js). [`src/chomper.py`](src/chomper.py) adds windows, lamps, arches and bearings. There is no STEP export yet.
- An original design. It carries no brand name, model name, logo or badge.
