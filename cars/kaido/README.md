# Kaido

Extreme street tuner: a long low wedge nose with a shovel splitter, box flares, twin tail stacks leaning back, side flashes and a tall tower wing with pointed openings.

![Kaido](renders/kaido-hero.png)

| | |
| --- | --- |
| Style | tuner street coupe |
| Size | 76.1 × 32.0 × 31.0 mm |
| Wheels | 13 mm eight-spoke by default, 2 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and 2 wheelsets. No screw, no glue |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its underside, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.2 mm layers, PLA): body 73 min and 16.2 g, wheelsets together 33 min and 4.9 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 76.1 × 30.9 × 27.1 | 1.26 mm | 4.41% | pass |
| wheelset | 2 | 13.0 × 13.0 × 32.0 | 2.61 mm | 1.86% | pass |

**Track.** 32 mm at its widest, to run in standard orange die-cast track. By CAD it clears a loop of 89 mm radius without a roof add-on. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

Each clip is calculated to hold its axle against a straight pull of about 34 N in PLA and 18 N in PETG. A pull on one wheel levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The long low wedge nose, shovel splitter and box flares are drawn in the shell. The two tail stacks are solid bars, about 5 mm square in print, that lean back at more than 60 degrees from the bed, so they print without supports.
- The tower wing is one solid wall with three pointed openings through it: you can see through it and nothing bridges.
- Body solids are modelled in 3DJ CAD: [`src/kaido-shell.3dj.js`](src/kaido-shell.3dj.js). [`src/kaido.py`](src/kaido.py) adds windows, lamps, arches and bearings. There is no STEP export yet.
- An original design. It carries no brand name, model name, logo or badge.
