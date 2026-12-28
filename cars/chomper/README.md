# Chomper

Dinosaur monster truck on 24 mm wheels: a jaw full of blunt teeth, two big eyes, claw stripes and a row of back plates.

![Chomper](renders/chomper-hero.png)

| | |
| --- | --- |
| Style | monster dinosaur truck |
| Size | 82.2 × 56.0 × 45.4 mm |
| Wheels | 24 mm petal by default, 2 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and 2 wheelsets. No screw, no glue |
| Ages | 3 and over: the roof add-ons are small parts |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its underside, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.2 mm layers, PLA): body 93 min and 22.5 g, wheelsets together 97 min and 19.6 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 82.2 × 36.3 × 36.9 | 0.76 mm | 3.31% | review |
| wheelset | 2 | 24.0 × 24.0 × 56.0 | 4.89 mm | 0.81% | pass |

**Review.** It reads `review` because a little over 0.5% of the surface is within 0.8 mm of another face. Those spots are the thin edges round the wheel arches and lamps, not walls. Feel them on the first print and sand any that are sharp. No layer starts in mid-air.

**Steering.** Press down on one side and both axles turn 7 to 12 degrees by CAD, so the truck carves that way; let go and it runs straight. Not test-printed yet. See [steering trucks](../../docs/steering.md).

Each clip is calculated to hold its axle against a straight pull of about 39 N in PLA and 22 N in PETG. A pull on one wheel levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Rides the big wheelset: 24 mm wheels, with the same 7 mm axle and clip as every other car.
- Teeth, eyes and back plates are thick blunt shapes that are part of the body. The surfboard add-on does not sit flat on this roof and the kayak touches it very slightly; the other ten add-ons fit in CAD.
- Body solids are modelled in 3DJ CAD: [`src/chomper-shell.3dj.js`](src/chomper-shell.3dj.js). [`src/chomper.py`](src/chomper.py) adds windows, lamps, arches and bearings. There is no STEP export yet.
- An original design. It carries no brand name, model name, logo or badge.
