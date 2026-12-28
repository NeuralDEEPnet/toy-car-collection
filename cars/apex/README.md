# Apex

Time-attack hatch: box flares, a deep splitter with end fences, nose canards, a bonnet scoop, a rear diffuser and a giant wing with end plates.

![Apex](renders/apex-hero.png)

| | |
| --- | --- |
| Style | tuner time-attack hatch |
| Size | 73.9 × 32.0 × 35.3 mm |
| Wheels | 13 mm six-spoke by default, 2 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and 2 wheelsets. No screw, no glue |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its underside, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.2 mm layers, PLA): body 79 min and 17.6 g, wheelsets together 32 min and 4.9 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 73.9 × 30.9 × 31.4 | 1.20 mm | 3.92% | review |
| wheelset | 2 | 13.0 × 13.0 × 32.0 | 2.51 mm | 2.09% | pass |

**Review.** It reads `review` because a little over 0.5% of the surface is within 0.8 mm of another face. Those spots are the thin edges of the tail fins and louvres, not walls. Feel them on the first print and sand any that are sharp. No layer starts in mid-air.

**Track.** 32 mm at its widest, to run in standard orange die-cast track. By CAD it clears a loop of 89 mm radius without a roof add-on. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

Each clip is calculated to hold its axle against a straight pull of about 34 N in PLA and 18 N in PETG. A pull on one wheel levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Box flares, a deep splitter with end fences, nose canards and a three-fin diffuser.
- The giant wing is one solid wall with three pointed openings and a thick end plate on each side that rises from the deck.
- Body solids are modelled in 3DJ CAD: [`src/apex-shell.3dj.js`](src/apex-shell.3dj.js). [`src/apex.py`](src/apex.py) adds windows, lamps, arches and bearings. There is no STEP export yet.
- An original design. It carries no brand name, model name, logo or badge.
