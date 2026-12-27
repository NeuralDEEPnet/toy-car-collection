# Apex

Time-attack hatch: box flares, a deep splitter with end fences, nose canards, a bonnet scoop, a rear diffuser and a giant wing with end plates.

![Apex](renders/apex-hero.png)

| | |
| --- | --- |
| Style | tuner time-attack hatch |
| Size | 79.2 × 37.4 × 35.3 mm |
| Wheels | 13 mm six-spoke by default, 2 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and 2 wheelsets. No screw, no glue |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its underside, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.2 mm layers, PLA): body 78 min and 20.6 g, wheelsets together 38 min and 5.7 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 79.2 × 36.3 × 31.4 | 1.44 mm | 4.01% | pass |
| wheelset | 2 | 13.0 × 13.0 × 37.4 | 2.61 mm | 1.84% | pass |

Each clip is calculated to hold its axle against a straight pull of about 40 N in PLA and 22 N in PETG. A pull on one wheel levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Box flares, a deep splitter with end fences, nose canards and a three-fin diffuser.
- The giant wing is one solid wall with three pointed openings and a thick end plate on each side that rises from the deck.
- Body solids are modelled in 3DJ CAD: [`src/apex-shell.3dj.js`](src/apex-shell.3dj.js). [`src/apex.py`](src/apex.py) adds windows, lamps, arches and bearings. There is no STEP export yet.
- An original design. It carries no brand name, model name, logo or badge.
